# Ergebnis H487 · Mit dem Faktor 1/3 je Stufe ist die Summe genau für Gewicht 2 gleich 1; der Faktor kommt an den P-Zuständen aber nur im Kanal J_B aus G, und die Normierung bleibt gesetzt

Datum 06.12.2026. Vorab `Vorab_H487.md` (Commit d142f34, vor der Rechnung, unverändert). Rechnung `k718_summe_eins_h487.py` → `k718_out.txt`
(Python, sympy exakt, numpy, mpmath, 2 s), Gegenprobe `k718b_gegenprobe.wl` → `k718b_out.txt` (Wolfram, exakt: K1, K3, K5; alle gemeinsamen
Zahlen gleich; K2 nur in Python). Fundstellen zu K4 in `k718_k4_fundstellen.md`. Hypothese, Kriterium, Vorwissen und Urteil: Fable. Rechnung,
Gegenprobe und Fundstellen: Sonnet-Subagent.

## Urteil: trägt teilweise
K1 und K3 sind erfüllt, K2 und K4 nicht. Exakt gilt: Ist der Faktor je Stufe 1/3, dann ist die Summe über alle Spins genau dann 1, wenn es
zwei Zustände je Spin gibt. „Summe = 1“ und „Gewicht 2“ sind dann eine Aussage. Der Faktor 1/3 ist das Eigenwert-Verhältnis von ½ + J aus G
(H288); zwischen den zwei P-Zuständen entsteht er aber nur, wenn man im G des Bestands J = L⁻¹R durch J_B ersetzt. Eine Normierungsregel für
(Spin, Seite) hat der Bestand nicht.

## Befunde
| Teil | Befund | Status |
|---|---|---|
| K1a | Σ_{k≥1} N·q^k = 1 ⇔ q = 1/(N + 1) ⇔ tanh η = N/(N + 2) (q = e^{−2η}). Gleichwertig: Spin 0 trägt die Hälfte des Gesamtgewichts; Pol von 1/(1 − f). N = 2: q = 1/3, tanh η = ½. | erfüllt (nicht blind) |
| K1b | ½ + S = (√3/2)·S·e^{ηS}, η = ½ ln 3 (S = Matrix von J_B). Eigenwerte 3/2 auf u = x₀ + x_e und −½ auf v = x₀ − x_e; auf u^k, v^k die Faktoren (3/2)^k und (−½)^k, Betragsverhältnis 3^{−k} (k = 1 … 8). | erfüllt (nicht blind) |
| K1c, d | Σ_{k≥1} N·3^{−k} = N/2. Allgemein a + S: tanh η = a, Summe = 1 ⇔ N = 2a/(1 − a); mit N = 2a + 1 nur a = ½ (und a = −1). Mit dem Quadrat des Verhältnisses als Gewicht wäre N = 8. | erfüllt (nicht blind) |
| K2a | J_R = L(e)⁻¹R(e) ist auf dem Kern die Eins und auf den Richtungen −1; J_B ist auf dem Kern der Tausch. Beide vertauschen. Im Kern stimmen sie nur auf u überein (ein Strahl; im ganzen Raum gemeinsamer +1-Eigenraum der Dimension 1). | blind; bestätigt H389 |
| K2b | Im Kanal J_B: ½ + J_B erhält die Spiegel-Leiter W_k, Eigenwerte (3/2)^a·(−½)^{k−a}; an den zwei P-Zuständen (3/2)^k und (−½)^k, Verhältnis 3^{−k} (Rest ≤ 10⁻¹³). | blind |
| K2c | Im Kanal des Bestands (J_R): ½ + J_R ist 3/2 auf dem Kern und −½ auf den Richtungen. Beide P-Zustände bekommen denselben Faktor (3/2)^k; das Verhältnis 3^{−k} besteht dort zwischen der k-ten Potenz einer Richtungs-Koordinate und dem Kern (G-Ladungen k/2 gegen 3k/2, Verhältnis exakt 3). | Verhältnis an den P-Zuständen folgt nicht aus G: nicht erfüllt |
| K2d | G_B = −L(e)(½ + J_B) ist nicht G (Abstand 1,0): Auf dem Kern ist es ein Schub mit den reellen Eigenwerten ±√3/2, G ist dort eine Drehung mit ±3i/2. | blind |
| K3 | Mit q = 1/3: N = 1 → ½, N = 2 → 1, N = 3 → 3/2, N = k + 1 → 5/4, 2⌈k/2⌉ → 9/8, ⌈k/2⌉ → 9/16; Casimir-Exponent → 0,4298, k + 1 → ⅓. Nur N = 2 mit dem Exponenten k gibt 1. Die Zählregel des Registers hat je Stufe den Faktor 0,441 bis 0,474, nicht 1/3. | erfüllt |
| K4 | (a) Eingabe ½: Gewichte ½ : 1 hergeleitet (H288 B), gesetzt bleibt, dass die Wand zu M die Rapidität von G trägt (H288 E). (b) Keine Normierung über (Spin, Seite) und keine Pol-Lesart im Bestand; S10 gibt die Bornsche Regel nur für die zwei Ausgänge eines HC und ist mit S2 nur bei m = 0 verträglich (H415). H356 liest die glatte Zählregel als Kette des fairen HC. (c) Den Kanal (J_B gegen L⁻¹R) wählt der Bestand nicht (H387–H389). | nicht erfüllt |
| K5 | N = 2 mit Casimir: 0,5494056; ½ ln 3 = artanh ½. | Kontrolle bestanden |

