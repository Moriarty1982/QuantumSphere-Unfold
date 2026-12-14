# Ergebnis H600 (k873): Steht die antilineare Paarkopplung der Stelle im Bestand?

Datum: 14.12.2026. Vorab-Notiz: `Vorab_H600_Paarkopplung_im_Bestand.md` (Commit 39b0ce04, vor der Rechnung).
Modell: Claude Opus 5.5 (Hypothese, Vorab, Rechnung, Urteil; Denktiefe nicht dokumentiert).
Rechnung: `k873_test_h600.py` → `k873_out.txt` (7 PASS, 1 FAIL im Hauptlauf, dazu der Nachtrag mit der Diagnose zum FAIL);
Wolfram: `k873b_gegenprobe.wl` → `k873b_out.txt` (W0–W4, exakt).

## Urteil: trägt teilweise (nach Wortlaut der Vorab-Regel; Teil a und d nicht blind, Teil b in Richtung und θ blind, Teil c blind)

Der Bestand führt J_B als antilineare Involution (v4.9.0-r02.3: J_B z = i z̄ auf ℂ³, „antilinearity is time reversal“).
Schreibt man in der Feldzeit Z2 eine Strafe auf den Kompensator-Kanal, P_λ(F) = λ ‖F − J_B F̄‖², so zerfällt sie exakt in eine
Verstimmung μ = 2λ und eine antilineare Paarkopplung mit M = J_B und |g| = 2λ = μ. Das ist genau die Schwelle aus H599: die Stelle liegt
für jedes λ > 0 auf dem Deckel (Jordan-Blöcke, u² = 0). Der Deckel ist dann eine Identität, keine Abstimmung.
Der Bestand setzt diese Strafe aber nicht auf das Feld. Seine Strafe λ_H‖𝓗_C − Λ‖² wirkt auf das Hilfsfeld 𝓗_C, und die Kopplung an Ψ ist
γ Ψ̄ 𝓗_C Ψ. Im J_B-Kanal gibt sie eine Paarkopplung ohne Verstimmung, und die ist nach H599 bei jeder Stärke instabil.
Der HC-Schritt H345 ist auf dem komplexen Feld ℂ-linear und liefert keine Paarkopplung.

## Teile

| Teil | Befund | Kriterium |
|---|---|---|
| a | J_B reell, symmetrisch, J_B² = 1. P_λ = 2λ·1 + Vanti(J_B, −2λ) exakt (Python Abweichung 0; Wolfram W2 symbolisch in λ True). Der Paarteil antivertauscht mit i, die Verstimmung vertauscht. Die Strafe ist positiv semidefinit, Eigenwerte 0 (×32) und 4λ (×32), Kern = Felder mit F = J_B F̄ (Bedingung aus H597). | erfüllt |
| b | θ = 0: Wolfram exakt für drei Richtungen (e₁, (1,2,2,0,0,0,0,4)/5, (2,0,1,0,0,2,0,4)/5) und λ = 1/5, 3: charakteristisches Polynom (1 + x²)³², dim Kern(A − i) = 16, dim Kern(A − i)² = 32. Das Spektrum ist genau ±i\|k\| (die Frequenz bleibt \|k\|, Verstimmung und Paarteil heben sich auf), mit 16 Jordan-Blöcken der Größe 2 je Vorzeichen. Python: Jordan-Block in allen 200 Fällen. | erfüllt (siehe Hinweis zum FAIL) |
| c | c1 erfüllt: r02.3 schreibt J_B auf ℂ³ (z = E + iB) antilinear, nennt die Antilinearität Zeitumkehr und J_B eine Symmetrie der quellfreien Maxwell-Gleichungen; das ℂ von r02 ist also das ℂ, mit dem die Zeit läuft. c2 nicht erfüllt: die einzige Strafe des Bestands ist λ_H Tr(H − Λ)² auf das Hilfsfeld (`hc-dynamics-and-geometry.tex` Z. 240–258; H387), an Ψ koppelt nur γ Ψ̄ H Ψ. Keine Stelle setzt den Kompensator als quadratischen Term auf das Feld selbst. | nicht erfüllt (c1 ja, c2 nein) |
| d | HC-Schritt Ψ = (1 − ε i I)F: antilinearer Anteil bezüglich des äußeren i exakt 0 (ε = 0,3; 0,7). Auf reellem Eingang ist Ψ = (1 + ε)ψ + (1 − ε)ψ̄, eine Bogoljubow-Abbildung relativ zur Aufteilung nach I (Zeit Z1), mit tanh r = (1 − ε)/(1 + ε) = e^{−μ} (ε = tanh(μ/2)). | nicht erfüllt (wie erwartet) |

Regel: a und b erfüllt, c1 ohne c2 ⇒ **trägt teilweise**.

