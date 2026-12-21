"""Beweispruefungen von AnTT (Rattles Beweispruefer) ueber den QAM-ZFS-Speicher cachen und messen.

Jeder Lauf ("Build") bekommt ein leeres Cache-Verzeichnis oder den ROLLBACK eines frueheren Schnappschusses,
ruft ``antt check`` auf und legt das danach vorhandene Cache-Verzeichnis als neuen Schnappschuss ab (SNAP).
Ob ein Artefakt wiederverwendet wird, entscheidet AnTT selbst (VALIDITY: Build-ID, Quellhash, Lesespuren);
der Speicher liefert nur die Bytes, sichert sie (Spiegel, Pruefsummen, Merkle-Wurzel, Ledger) und erlaubt
SNAPSHOT/ROLLBACK/SCRUB.

    python -m qam.examples.proofcache.antt_experiment --antt BIN/antt --antt-core BIN/antt-core \
        --lib-root ANTT/lib --work DIR --out RESULT.json

Szenarien (alle auf einer Kopie von ``lib/``):
  S1 std kalt             leerer Cache
  S2 std warm             ROLLBACK von S1
  S3 std nach Aenderung   ein Lemma am Ende eines Moduls angehaengt, ROLLBACK von S2
  S4 reals kalt           eigener leerer Cache (Vergleich)
  S5 reals ueber std      ROLLBACK von S2: das zweite Projekt nutzt die std-Beweise mit
  S6 SCRUB                ein Spiegel-Byte gekippt; Pruefsummen-Scrub + Nachpruefung mit antt-core
  S7 Build-ID             gleiche Bytes, aber Artefakt-Kopfzeile ``--@ kernel`` verfaelscht -> wird nicht genommen
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import time
from pathlib import Path

from qam.examples.proofcache.qzfs import QZFS, canonical, sha256


def header(path):
    """Textkopf eines .oantt-Artefakts (Zeilen ``--@ key value``)."""
    head = {}
    with open(path, 'rb') as f:
        for raw in f:
            if not raw.startswith(b'--@ '):
                break
            key, _, val = raw[4:].decode('utf-8', 'replace').rstrip('\n').partition(' ')
            head.setdefault(key, []).append(val)
    return head


def claims(cache_dir):
    """QAM-Aussagen je geprueftem Modul: Schluessel, Status, Hash (Kanonform siehe Entwurf)."""
    out = []
    for p in sorted(Path(cache_dir).rglob('*.oantt')):
        if '.decls.' in p.name:
            continue
        h = header(p)
        if 'module' not in h:
            continue
        axioms = [a for a in h.get('axioms', []) if a.strip()]
        key = {
            'checker': 'antt',
            'kernel_build_id': h.get('kernel', [''])[0],
            'format': h.get('antt-checked', [''])[0],
            'module': h['module'][0],
            'source': h.get('source', [''])[0],
            'imports': sorted(h.get('import', [])),
            'saw': sorted(h.get('saw', [])),
            'limits': sorted(v for k, vs in h.items() if 'limit' in k for v in vs),
        }
        status = 'axiom-gestuetzt' if axioms else 'hergeleitet'
        out.append({'module': key['module'], 'claim_hash': sha256(canonical(key).encode()),
                    'content': h.get('content', [''])[0], 'seal': h.get('seal', [''])[0],
                    'status': status, 'axioms': axioms})
    return out


class Experiment:
    def __init__(self, antt, antt_core, work, jobs):
        self.antt, self.antt_core, self.jobs = antt, antt_core, jobs
        self.work = Path(work)
        self.store = QZFS(self.work / 'store')
        self.rows = []

    def build(self, label, src, base=None, extra=()):
        cache = self.work / 'cache' / label
        if cache.exists():
            shutil.rmtree(cache)
        if base:
            self.store.rollback(base, cache)
        else:
            cache.mkdir(parents=True)
        before = {p.relative_to(cache).as_posix(): sha256(p.read_bytes()) for p in cache.rglob('*') if p.is_file()}
        env = dict(os.environ, ANTT_CACHE_DIR=str(cache.resolve()))
        t0 = time.time()
        r = subprocess.run([self.antt, 'check', '-j', str(self.jobs), *extra, str(src)], env=env,
                           capture_output=True, text=True)
        dt = time.time() - t0
        (self.work / f'{label}.log').write_text(r.stdout + '\n--- stderr ---\n' + r.stderr)
        after = {p.relative_to(cache).as_posix(): sha256(p.read_bytes()) for p in cache.rglob('*') if p.is_file()}
        changed = sorted(k for k in after if before.get(k) != after[k])
        snap = self.store.snap_dir(label, cache, meta={'src': str(src), 'base': base, 'rc': r.returncode,
                                                       'seconds': round(dt, 2)})
        cl = claims(cache)
        row = {'label': label, 'base': base, 'rc': r.returncode, 'seconds': round(dt, 2),
               'files': len(after), 'files_written': len(changed),
               'modules_rewritten': sorted(c[:-6] for c in changed if c.endswith('.oantt') and '/' not in c),
               'merkle_root': snap['merkle_root'], 'claims': len(cl),
               'claims_axiom': sum(c['status'] != 'hergeleitet' for c in cl),
               'store_blocks': len(self.store.blocks()),
               'store_bytes': sum((self.store.root / 'a' / h[:2] / h).stat().st_size for h in self.store.blocks()),
               'tail': (r.stdout + r.stderr).strip().splitlines()[-3:]}
        row['modules_rewritten_n'] = len(row['modules_rewritten'])
        if len(row['modules_rewritten']) > 12:
            row['modules_rewritten'] = row['modules_rewritten'][:12] + ['...']
        self.rows.append(row)
        print(json.dumps({k: v for k, v in row.items() if k != 'modules_rewritten'}, ensure_ascii=False), flush=True)
        return row, cl

    def recheck(self, label):
        """Fachliche Nachpruefung: Artefakte mit antt-core (langsamer, bewiesener Kern) neu pruefen."""
        d = self.work / 'scrub' / label
        self.store.rollback(label, d)
        r = subprocess.run([self.antt_core, str(d)], capture_output=True, text=True)
        (self.work / f'scrub_{label}.log').write_text(r.stdout + '\n--- stderr ---\n' + r.stderr)
        return r.returncode == 0, {'rc': r.returncode, 'tail': (r.stdout + r.stderr).strip().splitlines()[-3:]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--antt', required=True)
    ap.add_argument('--antt-core', required=True)
    ap.add_argument('--lib-root', required=True, help='Pfad zu antt/lib (wird kopiert, symlinks aufgeloest)')
    ap.add_argument('--work', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('-j', '--jobs', type=int, default=os.cpu_count() or 1)
    ap.add_argument('--skip-recheck', action='store_true')
    a = ap.parse_args()

    work = Path(a.work)
    if work.exists():
        shutil.rmtree(work)
    lib = work / 'lib'
    shutil.copytree(a.lib_root, lib, symlinks=False)
    ex = Experiment(a.antt, a.antt_core, work, a.jobs)
    res = {'jobs': a.jobs}

    s1, cl1 = ex.build('S1_std_kalt', lib / 'src')
    s2, cl2 = ex.build('S2_std_warm', lib / 'src', base='S1_std_kalt')
    res['S2_same_merkle_as_S1'] = s1['merkle_root'] == s2['merkle_root']

    # S3: ein Lemma an ein Blatt-Modul anhaengen (Modul, das kein anderes importiert, aus S1 ermittelt)
    target = choose_leaf(lib / 'src')
    res['S3_edited_file'] = str(target.relative_to(lib))
    with open(target, 'a', encoding='utf-8') as f:
        f.write('\n\nqam_probe_lemma : Type 0 → Type 0\nqam_probe_lemma A = A\n')
    s3, _ = ex.build('S3_std_edit', lib / 'src', base='S2_std_warm')

    s4, _ = ex.build('S4_reals_kalt', lib / 'reals')
    s5, cl5 = ex.build('S5_reals_ueber_std', lib / 'reals', base='S3_std_edit')

    # Dedup ueber Projekte: wie viele Bloecke von S5 lagen schon aus S3 vor?
    e3 = set(ex.store.load_snap('S3_std_edit')['entries'].values())
    e5 = ex.store.load_snap('S5_reals_ueber_std')['entries']
    res['S5_blocks_shared_with_std'] = sum(h in e3 for h in e5.values())
    res['S5_blocks_total'] = len(e5)

    # S6: Scrub
    h = next(iter(e5.values()))
    pa = ex.store._blk('a', h)
    data = bytearray(pa.read_bytes())
    data[len(data) // 2] ^= 0x01
    pa.write_bytes(bytes(data))
    res['S6_scrub'] = ex.store.scrub(recheck=None if a.skip_recheck else ex.recheck, label='S2_std_warm')

    # S7: verfaelschte Build-ID -> AnTT nimmt das Artefakt nicht (Schluessel vollstaendig?)
    forged = work / 'cache' / 'S7'
    ex.store.rollback('S2_std_warm', forged)
    n = 0
    for p in forged.glob('*.oantt'):
        b = p.read_bytes()
        b2 = re.sub(rb'^--@ kernel [0-9a-f]+', b'--@ kernel ' + b'0' * 40, b, count=1, flags=re.M)
        if b2 != b:
            p.write_bytes(b2)
            n += 1
    ex.store.snap_dir('S7_forged_src', forged)
    s7, _ = ex.build('S7_buildid_gefaelscht', lib / 'src', base='S7_forged_src')
    res['S7_forged_files'] = n

    res['rows'] = ex.rows
    res['claims_S2'] = {'n': len(cl2), 'axiom_gestuetzt': [c['module'] for c in cl2 if c['status'] != 'hergeleitet']}
    res['claims_sample'] = cl2[:3]
    res['ledger_ok'] = ex.store.verify_ledger()
    res['store_stats'] = ex.store.stats
    Path(a.out).write_text(json.dumps(res, ensure_ascii=False, indent=1))
    print('fertig', a.out)


def choose_leaf(src):
    """Ein Modul, dessen Name in keiner anderen Datei als Import vorkommt (Blatt), deterministisch."""
    files = sorted(src.rglob('*.antt'))
    texts = {p: p.read_text(encoding='utf-8', errors='replace') for p in files}
    for p in files:
        stem = p.stem
        if stem in ('mod', 'lib') or p.parent == src:
            continue
        if not any(re.search(rf'\b{re.escape(stem)}\b', t) for q, t in texts.items() if q != p):
            return p
    return files[-1]


if __name__ == '__main__':
    main()
