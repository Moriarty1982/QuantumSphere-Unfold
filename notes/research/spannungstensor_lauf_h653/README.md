# H653 (k928): Bleibt die Sperre des OP5-Sonden-Laufs mit dem tatsächlichen Spannungstensor der Kompensator-Kinetik?

H652 hatte dem Heisenberg-Kompensator eine homogene Trägheit mit Druck p = ρ gegeben (n im orthonormalen Rahmen fest). Die Variation nach der Metrik bei festem n_μ gibt aber den mittleren Druck ρ/3. Der Test rechnet den OP5-Sonden-Lauf mit dem Gewicht a^(2s) der Kinetik für s = −1 (n_μ fest), s = +1 (n^μ fest) und vergleicht mit s = 0 (H652) (Saat 650, 137 Starts, bis t = 8). Wahl des Autors vom 24.12.2026 (Karte „OP5: Lauf mit echtem Spannungstensor“).

**Urteil (25.12.2026):** trägt teilweise nach Wortlaut der Vorab-Regel (a und b erfüllt, d nicht erfüllt). Teilweise blind (blind: partial), kein Mensch hat geprüft. OP5 offen, Seed-Liste gleich.

In keinem gerechneten Punkt eines Kern-Laufs mit s = −1 ist J < 10⁻⁸ (numerisch belegt, kein Satz). Fertig bis t = 8 sind je nach Konfiguration 69,3 % bis 92,0 % der Läufe; die Anteile hängen an der Zeitgrenze und der Maschine. Die Läufe mit kleinem J₀ sind überwiegend nicht bis t = 8 gerechnet, und Einzelbahnen sind spät nicht punktweise konvergiert. Die Minima von J liegen bei s = −1 tiefer als bei s = 0 und s = +1. Der Bestand legt den Spannungstensor für einen zeitabhängigen homogenen Kompensator nicht fest. Keine Expansion, kein Wert für Λ.

## Dateien

- `Vorab_H653_Spannungstensor_Lauf.md`: Vorab-Notiz (Commit 1a0ff7b, vor jeder Rechnung).
- `Ergebnis_H653_Spannungstensor_Lauf.md`: Ergebnis-Notiz.
- `k928_spannungstensor_lauf.py`, `k928_out.txt`, `k928_daten.json`: Rechnung.
- `k928b_gegenprobe.wl`, `k928b_out.txt`: Wolfram-Gegenprobe (18 von 18 Wertepaaren; Werte von Hand übertragen).
- `vergleich.json`: Wertevergleich Python gegen Wolfram.
- `qam/`: QAM-Akte und MMA-Quittung.
- `k928_bild.py`, `k928_bild.png`: Bild und sein Skript.

Der Rundentext steht in `../v5_r170_spannungstensor_lauf/rounds/v5_r170_round.tex` (Runde v5-r170, Label `sec:v5-r170-compensator-stress-tensor-run`). Modelle: `llm/Modell-Einsatz.md`.
