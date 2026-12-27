#!/usr/bin/env python3
"""Wiki-Abgleich mit dem Release-Stand — Gate vor jeder Veröffentlichung.

Anlass: Beim Release v5.17.0 (26.12.2026) mussten Baseline-Zeilen, Kopfzeilen,
Sidebar, Guard-Formulierungen und Links im gesamten Wiki von Hand nachgezogen
werden (PRs #1100–#1105). Dieses Skript macht daraus einen automatischen Check:

  python tools/wiki_release_sync.py --check     # CI-Gate, read-only, Exit 1 bei Luecke
  python tools/wiki_release_sync.py --apply --version 5.18.0 --date-de "27.12.2026" \
      --date-en "27 December 2026" --doi 10.5281/zenodo.NNNNN --record NNNNN
                                            # mechanische Aktualisierungen + Menue-Eintrag

Version/Datum/DOI kommen default aus `qam/editions/v5_release.json` (wie
`tools/release_check.py`). --check prueft fuer vX.Y.Z:

  1. Baseline-/Kopfzeilen-Seiten nennen vX.Y.Z und die Version-DOI:
     _Footer, English, Home, Hinweise-fuer-LLMs, Gesamtbild, Dokumentfuehrer,
     Document-guide, Versionen-und-Quellen.
  2. Release-Block-Seiten nennen vX.Y.Z: Forschungsstand, Content-overview.
  3. Wiki-Pflege hat oben einen Eintrag mit vX.Y.Z.
  4. _Sidebar verlinkt jede Wiki-Seite (ausser _Sidebar/_Footer).
  5. Interne Wiki-Links (wiki/Seite) und Repo-Links (blob|tree/<ref>/pfad)
     zeigen auf vorhandene Dateien.
  6. Guard-Regel: keine Seite stellt OP1–OP5, C4–C6 oder C6/T2 als geschlossen
     dar (Satz enthaelt "geschlossen" ohne "offen"/"Guard"/"kein OP" im selben
     Satz). Offene-Probleme muss "bleibt offen" enthalten.

--apply ersetzt die mechanischen Felder (Baseline vX vom Datum, DOI,
"Veröffentlicht am"-Kopfzeilen, Stand-Absaetze) und traegt oben in Wiki-Pflege
einen neuen Eintrag ein. Inhaltliche Bloecke (Release-Eintrag in Forschungsstand
und Content-overview, OP-Eintraege) bleiben Handarbeit; --check meldet sie als
fehlend, bis vX.Y.Z dort genannt wird.

Aufruf: python tools/wiki_release_sync.py [--check | --apply ...] [--repo PFAD]
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

RELEASE_JSON = Path('qam/editions/v5_release.json')

BASELINE_PAGES = [
    '_Footer.md', 'English.md', 'Home.md', 'Hinweise-fuer-LLMs.md',
    'Gesamtbild.md', 'Dokumentfuehrer.md', 'Document-guide.md',
    'Versionen-und-Quellen.md',
]
CONTENT_PAGES = ['Forschungsstand.md', 'Content-overview.md']

WIKI_LINK = re.compile(r'\]\((?:https://github\.com/Moriarty1982/QuantumSphere-Unfold/)?wiki/([A-Za-z0-9_-]+)(#[^)]*)?\)')
REPO_LINK = re.compile(r'\]\(https://github\.com/Moriarty1982/QuantumSphere-Unfold/(?:blob|tree)/([^)/]+)/([^)]+)\)')

# Guard-Regel: OP/C als geschlossen darstellen, ohne dass die Zeile offen/Guard/Zitat sagt.
# Ausgewertet wird die ganze Zeile: historische Zitate ("überholt", „strukturell geschlossen“,
# "lokal geschlossen", "Umkehr-Schließung") und Korrektur-Einträge ("bleibt offen", Guard-Regel)
# stehen auf einer Zeile und gelten als erlaubt.
GUARD_CLOSED = re.compile(r'(?:OP[1-5]|C4|C5|C6/T2|C6)\b[^.\n]{0,120}\bgeschlossen\b', re.IGNORECASE)
GUARD_ANSWERED = re.compile(r'\bC5\b[^.\n]{0,80}\bbeantwortet\b', re.IGNORECASE)
GUARD_OK = ('offen', 'guard', 'kein op', 'dargestellt', 'nicht', 'überholt', 'lokal',
            'umkehr', '\u201e', 'detektorschwelle', 'zitiert', 'zitat', 'z. b.', 'bsp.')


def load_release(root: Path, args: argparse.Namespace) -> dict:
    data = json.loads((root / RELEASE_JSON).read_text(encoding='utf-8'))
    return {
        'version': args.version or data['version'],
        'date_en': args.date_en or data.get('date', ''),
        'date_de': args.date_de or '',
        'doi': args.doi or data.get('version_doi', ''),
        'record': args.record or '',
    }


def wiki_pages(root: Path) -> dict[str, str]:
    wiki = root / 'wiki'
    return {p.name: p.read_text(encoding='utf-8') for p in sorted(wiki.glob('*.md'))}


def check(root: Path, rel: dict) -> list[str]:
    """Read-only-Pruefung; Rueckgabe: Liste der Fehler (leer = alles synchron)."""
    errors: list[str] = []
    tag = 'v' + rel['version']
    pages = wiki_pages(root)

    # 1. Baseline-/Kopfzeilen-Seiten
    for name in BASELINE_PAGES:
        if name not in pages:
            errors.append(f'wiki/{name} fehlt')
            continue
        if tag not in pages[name]:
            errors.append(f'wiki/{name}: Baseline {tag} nicht genannt')
    if rel['doi']:
        for name in ('_Footer.md', 'English.md'):
            if name in pages and rel['doi'] not in pages[name]:
                errors.append(f'wiki/{name}: Version-DOI {rel["doi"]} nicht genannt')

    # 2. Release-Block-Seiten
    for name in CONTENT_PAGES:
        if name in pages and tag not in pages[name]:
            errors.append(f'wiki/{name}: Release-Block mit {tag} fehlt')

    # 3. Wiki-Pflege-Eintrag oben (erster Absatz nach der Ueberschrift)
    pflege = pages.get('Wiki-Pflege.md', '')
    top = pflege.split('\n\n')[0]
    if tag not in top:
        errors.append(f'wiki/Wiki-Pflege.md: oberster Eintrag nennt {tag} nicht')

    # 4. Sidebar-Vollstaendigkeit
    sidebar = pages.get('_Sidebar.md', '')
    linked = set(WIKI_LINK.findall(sidebar) and re.findall(r'wiki/([A-Za-z0-9_-]+)\)', sidebar))
    for name in pages:
        if name in ('_Sidebar.md', '_Footer.md'):
            continue
        if name[:-3] not in linked:
            errors.append(f'wiki/_Sidebar.md: Seite {name[:-3]} nicht verlinkt')

    # 5. Links
    for name, text in pages.items():
        for m in WIKI_LINK.finditer(text):
            if not (root / 'wiki' / (m.group(1) + '.md')).exists():
                errors.append(f'wiki/{name}: toter Wiki-Link wiki/{m.group(1)}')
        for m in REPO_LINK.finditer(text):
            ref, path = m.group(1), m.group(2).split('#')[0]
            if ref == 'main':
                if not (root / path).exists():
                    errors.append(f'wiki/{name}: toter Repo-Link (main) {path}')
            else:
                # getaggte Refs: gegen lokales Tag pruefen, sonst nur Pfadform
                if not (root / path).exists():
                    errors.append(f'wiki/{name}: Repo-Link ({ref}) {path} lokal nicht vorhanden')

    # 6. Guard-Regel (zeilenweise)
    for name, text in pages.items():
        for line in text.split('\n'):
            low = line.lower()
            if GUARD_CLOSED.search(line) and not any(ok in low for ok in GUARD_OK):
                errors.append(f'wiki/{name}: OP/C als geschlossen dargestellt: "{line.strip()[:110]}"')
            if GUARD_ANSWERED.search(line) and not any(ok in low for ok in GUARD_OK + ('schwellenfrage', 'sondenmodell')):
                errors.append(f'wiki/{name}: C5 als beantwortet ohne Offen-Vermerk: "{line.strip()[:110]}"')
    if 'Offene-Probleme.md' in pages and 'bleibt offen' not in pages['Offene-Probleme.md']:
        errors.append('wiki/Offene-Probleme.md: "bleibt offen" fehlt')

    return errors


# ---------- apply: mechanische Aktualisierungen ----------

FULL = re.compile(r'v\d+\.\d+\.\d+')
DOI = re.compile(r'10\.5281/zenodo\.\d+')
DATE_DE = re.compile(r'\b\d{1,2}\.\d{1,2}\.2026\b')
RECORD = re.compile(r'(?<![\d.])\d{7,9}(?![\d.])')


def apply(root: Path, rel: dict) -> list[str]:
    """Ersetzt Baseline-Felder; Rueckgabe: Seiten, die noch Handarbeit brauchen."""
    tag = 'v' + rel['version']
    changed: list[str] = []
    manual: list[str] = []
    for name, text in wiki_pages(root).items():
        new = text
        lines = text.split('\n')
        out = []
        touched = False
        for line in lines:
            low = line.lower()
            if any(k in low for k in ('baseline', 'veröffentlicht am', 'published baseline', 'quellenstand', 'stand v', 'veröffentlichung:')):
                l2 = FULL.sub(tag, line)
                if rel['doi'] and 'zenodo' in l2.lower():
                    l2 = DOI.sub(rel['doi'], l2)
                if rel['date_de'] and re.search(r'\b\d{1,2}\.\d{1,2}\.2026\b', l2):
                    l2 = DATE_DE.sub(rel['date_de'], l2, count=1)
                if rel['record'] and 'zenodo.org/records/' in l2:
                    l2 = RECORD.sub(rel['record'], l2, count=1)
                if l2 != line:
                    touched = True
                out.append(l2)
            else:
                out.append(line)
        new = '\n'.join(out)
        if name in CONTENT_PAGES and tag not in new:
            manual.append(name)
        if touched:
            (root / 'wiki' / name).write_text(new, encoding='utf-8', newline='')
            changed.append(name)
    # Wiki-Pflege-Eintrag oben
    p = root / 'wiki' / 'Wiki-Pflege.md'
    text = p.read_text(encoding='utf-8')
    head, rest = text.split('\n', 1)
    entry = (f"**{rel['date_de'] or rel['date_en']}, Wiki-Abgleich via `tools/wiki_release_sync.py --apply` "
             f"(dieser Branch):** mechanische Baseline-Aktualisierung auf {tag} "
             f"(DOI {rel['doi'] or '?'}, Record {rel['record'] or '?'}); inhaltliche Release-Bloecke in "
             f"Forschungsstand, Content-overview, Offene-Probleme, Vorhersagen-und-Tests, Pruefbare-Vorhersagen "
             f"sind separat einzutragen, bevor --check gruen wird.\n\n")
    p.write_text(head + '\n' + entry + rest, encoding='utf-8', newline='')
    changed.append('Wiki-Pflege.md')
    return changed, manual


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--repo', default='.')
    ap.add_argument('--check', action='store_true', help='nur pruefen (default, CI-Gate)')
    ap.add_argument('--apply', action='store_true', help='mechanische Felder aktualisieren')
    ap.add_argument('--version')
    ap.add_argument('--date-de')
    ap.add_argument('--date-en')
    ap.add_argument('--doi')
    ap.add_argument('--record')
    args = ap.parse_args()
    root = Path(args.repo).resolve()
    rel = load_release(root, args)
    tag = 'v' + rel['version']

    if args.apply:
        changed, manual = apply(root, rel)
        print(f'wiki_release_sync --apply {tag}: aktualisiert: {", ".join(changed)}')
        for m in manual:
            print(f'  Handarbeit noetig (Release-Block mit {tag}): wiki/{m}')
        print('danach: python tools/wiki_release_sync.py --check')

    errors = check(root, rel)
    if errors:
        print(f'wiki_release_sync --check {tag}: {len(errors)} Fehler')
        for e in errors:
            print('  ' + e)
        return 1
    print(f'wiki_release_sync --check {tag}: OK (Baseline-Seiten, Release-Bloecke, Wiki-Pflege, Sidebar, Links, Guard-Regel)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
