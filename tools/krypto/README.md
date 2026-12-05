# Krypto-Werkzeuge (rein diagnostisch)

Lauffähige Fassung der Krypto-Analogie-Schicht des Companion. Die Werkzeuge suchen Wiederholung, Periode,
Übergangsstruktur und einen verborgenen Erzeuger in einem Symbolstrom und vergleichen jede Kennzahl mit einem
Nullmodell. **Sie geben nichts frei:** Nach `prop:conservative-monte-carlo-qam-probe-rule` bestimmt ein Befund
höchstens die Reihenfolge der nächsten Prüfung. Er führt keinen zweiten Träger ein, wirft keine eingefrorene
Basislinie um und ersetzt keinen Beweis.

| Werkzeug | Companion-Definition | Befehl |
|---|---|---|
| Frequenzanalyse (Häufigkeit, IC, Entropie, χ²) | Grundlage von Markov und Friedman | `freq` |
| Kasiski-Abstandsscan | `def:kasiski-persistence-scan`, `def:kasiski-style-recurrence-scan` | `period` |
| Friedman-Koinzidenzindex | Runde v4.10.0-r71 (k419) | `period` |
| Hash-Fenster + Markov-Fläche | `def:hashed-persistence-window`, `def:markov-persistence-surface` | `markov --window m` |
| Vernam-Heuristik (Muster je Spalte, Deckung, Kompression, lineare Komplexität) | `def:vernam-like-persistence-stream-heuristic` | `report` |
| Residuen → Signaturwort | residual-signature word (Teil 08) | `symbolize` |
| Persistenz-Kette Kasiski → Hash → Markov → Bombe/Sieb → Menü-Auslese → Newton | `def:crypto-guided-persistence-analysis-pipeline` | `pipeline` (`--werte`, `--gedaempft`, `--null markov`) |
| Newton-Nachschärfung einer gewählten Periode, gedämpfte Schwingung | `def:newton-persistence-refinement` | `newton --start-periode P [--gedaempft]` |
| Zufalls-/Look-elsewhere-Abschätzung | k235 (`notes/research/chance_estimate_2026_11_18/`) | `chance` |

## Aufruf
```
python3 tools/krypto/krypto_scan.py report  <strom.txt> [--lmax 21] [--window 1] [--perm 199] [--seed 0] [--json out.json]
python3 tools/krypto/krypto_scan.py symbolize <werte.csv> --column 2 --mode sign|diff|bin  > strom.txt
python3 tools/krypto/krypto_scan.py pipeline <strom.txt> | <werte.txt> --werte [--gedaempft] [--null markov] [--json out.json]
python3 tools/krypto/krypto_scan.py newton <werte.txt> --start-periode 7.27 [--gedaempft]
python3 tools/krypto/krypto_scan.py chance --p 0.73 0.12 0.17 0.29 --observed 4 --p-single 0.0226 --trials 36
```
Symbole durch Leerzeichen, Komma oder Zeilenumbruch getrennt (`--chars`: jedes Zeichen ein Symbol). Keine festen Pfade.

## Lesart der Ausgabe
- `p_global` (Periode) ist schon über alle geprüften Perioden L ≤ lmax korrigiert (Maximum des Spalten-IC-Überschusses gegen Permutationen).
  Nur dieser Wert zählt für „Periode da“. Kamm und Kasiski-Teiler sind Hinweise.
- `perm_p_coverage` der Vernam-Rekonstruktion gilt bei der **aus denselben Daten gewählten** Periode; er ist nachträglich und zählt nicht allein.
- Permutationen erhalten die Häufigkeiten und zerstören die Reihenfolge. Kleinster erreichbarer p-Wert = 1/(perm+1).
- Mehrere Ströme oder Fenster geprüft? Dann `chance` für den Versuchsfaktor nutzen und die Zahl der Versuche in der Notiz nennen.

## Erweitern
Neue Methoden als Datei in `methoden/` (automatisch geladen, Nullmodell-Test in der CI). Regel, Grenzen, Katalog und Änderungslog: [`METHODEN.md`](METHODEN.md).

## Prüfung
- Tests: `python3 -m unittest discover -s tools/krypto -p 'test_*.py'` (CI: `.github/workflows/krypto-tools.yml`).
  Sie reproduzieren k419 (IC 0,31357, Spalten-IC(7) 0,73374, Periode 7) und k235 (P(≥4) = 0,0043, 36·p = 0,81) und prüfen,
  dass ein Zufallsstrom nicht anschlägt.
- Wolfram-Gegenprobe: `krypto_gegenprobe.wl` → `krypto_gegenprobe_out.txt` (alle Kennzahlen übereinstimmend).
- Beispiel: `beispiel_k419_strom.txt` → `beispiel_k419_report.txt`.

Methode für Sprachmodelle: [`skills/crypto-pattern-scan/SKILL.md`](../../skills/crypto-pattern-scan/SKILL.md) und
[`skills/chance-look-elsewhere/SKILL.md`](../../skills/chance-look-elsewhere/SKILL.md).
