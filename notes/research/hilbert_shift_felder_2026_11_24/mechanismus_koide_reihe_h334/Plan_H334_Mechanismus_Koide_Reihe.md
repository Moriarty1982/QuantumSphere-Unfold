# Plan H334 (k561): Erkundung — gibt es im Bestand einen Mechanismus für die Reihe K = ⅔, ¾, 8/9?

Stand 01.12.2026, vor der Rechnung. **Erkundung mit vorab festen Schritten und Zufallskontrolle; überwiegend nicht blind** (siehe unten).
Anlass: Autor, 01.12.2026, 22:43 MEZ: „mechanismus finden“ (nach H333). Vorerst nicht ins Register. Die festgeschriebenen Zahlen aus H333
(K_Down = ¾, K_Up = 8/9, Skala M_Z) werden nicht nachjustiert. Bezug: OP3. Nummern H334 und k561 gegen `main` und offene Zweige geprüft (frei).

## Vorwissen geprüft
- **H333 (k560):** Festschreibung; heute Spannung (K_Down 2,4 σ, K_Up 1,5 σ unter der Vermutung). **H332, H329:** Herkunft.
- **k376 (26.11.2026, Erkundung):** K = (1 + tan²θ)/3; Leptonen θ = 45° (Fixpunkt des Frame-Tauschs J), Down 48,1°, Up 52,2° bei M_Z.
  „K ≠ ⅔ ist ein Bruch des Frame-Tauschs, nicht der Dreiersymmetrie“; offen blieb, warum J nur bei Quarks gebrochen ist (Kandidat Farbe).
  **Dort steht schon: „Nachträgliche Zahlenvergleiche (K_d nahe ¾, K_u nahe 8/9 …) tragen nicht.“** Die Stelle ist also seit dem 26.11.
  bekannt; in H333 hatte ich nur H329 und H332 als Herkunft genannt. Das wird in der Ergebnis-Notiz berichtigt.
- **k374:** hermitesche 3×3-Formen über ℝ, ℂ, ℍ, 𝕆 haben 6, 9, 15, 27 Dimensionen, davon brechen 4, 6, 10, 18 die Dreiersymmetrie.
- **H325, H327, H328:** G = −I·H mit H = 3/2 (Kern), ½ (Richtungen); Leptonblock mit Kern, farbige Bilder ohne Kern. Ladungsoperator der
  Sedenionen (OP3-Module): ½ − (i/6)L(e₇) − (i/3)R(e₇) mit den Ladungen 0, 1 und ⅓, ⅔.
- **H319, r63:** Der Koide-Kern liegt auf dem Lichtpunkt (J-fest). **H183 bis H194, H329 bis H331:** kein Modell trägt die Quarkmassen.

## Was „Mechanismus“ hier heißt (fest)
Drei Stufen, vorab unterschieden:
- **Mechanismus:** Eine Regel, die aus Operatoren und Zahlen des Bestands folgt, ohne neue Zahl, und die ¾ und 8/9 gibt.
- **Regel ohne Mechanismus:** Eine einfache exakte Beziehung zwischen der Reihe und einer Kenngröße der Sektoren im Bestand, die aber eine
  unerklärte Zahl oder Form braucht. Das ist eine Umschreibung der Vermutung, keine Erklärung.
- **Nichts.**

## Schritte (k561 Python, k561b Wolfram exakt)
- **Teil A (kompakte Formen).** Die Reihe exakt in den Größen K, 1 − K, 1/K − 1, K − ⅓, K − ⅔, T = 1/(3K − 1), ρ² = tan²θ = 3K − 1,
  cos²θ = 1/(3K), cos 2θ, n = K/(1 − K).
- **Teil B (Bezug zum Bestand).** Rechnen, nicht behaupten: Spektrum des Ladungsoperators mit e₈, ½ − (i/6)L(e₈) − (i/3)R(e₈), auf Kern und
  Richtungen; Beziehung zu G und H. Daraus die Kenngrößen je Sektor (geladene Leptonen, Down, Up), feste Liste: |Q|, Q², t = 3·(|Q| mod 1),
  das Gewicht H, das Vorzeichen s in Q = ½ + s·H/3, 3|Q|, N_c, N_c·|Q|, Drehsinn w der Familie (H326).
- **Teil C (Suche mit Kontrolle).** Für jede Größe aus Teil A und jede Kenngröße aus Teil B mit drei verschiedenen Werten: Liegt die Reihe
  **exakt** auf einer Geraden über der Kenngröße (drei Punkte, eine Bedingung)? Kontrolle: dieselbe Zählung für **alle** Paare
  (K_Down, K_Up) aus Brüchen mit Nenner ≤ 12 und ⅔ < K_Down < K_Up < 1. Berichtet wird, wie viele Paare mindestens so viele Geraden haben
  wie das echte.
- **Teil D (Prüfung der gefundenen Regel am Bestand).** Für jede in Teil C gefundene Gerade: Welche Zahlen stehen in ihr, und kommen sie in
  den Operatoren des Bestands vor (Gewichte von G und Q, Dimensionen der Blöcke, Zählung der hermiteschen Formen aus k374)? Was gäbe die
  Regel für die Neutrinos (im Bestand ist K_ν = ⅔ gesetzt)?
- **Teil E (Frame-Sprache, Bericht).** Lage der drei Sektoren auf der Höhenlinie (tan θ, J: tan θ ↦ 1/tan θ) gegen Lichtpunkt und β_sym.

## Einstufung (fest)
- **Mechanismus gefunden** nur, wenn eine Regel aus Teil C in Teil D ohne neue Zahl aus dem Bestand folgt.
- **Regel ohne Mechanismus**, wenn in Teil C eine exakte Gerade vorliegt und höchstens 5 % der Kontrollpaare mindestens so viele haben, die
  Regel aber in Teil D eine unerklärte Zahl oder Form behält.
- **Nichts**, sonst.

## Was nicht blind ist
Fast alles. Vor diesem Plan habe ich auf Papier umgeformt und dabei gesehen: 1/K − 1 = ½, ⅓, ⅛; 1 − K = ⅓, ¼, 1/9; **T = 1, 4/5, 3/5 ist
eine arithmetische Folge** in der Reihenfolge Leptonen, Down, Up, also T = 1 − t/5 mit t = 0, 1, 2 = 3·(|Q| mod 1); cos²θ = (5 − t)/(10 − t);
cos 2θ = 0, −1/9, −¼. Ich habe auch gesehen, dass die Formen mit Dreiersymmetrie über ℍ fünf Dimensionen haben (15 − 10), und dass die
Rapiditäten artanh √T in Einheiten von artanh β_sym nahe 5/3 und 7/3 liegen (auf 0,5 % und 1 %, mit den Messwerten aus H332). **Ich erwarte
„Regel ohne Mechanismus“**: eine Gerade über t mit der unerklärten Zahl 5. Blind sind nur die Kontrolle in Teil C, das Spektrum in Teil B als
Rechnung und was Teil D dazu findet. Die Beobachtung mit den Rapiditäten ist nicht Teil des Plans und wird nicht weiterverfolgt.

## Folge, vorab festgelegt
Register v5.8.0 und die Festschreibung H333 bleiben unverändert. Auch bei „Mechanismus gefunden“ entsteht keine Registerzeile ohne
Entscheidung des Autors. Bei „Regel ohne Mechanismus“ wird benannt, was eine Herleitung leisten müsste. Keine Companion-Runde.
