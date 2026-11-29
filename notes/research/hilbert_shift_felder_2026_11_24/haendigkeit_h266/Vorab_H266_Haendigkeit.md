# Vorab H266 (k483): Händigkeitsregel für Kopien-Ströme

**Datum:** 2026-11-29, vor der Rechnung committet. **Anlass:** Marc „mach weiter“ (09:12 MEZ). Erst Bilanz (`Bilanz_H263_H265.md`), dann Test der
Händigkeitsregel: Flavor-Ströme werden mit der zur Masse entgegengesetzten Multiplikationsrichtung erzeugt. Mit Opus. Nummern H266/k483 gegen `origin/main`
(0997932) geprüft. **Einstufung:** T1 blind, T2 ist eine Vorzeichenkette aus T1 und bekannten Setzungen (nicht blind im Rechenweg, Ergebnis vorab nicht
ausgerechnet), T3 blind.

## Vorwissen geprüft
- **H247:** G = −½L(e₈) − R(e₈); reine Richtungsdrehung (L(e₈) − R(e₈))/2, auf dem Kern null.
- **H251:** unter L(e₈) Kern −3δ, Richtungen +δ. **H265 T4:** Kernphase des Ladungssektors −3δ_e ⇒ Flavor-i ↔ +e₈ bei L.
- **H264:** [u_a, u_b] = 2u_c(p × q) − 2(p·q) sin(θ_b − θ_a) e₈; L ↔ R kehrt die Kopien-Ströme um. **H263:** s = +1 (P = +Σ Δo_c j_opp(c)) gibt das Fenster.
- **H259/H262:** Daten im Gegensinn zur L(e₈)-Kernphase (Term dritter Ordnung sin 3a).
- **Zurückgestellte Ideen I1–I6:** kein Auslöser.

## Kette
Flavor-Strom j_ab = i·(E_ab − E_ba). Setzungen: (i) E_ab ↔ u_a u_b (Zeile = linker Faktor, Matrix-Konvention), also (E_ab − E_ba) ↔ [u_a, u_b]/2 mit
Kopien-Anteil +u_c; (ii) das Flavor-i wirkt als e₈ mit der Hand der Masse (L, H265) oder mit der anderen Hand (R, Händigkeitsregel).
Dann ist P ↔ Σ Δo_c · e₈∘u_c, und das Vorzeichen s hängt davon ab, wie L(e₈) und R(e₈) auf den Kopien-Richtungen wirken.

## Tests und Kriterien
- **T1 (blind):** Sedenionen: L(e₈) und R(e₈) auf dem Kern span{1, e₈} und auf Kopien-Richtungen u_θ(p): Gilt L = R auf dem Kern und L = −R auf den
  Richtungen? Bildet L(e₈) u_θ(p) auf u_{θ±90°}(±p) ab (welches Vorzeichen)?
- **T2:** Vorzeichen s der Störung in der Kette für „gleiche Hand“ (i ↔ L(e₈)) und „Händigkeitsregel“ (i ↔ R(e₈)), gemessen am Vergleich mit dem L-Fall, der
  per Konstruktion s = +1 der Matrix-Konvention entspricht.
- **T3 (blind):** Konsistenz der Matrix-Konvention: Erfüllt die Kopien-Multiplikation die Komposition E_ab E_bc ∝ E_ac in der Form „Kante (a,b) mal Kante (b,c)
  landet auf Kante (a,c)“ (über die Kopien-Zuordnung), oder liefert sie die umgekehrte Reihenfolge?
- **Urteil:** Händigkeitsregel **trägt**, wenn sie in der Kette s = +1 (Fenster) gibt und T3 die Matrix-Konvention stützt. **Widerlegt**, wenn sie s = −1
  (verworfener Zweig) gibt, während „gleiche Hand“ das Fenster gibt. **Trägt teilweise**, wenn T3 die Kette nicht stützt (Ergebnis hängt dann an Setzung (i)).

## Werkzeuge
Python (eigene Cayley-Dickson-Sedenionen), Wolfram exakt für T1. Qiskit und HDL nicht einschlägig.
