# Vorab H713 (k988, v5-r227): Register-Sonde — kann irgendeine Bestandszahl den Massenkanal mimikryfähig sein?

**Datum:** 30.12.2026. **Autor:** „weiter" (Abschluss der Eindeutigkeitskette nach H712: H710 testete die H699-Kandidatenmenge, H712 die Kanal-Klassen — offen ist, ob die 83 Register-Floats je durch die Massenformel geschickt wurden; das ist nicht der Fall, also Lückenschluss mit Zufallskontrolle). **Teilweise blind:** H694–H712 lagen vor (H708: K = 2/3 extern, σ_K = 5,08e-6; H710: Doppel-Anker-Eindeutigkeit von 6φ über die H699-Menge; H712: Existenzregion [0,1872521; 0,3325609], K-Karte); blind sind die τ-Massen der Register-Floats und die Zufallserwartung (Überschlag: nächste Fenster-Werte ~0,24 liegen ~65σ entfernt — kein Treffer erwartet).

## Frage

Die Doppel-Anker-Eindeutigkeit des Massenkanals (6φ ist der einzige Kandidat mit |z_PDG| ≤ 2 UND |z_K| ≤ 0,1) beruht bisher auf der H699-Kandidatenmenge (Tokens + Kombinationen) und den Kanal-Klassen (H712). Die 83 Register-Floats (reine Bestandszahlen, H691-Konvention) wurden nie durch die Massenformel geschickt. Zehn von ihnen liegen in der Existenzregion [0,1872521; 0,3325609]: die θ₁₂-Familie (H9 = 0,30862, H176 = 0,3012/0,3019/0,3025, Full-Modell = 0,30405, K2-Varianten = 0,3195/0,3198), H96-Ω_M = β² = 0,30185, die Neutrino-Summen-σ 0,24 (H227) und eps\* = 0,2407365600 (nicht registriert, v5-r74). Das sind alles **Vorhersagen des Modells auf der Zählseite** — das β²/Mischungs-Cluster bei ~0,30 neben dem γ-Cluster bei 0,2375. Kann eine davon den Massenkanal mimikryfähig sein (|z_PDG| ≤ 2, gar |z_K| ≤ 0,1)? Falls nein (mit Zufallskontrolle): Die Eindeutigkeit von 6φ ist register-weit robust, und das Modell hat zwei numerisch getrennte Zahlen-Cluster — nur das γ-Cluster trägt die Masse.

## Festgelegtes Verfahren (vor der Rechnung)

- K0: β(γ_Z/γ_T) = β_sym_voll ≤ 1e-10; T-Gleichung ≤ 1e-15; M-Zählgleichung |zv| ≤ 1e-9; m_τ(6φ) z = +0,427.
- H713a Register-Skan: die 83 pure floats (walk2 über register_v5_16_0.json, H691-Konvention) klassifizieren: in/außerhalb der Existenzregion [0,1872521; 0,3325609] (H712). Für jeden in-window Wert: Wurzel r2 in der Koide-Region [0,49; 0,52], m_τ, z_PDG = (m_τ − 1776,93)/0,09, z_K = (K(r2) − 2/3)/5,08e-6 mit K = (1 + 2r2)/3. Bericht aller 10 mit Eintragsnamen.
- H713b Referenz-Reihen (keine Register-Floats, zur Einordnung): γ_Z = 0,2375329580, γ_W = 0,2374758275, 6φ = 0,2374638 (das γ-Cluster; z = +2,268/+0,747/+0,427, z_K = +1,835/+0,314/−0,0065, bekannt aus H694/H708–H712); γ_T = 0,1273840 (außerhalb, H712).
- H713c Zufallskontrolle (H673-Stil): Bestimme das 2σ-PDG-Band in g um das Cluster ([g_lo, g_hi] mit |m_τ(g) − 1776,93| = 0,18, per Bisektion); Bandbreite w_band; erwartete Trefferzahl unter den n_in_window Register-Werten bei gleichverteilter Lage: n_in_window·w_band/(0,3325609 − 0,1872521). Vergleich mit beobachteten Treffern.

## Entscheidung (vor der Rechnung festgelegt)

- **Trägt (Lückenschluss)**, wenn: alle 83 Floats klassifiziert sind, UNTER den Register-Floats 0 den PDG-Anker (|z_PDG| ≤ 2) und 0 den Doppel-Anker (zusätzlich |z_K| ≤ 0,1) erfüllen, UND die Zufallserwartung < 0,05 liegt (0 Beobachtung ist die erwartungsgemäße Fortsetzung, die Sonde ist scharf). Dann: Kein Bestandswert ist massenkanal-mimikryfähig; die Doppel-Anker-Eindeutigkeit von 6φ (H710) ist register-weit robust; das β²/θ₁₂-Cluster (Zählseite) ist massenfern — das Modell hat zwei numerisch getrennte Cluster, und nur das γ-Cluster trägt die Masse.
- **Trägt teilweise**, wenn ein Register-Float den PDG-Anker (|z| ≤ 2) trifft, aber nicht den Doppel-Anker — dann wäre die PDG-Ebene verdünnt, die Doppel-Anker-Ebene nicht.
- **Fund (mit Folge nötig)**, falls ein Register-Float BEIDE Anker erfüllt — dann wäre ein Zweitkandidat gefunden; Bericht und Folgeprüfung (nicht die Eindeutigkeit bestätigend).

## Guard

Seed-Liste 6/1/8 und Register v5.16.0 bleiben unverändert (die Sonde liest das Register, sie ändert es nicht); OP1/OP3 bleiben offen; kein OP wird als geschlossen dargestellt; nichts wird veröffentlicht. Keine neue Λ-Rechnung (OP5-Sperre unberührt).
