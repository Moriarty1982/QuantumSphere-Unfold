# Ergebnis H613 (k886): Ist der γ_T-Treffer der Julia-Rate echt?

Datum 15.12.2026. Vorab-Notiz `Vorab_H613_Julia_GammaT_Treffer.md` (Commit 58edf483, vor der Rechnung). OP1.
Rechnung `k886_test_h613.py` → `k886_out.txt` (mpmath dps 40, numpy); Gegenprobe `k886b_gegenprobe.wl` → `k886b_out.txt` (Wolfram).

## Urteil: widerlegt (nach Wortlaut der Vorab-Regel; b1 nicht erfüllt, b2 knapp nicht erfüllt, c nicht erfüllt)

| Prüfung | Ergebnis |
|---|---|
| T1 | γ_T = ln 2/(π√3) = 0,127384023140948…; \|μ(γ_T)\| = 0,0156930869874594856; \|μ\|^{1/3} = 0,2503626044; Abstand zu ¼ = 3,626·10⁻⁴; \|μ\| − 1/64 = 6,81·10⁻⁵ (relativ 0,44 %) |
| T2 | γ* mit \|μ\| = 1/64: 0,127193053179997672; γ* − γ_T = −1,9097·10⁻⁴ (relativ −0,15 %); d\|μ\|/dγ = 0,357; keine Nähe zu γ_M, γ_P |
| a | erfüllt: T1, T2 in mpmath und Wolfram auf 30 Stellen gleich |
| b1 | nicht erfüllt: keine Identität; γ_T ist eine geschlossene Zahl ohne Fehlerbalken, der Abstand ist echt |
| b2 | knapp nicht erfüllt: 5000 Zufalls-γ in [0,05; 0,40] (Saat 613), 18 mit kleinstem Abstand ≤ 3,626·10⁻⁴ über die zwölf Ablesungen, 223 nicht konvergiert (vorab als „kein Treffer“ gezählt; ohne sie p₁ = 0,00377); p₁ = 0,0036, p_global = 0,0108 (Schwelle 0,01) |
| c | nicht erfüllt: keine Bestandsstelle verbindet Multiplikator oder Zyklus-Rate der Julia-Abbildung mit λ, \|k\|, Strafe oder Kompensator (auch nicht „pro Schritt“, \|μ\|^{1/3}) |

## Hergeleitet, gesetzt, nachträglich
- Hergeleitet (exakt bis auf Rechengenauigkeit): \|μ(γ_T)\| und γ* auf 30 Stellen, zwei Werkzeuge.
- Gesetzt: die zwölf Ablesungen und drei Ziele aus H612, das Nullmodell (Gleichverteilung in [0,05; 0,40]), die Lesart „Iterationsschritt = Einheit 1/|k|“.
- Nachträglich, kein Befund: p_global liegt mit 0,0108 genau an der Schwelle; ein auffälliger, aber nicht exakter Zufallstreffer. Ohne Bestandsweg (c) wäre auch b2 nur eine Umbenennung gewesen.

## Folgen
Der γ_T-Treffer aus H612 ist ein Zufall im Rahmen des Nullmodells, keine Identität (Abstand 0,15 % in γ). Die Julia-Abbildung des Bestands gibt der Rate der Strafe keinen Grund (H611, H612, H613). Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen); „Kompensator als Strafe auf das Feld“ (H600), die Rate der Strafe in Einheiten von |k| und u² = 0 bleiben gesetzt, β_sym bleibt Zählpostulat, ½ ln 3 Alternativlesart, Register v5.14.0 unverändert, OP1–OP5 offen.

Erwartung der Vorab-Notiz („widerlegt“) bestätigt; p_global war kleiner als erwartet (1 % statt einiger Prozent).

Modell: Opus 5.5 (Claude Code, Cloud), Denktiefe nicht dokumentiert.
