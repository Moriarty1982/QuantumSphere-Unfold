"""Inhaltsadressierte Memoisierung einzelner Build-Schritte im QAM-ZFS-Speicher.

Zwei Einsatzarten, beide ohne Aenderung am Rattle-Repository:

``antt``  als ``$ANTT`` fuer ``reference/stage0/stage0.sh`` (Stufe 1 des Bootstraps). Jeder Schritt dort ist ein
          eigener Prozess ``antt nf|check ... src/NAME.antt ...``. Zwei Schluesselarten (``QAM_KEY``):

          ``trace`` (Vorgabe, wenn ``strace`` da ist): pruefende Spur wie in Shake. Beim Fehlschlag laeuft antt unter
          ``strace``; jede Datei, die antt oeffnet oder prueft (auch fehlende), und jeder Ordner, den es auflistet,
          kommt mit Fingerabdruck in die Spur. Ein Treffer verlangt Salz und Argumente gleich und alle Fingerabdruecke
          unveraendert. Gilt also genau fuer die Module, die antt tatsaechlich liest; eine Aenderung an einem
          nicht gelesenen Modul in ``logic/`` oder ``reference/`` laesst den Schritt gueltig. Ein statischer
          Modulgraph reicht dafuer nicht: antt liest u. a. die Einzeldateien der std-Teile (siehe Ergebnisnotiz).
          Ausgenommen sind System-Pfade, ``ANTT_CACHE_DIR``, der Speicher und der Ordner des antt-Programms (das
          steckt im Salz).

          ``libraries`` (PR #1022): Salz + Argumente ohne Speichergrenzen + Inhalt von ``src/NAME.antt`` und der
          Module des eigenen Projekts, die es transitiv einbindet + je eingehaengter Bibliothek ein Hash.

          Ergebnis: Standardausgabe (``nf``) bzw. nur der Erfolg (``check``). Bei einem Fehlschlag nennt das
          Protokoll (``why``), was sich geaendert hat (Spur: der erste geaenderte Pfad).

``step``  als ``$RUN_UNDER`` fuer die Compiler-Schritte der Stufen 2 bis 5 (``COMPILER STEP ... --output OUT``).
          Schluessel: Inhalt des Compilers, Schritt, Argumente, Inhalt jeder genannten Datei und bei einer Wurzel
          ``*.rt`` aller ``*.rt`` darunter. Ergebnis: die Datei ``--output``.

Nur Erfolge (Rueckgabe 0) werden abgelegt. Treffer und Fehlschlaege kommen als JSON-Zeile nach ``$QAM_MEMO_LOG``.
Umgebung: ``QAM_STORE`` (Speicherwurzel), ``QAM_REAL_ANTT``, ``QAM_SALT``, ``QAM_KEY`` (``trace``/``libraries``),
``QAM_MEMO=off`` schaltet nur ab.
"""

import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

from qam.examples.proofcache.qzfs import QZFS, canonical

DROP_WITH_VALUE = {'--process-memory', '--memory-limit'}
PROJECT_FILE = 'antt-project.json'


