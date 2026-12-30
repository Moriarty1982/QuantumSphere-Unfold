---
test: H713
blind: partial
not_blind: ["H694–H712 lagen vor (H708: K = 2/3 extern, sigma_K = 5,08e-6; H710: Doppel-Anker-Eindeutigkeit über die H699-Menge; H712: Existenzregion und K-Karte)", "Autor: „weiter“ — Lückenschluss Register-Sonde", "Überschlag vorab: nächste Fenster-Werte ~0,24 liegen ~65σ entfernt"]
---

# Ergebnis H713: Keine Bestandszahl ist massenkanal-mimikryfähig — 0 der 83 Register-Floats erfüllen auch nur den PDG-Anker; das β²/θ₁₂-Cluster (Zählseite) ist massenfern (68–2400σ); Zufallserwartung 0,005

**30.12.2026. Vorab `Vorab_H713_Registersonde.md` (Commit ff608595, vor der Rechnung). Skript `k988_h713_registersonde.py` (`k988_out.txt`, `k988_daten.json`); Gegenprobe `k988b_gegenprobe.py` (mpmath 50, Bisektion) (`k988b_out.txt`, `k988b_daten.json`); `vergleich988.json` 13/13. Status: H713a–c — Urteil: **trägt (Lückenschluss)**: Alle 83 Register-Floats klassifiziert; 10 liegen in der Existenzregion [0,1872521; 0,3325609] (H712) — allesamt Vorhersagen der Zählseite: die θ₁₂-Familie (H9 = 0,30862, H176 = 0,3012/0,3019/0,3025, Full-Modell = 0,30405, K2-Varianten = 0,3195/0,3198), H96-Ω_M = β² = 0,30185, die Neutrino-Summen-σ 0,24 (H227) und eps\* = 0,2407365600. Keiner erfüllt den PDG-Anker (|z_PDG| ≤ 2: **0 Treffer**; kleinstes |z| = 68,1σ bei der σ 0,24), keiner den Doppel-Anker (0 Treffer); Ω_M = β² liegt mit +1841σ und H9-θ₁₂ mit +2050σ massenfern. Das 2σ-PDG-Band in g ist [0,2374102; 0,2374853], Breite 7,51e-5 — Zufallserwartung unter 10 gleichverteilten Fenster-Werten: 0,0052 ≪ 0,05. Damit ist die Doppel-Anker-Eindeutigkeit von 6φ (H710) **register-weit robust**: Der einzige Doppel-Anker-Treffer bleibt die Kombination 6·Z3; das Modell hat zwei numerisch getrennte Zahlen-Cluster (γ-Cluster bei 0,2375: Massenkanal; β²/θ₁₂-Cluster bei 0,30–0,32: Zählseite), und nur das γ-Cluster trägt die Masse — die Sonde trennt sie um Größenordnungen. OP1/OP3 bleiben offen; Seed-Liste 6/1/8, Register v5.16.0 unverändert (die Sonde liest das Register nur).**

## Kontrollen

- K0: β(γ_Z/γ_T) |d| = 5,93e-11; T-Gleichung Rest 0; M-Zählgleichung zv = −2,8e-10; m_τ(6φ) z = +0,427 — PASS.
- Gegenprobe: vergleich988.json 13/13 (float vs mpmath 50 digits).
- Referenz-Reihen (γ-Cluster, keine Register-Floats) reproduzieren die bekannten Werte: γ_Z z = +2,268/z_K = +1,835; γ_W +0,747/+0,314; 6φ +0,427/−0,0065 (H694/H708–H712).

## Ergebnis (Tabelle)

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| K0 | β \|d\| = 5,93e-11; zv = −2,8e-10; m_τ(6φ) z = +0,427 | ≤ 1e-10/1e-9 | PASS |
| H713a Register-Skan | 83 Floats, 10 im Fenster (θ₁₂-Familie, Ω_M, σ, eps\*); alle mit Wurzel, z von +68,1 bis +2403 | Bericht | 10 klassifiziert |
| H713b Doppel-Anker | \|z_PDG\| ≤ 2: **0**; zusätzlich \|z_K\| ≤ 0,1: **0**; Ω_M = β²: +1841σ, H9-s12: +2050σ | 0 Treffer | **erfüllt** |
| H713c Zufallskontrolle | 2σ-Band [0,2374102; 0,2374853], Breite 7,51e-5; Erwartung 10·w/Fenster = 0,0052 | < 0,05 | **erfüllt** (Sonde scharf) |

## Lesart

Die Eindeutigkeitskette des Massenkanals ist geschlossen: H710 testete die H699-Kandidatenmenge, H712 die Kanal-Klassen (Existenzregion, T-Zweig), H713 nun die 83 reinen Bestandszahlen. Das Ergebnis schärft das Bild der „zwei Cluster": Die Vorhersagen der Zählseite (β² = Ω_M, die θ₁₂-Familie) liegen zwar im Existenzfenster der Massenformel, sind aber massenfern um 68 bis 2400σ — das 2σ-Band um das γ-Cluster ist nur 7,5e-5 breit, und die Zufallserwartung für einen Treffer unter den zehn Fenster-Werten ist 0,5 %. Der einzige Doppel-Anker-Treffer des ganzen Bestands bleibt die Kombination 6·Z3 (c = 6, H706/H710) — kein Registerwert, keine Zählseiten-Vorhersage, keine der E-Vollendungen außer E4-Nähe kommt auch nur in die Nähe. Damit steht die Kanal-Selektion des Massen-Bogens endgültig: Massenkanal = 6φ (doppelt verankert, register-weit einzig), Zählkanal = γ_Z (einziger zähl-konsistenter Wert), und die Trennung der Cluster ist selbst ein Befund — das Modell hält seine Massenzahl und seine Winkel-/Dichtezahlen numerisch getrennt. OP1/OP3 offen — kein OP geschlossen. Teilweise blind — kein Mensch hat geprüft.