## Hinweis zum FAIL in Teil b (offen gesagt)
Das Vorab-Kriterium verlangte max Re ≤ 10⁻⁷ aus den numerischen Eigenwerten. Im Hauptlauf lag der größte Wert bei 1,7·10⁻⁷ (λ = 3).
An einem Jordan-Block der Größe 2 spalten Rundungsfehler die Eigenwerte um etwa √(ε_mach·‖A‖) auf. Der Nachtrag in `k873_out.txt`
zeigt, dass die gemessenen Werte mit dieser Größe wachsen (1·10⁻⁸ bei λ = 0,05 bis 1,8·10⁻⁷ bei λ = 3). Die Rangprobe ohne Eigenwerte
(dim Kern(A ∓ i)² = 32 + 32 = 64) und die exakte Wolfram-Rechnung (charakteristisches Polynom (1 + x²)³²) zeigen, dass das Spektrum
genau auf der imaginären Achse liegt. Die Schwelle 10⁻⁷ war für einen Jordan-Punkt zu eng gewählt; das Urteil stützt sich für b auf die
exakte Rechnung. Der FAIL bleibt im Lauf stehen.

## Zusatzbefunde (Bericht, ohne Kriterium)
- Kontrolle: bei |g| = 0,95 μ stabil (max Re 3·10⁻¹⁵), bei |g| = 1,05 μ instabil (0,32). Der Deckel liegt genau bei der Strafe.
- θ ≠ 0 (J_B antivertauscht dort nicht mit allen Einheiten, H597), λ = 1/2, 40 Richtungen: θ = π/6 stabil in allen; θ = π/4 in 93 %
  instabil (max Re bis 0,64), aber für die Wolfram-Richtung (1,2,2,0,0,0,0,4)/5 stabil; θ = π/2 in allen instabil.
- Mitgedrehte Fassung J_B(θ) = e^{θG} J_B e^{−θG} (H597): stabil bei θ = π/6 und π/4 in allen 40 Richtungen (max Re ≈ 3·10⁻⁸,
  Rundung am Jordan-Block). Die Strafe muss also mit dem θ der Feldgleichung mitgedreht sein.

## Hergeleitet, gesetzt, nachträglich
- Hergeleitet (exakt): die Zerlegung der Strafe (μ = 2λ, |g| = μ), der Deckel als Identität für jedes λ bei θ = 0, die Rolle des Kerns
  F = J_B F̄, die ℂ-Linearität des HC-Schritts.
- Aus dem Bestand: J_B als antilineare Involution der Zeit (r02.3), Kompensator ½(1 + J_B) (r02.4, r83).
- Gesetzt: die Strafe auf das Feld selbst (statt auf 𝓗_C), ihr Vorzeichen λ > 0, die Mitdrehung mit θ.
- Nachträglich, nicht in der Vorab-Notiz: die Frequenz bleibt auf dem Deckel genau |k|; die Abhängigkeit von θ und die mitgedrehte Fassung.
- Nichts rückwärts bestimmt, keine Messzahl.

## Folgen
- Die fehlende Zutat der Stelle ist von „Paarform, Stärke und Verstimmung“ (H599) auf eine Setzung geschrumpft: „der Kompensator wirkt
  als Strafe auf das Feld, P_λ = λ‖F − J_B F̄‖²“. Mit ihr folgen Paarform (M = J_B), Verhältnis |g| = μ und der Deckel u² = 0.
  Das ist dieselbe Gestalt wie H562 (Deckel als Identität bei gleichen Gewichten), jetzt mit dem Bestands-J_B.
- Die Kopplung des Bestands, γ Ψ̄ 𝓗_C Ψ mit 𝓗_C im J_B-Kanal (H387, gesetzt), gibt den Paarteil ohne die Verstimmung; die Stelle wäre dann
  instabil. Das Ausintegrieren von 𝓗_C gibt eine Quartik (H387), keinen quadratischen Projektor.
- T-Vorzeichen: auf dem Kern der Strafe (F = J_B F̄) ist T das J_B-Bild in Z2; das Vorzeichen bleibt eine Lesart (H77 Lesart B in Z2).

## Seed-Liste
Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen). Kein Eintrag fällt. Der Deckel u² = 0 und die Paarform sind auf die Setzung „Kompensator als
Strafe auf das Feld“ verschoben, nicht hergeleitet. Register v5.13.0 unverändert, OP1–OP5 offen.

## Möglicher Folgetest
Gibt der Bestand einen Grund, die Strafe auf das Feld zu setzen? Kandidaten: Ausintegrieren von 𝓗_C um einen Hintergrund (Mittelfeld der
Quartik aus H387 um einen Kondensatwert, Idee I4) und Prüfung, ob die quadratische Schwankung die Projektorform λ‖F − J_B F̄‖² mit |g| = μ hat.

## Grenzen
Nur das Paar (k, −k) einer Impulsrichtung, |k| = 1, keine räumliche Struktur. Wolfram exakt nur bei θ = 0 an drei Richtungen und θ = π/6,
π/4 numerisch an einer Richtung. Die Fundstellensuche für c2 war eine Textsuche (penalty, Strafterm, λ_H, U_HC) in `sources/research`.
