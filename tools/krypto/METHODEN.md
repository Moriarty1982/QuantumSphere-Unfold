# Methoden-Katalog und Änderungslog der Krypto-Werkzeuge

Das Werkzeug wächst mit der Arbeit (Wunsch des Autors vom 04.12.2026: „selbstadaptiv“). Diese Datei führt jede Methode
mit Anlass und jede Erweiterung mit Datum. Append-only: Einträge werden nicht umgeschrieben, Korrekturen kommen als
neue Zeile ins Änderungslog.

## Wann erweitern (Regel für jedes Modell)
Der Thread, der den Scan ausführt, erweitert Werkzeug und Skill **ohne Rückfrage per PR**, wenn einer dieser Fälle eintritt:
1. **Lücke:** Eine Folge zeigt erkennbar Struktur (Augenschein, anderer Test, Gegenprobe), aber keine vorhandene Methode
   schlägt an. Dann die Methode bauen, die diese Struktur trifft.
2. **Neue Methode nötig:** Für eine Frage war ein Verfahren nötig, das es hier noch nicht gibt (z. B. Autokorrelation
   mit Verschiebung, Berlekamp–Massey über GF(p), Hill-/Affin-Ansatz, Transpositionssuche, Entropie-Rate höherer Ordnung).
3. **Bestätigter Befund:** Ein Scan liefert `p_global` bzw. Bonferroni-p ≤ 0,01 und die Wolfram-Gegenprobe bestätigt
   ihn. Dann die Methode, die den Befund gebracht hat, als eigene Datei sichern, damit spätere Tests sie automatisch mitprüfen.

## Wie erweitern
- Neue Datei `methoden/<name>.py` mit dem Vertrag aus `methoden/__init__.py` (NAME, BESCHREIBUNG, ANLASS, `statistik`,
  optional `details`, `selbsttest`). Sie wird von `report` automatisch geladen und mit Permutations-Nullmodell und
  Bonferroni über alle Erweiterungen gemeldet.
- `selbsttest()` liefert einen Strom mit der Struktur und einen Zufallsstrom. Die CI prüft: Perm-p ≤ 0,01 auf dem
  ersten, > 0,01 auf dem zweiten. Ohne bestandenen Nullmodell-Test keine Aufnahme.
- Wolfram-Gegenprobe der neuen Statistik an `krypto_gegenprobe.wl` anhängen, Ausgabe in `krypto_gegenprobe_out.txt` nachtragen.
- Eintrag unten in Katalog und Änderungslog. Braucht die Methode eine neue Lesart, eine Zeile in
  `skills/crypto-pattern-scan/SKILL.md` ergänzen.
- PR wie üblich, Merge bei grüner CI.

## Grenzen
- Rein diagnostisch: Eine neue Methode bestimmt höchstens die Reihenfolge der nächsten Prüfung (Companion
  `prop:conservative-monte-carlo-qam-probe-rule`). Sie geht nicht in ein Urteil trägt/widerlegt ein und senkt keinen Seed-Eintrag.
- Schwellen (0,01, Zahl der Permutationen, lmax) werden nie an ein gewünschtes Ergebnis angepasst. Eine Methode, die
  nach dem Sehen der Daten gebaut wurde, ist für **diese** Daten nachträglich; als Test zählt sie erst an neuen Daten.
- Mit jeder neuen Methode steigt der Versuchsfaktor. Deshalb meldet `report` Bonferroni über alle Erweiterungen.
- Gemeinsame Kernfunktionen in `krypto_scan.py` nur ändern, wenn die Tests zu k419/k235 unverändert bestehen.

## Katalog
| Methode | Ort | Was sie findet | Anlass |
|---|---|---|---|
| `frequenz` | `krypto_scan.py` (`freq`) | ungleiche Häufigkeiten, IC, Entropie | Companion-Schicht, 04.12.2026 |
| `kasiski` | `krypto_scan.py` (`period`) | wiederholte Blöcke und ihre Abstände | `def:kasiski-persistence-scan` |
| `friedman` | `krypto_scan.py` (`period`) | Periode über Spalten-IC, mit `p_global` | r71, k419 |
| `markov` | `krypto_scan.py` (`markov`) | Information in Übergängen zwischen Hash-Fenstern | `def:markov-persistence-surface` |
| `vernam` | `krypto_scan.py` (`report`) | Muster je Spalte, Deckung, Kompression, lineare Komplexität | `def:vernam-like-persistence-stream-heuristic` |
| `chance` | `krypto_scan.py` (`chance`) | Versuchsfaktor, Poisson-Binomial | k235 |
| `laeufe` | `methoden/laeufe.py` | Klumpen oder erzwungener Wechsel (Wald–Wolfowitz) | erster Eintrag des Erweiterungspunkts, 04.12.2026 |

## Änderungslog
- 04.12.2026: Grundwerkzeug (PR #677).
- 04.12.2026: Erweiterungspunkt `methoden/`, Vertrag mit Nullmodell-Test in der CI, Bonferroni über Erweiterungen, erste Methode `laeufe`.
