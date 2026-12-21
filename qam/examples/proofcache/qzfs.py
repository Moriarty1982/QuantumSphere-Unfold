"""Inhaltsadressierter Speicher nach dem ZFS-Vorbild von ``hdl/qstore.sv``, auf Dateiebene.

Dieselben Befehle wie der Zustandsspeicher des Coprozessors, aber fuer beliebige Dateien
(hier: die geprueften Modul-Artefakte ``*.oantt`` und Record-Packs von AnTT):

=========  ================================================================================
PUT        Datei ablegen; gleicher Inhalt (SHA-256) schon da -> derselbe Block (Dedup)
GET        lesen; jeder Block liegt zweimal (Spiegel a/b). Passt ein Spiegel nicht zur
           Pruefsumme, wird aus dem anderen gelesen und repariert (Selbstheilung)
SNAP       Schnappschuss: Zuordnung Pfad -> Block mit Merkle-Wurzel, nur lesbar
CLONE      neuer, schreibbarer Name auf denselben Bloecken
ROLLBACK   einen Schnappschuss in ein Verzeichnis zurueckschreiben
SCRUB      alle (oder eine Stichprobe der) Bloecke gegen ihre Pruefsumme lesen und reparieren;
           optional zusaetzlich eine fachliche Nachpruefung (z. B. ``antt-core``) aufrufen
DEL        Schnappschuss loeschen; Bloecke frei, wenn kein Schnappschuss mehr darauf zeigt (GC)
=========  ================================================================================

Wie in ``qstore.sv`` laeuft ein Pruefhash (``audit``) ueber alle PUT; zwei Laeufe mit gleichem
Pruefhash haben dieselben Inhalte in derselben Reihenfolge abgelegt. Das Ledger ist append-only
(eine JSON-Zeile je Ereignis, jede Zeile verkettet mit dem Hash der vorigen).

Nur Standardbibliothek. Pfade werden immer als Argument uebergeben.
"""

import hashlib
import json
import os
import random
import shutil
import time
from pathlib import Path


def canonical(value):
    """Gleiche Kanonform wie ``qam.store.registry.canonical``."""
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False)


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def merkle_root(entries):
    """Merkle-Wurzel ueber {pfad: blockhash}; Blaetter sortiert nach Pfad, leere Menge -> Hash von b''."""
    level = [hashlib.sha256(b'\x00' + p.encode('utf-8') + b'\x00' + bytes.fromhex(h)).digest()
             for p, h in sorted(entries.items())]
    if not level:
        return sha256(b'')
    while len(level) > 1:
        if len(level) % 2:
            level.append(level[-1])
        level = [hashlib.sha256(b'\x01' + level[i] + level[i + 1]).digest() for i in range(0, len(level), 2)]
    return level[0].hex()


class StoreError(Exception):
    pass


