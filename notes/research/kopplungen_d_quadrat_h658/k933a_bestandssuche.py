#!/usr/bin/env python3
"""k933a (H658, Teil D): Bestandssuche nach einer Skala, an der Kopplungen zu lesen sind. Aufruf aus dem Repo-Wurzelordner."""
import pathlib
import re

ORTE = ["notes", "wiki", "sources/research/parts"]
A = re.compile(r"Renormierung|renormal|Maßstab|Skala μ|laufende Kopplung|running coupling|μ\s*=", re.I)
B = re.compile(r"Kopplung|coupling", re.I)
root = pathlib.Path(__file__).resolve().parents[3]
hits = []
for o in ORTE:
    for p in sorted((root / o).rglob("*")):
        if p.suffix not in (".md", ".tex") or "kopplungen_d_quadrat_h658" in str(p):
            continue
        try:
            for n, line in enumerate(p.read_text(encoding="utf-8", errors="ignore").splitlines(), 1):
                if A.search(line) and B.search(line):
                    hits.append((str(p.relative_to(root)), n, line.strip()[:260]))
        except OSError:
            pass
files = sorted({h[0] for h in hits})
print(f"d_zeilen = {len(hits)}")
print(f"d_dateien = {len(files)}")
for f in files:
    print(f"## {f} ({sum(1 for h in hits if h[0] == f)})")
for h in hits:
    print(f"{h[0]}:{h[1]}: {h[2]}")
