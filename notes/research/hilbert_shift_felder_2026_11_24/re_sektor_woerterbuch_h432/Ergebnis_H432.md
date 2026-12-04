# Ergebnis H432 · Legt ein Re-Sektor-Wörterbuch den Zweig B2 fest?

Datum 04.12.2026. Vorab: `Vorab_H432.md` (Commit 29b260bc, vor der Rechnung). Rechnung `k662_re_sektor_h432.py` → `k662_out.txt`,
Gegenprobe `k662b_gegenprobe.wl` → `k662b_out.txt` (Commit 433fe28b).

## Urteil: widerlegt

Nach dem Vorab-Kriterium: Das Re-Sektor-Wörterbuch lässt die Klasse j offen, und bei freiem j passen beide s_b mit entgegengesetztem
Vorzeichen von δ_CP. B2 bleibt. Seed-Liste gleich (7 Zahlen, 2 Bits, 9 Setzungen).

## Befunde

**T1 Phase.** Der Re-Zustand liegt exakt auf der Bahn τ^k V₀ (Rest 1e-16). Der Fluss von G gibt die Kettenphase dc = +θ/2 = +δ_ν
(Faktor 1, Vorzeichen +, exakt auch in x). Die Lage Z01 (a = −30° − x/2) verlangt dagegen dc = +δ_ν/2, also den Faktor ½ aus H431 T2.
Mit dem Fluss wörtlich (κ = 2) liegt die Lage bei a = −2,27° statt bei Z01. Z01 entsteht erst mit κ = 1, also bei θ = π/6 − x. Das ist der
Winkel des Im-Baums, nicht der Re-Baum π/3 aus H325. Zusätzlich hat der Re-Zustand am Baum Kernanteil Re z = cos 3δ = 0 und das
Wurzelspektrum √2·(±0,866; 0), nicht das von N̂. Der Fluss baut N̂ also nicht.

**T2 Reihenfolge und Klasse.** Die Reihenfolge ist g (g⁻¹ hat Bahnrest 1,5). Die Klasse j legt der Fluss nicht fest: er vertauscht mit
g und ψ. Eine Herleitung wie in H430 (Elektron auf der g-festen Richtung, H174) gibt es nur für den geladenen Sektor. Das Vorzeichen s
der Prüfgleichung ist aus dem Re-Zustand nicht zu gewinnen: bei θ = ±π/3, π/3 − 2x und π/6 − x sind alle 1344 Fälle leer. S8 wird aus
dem Im-Sektor übernommen (stillschweigende Annahme, hier offen benannt).

**T3 s_b und δ_CP.**
- κ = 2: j = 0 passt mit keinem s_b; nur j = 2, s_b = −1 streift die Toleranz (Abweichung 0,0085, sin δ_CP = +0,945).
- κ = 1, j = 0: nur s_b = +1, genau die Registerwinkel, sin δ_CP = −0,980 (258,5°).
- κ = 1, j = 2: s_b = −1 passt (Abweichung 0,00096), sin δ_CP = +0,982. Das ist der B2-Partner aus H431.

**T4 Alternativen.** Exakte Registerwinkel nur bei κ = ±1, je in vier Kombinationen aus Reihenfolge, Phasenvorzeichen, j und s_b:
(g, +1, j0, +1), (g, −1, j1, −1), (g⁻¹, +1, j2, −1), (g⁻¹, −1, j0, +1). Reihenfolge, Phasenvorzeichen und Klasse sind eine gemeinsame
Wahl; B2 sitzt in dieser Wahl.

## Hergeleitet, gesetzt, nachträglich
- Hergeleitet: Re-Zustand ist Bahnzustand; Fluss gibt Faktor 1 und Reihenfolge g; Fluss lässt j frei; Re-Zustand gibt kein s.
- Gesetzt bleibt: s_b (bzw. gleichwertig j oder Reihenfolge im Re-Sektor) = Bit B2; der Faktor ½ in Z01 hat im Fluss keinen Grund.
- Nachträglich: Z01 entspricht dem Im-Baum-Winkel θ = π/6 − x, nicht dem Re-Baum. Die Lage der neutralen Mischung „liest“ also den
  Im-Winkel; ob das ein Hinweis auf eine Kopplung der Sektoren ist, ist ungeprüft.
- Nicht blind gegenüber den Daten (wie in der Vorab angekündigt).

## Werkzeuge und Grenzen
Python und Wolfram stimmen in Lagen, Kern-, Kettenphase und Spektrum auf 15 Stellen überein (κ = ±1, ±2; g, g⁻¹; j = 0..2). Nicht in
Wolfram gegengerechnet: Massenfit, Winkel (k525-Modell), Prüfgleichung. Toleranz „passt“ 0,01 wie in k661. Übernommen aus k661/k552: δ_ν = θ/2
und die Verschiebung θ um 2x.

## Bilanz H426–H432
B2 ist durch sieben Tests gewandert: von sign(c) (H426, kein eigenes Bit) über den Kettenbaum (H427) und die Massen (H428, B2 = R∘K) zur
Z3-Klasse (H429/H430, für den geladenen Sektor hergeleitet) und zum Drehsinn s_b von N̂ (H431). H432 zeigt: Auch der Re-Sektor hat
kein Wörterbuch, das Klasse und Drehsinn festlegt. B2 ist die gemeinsame Wahl (Reihenfolge, Phasenvorzeichen, Klasse) im Re-Sektor.
Offene Spur: Z01 braucht den Im-Winkel und den Faktor ½. Eine Kopplung „Re-Sektor liest den Im-Baum“ wäre eine neue Setzung, könnte aber
die Klasse aus H430 übertragen.