**Berichtigung zum Vorab.** In K1(a) steht „Verhältnis angeregt : Grundzustand = (1 − tanh η)/tanh η = 1“. Allgemein ist das Verhältnis
N·(1 − tanh η)/(2·tanh η); die geschriebene Form gilt nur für N = 2. Das Kriterium ändert sich dadurch nicht.

## Was das heißt
1. **„Summe = 1“ ist dasselbe wie „Gewicht 2“, sobald der Faktor 1/3 feststeht.** Jeder Zustand vom Grad k hat das Gewicht 3^{−k}; über alle
   Spins summiert gibt das je Zustandsreihe genau ½. Zwei Reihen (zwei Seiten) geben 1, eine gibt ½, drei geben 3/2. Die Gewichte sind dann
   eine Wahrscheinlichkeitsverteilung über (Spin, Seite): auf jeder Stufe drei gleich gewichtete Ausgänge, zwei Enden und „eine Stufe
   tiefer“. Das ist das Gegenstück mit drei Ausgängen zur Kette des fairen HC aus H356.
2. **Der Faktor 1/3 ist die Eingabe ½.** ½ + J hat für jede Einheit J mit J² = 1 die Eigenwerte 3/2 und −½ und die Rapidität ½ ln 3. Dass
   die Gewichte ½ : 1 sind, ist hergeleitet (H288). Selbstkonsistent ist nur diese ½: Mit dem Gewicht a im Lift und 2a + 1 Zuständen je
   Spin schließt die Summe nur für a = ½.
3. **Aber: zwei verschiedene J.** Im G des Bestands ist J = L⁻¹R, und das trennt den Kern (3/2) von den Richtungen (−½). Die zwei
   P-Zustände liegen beide im Kern und bekommen denselben Faktor. Das Verhältnis 1/3 zwischen ihnen entsteht erst mit J_B an der Stelle von
   L⁻¹R. Die beiden stimmen nur auf dem 45°-Strahl u überein. Das ist die Weggabel der Kompensatoren aus H387 bis H389, die der Bestand
   nicht entscheidet. Im Kanal des Bestands heißt 3^{−k}: „Richtungs-Mode gegen Kern-Mode“.
4. **Die Normierung bleibt.** Dass die Gewichte sich zu 1 summieren sollen, ist in der Zählregel ein Postulat (S2), und der Bestand hat
   keine Regel, aus der es für (Spin, Seite) folgt.

## Hergeleitet / gesetzt / nur umbenannt / nachträglich
- Hergeleitet (exakt): Σ_{k≥1} N·3^{−k} = N/2; ½ + J = (√3/2)·J·e^{ηJ} mit dem Verhältnis 3^{−k} auf den k-ten Potenzen; Selbstkonsistenz
  nur bei a = ½; J_R und J_B stimmen im Kern nur auf u überein; im Kanal J_R besteht das Verhältnis zwischen Richtungen und Kern.
- Gesetzt: die Normierung (Summe = 1), der Kanal J_B für die Wand, das Gewicht als erste Potenz des Verhältnisses, die einseitige Rate
  (H486), β = Tiefe (H276).
- Nur umbenannt: „Summe = 1“ als „Gewicht 2 bei Faktor 1/3“.
- Nachträglich: die Lesart als Kette mit drei Ausgängen und der Bezug zu H356; G_B ist auf dem Kern ein Schub mit ±√3/2.

## Seed-Liste
Zahl der Einträge **gleich** (6 Zahlen, 1 Bit, 8 Setzungen). Kein Eintrag folgt aus den übrigen. Vermerk bei S2: In der Alternativlesart
½ ln 3 sind „Summe = 1“ und „Gewicht 2“ eine Aussage (Faktor 1/3 aus der Eingabe ½); offen bleiben dort der Kanal (J_B gegen L⁻¹R, H389)
und die Normierung. Das Register bleibt beim Zählpostulat mit Casimir-Fläche.

## Grenzen
K2 nur numerisch in Python (n = 4, k ≤ 5; n = 8, k ≤ 3). Die Kette läuft in der Spiegel-Lesart mit der einseitigen Rate, nicht mit der
Casimir-Fläche des Registers. Die Wolfram-Datei wurde nach dem Lauf an zwei Stellen auf die tatsächlich ausgeführte Fassung (Teilsummen bis
k = 400) angepasst und nicht noch einmal ausgeführt. Hinweise `Symbol::undefined2` ohne Folgen. K4 ist eine Textprüfung; H356 und der
Rundentext r67.P sind nur in Teilen gelesen.

## Mögliche nächste Frage (nicht gerechnet)
Wählt die Wand den Kanal? J_B und L⁻¹R stimmen nur auf dem 45°-Strahl überein, also genau dort, wo nach H479 der Kern-Zustand an der Wand
ruht. Zu prüfen wäre, ob „ruht an der Wand“ (W′) den Kanal J_B für die Zählung erzwingt, oder ob die Zählung im Kanal des Bestands
(Richtungen gegen Kern, 3^{−k}) eine eigene Lesart mit einer anderen Zahl gibt.
