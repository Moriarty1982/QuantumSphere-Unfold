# Ergebnis H434 · Legt eine chirale Kopplung durch G die relative Orientierung B2 fest?

Datum 04.12.2026. Vorab: `Vorab_H434.md` (Commit 6eb0ba25, vor der Rechnung, mit PR #696 gemergt). Rechnung `k664_chirale_kopplung_h434.py` →
`k664_out.txt`, Gegenprobe `k664b_gegenprobe.wl` → `k664b_out.txt` (Commit 01ad32fb).

## Urteil: trägt teilweise

Gemeinsame Hand und Zeitrichtung schließen den **exakten** B2-Partner aus: Mit dem Fluss +G in beiden Sektoren und Reihenfolge g ist der
Partner über keine Klasse j erreichbar; er braucht −G in beiden Sektoren (Zeitumkehr, gegen S6) oder einen Sektor allein gespiegelt. Die
Konjugation K führt Basis in Basis und Partner in Partner über (Falle H424 geprüft, hier nicht wirksam). Das reicht aber nicht für „trägt“:
1. Die Basis entsteht nur mit der Lesart C1 aus H433 (Re-Zustand beim Im-Winkel, κ = 1). Der Fluss wörtlich (κ = 2) trifft Z01 nicht.
2. Die Klasse j im Re-Sektor ist nicht hergeleitet. Mit +G, g gibt j = 2 einen Nachbarn mit s_b = −1 und sin δ_CP = +0,982, dessen Winkel nur um
   höchstens 0,001 von den Registerwerten abweichen (sin²θ₁₂ +0,00096, |U_e1|² −0,00103). Nach der Toleranz 0,01 aus k661–k663 passen damit
   wieder beide s_b.
3. Der Kopplungsterm W = ⟨V_Re, G V_Im⟩ unterscheidet Basis und Partner nur in der Phase (|W| = 3/2 in allen Fällen, W = −(3/2)·i·e^{i(φ_Im − φ_Re)}).
   Eine Orientierung bevorzugt er erst mit einer neuen Wahl (etwa Re W oder arg W extremal). Spiegelt man einen Sektor allein, mittelt sich W über
   die drei Kopien zu 0; W sieht die Orientierung also nicht als Vorzeichen.

B2 ist damit auf zwei Wahlen im Re-Sektor verschoben: Lesart C1 und Klasse j (0 gegen 2). Seed-Liste gleich (7 Zahlen, 2 Bits, 9 Setzungen).

## Befunde in Zahlen (x = φ, κ = 1)
- T1 (48 Kombinationen): 4 exakte Basiseinträge (+,±,g,j0) und (−,±,g⁻¹,j0): a = Z01, s_b = +1, sin δ_CP = −0,980. 4 exakte Partner (−,±,g,j1) und
  (+,±,g⁻¹,j2): a = 180° − Z01, s_b = −1, sin δ_CP = +0,980. 8 Nachbarn nur im Toleranzband (Abweichung ≈ 1e-3).
- T2: (+,+,g) Partner über kein j; (−,−,g) Partner bei j = 1. Nach exakten Winkeln bleibt mit +G genau s_b = +1.
- T3: W[G] Basis −0,0297 − 1,4997i (arg −91,13°), Partner −0,7756 + 1,2839i (arg +121,13°); L(e₈) gibt 2W, R(e₈) gibt −2W.
- T4: Gemeinsamer Spiegel W → −W̄ (|W|, Im W bleiben); Spiegel eines Sektors allein W = 0 (Mittelung).

## Hergeleitet, gesetzt, nachträglich
- Hergeleitet: Bei gemeinsamer Hand +G, Zeitrichtung S6 und Reihenfolge g (H432) ist der exakte Partner ausgeschlossen; K mischt Basis und
  Partner nicht.
- Gesetzt bleibt: Lesart C1 (Z01 = Re-Zustand beim Im-Winkel) und die Klasse j im Re-Sektor. Mit j = 0 folgt s_b = +1 und sin δ_CP < 0
  (258,5°), mit j = 2 der Nachbar mit sin δ_CP > 0.
- Nachträglich: Der Nachbar j = 2 unterscheidet sich in den Winkeln um etwa 1e-3 (sin²θ₁₂, |U_e1|²). Ob das messbar trennt, ist eine
  Präzisionsfrage, keine Herleitung. Annahme der Rechnung: s_Im an die S8-Paarung gekoppelt.
- Nicht blind gegenüber den Daten.

## Werkzeuge und Grenzen
Python und Wolfram stimmen in Lagen (12 Stellen), K-Abbildung und W-Werten überein (auch gegen die geschlossene Form). s_b und Winkel nur in
Python (k525-Modell). Mehrdeutig: ob „gleiche Hand“ auch −G für beide umfasst (hier durch S6 ausgeschlossen gelesen) und ob exakte Winkel oder
Toleranz 0,01 gelten (entscheidet zwischen einem und zwei s_b).

## Bilanz H432–H434 zu B2
H432 widerlegt, H433 widerlegt, H434 trägt teilweise. Die offene Wahl ist von „Orientierung des Re-Sektors“ auf „Lesart C1 und Klasse j im
Re-Sektor“ geschrumpft; die Zeitrichtung (S6) und die Hand von G schließen den exakten Partner aus. Ob das Ziel selbst gesetzt ist: Z01 ist aus
H263/H264 übernommen (Lage mit Faktor ½) und hat nur über C1 einen Ort im Fluss. Die nächste Frage ist, ob die Klasse j im Re-Sektor wie in H430
aus einer g-festen Richtung folgt.
