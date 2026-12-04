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
| `spektrum` | `methoden/spektrum.py`; reelle Folgen: `krypto_scan.py spektrum` | Periode als Spitze im Periodogramm (Fisher-g), auch ohne exakte Wiederholung | Feldsignale streng mathematisch, 04.12.2026 |
| `laeufe` | `methoden/laeufe.py` | Klumpen oder erzwungener Wechsel (Wald–Wolfowitz) | erster Eintrag des Erweiterungspunkts, 04.12.2026 |

## Grundlage der Methode `spektrum` (streng, ohne Messdaten)
**Setzung.** Strom s_0 … s_{N−1} über dem Alphabet A; Indikatoren x_a(n) = [s_n = a]; DFT X_a(k) = Σ_n x_a(n) e^{−2πikn/N};
Periodogramm S(k) = Σ_a |X_a(k)|²; zyklische Koinzidenzzahl C(d) = #{n : s_n = s_{(n+d) mod N}}.

**Satz (diskreter Wiener–Chintschin, exakt).** S(k) = Σ_{d=0}^{N−1} C(d) e^{−2πikd/N}.
*Beweis.* |X_a(k)|² = Σ_{n,n'} x_a(n) x_a(n') e^{−2πik(n−n')/N}. Mit d = n' − n mod N und Summe über a gilt
Σ_a x_a(n) x_a(n+d) = [s_n = s_{n+d}], also Σ_a |X_a(k)|² = Σ_d e^{2πikd/N} C(d). Da C(d) = C(N−d), ist das gleich Σ_d C(d) e^{−2πikd/N}. ∎
**Folgerungen.** S(0) = Σ_a n_a² = N²·IC·(N−1)/N + N trägt nur Häufigkeiten; Σ_k S(k) = N·C(0) = N² (Parseval).
Friedman (Koinzidenz bei Verschiebung) und Spektrum (Leistung je Frequenz) sind also Fourier-Paare derselben Größe C(d);
das Spektrum sieht eine Periode L auch dann, wenn N kein Vielfaches von L ist oder die Periode nicht ganzzahlig ist.
Wolfram prüft die Identität symbolisch für alle Ströme N = 5 (3 Symbole) und N = 6 (2 Symbole).

**Statistik.** g = max_k S(k) / Σ_k S(k) über k = 1 … m, m = ⌊(N−1)/2⌋ (ohne k = 0 und ohne Nyquist-Bin).
**Exakte Nullverteilung (Fisher 1929).** Sind die Werte unabhängig und gaußverteilt, sind die S(k)/Σ S Dirichlet(1,…,1)-verteilt und
P(G > x) = Σ_{j=1}^{⌊1/x⌋} (−1)^{j−1} C(m,j) (1 − jx)^{m−1}. Wolfram bestätigt m = 2 (4/5), m = 3 (24/25 als Integral über den Simplex)
und m = 4 (Monte Carlo). Für reelle Feldsignale gibt `krypto_scan.py spektrum` diesen exakten p-Wert aus.
Für Symbolströme sind die Indikatoren nicht gaußverteilt; dort zählt das Permutations-Nullmodell, Fisher-p ist nur Näherung.

**Grenzen der Diskretisierung.**
- *Abtasttheorem:* Frequenzen über k = N/2 (Perioden unter 2 Abtastschritten) erscheinen gespiegelt (Aliasing). Periode 2 liegt
  genau im Nyquist-Bin und ist ausgeschlossen; sie findet Friedman (Test `test_grenze_nyquist`).
- *Auflösung und Leckage:* Auflösung Δk = 1, also Periode N/k. Ist N/L nicht ganzzahlig, verteilt sich die Leistung auf Nachbar-Bins
  (Leckage) und g sinkt; die Aussage bleibt gültig, wird aber konservativ.
- *Quantisierung:* Symbolisieren (z. B. Quartile) ist nichtlinear und erzeugt Oberschwingungen k, 2k, 3k …; eine Spitze bei 2k ist dann
  keine eigene Periode. Für Feldsignale die reelle Folge mit `spektrum` prüfen, nicht nur die Symbole.
- *Stationarität:* Die Nullverteilung setzt gleich verteilte, unabhängige Werte voraus; Trends vorher entfernen (Mittelwert wird abgezogen).
- *Mehrere Spitzen:* g prüft nur die größte; weitere Perioden mit neuer Vorab-Festlegung prüfen (Versuchsfaktor).

## Änderungslog
- 04.12.2026: Grundwerkzeug (PR #677).
- 04.12.2026: Erweiterungspunkt `methoden/`, Vertrag mit Nullmodell-Test in der CI, Bonferroni über Erweiterungen, erste Methode `laeufe`.
- 04.12.2026: Methode `spektrum` (Periodogramm, Fisher-g, exakte Nullverteilung, Wiener–Chintschin), Befehl `spektrum` für reelle Feldsignale, CI mit numpy.
