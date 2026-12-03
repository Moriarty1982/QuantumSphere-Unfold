# H381 · Legt die OP5-Sonden-Koframe die Nullmode ε = 2g des W-Vermittlers fest? Vorab-Notiz

03.12.2026, vor der Rechnung. Auftrag: Ziel des Autors „Setze die Arbeit an W und OP5 fort“ (nach den ChatGPT-Erkundungen #626, #627, #628).
Rechnung k609 (Python, Hauptrechnung), k609b (Wolfram, Gegenprobe).
Seed-Eintrag, den der Test berühren könnte: **Z2** (K = ⅔, Kern bei 45°, gleichbedeutend mit „Kern fair unter der Zeitumkehr“, H380) nur
mittelbar: W = P₊ − iP₋ ist die HC-Viertelphase, deren native Herkunft für Z2 fehlt. Allein kann H381 keinen Eintrag senken, weil W zusätzlich
die gemeinsame Mehrkern-Ablesung braucht (Erkundung HC-Viertelphase). Ziel ist, eine der zwei offenen Lücken von W zu schließen oder auszuschließen.

## Frage
Die Erkundung „W-Vermittler“ zeigt: Im gleich gekoppelten Dreisondenmodell H = {{0,g,g},{g,0,g},{g,g,ε}} ergibt sich der für W nötige
signierte Zweikanalquotient (3g, −g) genau bei ε = 2g, äquivalent zu einer Nullmode des geraden Blocks {{g, √2g},{√2g, ε}}
(Summensonde s, dritte Sonde p). Der OP5-Bestand legt ε nicht fest. Die Erkundung „Drei Sondenmoden“ (`analysis/OP5_Triadic_Sonde_Field_Equation.md`)
gibt für denselben Typ von Dreimodensystem eine geschlossene, selbstkonsistente Koframe-Dynamik:
i u̇ = [M + F(t) C] u, F(t) = ρ_vac/t + 1/(κt³), a³ = tr(u†Cu)/t, u†u = s I₂, mit Selektor C = σ_x/4 ⊕ 0 auf (Sonde 1, Sonde 2, dritte Mode).
**Legt diese Koframe-Dynamik bei gleich gekoppelten Sonden (M = H) die Diagonalenergie ε auf 2g fest?** Dann käme das 3:1 von W aus OP5.

## Vorwissen geprüft
- `kern_hc_halb_h380/Erkundung_W_Vermittler.md` (#627): Rang-2-Kreuzblock {{3,−3},{−1,−1}}, Schurterm diag(g + v²/(z−ε), −g), Arbeitspunkt
  z = 3g ⇔ ε = 2g, Nullmode des geraden Blocks; Eichkern ∂_ϑΨ und Schließung [M₁₆, P_C7] = 0 legen ε nicht fest.
- `kern_hc_halb_h380/Erkundung_HC_Viertelphase.md` (#626): W bedingt konstruierbar (≈ 4,85 %), gemeinsame Ablesung offen; Bilanz: Feldbestand
  liefert keine Mehrkern-Wechselwirkung.
- `analysis/OP5_Vector_Torsion_Field_Equation.md` (#628): Auslese e^a = DX^a, Vektortorsion V_t = 1/t − H, Π_Sonden − ρ_vac = 1/(κt²).
- `analysis/OP5_Triadic_Sonde_Field_Equation.md` (#628): zwei Dirac-Sonden ⇒ X⁰ = 0 (ausgeschlossen); drei Moden geschlossen; Beispiel
  M = σ_y ⊕ 0, (J, J̇, J̈) = (1/12, 1/3, 1) bei t = ½; a³t beschränkt. Nächster nativer Schritt dort: triadische Austauschslots.
- H344 (`zwei_arme_ablenkung_h344/`): Austauschkandidaten H147 (neutraler Skalar, gleiche Kopplung an vier Kopien) und r50/H120c; keiner gibt
  einen Mehrkern-Tauschblock.
- H359 (`hc_gewichte_h359/`, S10): Stromerhaltung beim HC; H380: Kern fair unter C ⇔ K = ⅔.
- Keine frühere Rechnung koppelt die Koframe-Dynamik an den W-Vermittler (Suche nach „2g“, „Nullmode“, „Triadic“, „Koframe“ in
  `notes/research/` und `analysis/OP5_*`).

## Ansatz
Basis Summe s = (e₁+e₂)/√2, Differenz d = (e₁−e₂)/√2, dritte Mode p. Dann C = diag(¼, −¼, 0), M = gerader Block {{g, √2g},{√2g, ε}} auf (s, p)
und −g auf d. d entkoppelt exakt (auch unter F C); seine Besetzung P_d ist erhalten. J(t) = tr(u†Cu) = ¼ (P_s(t) − P_d).
Vergleichseinheiten wie in #628: κ = 1, ρ_vac = 0 (Hauptfall), dazu ρ_vac ∈ {−1, 1} als Variation; g = 1.

- **A (blind, numerisch + exakt wo möglich).** Zulässigkeit: Für welche ε gibt es Anfangsdaten u(t₀) mit u†u = s I₂, so dass J(t) > 0 für alle
  t ≥ t₀ (a > 0 auf dem ganzen Zweig)? Und: für welche ε gilt das für *alle* Anfangsdaten mit fester Belegung P_s(t₀) > P_d? Menge der ε
  bestimmen (Raster ε/g ∈ [−4, 6], t₀ ∈ {½, 1, 2}, je 200 zufällige Anfangsdaten, Integration bis t = 200). Ist ε = 2g Rand oder
  ausgezeichneter Punkt dieser Menge?
- **B (nicht blind).** Momentane Nullmode: gerader Block von M + F C ist {{g + F/4, √2g},{√2g, ε}}, Nullmode ⇔ ε (g + F/4) = 2g². Mit konstantem
  ε gilt das nur zu einem Zeitpunkt t* mit F(t*) = 4g(2g/ε − 1), bei ρ_vac ≥ 0 und ε = 2g nur im Grenzwert t → ∞. Prüfen, ob die Koframe einen
  Zeitpunkt auszeichnet, an dem die Bedingung genau bei ε = 2g erfüllt ist: torsionsfreier Moment V_t = 0 (H = 1/t), Wendepunkt ä = 0,
  Maximum von a³t = J.
- **C (blind).** Adiabatische Mitführung: Gibt es selbstkonsistente Lösungen, deren gerader Anteil dauerhaft in der momentanen Nullmode bleibt
  (Fehler ≤ 10⁻⁶ über t ∈ [t₀, 200])? Wenn ja, für welche ε; wenn nein, wie groß ist der unvermeidliche Anteil der 3g-Mode.
- **Kontrolle.** Beispiel aus #628 reproduzieren ((J, J̇, J̈) = (1/12, 1/3, 1), H = 2/3, ä/a = 4/9 bei t = ½ mit M = σ_y ⊕ 0); Eigenwerte bei
  ε = 0 {2g, −g, −g}; bei ε = 2g {3g, 0, −g}; Erhaltung u†u und P_d auf 10⁻¹⁰.

## Kriterien (vor der Rechnung)
- **trägt:** Die Koframe-Bedingungen (J > 0 auf dem ganzen Zweig, Zwang e⁰ = DX⁰, Lapse- und Verbindungsgleichungen) lassen bei gleich
  gekoppelten Sonden nur ε = 2g zu, oder ein von der Koframe selbst ausgezeichneter Zeitpunkt erzwingt die Nullmode genau bei ε = 2g ohne neue
  Setzung. Dann ist die Lücke „Diagonalenergie“ von W aus OP5 geschlossen (die Ablese-Lücke bleibt).
- **trägt teilweise:** ε = 2g ist ausgezeichnet (Rand der zulässigen Menge, Grenzwert t → ∞, adiabatisch einzige Nullmoden-Lösung), aber nur mit
  einer zusätzlichen benennbaren Regel (z. B. ρ_vac = 0, Grenzwert statt Zeitpunkt, Wahl der Anfangsdaten).
- **widerlegt:** Die zulässigen ε bilden eine offene Menge, in der 2g nicht ausgezeichnet ist, und kein Zeitpunkt oder Lösungszweig der Koframe
  zeichnet ε = 2g aus.

## Erwartung (offen)
Auf Papier: d entkoppelt, J hängt nur an der Rabi-Schwingung zwischen s und p; deren Minimum hängt stetig von ε ab, also erwarte ich in A eine
offene Menge ohne Auszeichnung von 2g. B gibt ε = 2g nur als Grenzwert t → ∞ bei ρ_vac ≥ 0 (nicht blind). Erwartet: **widerlegt** oder
**trägt teilweise** (nur über den Grenzwert). Seed-Zahl gleich. Blind sind die zulässige Menge in A, die Werte an den Koframe-Zeitpunkten in B
und das Ergebnis von C.

## Werkzeuge
Hauptrechnung Python (NumPy/SciPy, exakte Teile SymPy) `k609_test_h381.py` → `k609_out.txt`; Gegenprobe Wolfram (`k609b_gegenprobe.wl` →
`k609b_out.txt`) für B, die Kontrollen und Stichproben aus A. Keine Quantenschaltung, daher kein Qiskit.
Arbeitsteilung (Regel des Autors 02.12.): Hypothese, Kriterium und Urteil vom starken Modell, Rechnung und Notizen vom kleinen Modell.