def file_hash(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def project_of(path):
    """Ordner und Inhalt der naechsten ``antt-project.json`` ueber ``path`` (wie antt selbst sucht)."""
    d = Path(path).resolve().parent
    for p in [d, *d.parents]:
        if (p / PROJECT_FILE).is_file():
            return p, json.loads((p / PROJECT_FILE).read_text(encoding='utf-8'))
    return None, {}


def src_dir(lib, project=None):
    """Quellordner einer Bibliothek: ``src/`` oder der Ordner, den ``"src"`` in ``antt-project.json`` nennt."""
    if project is None:
        pf = lib / PROJECT_FILE
        project = json.loads(pf.read_text(encoding='utf-8')) if pf.is_file() else {}
    return (lib / project.get('src', 'src')).resolve()


def build_closure(path, name='Build'):
    """Hash von ``path`` und aller transitiv per ``from NAME.X use`` / ``use NAME.X`` eingebundenen Module des eigenen
    Projekts unter ``src/`` (``NAME`` ist der Projektname, beim Bootstrap ``Build``)."""
    src = Path(path).parent
    while src.name != 'src' and src.parent != src:
        src = src.parent
    if src.name != 'src':
        src = Path(path).parent
    pat = re.compile(r'^(?:from|use)\s+' + re.escape(name) + r'\.([A-Za-z0-9_.]+)', re.M)
    seen, todo, out = set(), [Path(path)], []
    while todo:
        p = todo.pop()
        if p in seen or not p.exists():
            continue
        seen.add(p)
        text = p.read_bytes()
        out.append((p.relative_to(src).as_posix() if p.is_relative_to(src) else p.name,
                    hashlib.sha256(text).hexdigest()))
        for m in pat.findall(text.decode('utf-8', 'replace')):
            parts = m.split('.')
            for k in range(len(parts), 0, -1):  # laengster Anfang, der ein Modul ist (wie antt)
                cand = src.joinpath(*parts[:k]).with_suffix('.antt')
                if cand.exists():
                    todo.append(cand)
                    break
    return sorted(out)


def libraries(root, project):
    """Alle Bibliotheken, die das Projekt in ``root`` transitiv einhaengt: {Ordner: Bibliotheksname}."""
    found, todo = {}, [(root, project)]
    while todo:
        d, proj = todo.pop()
        for rel in proj.get('mounts', {}).values():
            lib = (d / rel).resolve()
            if lib in found or lib == root:
                continue
            pf = lib / PROJECT_FILE
            sub = json.loads(pf.read_text(encoding='utf-8')) if pf.is_file() else {}
            found[lib] = sub.get('name', lib.name)
            todo.append((lib, sub))
    return found


class LibraryHashes:
    """Hash je Bibliothek: Projektdatei und alle Dateien unter ``src/``. Zwischengespeichert unter
    ``STORE/libs/`` mit einer Signatur aus Pfad, Groesse und Aenderungszeit jeder Datei, damit nicht jeder der
    rund tausend antt-Prozesse alle Bibliotheken neu liest. Mit ``frozen`` (``$QAM_LIBS_FROZEN``) gilt
    innerhalb eines Bootstrap-Laufs, in dem die Quellen feststehen, der erste berechnete Hash jeder Bibliothek
    weiter, ohne erneutes Durchgehen der Dateien; qam_bootstrap.sh legt die Datei je Lauf neu an."""

    def __init__(self, cache_dir=None, frozen=None):
        self.cache = Path(cache_dir) if cache_dir else None
        if self.cache:
            self.cache.mkdir(parents=True, exist_ok=True)
        self.frozen = Path(frozen) if frozen else None
        self.known = json.loads(self.frozen.read_text()) if self.frozen and self.frozen.is_file() else {}

    def __call__(self, lib):
        if str(lib) in self.known:
            return self.known[str(lib)]
        h = self.compute(lib)
        if self.frozen:
            cur = json.loads(self.frozen.read_text()) if self.frozen.is_file() else {}
            cur[str(lib)] = h
            self.known.update(cur)
            tmp = self.frozen.with_name(f'{self.frozen.name}.{os.getpid()}.tmp')
            tmp.write_text(json.dumps(cur, sort_keys=True))
            os.replace(tmp, self.frozen)
        return h

    @staticmethod
    def files(lib):
        out = []
        if (lib / PROJECT_FILE).is_file():
            out.append(lib / PROJECT_FILE)
        src = src_dir(lib)
        if src.is_dir():
            for dirpath, dirnames, filenames in os.walk(src):
                dirnames.sort()
                out.extend(Path(dirpath) / f for f in sorted(filenames))
        return out

    def compute(self, lib):
        files = self.files(lib)
        sig = hashlib.sha256()
        for f in files:
            st = f.stat()
            sig.update(f'{Path(os.path.relpath(f, lib)).as_posix()}\0{st.st_size}\0{st.st_mtime_ns}\n'.encode())
        sig = sig.hexdigest()
        cf = self.cache / (hashlib.sha256(str(lib).encode()).hexdigest()[:32] + '.json') if self.cache else None
        if cf and cf.is_file():
            c = json.loads(cf.read_text())
            if c.get('sig') == sig:
                return c['hash']
        h = hashlib.sha256()
        for f in files:
            h.update(f'{Path(os.path.relpath(f, lib)).as_posix()}\0{file_hash(f)}\n'.encode())
        h = h.hexdigest()
        if cf:
            tmp = cf.with_name(f'{cf.name}.{os.getpid()}.tmp')
            tmp.write_text(json.dumps({'lib': str(lib), 'sig': sig, 'hash': h}))
            os.replace(tmp, cf)
        return h


# --- Spur-Schluessel: was antt beim Lauf tatsaechlich anfasst ----------------------------------------------------------
#
# Ein statischer Modulgraph aus den ``use``-Zeilen reicht nicht: antt liest auch Module, die als Teile (ein Ordner mit
# einer Datei je Eintrag, etwa ``std/src/Bool/false.antt``) kommen, und prueft Ordner und fehlende Dateien. Darum zeichnet
# memo.py bei jedem Fehlschlag mit ``strace`` auf, welche Pfade antt oeffnet, prueft oder auflistet, und haelt fuer jeden
# Pfad einen Fingerabdruck fest (Inhalt, Ordnerliste oder „fehlt“). Ein spaeterer Aufruf mit gleichen Argumenten ist
# ein Treffer, wenn jeder aufgezeichnete Pfad noch denselben Fingerabdruck hat (pruefende Spur wie bei Shake bzw.
# „Build Systems a la Carte“). Das ist so fein wie antts eigener Cache: was antt nicht ansieht, kann sein Ergebnis
# nicht aendern. Nicht aufgezeichnet werden antts Cache-Ordner (antt prueft ihn selbst, und er wird mitgesichert),
# System-Pfade und /proc; antt selbst haengt an der Build-ID im Salz.

TRACE_LINE = re.compile(r'^\d+\s+(\w+)\((?:(?:AT_FDCWD|\d+)<([^>]*)>, )?"((?:[^"\\]|\\.)*)"')
DIR_LINE = re.compile(r'^\d+\s+getdents64\(\d+<([^>]*)>')
SYSTEM_PREFIXES = ('/proc/', '/sys/', '/dev/', '/etc/', '/usr/', '/lib/', '/lib64/', '/bin/', '/sbin/', '/run/')


def strace_paths(text):
    """Absolute Pfade aus einer ``strace -f -y -s 4096``-Ausgabe: (gelesene/gepruefte Pfade, aufgelistete Ordner)."""
    import codecs
    paths, dirs = set(), set()
    for line in text.splitlines():
        m = DIR_LINE.match(line)
        if m:
            dirs.add(m.group(1))
            continue
        m = TRACE_LINE.match(line)
        if not m or m.group(1) in ('execve', 'unlink', 'unlinkat', 'rename', 'renameat', 'renameat2', 'mkdir',
                                   'mkdirat', 'chdir'):
            continue
        raw = codecs.escape_decode(m.group(3).encode('latin-1', 'backslashreplace'))[0]
        name = raw.decode('utf-8', 'surrogateescape')
        if not name:
            continue
        base = m.group(2) or os.getcwd()
        paths.add(os.path.normpath(os.path.join(base, name)))
    return paths, dirs


class Fingerprints:
    """Fingerabdruck eines Pfads: ('f', Inhalts-Hash), ('d', Hash der Namensliste) oder ('-',) fuer „fehlt“.
    Pfade ausserhalb von ``volatile`` (dem Arbeitsordner des Schritts) gelten mit ``frozen`` fuer den ganzen Lauf.

    Ausnahme ``volatile/src/Lib.antt``: stage0.sh haengt dort je fertigem Schritt eine Zeile ``pub mod NAME`` an, in
    der Reihenfolge, in der die parallelen Schritte fertig werden. Fingerabdruck ist dann ('l', Zeilen); in der Spur
    bleiben nur die Zeilen der Module, deren Datei antt im Schritt gelesen hat (``trace_deps``), und die Spur gilt,
    solange diese Zeilen noch da sind."""

    def __init__(self, frozen=None, volatile=None):
        self.frozen = Path(frozen) if frozen else None
        self.volatile = str(volatile) if volatile else None
        self.known = json.loads(self.frozen.read_text()) if self.frozen and self.frozen.is_file() else {}
        self.fresh = {}

    def stable(self, path):
        return not (self.volatile and (path == self.volatile or path.startswith(self.volatile + os.sep)))

    def __call__(self, path, listed=False):
        k = ('D:' if listed else 'F:') + path
        if self.stable(path) and k in self.known:
            return self.known[k]
        if self.volatile and path == os.path.join(self.volatile, 'src', 'Lib.antt') and os.path.isfile(path):
            fp = ['l', sorted({x.strip() for x in Path(path).read_text(errors='surrogateescape').splitlines()
                               if x.strip()})]
        elif listed and os.path.isdir(path):
            fp = ['d', hashlib.sha256('\0'.join(sorted(os.listdir(path))).encode('utf-8', 'surrogateescape')).hexdigest()]
        elif os.path.isfile(path):
            fp = ['f', file_hash(path)]
        elif os.path.isdir(path):
            fp = ['d']
        else:
            fp = ['-']
        if self.stable(path):
            self.known[k] = self.fresh[k] = fp
        return fp

    def save(self):
        if not (self.frozen and self.fresh):
            return
        cur = json.loads(self.frozen.read_text()) if self.frozen.is_file() else {}
        cur.update(self.fresh)
        tmp = self.frozen.with_name(f'{self.frozen.name}.{os.getpid()}.tmp')
        tmp.write_text(json.dumps(cur, sort_keys=True))
        os.replace(tmp, self.frozen)
        self.fresh = {}


def trace_deps(paths, dirs, fp, ignore=()):
    """Fingerabdruecke der aufgezeichneten Pfade, ohne System-Pfade und ``ignore`` (Praefixe)."""
    keep = lambda p: not p.startswith(SYSTEM_PREFIXES) and not any(p == i or p.startswith(i + os.sep) for i in ignore)
    deps = {p: fp(p) for p in sorted(paths) if keep(p)}
    deps.update({'ls:' + d: fp(d, listed=True) for d in sorted(dirs) if keep(d)})
    for p, v in deps.items():  # Modulliste: nur Zeilen der Module, die antt in diesem Schritt gelesen hat
        if v[0] == 'l':
            src = os.path.dirname(p)
            v[1] = [x for x in v[1] if x.startswith('pub mod ') and
                    deps.get(os.path.join(src, x[8:].strip() + '.antt'), ['-'])[0] == 'f']
    return deps


def trace_holds(deps, fp):
    """Erster Pfad, dessen Fingerabdruck sich geaendert hat, oder None."""
    for p, old in deps.items():
        now = fp(p[3:], listed=True) if p.startswith('ls:') else fp(p)
        if old[0] == 'l' and now[0] == 'l':
            if not set(old[1]) <= set(now[1]):
                return p
        elif now != old:
            return p
    return None


def antt_parts(args, salt, lib_hash=None):
    """Bestandteile des Bibliotheks-Schluessels eines antt-Aufrufs (PR #1022): Argumente ohne Speichergrenzen, das eigene
    Modul mit seinen Importen im eigenen Projekt und je eingehaengter Bibliothek ein Hash. Gilt ohne ``strace``
    (``QAM_KEY=libraries``); sonst entscheidet die Spur (``run_antt``)."""
    lib_hash = lib_hash or LibraryHashes()
    norm, own, libs, skip = [], [], {}, False
    for a in args:
        if skip:
            skip = False
            continue
        if a in DROP_WITH_VALUE:
            skip = True
            continue
        if a.endswith('.antt') and os.path.isfile(a):
            norm.append('<file>')
            root, proj = project_of(a)
            own.append(build_closure(a, proj.get('name', 'Build')))
            if root is not None:
                for lib, name in libraries(root, proj).items():
                    if name in libs:  # zwei Bibliotheken gleichen Namens: Ordner anhaengen
                        name = f'{name}@{lib.name}-{hashlib.sha256(str(lib).encode()).hexdigest()[:8]}'
                    libs[name] = lib_hash(lib)
        else:
            norm.append(a)
    return {'kind': 'antt', 'salt': salt, 'args': norm, 'files': own, 'libs': dict(sorted(libs.items()))}


def trace_base(args, salt):
    """Grundschluessel fuer die Spuren eines antt-Aufrufs: Salz, Arbeitsordner und Argumente ohne Speichergrenzen."""
    norm, skip = [], False
    for a in args:
        if skip:
            skip = False
            continue
        if a in DROP_WITH_VALUE:
            skip = True
            continue
        norm.append(a)
    return hashlib.sha256(canonical({'kind': 'antt-trace', 'salt': salt, 'cwd': os.getcwd(),
                                     'args': norm}).encode()).hexdigest()


def antt_key(args, salt, lib_hash=None):
    return hashlib.sha256(canonical(antt_parts(args, salt, lib_hash)).encode()).hexdigest()


def why_changed(old, new):
    """Welche Bestandteile eines frueheren Schluessels sich geaendert haben (fuer das Protokoll bei Fehlschlag)."""
    if not old:
        return ['neu']
    out = [k for k in ('salt', 'args') if old.get(k) != new.get(k)]
    if old.get('files') != new.get('files'):
        o = {n: h for f in old.get('files', []) for n, h in f}
        n = {n: h for f in new.get('files', []) for n, h in f}
        out += [f'modul:{m}' for m in sorted(set(o) | set(n)) if o.get(m) != n.get(m)]
    ol, nl = old.get('libs', {}), new.get('libs', {})
    out += [f'bibliothek:{m}' for m in sorted(set(ol) | set(nl)) if ol.get(m) != nl.get(m)]
    return out or ['gleich']


def rt_tree(root):
    d = Path(root).parent
    return sorted((p.relative_to(d).as_posix(), file_hash(p)) for p in d.rglob('*.rt'))


def step_key(argv, salt):
    compiler, rest = argv[0], argv[1:]
    out, parts, i = None, [], 0
    while i < len(rest):
        a = rest[i]
        if a == '--output' and i + 1 < len(rest):
            out = rest[i + 1]
            parts.append(['--output', os.path.basename(out)])
            i += 2
            continue
        if os.path.isfile(a):
            parts.append(['file', os.path.basename(a), file_hash(a)] + (rt_tree(a) if a.endswith('.rt') else []))
        else:
            parts.append(a)
        i += 1
    key = hashlib.sha256(canonical({'kind': 'step', 'salt': salt, 'compiler': file_hash(compiler),
                                    'args': parts}).encode()).hexdigest()
    return key, out


class Memo:
    def __init__(self):
        self.store = QZFS(os.environ['QAM_STORE'])
        self.index = Path(os.environ['QAM_STORE']) / 'memo'
        self.index.mkdir(exist_ok=True)
        self.salt = os.environ.get('QAM_SALT', '')
        self.logf = os.environ.get('QAM_MEMO_LOG')
        self.lib_hash = LibraryHashes(Path(os.environ['QAM_STORE']) / 'libs', os.environ.get('QAM_LIBS_FROZEN'))

    def log(self, **row):
        if self.logf:
            with open(self.logf, 'a', encoding='utf-8') as f:
                f.write(json.dumps(row) + '\n')

    def lookup(self, key):
        p = self.index / key[:2] / key
        if not p.exists():
            return None
        return json.loads(p.read_text())

    def record(self, key, entry):
        p = self.index / key[:2] / key
        p.parent.mkdir(exist_ok=True)
        tmp = p.with_name(f'{key}.{os.getpid()}.tmp')
        tmp.write_text(canonical(entry))
        os.replace(tmp, p)

    def _name_path(self, name):
        h = hashlib.sha256(name.encode()).hexdigest()
        return self.index.parent / 'memo-by-name' / h[:2] / h

    def last_parts(self, name):
        """Schluesselbestandteile des zuletzt abgelegten Laufs desselben Schritts (Name und Befehl)."""
        p = self._name_path(name)
        return json.loads(p.read_text()) if p.exists() else None

    def remember_parts(self, name, parts):
        p = self._name_path(name)
        p.parent.mkdir(parents=True, exist_ok=True)
        tmp = p.with_name(f'{p.name}.{os.getpid()}.tmp')
        tmp.write_text(canonical(parts))
        os.replace(tmp, p)


def key_mode():
    """``trace`` (Vorgabe, braucht ``strace``) oder ``libraries`` (Schluessel je Bibliothek, PR #1022)."""
    mode = os.environ.get('QAM_KEY')
    if mode:
        return mode
    return 'trace' if shutil.which('strace') else 'libraries'


STRACE = ['strace', '-f', '-qq', '-y', '-s', '4096', '--seccomp-bpf', '-e', 'trace=%file,getdents64']
MAX_TRACES = 8


def run_antt(args):
    real = os.environ['QAM_REAL_ANTT']
    if os.environ.get('QAM_MEMO') == 'off' or not args or args[0] not in ('nf', 'check'):
        os.execv(real, [real, *args])
    m = Memo()
    if key_mode() == 'trace':
        return run_antt_trace(args, m, real)
    return run_antt_libraries(args, m, real)


def run_antt_trace(args, m, real):
    t0 = time.time()
    name = next((a for a in args if a.endswith('.antt')), '')
    root = project_of(name)[0] if name and os.path.isfile(name) else None
    frozen = os.environ.get('QAM_LIBS_FROZEN')
    fp = Fingerprints(frozen + '.fp' if frozen else None, volatile=root)
    base = trace_base(args, m.salt)
    tdir = m.index.parent / 'trace' / base[:2] / base
    entries = sorted(tdir.glob('*.json'), key=lambda e: e.stat().st_mtime, reverse=True)[:MAX_TRACES] \
        if tdir.is_dir() else []
    why = None
    for e in entries:
        t = json.loads(e.read_text())
        changed = trace_holds(t['deps'], fp)
        if changed is None:
            try:
                sys.stdout.buffer.write(m.store.get(t['stdout']))
                sys.stdout.flush()
                fp.save()
                m.log(t=time.time(), kind='antt', cmd=args[0], file=name, hit=True, key=e.stem[:16], mode='trace',
                      deps=len(t['deps']), saved=t.get('seconds'), cost=round(time.time() - t0, 3))
                return 0
            except Exception as err:  # defekter Block: neu rechnen
                m.log(kind='antt', file=name, error=str(err))
        why = why or changed
    t1 = time.time()
    with tempfile.TemporaryDirectory() as tmp:
        log = os.path.join(tmp, 'strace.txt')
        r = subprocess.run([*STRACE, '-o', log, real, *args], stdout=subprocess.PIPE)
        text = Path(log).read_text(encoding='latin-1')
    sys.stdout.buffer.write(r.stdout)
    sys.stdout.flush()
    dt = time.time() - t1
    n = 0
    if r.returncode == 0:
        paths, dirs = strace_paths(text)
        ignore = [p for p in (os.environ.get('ANTT_CACHE_DIR'), os.environ.get('QAM_STORE'),
                              os.path.dirname(os.path.realpath(real))) if p]
        deps = trace_deps(paths, dirs, fp, [os.path.realpath(p) for p in ignore] + ignore)
        n = len(deps)
        h, _ = m.store.put_bytes(r.stdout)
        entry = {'deps': deps, 'stdout': h, 'seconds': round(dt, 2), 'cmd': args[0], 'file': name}
        tdir.mkdir(parents=True, exist_ok=True)
        ek = hashlib.sha256(canonical(deps).encode()).hexdigest()
        tmpf = tdir / f'{ek}.{os.getpid()}.tmp'
        tmpf.write_text(canonical(entry))
        os.replace(tmpf, tdir / f'{ek}.json')
        fp.save()
    m.log(t=time.time(), kind='antt', cmd=args[0], file=name, hit=False, mode='trace', rc=r.returncode,
          seconds=round(dt, 2), overhead=round(t1 - t0, 3), deps=n,
          why=[why if why else 'neu'])
    return r.returncode


def run_antt_libraries(args, m, real):
    t0 = time.time()
    parts = antt_parts(args, m.salt, m.lib_hash)
    key = hashlib.sha256(canonical(parts).encode()).hexdigest()
    hit = m.lookup(key)
    name = next((a for a in args if a.endswith('.antt')), '')
    step_name = f'{args[0]} {name}'
    if hit:
        try:
            sys.stdout.buffer.write(m.store.get(hit['stdout']))
            sys.stdout.flush()
            m.log(t=time.time(), kind='antt', cmd=args[0], file=name, hit=True, key=key[:16],
                  saved=hit.get('seconds'), cost=round(time.time() - t0, 3))
            return 0
        except Exception as e:  # defekter Block: neu rechnen
            m.log(kind='antt', file=name, error=str(e))
    t1 = time.time()
    r = subprocess.run([real, *args], stdout=subprocess.PIPE)
    sys.stdout.buffer.write(r.stdout)
    sys.stdout.flush()
    dt = time.time() - t1
    if r.returncode == 0:
        h, _ = m.store.put_bytes(r.stdout)
        m.record(key, {'stdout': h, 'seconds': round(dt, 2), 'cmd': args[0], 'file': name})
    why = why_changed(m.last_parts(step_name), parts)
    if r.returncode == 0:
        m.remember_parts(step_name, parts)
    m.log(t=time.time(), kind='antt', cmd=args[0], file=name, hit=False, key=key[:16], rc=r.returncode,
          seconds=round(dt, 2), overhead=round(t1 - t0, 3), why=why)
    return r.returncode


def run_step(argv):
    if os.environ.get('QAM_MEMO') == 'off':
        os.execv(argv[0], argv)
    m = Memo()
    t0 = time.time()
    key, out = step_key(argv, m.salt)
    hit = m.lookup(key) if out else None
    if hit:
        try:
            data = m.store.get(hit['output'])
            tmp = out + '.qam'
            with open(tmp, 'wb') as f:
                f.write(data)
            os.chmod(tmp, hit.get('mode', 0o644))
            os.replace(tmp, out)
            m.log(t=time.time(), kind='step', step=argv[1], out=os.path.basename(out), hit=True,
                  saved=hit.get('seconds'), cost=round(time.time() - t0, 3))
            return 0
        except Exception as e:
            m.log(kind='step', out=out, error=str(e))
    t1 = time.time()
    r = subprocess.run(argv)
    dt = time.time() - t1
    if r.returncode == 0 and out and os.path.isfile(out):
        h, _ = m.store.put_bytes(Path(out).read_bytes())
        m.record(key, {'output': h, 'seconds': round(dt, 2), 'step': argv[1],
                       'mode': os.stat(out).st_mode & 0o777})
    m.log(t=time.time(), kind='step', step=argv[1], out=os.path.basename(out or ''), hit=False,
          rc=r.returncode, seconds=round(dt, 2), overhead=round(t1 - t0, 3))
    return r.returncode


def main():
    mode, args = sys.argv[1], sys.argv[2:]
    sys.exit(run_antt(args) if mode == 'antt' else run_step(args))


if __name__ == '__main__':
    main()
