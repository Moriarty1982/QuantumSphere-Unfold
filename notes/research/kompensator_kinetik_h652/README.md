# H652 (k927): Bleibt die Sperre des OP5-Sonden-Laufs, wenn der Heisenberg-Kompensator eine eigene Kinetik bekommt?

H650 hatte die Sperre (J = tr u†Cu erreicht nie null) aus dem Kompensator H ohne eigene Kinetik hergeleitet (gesetzt). Der Test gibt H eine homogene zeitliche Trägheit μ und rechnet den OP5-Sonden-Lauf mit den vollen Gleichungen (Saat 650, 137 Starts, bis t = 8). Wahl des Autors vom 24.12.2026 (Karte „OP5: Kompensator mit eigener Kinetik“).

**Urteil:** trägt teilweise nach Wortlaut der Vorab-Regel (a und b erfüllt, c und d nicht erfüllt). Teilweise blind (blind: partial), kein Mensch hat geprüft. OP5 offen, Seed-Liste gleich.

In keinem gerechneten Punkt eines Kern-Laufs ist J < 10⁻⁸ (numerisch belegt, nicht bewiesen; kein Satz). Fertig bis t = 8 sind je nach Konfiguration 61,3 % bis 87,6 % der Läufe; die Anteile hängen an der Zeitgrenze je Lauf, und die Einzelbahnen sind spät nicht punktweise konvergiert (bis 4,1·10⁻²). Der Grenzfall μ → 0 ist nicht der Lauf aus H650 (größte Abweichung 0,114 bei μ = 10⁻³). Der Bestand legt die Kinetik nicht fest. Keine Expansion, kein Wert für Λ.

**Berichtigungen zur Vorab-Notiz:** der Spannungstensor ist nicht ∝ n_μ n_ν, sondern diag(ρ, −ρ, ρ, ρ); die Skizze zur Sperre (Punkt 4) ist kein Beweis.

## Dateien

- `Vorab_H652_Kompensator_Kinetik.md`: Vorab-Notiz (Commit f5755f3, vor jeder Rechnung).
- `Ergebnis_H652_Kompensator_Kinetik.md`: Ergebnis-Notiz.
- `k927_kompensator_kinetik.py`, `k927_out.txt`, `k927_daten.json`: Rechnung.
- `k927b_gegenprobe.wl`, `k927b_out.txt`: Wolfram-Gegenprobe (17 von 18 Wertepaaren, 1 FAIL bleibt stehen; Werte von Hand übertragen).
- `vergleich.json`: Wertevergleich Python gegen Wolfram.
- `qam/`: QAM-Akte und MMA-Quittung.
- `k927_bild.py`, `k927_bild.png`: Bild und sein Skript.

Der Rundentext steht in `../v5_r169_kompensator_kinetik/rounds/v5_r169_round.tex` (Runde v5-r169, Label `sec:v5-r169-compensator-kinetics-barrier`). Modelle: `llm/Modell-Einsatz.md`.
