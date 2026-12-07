# Zufallscheck zu μ ≈ ¾ (k754), Methoden-Notiz vor der Rechnung

Stand 07.12.2026. Auftrag des Autors (Karte „Zufallscheck μ ≈ ¾“). Erkundung, **nicht blind**: Der Treffer ist schon gesehen
(Ergebnis_H519, „Nachträglich gesehen“). Keine H-Nummer. Rein diagnostisch (Skill `chance-look-elsewhere`, `tools/krypto/METHODEN.md`):
Das Ergebnis geht in kein Urteil ein und ändert die Seed-Liste nicht (kein Eintrag kann sinken).

## Der Treffer
Schwarzschild–de Sitter, μ = M/M_Nariai. T_b/T_c = γ_L bei μ_T = 0,7500907; relativer Abstand zu ¾: d = 1,21·10⁻⁴.

## Zählung der Suche (vor der Rechnung festgelegt)
- **Größen.** Eng (G2): die zwei Wurzeln μ_A (Flächen) und μ_T (Temperaturen), wie in k750 gedruckt.
  Weit (G8): je Wurzel vier gleich nahe liegende Größen: μ, μ² (= 9M²Λ), r_b/r_c und das jeweils andere Verhältnis an der Wurzel.
- **Ziele.** Einfache Brüche p/q (gekürzt, auch > 1 bis 10) mit q ≤ Q für Q = 4, 6, 10. Q = 4 ist die kleinste Menge, die ¾ enthält.
- **Fenster.** Relativer Abstand ≤ d (der beobachtete).
- **Nullmodell.** γ_L wird durch eine Zufallszahl g ersetzt, gleichverteilt in [1,5; 2,5] (fester Seed, 200 000 Züge); gezählt wird der Anteil
  der Züge mit mindestens einem Treffer (Abhängigkeiten zwischen den Größen sind damit enthalten) und die erwartete Trefferzahl.
- **Look-elsewhere über H519.** k750_out.txt druckt 178 verschiedene Dezimalzahlen. Obergrenze: Einzelwahrscheinlichkeit aus G2/Q
  je Größe mal 178 (`krypto_scan.py chance --p-single … --trials 178`).
- **Maßstab (k235, nicht angepasst).** Erwartete Trefferzahl ≳ 0,3: mit Zufall verträglich. Darunter: „unter Zufall unwahrscheinlich bei N
  gezählten Versuchen“; auch dann keine Herleitung, μ bleibt rückwärts bestimmt.

## Zweite Frage (exakt, kein Zufall)
γ_L ist eine exakte Zahl des Modells, keine Messung. Geprüft wird, ob T_b/T_c bei μ = ¾ **gleich** γ_L ist (50 Stellen) und wo der
zugehörige Wert β im m_W-Fenster läge (Maßstab aus H491: 4,318 MeV zwischen ½ ln 3 und Registerwert).

## Gegenprobe
Wolfram: Wurzeln μ_A, μ_T, Wert bei μ = ¾, Trefferanteil G2/Q = 4 auf einem Gitter.
