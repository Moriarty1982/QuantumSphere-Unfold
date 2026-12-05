# Vorab H455 · Legt ein Sektor-Transport aus dem Bestand die Wahl t = 0 (Bit B4) fest?

Datum 05.12.2026, vor der Rechnung festgeschrieben. Rechnung k685 (Python), Gegenprobe k685b (Wolfram). Ordner `t_null_sektor_transport_h455/`.
Auftrag des Autors (Karte nach H454: „erst a, dann b“, b = „Grund für t = 0 suchen“).

## Frage
H454: Z5 ist keine Zahl, sondern die Wahl t ∈ ℤ₃ der Zuordnung Generation → Kopie im Re-Sektor (a₀ = 30°, 150°, 270°); seit dem 05.12.2026 Bit B4.
H453: H264 und die H430-Regeln legen t im Re-Sektor nicht fest; t = 0 entsteht in Variante Ca nur, wenn der Re-Sektor die Im-Konfiguration
wiederholt (gleicher Brannen-Versatz, Kopie 2 auf der g-festen Richtung F′, S8-Vorzeichen wie im Im-Sektor); mit S8 nach der Re-Ablesung j = 1.
**Hypothese:** Der Bestand enthält eine Abbildung Im-Sektor → Re-Sektor (Sektor-Transport), die eine Symmetrie der H430-Regeln ist und die
Im-Konfiguration (Elektron auf F, S8, Zweig) eindeutig in den Re-Sektor trägt. Dann ist t keine Wahl, sondern Folge des Im-Sektors.

## Kandidaten (alle aus dem Bestand, keine neuen)
- T_a: Symmetrie (c, δ) ↦ (−c, −δ), k ↦ −k (H426).
- T_b: Lesart C1, Re-Zustand beim Im-Winkel θ = π/6 − x (H433/H435, mit H449/H452 als Prüfgleichung für die Generationsfelder).
- T_c: Sektoren als Seiten der Wand, Zuordnung 2 (H281), Sektortausch.
- T_d: Frame-Tausch J_B (S1) auf dem Kern, soweit er die Sektoren vertauscht (H297/H386).
- T_e: gemeinsamer Versatz beider Sektoren (H273/H291; dort als Setzung geführt; hier nur als Kontrolle, ob er t festlegt).

## Teile
- A: Für jeden Kandidaten prüfen, ob er die H430-Regeln (Operator C_g, F, S8) in die Re-Regeln überführt (Rest exakt 0 oder nicht).
- B: Für jeden zulässigen Kandidaten das Bild der Im-Konfiguration im Re-Sektor bestimmen: welche t (und ε) entstehen, mit S8-Lesart Im und R.
- C: Lage a(φ), edge, j_eff und s_b für jedes entstehende t; Vergleich mit Z01 (−31,1338°).
- D: Kontrolle: H453 Variante Ca reproduzieren (j_eff = 0 mit S8-Im, j_eff = 1 mit S8-R).

## Kriterien
- K1: Mindestens ein Kandidat ist exakt eine Symmetrie zwischen den Sektor-Regeln (Rest < 1e-12, Wolfram exakt).
- K2: Unter jedem zulässigen Kandidaten ist t eindeutig (ohne zusätzliche Lesart, insbesondere ohne freie S8-Wahl im Re-Sektor).
- K3: Das eindeutige t ist t = 0 (Z01, s_b = +1).
- K4: Alle zulässigen Kandidaten geben dasselbe t (keine Auswahl unter Kandidaten nötig).

## Urteilsregel
- trägt: K1–K4 erfüllt ⇒ Vorschlag, B4 zu streichen (Seed-Liste 6 Zahlen, 0 Bits, 9 Setzungen); Entscheidung beim Autor.
- trägt teilweise: K1–K3 erfüllt, K4 nicht (oder K2 nur mit einer benannten Lesart aus dem Bestand) ⇒ B4 bleibt, wird zur Wahl des Transports umbenannt; Umbenennung zählt nicht.
- widerlegt: K1 oder K3 verletzt, oder K2 ohne neue Lesart nicht erfüllbar ⇒ B4 bleibt.
Seed-Eintrag, den der Test senken könnte: B4 (bisher Z5).

## Vorwissen geprüft
H453 (Variante Ca, S8-Abhängigkeit; `klasse_j_ohne_z5_h453/`), H454 (t ∈ ℤ₃, Bahn schließt ε = − aus; `z5_zuordnung_h454/`), H426 (Symmetrie
(c, δ) ↦ (−c, −δ); `vorzeichen_c_h426/`), H433 (C1 trifft Z01, lässt j offen; `re_liest_im_baum_h433/`), H435/H449/H452 (C1, Prüfgleichung),
H430 (Wörterbuch; `versatz_woerterbuch_h430/`), H273 (Sektoren driften, gemeinsamer Versatz Setzung; `sektor_drift_h273/`), H291 (gemeinsamer
Versatz = Phase von ℂ⁷ gegen den Kern), H281 (Sektoren als Seiten der Wand), H297/H386 (J_B auf dem Kern).

## Blindheit
Teilweise nicht blind: H453 zeigt schon, dass „Re wiederholt Im“ mit S8-Im t = 0 gibt. Neu und offen ist, ob ein Bestands-Transport die
S8-Lesart im Re-Sektor mitbringt (K2) und ob die Kandidaten übereinstimmen (K4). T_e ist als Setzung bekannt und zählt nicht für „trägt“.
