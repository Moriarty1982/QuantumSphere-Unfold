---
name: persistence-analysis
description: Führe die krypto-geführte Persistenz-Analyse des Companion aus (Kasiski, Hash, Markov, Bombe/Sieb, Menü-Auslese, Newton) auf einem Symbolstrom oder einem Schwingungssignal, rein diagnostisch.
---

# Krypto-geführte Persistenz-Analyse

Companion `def:crypto-guided-persistence-analysis-pipeline` (Teil 19, `sources/research/parts/v470/19_local_op_entry.tex`):
Kasiski → Hash → Markov → Bombe/Sieb → spektrale Menü-Auslese → Newton. Lauffähig in [`tools/krypto/persistenz.py`](../../tools/krypto/persistenz.py).

- **Wann:** Eine Folge (Persistenz-, Status- oder Residuenstrom, Zweigwahl je Schritt) oder ein reelles Signal (Feld, Schwingung,
  Lösung einer Schwingungsgleichung) soll auf eine wiederkehrende Periode geprüft und diese dann genau bestimmt werden.
  Für die bloße Frage „steckt Struktur drin?“ reicht der [Krypto-Musterscan](../crypto-pattern-scan/SKILL.md).
- **Vorher festlegen** (Vorab-Notiz): Folge, Symbolisierung (`--mode bin --bins 4` für Signale), lmax, α, Permutationen, Seed,
  Nullmodell. Für Signale mit kurzer Korrelation (Schwingungen, gefiltertes Rauschen, Markov-artige Ströme) **`--null markov`**,
  sonst meldet das Spektrum rotes Rauschen als Periode (Fehlalarm bis 92 % im Vergleich, `tools/krypto/vergleich/`).
- **Aufruf:**
  - Symbolstrom: `python3 tools/krypto/krypto_scan.py pipeline strom.txt --json <ordner>/kNNNp_persistenz.json`
  - Signal: `python3 tools/krypto/krypto_scan.py pipeline werte.txt --werte --column N --null markov [--gedaempft]`
  - Nur Nachschärfen einer schon gewählten Periode: `… newton werte.txt --start-periode P [--gedaempft]`
  - Textausgabe als `kNNNp_persistenz_out.txt` neben das Skript legen.
- **Lesen, Schritt für Schritt:**
  1. Kasiski (Wiederholung von Dreierblöcken), Hash-Fenster, Markov-Gewinn: Hinweise, kein Befund.
  2. Menü: Kandidaten aus Kasiski, Friedman (Kamm und Teilerregel) und Spektrum (auch nicht ganzzahlige Perioden N/k).
  3. Bombe/Sieb: Protokoll mit Grund je Kandidat. „Sieb“ = nicht über der globalen Nullschwelle (Look-elsewhere eingerechnet);
     „Bombe“ = Widerspruch (Vielfaches ohne Zusatzinformation per χ², Oberschwingung, Muster hält in der zweiten Hälfte nicht).
     Nur „überlebt“ zählt. Leeres Ergebnis heißt: keine Periode, Newton läuft dann nicht.
  4. Auslese: oberste Eigenrichtung der Gram-Matrix der Kandidaten; „erklärt“ = Varianzanteil.
  5. Newton: schärft nur innerhalb des gewählten Bins (Companion `rem:why-newton-comes-last`), mit Cramér-Rao-Fehler.
     `--gedaempft` passt x_n = μ + A e^{−γn} cos(ωn + φ) an und gibt γ, ω₀ = √(ω² + γ²) und Güte Q = ω₀/(2γ) der
     Schwingungsgleichung x″ + 2γx′ + ω₀²x = 0 (Zeiteinheit = Abtastschritt).
- **Welcher Periodentest?** (Vergleich 05.12.2026, `tools/krypto/vergleich/README.md`): Friedman weist Perioden in Symbolströmen
  deutlich öfter nach als Kasiski, besonders bei Rauschen und vielen Symbolen; benannt wird die Periode mit der Teilerregel.
  Kasiski hat am wenigsten Fehlalarme bei rotem Rauschen. Bei Schwingungen mit nicht ganzzahliger Periode versagen beide;
  dort trägt das Spektrum mit Newton.
- **Grenzen:** Rein diagnostisch (`thm:first-crypto-guided-persistence-scan-theorem`): der Befund bestimmt höchstens die Reihenfolge der nächsten
  Prüfung, ist kein Urteil „trägt“, senkt keinen Eintrag der Seed-Liste, gibt keinen Guard frei. Mehrere Folgen oder Einstellungen
  ausprobiert: [Zufall und Look-elsewhere](../chance-look-elsewhere/SKILL.md). Aliasing, Leckage und Quantisierung: `tools/krypto/METHODEN.md`.
- **Gegenprobe:** Wolfram nach `tools/krypto/krypto_gegenprobe.wl` (Abschnitt persistenz.py: Periodogramm-Maximum mit `FindMaximum`,
  gedämpfte Schwingung mit `FindFit`, χ² der Unterspalten).
- **Selbstadaptiv:** Fehlt eine Methode oder bestätigt sich ein Befund, nach [`tools/krypto/METHODEN.md`](../../tools/krypto/METHODEN.md) erweitern (PR, Nullmodell-Test in der CI).
