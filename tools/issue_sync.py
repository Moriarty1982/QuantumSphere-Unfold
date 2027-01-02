#!/usr/bin/env python3
"""GitHub-Issues automatisch mit dem Forschungsstand synchron halten.

Anlass: Die OP-Issues (#10 OP1, #11 OP4, #12 OP5, #13 C5, #14 C6/T2, #15 MM/HC,
#16 Cartan/HC, #131 OP3, #189 OP2) und das Register #17 sollen nach jeder
Forschungsrunde aktuell sein, ohne dass das von Hand passiert. Dieses Skript
leitet die Zuordnung aus dem Wiki ab (Forschungsstand, Offene-Probleme,
Vorhersagen-und-Tests, Pruefbare-Vorhersagen, Forschungslinie, Inhalt) und
vergleicht sie mit den Runden, die in den Issue-Kommentaren schon genannt sind
(stateless: neueste genannte Runde pro Issue via `gh issue comments`).

  python tools/issue_sync.py --check    # CI-Gate: Exit 1, wenn ein Issue eine
                                        # Runde nicht nennt, die das Wiki hat
  python tools/issue_sync.py --apply    # postet je Issue einen Fortschritts-
                                        # kommentar mit den fehlenden Runden
                                        # (Format siehe Skill qsc-open-points)

Voraussetzung fuer --apply: gh ist angemeldet (lokal) bzw. GH_TOKEN mit
issues:write in CI. --check liest nur (issues:read).

Guard-Regel: Kommentare stellen kein OP als geschlossen dar; jeder Kommentar
endet mit dem Offen-Vermerk. Wiki-Zeilen, die die Guard-Regel verletzen wuerden,
werden nicht uebernommen.

Aufruf: python tools/issue_sync.py [--check | --apply] [--repo PFAD] [--gh-repo Moriarty1982/QuantumSphere-Unfold]
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

GH_REPO = 'Moriarty1982/QuantumSphere-Unfold'

# OP-Thema -> Issue (siehe Skill qsc-open-points; Titel vor Verwendung gegen gh pruefen)
OP_ISSUES = {
    'OP1': 10, 'OP4': 11, 'OP5': 12, 'C5': 13, 'C6/T2': 14, 'C6': 14,
    'MM/HC': 15, 'CARTAN/HC': 16, 'OP3': 131, 'OP2': 189,
}
REGISTER_ISSUE = 17

WIKI_SOURCES = [
    'wiki/Forschungsstand.md', 'wiki/Offene-Probleme.md',
    'wiki/Vorhersagen-und-Tests.md', 'wiki/Pruefbare-Vorhersagen.md',
    'wiki/Forschungslinie.md', 'wiki/Inhalt.md',
]

ROUND = re.compile(r'v5-r(\d+)')
# Zukunftsnennungen zaehlen nicht als bereits kommentierte Runde. Der Abgleich
# endet beim ersten Rundenverweis nach der Zukunftsformulierung und nur innerhalb
# derselben Zeile, damit ein tatsaechlicher Bericht davor erhalten bleibt.
FUTURE_ROUND_CLAUSE = re.compile(
    r'(?i)(?:nächst\w*\s+freie\s+(?:nummern|runde|runden)'
    r'|next\s+free\s+(?:numbers?|rounds?)'
    r'|nächst\w*\s+(?:test|schritt)'
    r'|next\s+(?:test|step))[^.\r\n]*?v5-r\d+')
OPTAG = re.compile(r'\b(OP[1-5]|C4|C5|C6/T2|C6|MM/HC|Cartan/HC)\b', re.IGNORECASE)
GUARD_BAD = re.compile(r'(?:OP[1-5]|C4|C5|C6/T2|C6)\b[^.\n]{0,120}\bgeschlossen\b', re.IGNORECASE)
GUARD_OK = ('offen', 'guard', 'kein op', 'dargestellt', 'nicht', 'überholt', 'lokal',
            'umkehr', '\u201e', 'detektorschwelle', 'zitiert', 'zitat')

OFFEN_VERMERK = ('Guard-Regel: OP1–OP5, C5 und C6/T2 bleiben offen; kein OP wird als '
                 'geschlossen dargestellt. Quelle: Wiki (Forschungsstand / Offene-Probleme), '
                 'geprüft von tools/wiki_release_sync.py --check.')


def collect_rounds(root: Path) -> dict[int, dict]:
    """Runden -> {op-tags, excerpts} aus den Wiki-Quellen."""
    rounds: dict[int, dict] = {}
    for src in WIKI_SOURCES:
        p = root / src
        if not p.exists():
            continue
        for line in p.read_text(encoding='utf-8').split('\n'):
            m = ROUND.search(line)
            if not m:
                continue
            n = int(m.group(1))
            tags = {t.upper().replace('CARTAN/HC', 'CARTAN/HC') for t in OPTAG.findall(line)}
            if GUARD_BAD.search(line) and not any(ok in line.lower() for ok in GUARD_OK):
                continue  # Guard-Verletzung nicht in Issues übernehmen
            entry = rounds.setdefault(n, {'ops': set(), 'lines': []})
            entry['ops'] |= tags
            if len(entry['lines']) < 3:
                entry['lines'].append(line.strip()[:280])
    return rounds


def issue_bodies(issue: int, gh_repo: str) -> list[str]:
    """Alle Kommentar-Texte eines Issues (gh api, --paginate)."""
    r = subprocess.run(
        ['gh', 'api', f'repos/{gh_repo}/issues/{issue}/comments', '--paginate',
         '--jq', '.[].body'],
        capture_output=True)
    if r.returncode != 0:
        return []
    out = r.stdout.decode('utf-8', errors='replace')
    return [b for b in out.split('\n') if b.strip()]


def comment_rounds(body: str) -> list[int]:
    """Tatsächlich berichtete Runden; Zukunftsnennungen werden ausgeblendet."""
    return [int(n) for n in ROUND.findall(FUTURE_ROUND_CLAUSE.sub('', body))]


def issue_max_round(issue: int, gh_repo: str) -> int:
    """Höchste erledigte Runde in den Issue-Kommentaren (0 = keine)."""
    nums = [n for b in issue_bodies(issue, gh_repo) for n in comment_rounds(b)]
    return max(nums) if nums else 0


# Automation eingefuehrt am 26.12.2026 mit Stand v5-r181: Aeltere Runden stehen im
# Wiki und werden nicht nachtraeglich als Kommentare gespammt. Pro Issue zaehlt nur,
# was das Issue selbst noch nicht kommentiert hat (Rounds > AUTOMATION_FLOOR und
# neuer als die diesem Issue zuletzt kommentierte Runde).
AUTOMATION_FLOOR = 181


def missing_per_issue(rounds: dict[int, dict], gh_repo: str) -> dict[int, list[int]]:
    """Issue -> fehlende Runden (neuer als AUTOMATION_FLOOR, relevant fuer das Issue,
    und neuer als die diesem Issue zuletzt kommentierte Runde)."""
    out: dict[int, list[int]] = {}
    maxes = {i: issue_max_round(i, gh_repo) for i in set(OP_ISSUES.values()) | {REGISTER_ISSUE}}
    for n in sorted(rounds):
        if n <= AUTOMATION_FLOOR:
            continue
        ops = rounds[n]['ops']
        targets = {OP_ISSUES[o] for o in ops if o in OP_ISSUES} | {REGISTER_ISSUE}
        for issue in targets:
            if n > maxes[issue]:
                out.setdefault(issue, []).append(n)
    return out


def build_comment(issue: int, rounds: dict[int, dict], nums: list[int], gh_repo: str) -> str:
    lines = [
        f'**Fortschrittspflege (automatisch, tools/issue_sync.py), Issue #{issue}.**',
        '',
        f'Neue Runden im Wiki seit dem letzten Kommentar hier: ' + ', '.join(f'v5-r{n}' for n in nums) + '.',
        '',
    ]
    for n in nums:
        r = rounds[n]
        ops = ', '.join(sorted(r['ops'])) if r['ops'] else 'allgemein'
        lines.append(f'- **v5-r{n}** ({ops}):')
        for l in r['lines']:
            lines.append(f'  > {l}')
    lines += [
        '',
        'Fundstelle: `wiki/Forschungsstand.md`, `wiki/Offene-Probleme.md` (Abgleich: `python tools/wiki_release_sync.py --check`).',
        'Nächster überprüfbarer Schritt: nächster Test HNNN mit Vorab-Notiz, QAM-Akte und MMA-Quittung.',
        '',
        OFFEN_VERMERK,
    ]
    return '\n'.join(lines)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--repo', default='.')
    ap.add_argument('--gh-repo', default=GH_REPO)
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--apply', action='store_true')
    args = ap.parse_args()
    root = Path(args.repo).resolve()

    rounds = collect_rounds(root)
    if not rounds:
        print('issue_sync: keine Runden im Wiki gefunden')
        return 1
    missing = missing_per_issue(rounds, args.gh_repo)
    total = sum(len(v) for v in missing.values())
    if not missing:
        print(f'issue_sync --check: OK (Issues aktuell, neueste Runde v5-r{max(rounds)})')
        return 0
    print(f'issue_sync: {total} Runden fehlen in Issues: ' +
          ', '.join(f'#{i}: v5-r{min(v)}–v5-r{max(v)}' for i, v in sorted(missing.items())))
    if args.check:
        return 1
    if not args.apply:
        print('issue_sync --check: Exit 1 (fehlende Issue-Kommentare)')
        return 1

    rc = 0
    for issue, nums in sorted(missing.items()):
        body = build_comment(issue, rounds, nums, args.gh_repo)
        with tempfile.NamedTemporaryFile('w', suffix='.md', delete=False, encoding='utf-8') as f:
            f.write(body)
            path = f.name
        r = subprocess.run(['gh', 'issue', 'comment', str(issue), '--repo', args.gh_repo,
                            '--body-file', path], capture_output=True)
        if r.returncode != 0:
            print(f'  FEHLER bei #{issue}: {r.stderr.decode("utf-8", errors="replace")[:200]}')
            rc = 1
        else:
            url = r.stdout.decode('utf-8', errors='replace').strip()
            print(f'  #{issue}: kommentiert ({len(nums)} Runden) {url}')
    return rc


if __name__ == '__main__':
    sys.exit(main())
