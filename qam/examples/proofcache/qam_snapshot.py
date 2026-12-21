"""Kommandozeile zum QAM-ZFS-Speicher fuer den Rattle-Bootstrap.

  save PREFIX DIR [--only NAME]       Schnappschuss PREFIX-<zeit> von DIR (nur lesbar, Merkle-Wurzel)
  restore-latest PREFIX DIR           juengsten Schnappschuss PREFIX-* nach DIR zurueckschreiben; Rueckgabe 1, wenn keiner
  ingest-stage1 WORK SALT             fertige Schritte eines frueheren stage0.sh-Laufs (ohne memo.py) in den Memo-Index
                                      uebernehmen: jede Datei NAME mit src/StepNAME.antt (``evaluate``) und jedes
                                      src/SyntaxN_x.antt mit Logdatei ohne Fehler (``parse``-Pruefung)
  scrub [--fraction F] [--seed S]     SCRUB ueber alle Bloecke
  report                              Schnappschuesse, Bloecke, Memo-Eintraege

Speicher: ``$QAM_STORE``.
"""

import argparse
import hashlib
import json
import os
import sys
import time
from pathlib import Path

from qam.examples.proofcache.memo import Memo, antt_parts
from qam.examples.proofcache.qzfs import QZFS, StoreError, canonical


def store():
    return QZFS(os.environ['QAM_STORE'])


def latest(s, prefix):
    cands = [n for n in s.snaps() if n.startswith(prefix + '-')]
    return max(cands, key=lambda n: s.load_snap(n)['meta'].get('time', 0)) if cands else None


def ingest_one(m, args, salt):
    parts = antt_parts(args, salt, m.lib_hash)
    m.remember_parts(f'{args[0]} {args[-2] if args[0] == "nf" else args[-1]}', parts)
    return hashlib.sha256(canonical(parts).encode()).hexdigest()


def ingest_stage1(work, salt):
    os.environ['QAM_SALT'] = salt
    m = Memo()
    os.chdir(work)
    n_nf = n_check = 0
    for step in sorted(Path('src').glob('Step*.antt')):
        name = step.stem[4:]
        out = Path(name)
        if not out.is_file():
            continue
        args = ['nf', '--whole', '--step-limit', '400000000000', '--memory-limit', '256GiB',
                str(step), 'value']
        key = ingest_one(m, args, salt)
        h, _ = m.store.put_bytes(out.read_bytes())
        m.record(key, {'stdout': h, 'seconds': None, 'cmd': 'nf', 'file': str(step), 'ingested': True})
        n_nf += 1
    for mod in sorted(Path('src').glob('Syntax*.antt')):
        log = Path(f'{mod.stem}.log')
        nxt_done = log.is_file() and 'error' not in log.read_text(errors='replace').lower()
        if not nxt_done:
            continue
        args = ['check', '--step-limit', '400000000000', str(mod)]
        key = ingest_one(m, args, salt)
        h, _ = m.store.put_bytes(log.read_bytes())
        m.record(key, {'stdout': h, 'seconds': None, 'cmd': 'check', 'file': str(mod), 'ingested': True})
        n_check += 1
    return {'nf': n_nf, 'check': n_check}


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest='cmd', required=True)
    a1 = sub.add_parser('save'); a1.add_argument('prefix'); a1.add_argument('dir'); a1.add_argument('--only')
    a2 = sub.add_parser('restore-latest'); a2.add_argument('prefix'); a2.add_argument('dir')
    a3 = sub.add_parser('ingest-stage1'); a3.add_argument('work'); a3.add_argument('salt')
    a4 = sub.add_parser('scrub'); a4.add_argument('--fraction', type=float, default=1.0); a4.add_argument('--seed', type=int, default=0)
    sub.add_parser('report')
    a = ap.parse_args()
    s = store()
    if a.cmd == 'save':
        label = f'{a.prefix}-{time.time():.0f}'
        keep = (lambda rel: rel == a.only) if a.only else None
        snap = s.snap_dir(label, a.dir, meta={'time': time.time(), 'dir': os.path.abspath(a.dir)}, keep=keep)
        print(json.dumps({'label': label, 'files': len(snap['entries']), 'merkle_root': snap['merkle_root']}))
    elif a.cmd == 'restore-latest':
        label = latest(s, a.prefix)
        if not label:
            sys.exit(1)
        snap = s.rollback(label, a.dir, clear=False)
        for rel in snap['entries']:
            p = Path(a.dir) / rel
            if p.name == 'antt':
                p.chmod(0o755)
        print(json.dumps({'label': label, 'files': len(snap['entries']), 'merkle_root': snap['merkle_root']}))
    elif a.cmd == 'ingest-stage1':
        print(json.dumps(ingest_stage1(a.work, a.salt)))
    elif a.cmd == 'scrub':
        r = s.scrub(fraction=a.fraction, seed=a.seed)
        print(json.dumps({k: (len(v) if k == 'bad' else v) for k, v in r.items()}))
    else:
        memo = list((Path(os.environ['QAM_STORE']) / 'memo').glob('*/*'))
        print(json.dumps({'snaps': s.snaps(), 'blocks': len(s.blocks()), 'memo_entries': len(memo),
                          'ledger_ok': s.verify_ledger()}, indent=1))


if __name__ == '__main__':
    main()
