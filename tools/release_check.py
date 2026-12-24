#!/usr/bin/env python3
"""Prueft Release-Vollstaendigkeit und lokale Links in Anleitungen und Release-Notizen.

Anlass: Bei v5.10.0 und v5.11.0 blieb der LLM-Kontext (Kernkarte) auf v5.9.0 stehen, und
Vermerke-PRs (nur AGENTS.md, release/, wiki/) bekamen keine CI, weil kein Workflow diese Pfade
abdeckte. Dieses Skript laeuft deshalb in `docs-check.yml` bei jedem PR.

Geprueft wird fuer die Version aus `qam/editions/v5_release.json`:
  1. `release/vX.Y.Z/README.md` existiert (Companion-Release-Notiz).
  2. `release/zenodo/metadata_vX_Y_Z.json` existiert.
  3. Kopfzeile der Kernkarte nennt vX.Y.Z (Schritt 3 der Datenbank-Anleitung).
  4. `wiki/Hinweise-fuer-LLMs.md` und `AGENTS.md` nennen vX.Y.Z.
Dazu: relative Markdown-Links in AGENTS.md, notes/anleitungen/*.md und release/v5*/README.md
zeigen auf vorhandene Dateien; in Release-Notizen genannte Pfade (`release/...`,
`notes/...`, `qam/...`) existieren.

Dazu das Menue `notes/MENUE.md`: jeder Ablauf (`notes/anleitungen/*.md`), jede Methode (`skills/*/`), jedes
Werkzeug (`tools/*`) und jeder MCP-Server (`mcp/*_server.py`) muss dort in Backticks stehen; jeder dort genannte
Pfad unter diesen Ordnern muss existieren.

Aufruf: python tools/release_check.py [--repo PFAD]
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

KERNKARTE = Path('notes/research/v4_8_0_r03_r12/llm/Kernkarte_Quantum_Sphaera_v1.md')
LINK = re.compile(r'\[[^\]]*\]\(([^)\s]+)\)')
TICK = re.compile(r'`((?:release|notes|qam|sources|paper|wiki|tools)/[^`\s*]+)`')
PLACEHOLDER = re.compile(r'[<>]|X\.Y|X_Y|vX|NN|\{')


def local_target(base: Path, target: str) -> Path | None:
    if re.match(r'^[a-z]+:', target) or target.startswith('#'):
        return None
    target = target.split('#', 1)[0]
    if not target or PLACEHOLDER.search(target):
        return None
    return (base / target).resolve()


MENU = Path('notes/MENUE.md')
MENU_PATH = re.compile(r'`((?:notes/anleitungen|skills|tools|mcp)/[^`\s]+?)/?`')


def menu_expected(root: Path) -> set[str]:
    """Pfade, die im Menue stehen muessen (Abstufung: Ablauf, Methode, Werkzeug, MCP-Server)."""
    out = {p.relative_to(root).as_posix() for p in (root / 'notes/anleitungen').glob('*.md') if p.name != 'README.md'}
    out |= {p.parent.relative_to(root).as_posix() for p in (root / 'skills').glob('*/SKILL.md')}
    out |= {p.relative_to(root).as_posix() for p in (root / 'tools').iterdir()
            if not p.name.startswith(('.', '_')) and p.name != '__pycache__'}
    out |= {p.relative_to(root).as_posix() for p in (root / 'mcp').glob('*_server.py')}
    return out


def menu_errors(root: Path) -> list[str]:
    menu = root / MENU
    if not menu.is_file():
        return [f'{MENU} fehlt']
    listed = {m.group(1) for m in MENU_PATH.finditer(menu.read_text(encoding='utf-8'))}
    errors = [f'{MENU}: {p} fehlt im Menue' for p in sorted(menu_expected(root) - listed)]
    errors += [f'{MENU}: {p} steht im Menue, existiert aber nicht' for p in sorted(listed)
               if not (root / p).exists() and not PLACEHOLDER.search(p)]
    return errors


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--repo', type=Path, default=Path(__file__).resolve().parents[1])
    root = ap.parse_args().repo.resolve()
    errors: list[str] = []

    version = json.loads((root / 'qam/editions/v5_release.json').read_text(encoding='utf-8'))['version']
    tag = 'v' + version
    under = tag.replace('.', '_')
    for rel in (f'release/{tag}/README.md', f'release/zenodo/metadata_{under}.json'):
        if not (root / rel).is_file():
            errors.append(f'{rel} fehlt (Version {tag} aus qam/editions/v5_release.json)')
    kk = root / KERNKARTE
    if not kk.is_file():
        errors.append(f'{KERNKARTE} fehlt')
    else:
        head = kk.read_text(encoding='utf-8').splitlines()[0]
        if tag not in head:
            errors.append(f'Kernkarte steht nicht auf {tag} (Kopfzeile: "{head}"); '
                          'Schritt 3 in notes/anleitungen/zenodo-datenbank-vorbereiten.md')
    for rel in ('wiki/Hinweise-fuer-LLMs.md', 'AGENTS.md'):
        if tag not in (root / rel).read_text(encoding='utf-8'):
            errors.append(f'{rel} nennt {tag} nicht')

    docs = [root / 'AGENTS.md', *sorted((root / 'notes/agents').glob('*.md')),
            *sorted((root / 'notes/anleitungen').glob('*.md')),
            *sorted(root.glob('release/v5*/README.md'))]
    for doc in docs:
        text = doc.read_text(encoding='utf-8')
        rel = doc.relative_to(root)
        for m in LINK.finditer(text):
            t = local_target(doc.parent, m.group(1))
            if t is not None and not t.exists():
                errors.append(f'{rel}: Link {m.group(1)} zeigt ins Leere')
        if rel.parts[0] == 'release':
            for m in TICK.finditer(text):
                p = m.group(1).rstrip('.,;:)')
                if not PLACEHOLDER.search(p) and not (root / p).exists():
                    errors.append(f'{rel}: Pfad {p} fehlt')

    errors.extend(menu_errors(root))

    for e in errors:
        print('FEHLER:', e)
    print(f'release_check {tag}: {len(docs)} Dokumente, {len(errors)} Fehler')
    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main())
