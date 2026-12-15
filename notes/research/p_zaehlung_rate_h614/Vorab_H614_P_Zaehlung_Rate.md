# Vorab-Notiz H614 (k887): Gibt die Zählung am Lichtpunkt (γ_P) eine Rate der Strafe?

Datum: 15.12.2026, vor jeder Rechnung festgeschrieben. Wahl des Autors auf der Karte nach H613 („P-Zählung prüfen“). OP1.

## Anlass
H605–H608: die Rate der Strafe λ (in Einheiten von |k|) ist gesetzt; H607: mit t = μ/|k| = 2λ ↔ |B|/|E| ist „T-Zweig ruht“
genau der Lichtpunkt P (t = 1, λ = ½), t = ½ (λ = ¼) hat Rapidität ½ ln 3. H611–H613: die Julia-Abbildung gibt keine Rate.
Offen ist, ob die dritte Zählart, die dem Lichtpunkt zugeordnet ist (P zählt alle 2j + 1 Zustände, γ_P = 0,274067), λ festlegt.

## Vorwissen geprüft
- op1_hc_blur_2026_11_16: P-HC wählt nichts aus (Annahme a_P(j) = 1, a_M = 2/(2j+1), a_T nur j = ½); T ⊆ M ⊆ P; Zuordnung
  „P zählt alles“ gesetzt; Nachtrag: P liegt bei unendlicher Rapidität (gemeinsamer Endpunkt beider Äste), HC von P kein Grenzwert.
- op1_frame_irreducibility_2026_11_15: γ_P/γ_T = 2,1515 gibt über das Wörterbuch der Zählregel β = 0,604 (bekannt, also nicht blind).
- op1_moran_geometry_2026_11_17: D_P = 2,1515, P passt nur in den Raum. op1_entropy_count: Register b = 0 zählt 2j + 1.
- H518 (widerlegt): kein Zählpaar gibt β_sym; über P kein reelles Verhältnis (Doppelverhältnis −1).
- H612 R2: Julia-Multiplikator bei γ_P (|μ| = 0,1508) trifft keine Rate.
- H607, H608: λ = ½ ⇔ t = 1 ⇔ P; λ = ¼ Einheitsgewicht des Projektors.

## Lesarten (vorab festgelegt)
- P1 (Wörterbuch wie bei M): γ_X/γ_Y = cosh 2ε, t = tanh ε, λ = t/2. Paare (P, T) und (P, M); zur Kontrolle (M, T) gibt β_sym.
  Ziele: t = 1 (Lichtpunkt) oder λ ∈ {¼, ½}, Toleranz 10⁻³.
- P2 (HC als Strafe): der P-HC ist je Spin der Projektor auf alle 2j + 1 Zustände, also die Eins. Strafe λ‖(1 − P_P)F‖² für
  beliebiges λ; Frage: ist sie bei λ = ½ von null verschieden (sonst legt sie λ nicht fest)? Vergleich mit dem M-HC
  (Anteil der verworfenen Zustände (2j − 1)/(2j + 1)) und dem T-HC.
- P3 (Zahl direkt): γ_P selbst und γ_P/γ_M, γ_P/γ_T als λ oder t gegen dieselben Ziele.

## Kriterien
- a: alle Zahlen in Python und Wolfram auf mindestens 12 Stellen gleich.
- b: eine Lesart P1 oder P3 trifft ein Ziel innerhalb 10⁻³ (dann Zufallskontrolle: 2000 zufällige γ-Paare aus [0,1; 0,4], Saat 614,
  dieselben Lesarten; nötig p ≤ 0,05).
- b2: P2 gibt bei λ = ½ eine nicht verschwindende Strafe mit Deckel (Jordan-Block wie H600).
- c: eine Bestandsstelle verbindet die P-Zählung mit λ, |k|, Strafe oder Kompensator-Gewicht.

## Urteil (vorab)
- trägt: b und c; trägt teilweise: b ohne c, oder b2; nur umbenannt: nur eine Umschreibung von t = 1 ⇔ P (H607) ohne Zahl;
  widerlegt: weder b noch b2.

Erwartung der Handrechnung (nicht blind für P1, P2): widerlegt. P1 gibt mit (P, T) t ≈ 0,604 (bekannt), also endlich, während P
bei t = 1 liegt; P2 ist die Eins, die Strafe verschwindet für jedes λ.

## Seed-Liste
Könnte senken: die gesetzte Rate der Strafe (Teil von „Kompensator als Strafe auf das Feld“, H600) bzw. die Zuordnung „P zählt
alles“. Erwartet: gleich (6 Zahlen, 1 Bit, 8 Setzungen).

## Frames
Rechen-Frame: Zählregeln je Frame (R, M, T, P, Konvention F); invariant: γ-Verhältnisse; übersetzt: γ-Verhältnis → Rapidität
über das Wörterbuch der Zählregel (gesetzt, wie für γ_L), t = |B|/|E| über H296/H607 (gesetzt).

Modell: Opus 5.5 (Claude Code, Cloud), Denktiefe nicht dokumentiert.
