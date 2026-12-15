# Vorab-Notiz H613 (k886): Ist der γ_T-Treffer der Julia-Rate echt?

Datum: 15.12.2026, vor jeder Rechnung festgeschrieben. Wahl des Autors auf der Karte nach H612 („γ_T-Treffer prüfen“). OP1.

## Anlass
H612 (k885): am anziehenden 3-Zyklus von F_c(w) = 1/conj(w² + c), c = −1 + iγ, hat der Multiplikator bei γ_T = 0,127384 den Wert
|μ| = 0,0156931, also |μ|^{1/3} = 0,2503626, Abstand 3,6·10⁻⁴ zu ¼ = λ (Strafe bei Vollstabilität, H605–H608). Toleranz dort 10⁻³,
Zufallsanteil 0,0155 je γ, über drei Bestandswerte etwa 0,046. Nicht exakt, aber nicht weiter geprüft.

## Vorwissen geprüft
- γ_T = ln 2/(π√3) exakt (ABCK, nur j = ½; r03 F11a, H47, H519, Seed-Liste Z1). Der Wert ist eine geschlossene Zahl, keine Messung:
  jeder Abstand ≠ 0 ist echt, es gibt keinen Fehlerbalken, der ihn deckt.
- Julia-Abbildung k249, Julia_Frames, v470/14–15 (Randauslese, Diagnose), H611 (Dimension, widerlegt), H612 (Rate, nur umbenannt).
- Keine Bestandsstelle verbindet Multiplikator der Julia-Abbildung und Strafe (H612 c).

## Fragen und Rechnung
- T1 (Genauigkeit): |μ(γ_T)| mit γ_T = ln 2/(π√3) auf 30 Stellen, zwei Werkzeuge (mpmath, Wolfram). Abstand |μ|^{1/3} − ¼.
- T2 (Wurzel): γ* mit |μ(γ*)| = 1/64 auf 30 Stellen (Newton/findroot, zwei Werkzeuge). Abstand γ* − γ_T, relativ.
  Vergleich von γ* mit der festen Liste {γ_T, γ_M = 0,237533, γ_P = 0,274067}; keine neue Formelsuche für γ*.
- T3 (Zufall, schärfer als H612): Nullmodell 5000 γ gleichverteilt in [0,05; 0,40], Saat 613, dieselben zwölf Ablesungen wie H612
  (vier Raten × drei Ziele {¼, ½, 1}); p₁ = Anteil der γ mit kleinstem Abstand ≤ dem bei γ_T gemessenen; p_global = 1 − (1 − p₁)³
  (drei Bestandswerte). Nichtkonvergierte Läufe zählen als „kein Treffer“ und werden gezählt.
- T4 (Bestandsbezug): Suche im Repo nach einer Stelle, die Multiplikator, Zyklus-Rate oder |μ|^{1/3} der Julia-Abbildung mit λ, |k|,
  Strafe oder Kompensator verbindet (Erweiterung von H612 c auf die Lesart „pro Schritt“).

## Kriterien
- a: T1 und T2 stimmen in zwei Werkzeugen auf mindestens 20 Stellen überein (Rechenprüfung).
- b1 (Identität): |γ* − γ_T| < 10⁻¹² bzw. |μ(γ_T)| = 1/64 auf 20 Stellen.
- b2 (Auffälligkeit): p_global ≤ 0,01.
- c: T4 findet eine Bestandsstelle.

## Urteil (vorab)
- trägt: b1 und c.
- trägt teilweise: b1 ohne c, oder b2 und c.
- nur umbenannt: b2 ohne c (auffällig, aber ohne Bestandsweg).
- widerlegt: weder b1 noch b2 (Zufall im Rahmen des Nullmodells).

Erwartung der Handrechnung: widerlegt. Der Abstand 3,6·10⁻⁴ bei einer geschlossenen Zahl γ_T ist kein Rundungsrest; p_global
liegt nach H612 eher bei einigen Prozent.

## Seed-Liste
Könnte senken: nichts direkt; träfe es, stünde die Rate der Strafe in Einheiten von |k| (gesetzt, H600/H605–H608) an einer
Bestandsgröße. Erwartet: gleich (6 Zahlen, 1 Bit, 8 Setzungen).

## Frames
Rechen-Frame: Julia-Abbildung als Randauslese (k249), ohne Abbildung auf R/M/T/P; γ_T ist die T-Zählung (ABCK). Vergleich mit λ
nur als Zahl, kein Frame-Wechsel erklärt.

Modell: Opus 5.5 (Claude Code, Cloud), Denktiefe nicht dokumentiert.
