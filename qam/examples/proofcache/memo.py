"""Inhaltsadressierte Memoisierung einzelner Build-Schritte im QAM-ZFS-Speicher.

Zwei Einsatzarten, beide ohne Aenderung am Rattle-Repository:

``antt``  als ``$ANTT`` fuer ``reference/stage0/stage0.sh`` (Stufe 1 des Bootstraps). Jeder Schritt dort ist ein
          eigener Prozess ``antt nf|check ... src/NAME.antt ...``. Schluessel: Salz (Build-ID von antt und Hash der
          eingebundenen Bibliotheken) + Argumente ohne Speichergrenzen + Inhalt von ``src/NAME.antt`` und aller
          Module, die es transitiv ueber ``from Build.X use`` einbindet. Ergebnis: Standardausgabe (``nf``)
          bzw. nur der Erfolg (``check``).

``step``  als ``$RUN_UNDER`` fuer die Compiler-Schritte der Stufen 2 bis 5 (``COMPILER STEP ... --output OUT``).
          Schluessel: Inhalt des Compilers, Schritt, Argumente, Inhalt jeder genannten Datei und bei einer Wurzel
          ``*.rt`` aller ``*.rt`` darunter. Ergebnis: die Datei ``--output``.

Nur Erfolge (Rueckgabe 0) werden abgelegt. Treffer und Fehlschlaege kommen als JSON-Zeile nach ``$QAM_MEMO_LOG``.
Umgebung: ``QAM_STORE`` (Speicherwurzel), ``QAM_REAL_ANTT``, ``QAM_SALT``, ``QAM_MEMO=off`` schaltet nur ab.
"""

import hashlib
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

from qam.examples.proofcache.qzfs import QZFS, canonical

IMPORT = re.compile(r'^from Build\.([A-Za-z0-9_]+) use', re.M)
DROP_WITH_VALUE = {'--process-memory', '--memory-limit'}


def file_hash(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def build_closure(path):
    """Hash von ``path`` und aller transitiv per ``from Build.X use`` eingebundenen Module unter ``src/``."""
    src = Path(path).parent
    seen, todo, out = set(), [Path(path)], []
    while todo:
        p = todo.pop()
        if p in seen or not p.exists():
            continue
        seen.add(p)
        text = p.read_bytes()
        out.append((p.name, hashlib.sha256(text).hexdigest()))
        for m in IMPORT.findall(text.decode('utf-8', 'replace')):
            todo.append(src / f'{m}.antt')
    return sorted(out)


def antt_key(args, salt):
    norm, files, skip = [], [], False
    for a in args:
        if skip:
            skip = False
            continue
        if a in DROP_WITH_VALUE:
            skip = True
            continue
        if a.endswith('.antt') and os.path.isfile(a):
            norm.append('<file>')
            files.append(build_closure(a))
        else:
            norm.append(a)
    return hashlib.sha256(canonical({'kind': 'antt', 'salt': salt, 'args': norm, 'files': files}).encode()).hexdigest()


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


def run_antt(args):
    real = os.environ['QAM_REAL_ANTT']
    if os.environ.get('QAM_MEMO') == 'off' or not args or args[0] not in ('nf', 'check'):
        os.execv(real, [real, *args])
    m = Memo()
    t0 = time.time()
    key = antt_key(args, m.salt)
    hit = m.lookup(key)
    name = next((a for a in args if a.endswith('.antt')), '')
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
    m.log(t=time.time(), kind='antt', cmd=args[0], file=name, hit=False, key=key[:16], rc=r.returncode,
          seconds=round(dt, 2), overhead=round(t1 - t0, 3))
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