class QZFS:
    def __init__(self, root):
        self.root = Path(root)
        for sub in ('a', 'b', 'snaps'):
            (self.root / sub).mkdir(parents=True, exist_ok=True)
        self.ledger_path = self.root / 'ledger.jsonl'
        self.stats = {'put': 0, 'dedup': 0, 'repair': 0, 'bad': 0}

    # --- Bloecke -------------------------------------------------------------------------
    def _blk(self, mirror, h):
        return self.root / mirror / h[:2] / h

    def put_bytes(self, data):
        h = sha256(data)
        self.stats['put'] += 1
        pa, pb = self._blk('a', h), self._blk('b', h)
        if pa.exists() or pb.exists():
            self.stats['dedup'] += 1
            self.get(h)  # Treffer erst nach Pruefung zaehlen; repariert einen defekten Spiegel
            return h, True
        for p in (pa, pb):
            p.parent.mkdir(parents=True, exist_ok=True)
            tmp = p.with_suffix('.tmp')
            tmp.write_bytes(data)
            os.replace(tmp, p)
        return h, False

    def get(self, h):
        pa, pb = self._blk('a', h), self._blk('b', h)
        da = pa.read_bytes() if pa.exists() else None
        db = pb.read_bytes() if pb.exists() else None
        ok_a = da is not None and sha256(da) == h
        ok_b = db is not None and sha256(db) == h
        if ok_a and not ok_b:
            pb.parent.mkdir(parents=True, exist_ok=True)
            pb.write_bytes(da)
            self.stats['repair'] += 1
        elif ok_b and not ok_a:
            pa.parent.mkdir(parents=True, exist_ok=True)
            pa.write_bytes(db)
            self.stats['repair'] += 1
        elif not ok_a and not ok_b:
            self.stats['bad'] += 1
            raise StoreError(f'Block {h[:16]}: beide Spiegel falsch oder fehlend')
        return da if ok_a else db

    def blocks(self):
        seen = set()
        for mirror in ('a', 'b'):
            for p in (self.root / mirror).glob('??/*'):
                if not p.name.endswith('.tmp'):
                    seen.add(p.name)
        return sorted(seen)

    # --- Ledger --------------------------------------------------------------------------
    def _last_line_hash(self):
        if not self.ledger_path.exists():
            return sha256(b'')
        last = b''
        with open(self.ledger_path, 'rb') as f:
            for line in f:
                if line.strip():
                    last = line.strip()
        return sha256(last) if last else sha256(b'')

    def log(self, event, **fields):
        row = {'event': event, 'prev': self._last_line_hash(), **fields}
        with open(self.ledger_path, 'a', encoding='utf-8') as f:
            f.write(canonical(row) + '\n')
        return row

    def verify_ledger(self):
        prev = sha256(b'')
        if not self.ledger_path.exists():
            return True
        for line in self.ledger_path.read_bytes().splitlines():
            if not line.strip():
                continue
            if json.loads(line)['prev'] != prev:
                return False
            prev = sha256(line.strip())
        return True

    # --- Schnappschuesse -----------------------------------------------------------------
    def _snap_path(self, label):
        if not label or '/' in label or label.startswith('.'):
            raise StoreError(f'ungueltiger Name {label!r}')
        return self.root / 'snaps' / f'{label}.json'

    def snap_dir(self, label, directory, meta=None, keep=None):
        """SNAP: alle Dateien unter ``directory`` (Filter ``keep(relpath)``) ablegen."""
        directory = Path(directory)
        entries, audit, new, dedup = {}, sha256(b''), 0, 0
        for p in sorted(directory.rglob('*')):
            if not p.is_file():
                continue
            rel = p.relative_to(directory).as_posix()
            if keep and not keep(rel):
                continue
            h, hit = self.put_bytes(p.read_bytes())
            entries[rel] = h
            audit = sha256(bytes.fromhex(audit) + bytes.fromhex(h))
            dedup += hit
            new += not hit
        return self._write_snap(label, entries, meta or {}, audit, new, dedup)

    def _write_snap(self, label, entries, meta, audit, new=0, dedup=0, readonly=True):
        sp = self._snap_path(label)
        if sp.exists():
            raise StoreError(f'Schnappschuss {label} existiert schon (nur lesbar)')
        snap = {'format': 'qzfs-snap-v1', 'label': label, 'readonly': readonly, 'meta': meta,
                'entries': entries, 'merkle_root': merkle_root(entries), 'audit': audit}
        sp.write_text(canonical(snap), encoding='utf-8')
        self.log('SNAP', label=label, merkle_root=snap['merkle_root'], files=len(entries),
                 new_blocks=new, dedup_blocks=dedup, meta=meta)
        return snap

    def load_snap(self, label):
        sp = self._snap_path(label)
        if not sp.exists():
            raise StoreError(f'kein Schnappschuss {label}')
        snap = json.loads(sp.read_text(encoding='utf-8'))
        if merkle_root(snap['entries']) != snap['merkle_root']:
            raise StoreError(f'Schnappschuss {label}: Merkle-Wurzel stimmt nicht')
        return snap

    def snaps(self):
        return sorted(p.stem for p in (self.root / 'snaps').glob('*.json'))

    def clone(self, src, dst, meta=None):
        s = self.load_snap(src)
        return self._write_snap(dst, dict(s['entries']), {**s['meta'], **(meta or {}), 'clone_of': src},
                                s['audit'], readonly=False)

    def rollback(self, label, directory, clear=True):
        """ROLLBACK: Schnappschuss nach ``directory`` schreiben (vorher leeren, wenn ``clear``)."""
        snap = self.load_snap(label)
        directory = Path(directory)
        if clear and directory.exists():
            shutil.rmtree(directory)
        directory.mkdir(parents=True, exist_ok=True)
        for rel, h in snap['entries'].items():
            out = directory / rel
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_bytes(self.get(h))
        self.log('ROLLBACK', label=label, merkle_root=snap['merkle_root'], files=len(snap['entries']))
        return snap

    def delete(self, label):
        self._snap_path(label).unlink()
        live = set()
        for other in self.snaps():
            live.update(self.load_snap(other)['entries'].values())
        freed = 0
        for h in self.blocks():
            if h not in live:
                for m in ('a', 'b'):
                    p = self._blk(m, h)
                    if p.exists():
                        p.unlink()
                freed += 1
        self.log('DEL', label=label, freed_blocks=freed)
        return freed

    # --- Scrub ---------------------------------------------------------------------------
    def scrub(self, fraction=1.0, seed=0, recheck=None, label=None):
        """SCRUB: Bloecke gegen Pruefsumme lesen (und reparieren).

        ``fraction`` < 1 zieht eine Stichprobe (Saat ``seed``). ``recheck(label)`` ist eine optionale
        fachliche Nachpruefung (z. B. ``antt-core`` mit dem langsamen Kern) und gibt
        ``(ok: bool, info: dict)`` zurueck.
        """
        blocks = self.blocks()
        if fraction < 1.0:
            rng = random.Random(seed)
            blocks = sorted(rng.sample(blocks, max(1, round(fraction * len(blocks))))) if blocks else []
        before = dict(self.stats)
        bad = []
        for h in blocks:
            try:
                self.get(h)
            except StoreError:
                bad.append(h)
        result = {'checked': len(blocks), 'repaired': self.stats['repair'] - before['repair'], 'bad': bad}
        if recheck is not None and label is not None:
            t0 = time.time()
            ok, info = recheck(label)
            result['recheck'] = {'label': label, 'ok': ok, 'seconds': round(time.time() - t0, 2), **info}
        self.log('SCRUB', fraction=fraction, seed=seed, **{k: v for k, v in result.items() if k != 'bad'},
                 bad_blocks=len(bad))
        return result
