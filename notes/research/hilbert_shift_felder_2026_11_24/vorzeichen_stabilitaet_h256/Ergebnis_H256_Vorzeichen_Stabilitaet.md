# Ergebnis H256 (k473): Vorzeichen der θ₁₂-Störung aus der Stabilität

**Datum:** 2026-11-29. **Vorab:** `Vorab_H256_Vorzeichen_Stabilitaet.md` (Commit 3a760c4, vor der Rechnung). **Rechnung:** `k473_test_h256.py` → `k473_out.txt`;
**Gegenprobe:** `k473b_gegenprobe.wl` → `k473b_out.txt` (Wolfram, eigener Aufbau, exakt; alle Werte stimmen).

**Urteil nach Vorab: trägt teilweise** (B und R2 erfüllt, R1 nicht).
- Das Prinzip „die Störung koppelt über c·‖C + P‖² mit c > 0“ wählt am ungestörten Vakuum genau das Daten-Vorzeichen: P = −√2 sin x·j₀₁, a = −30°.
  Es hängt nur am Zweig sin δ_e > 0 (H222/H245, hergeleitet); auf dem verworfenen Zweig wählte es +150°.
- **Aber:** Werden die Massen nach dem Anlegen der Störung nachgefittet, ist ‖C_fit + P‖² = Tr(C_fit + P)² = Σ m-Wurzeln² für beide Vorzeichen exakt
  gleich (Differenz 4·10⁻¹⁵). Die Energie kann das Vorzeichen dann nicht mehr auswählen. Was bleibt, ist die Ausrichtung ⟨C_fit, P⟩ < 0 als Regel,
  nicht als Folge eines Minimums.
- Damit ist das Vorzeichenbit aus H254/H255 auf eine Regel mit klarer Lesart zurückgeführt: **Gegenumlauf zum geladenen Sektor**. Hergeleitet ist es
  nur bei festem Vakuum. OP4 bleibt offen, φ bleibt Messzahl, eingefrorene Vorhersagen unberührt.

## Befunde
- **Exakt (Wolfram):** ⟨C, j₀₁⟩ = ⟨C, j₁₂⟩ = ⟨C, j₀₂⟩ = √2·ρ·sin δ_e; ⟨C², j₀₁⟩ = 2ρ(√2 − ρ cos δ_e) sin δ_e; E(+) − E(−) = 4√2·q·ρ·sin δ_e für P = ±q·j₀₁.
  Der T-ungerade Teil von C ist (ρ/√2) sin δ_e·U (Rest 0).
- **B (nicht blind):** δ_e = 132,73°, sin δ_e = +0,7345. E(+1) = 6,1225, E(−1) = 5,8900 ⇒ s = −1, a = −30,000°, κ = 0,064613. Erfüllt.
- **R1 (blind): nicht erfüllt.**
  - s = +1: ρ 0,98006, δ_e 133,68° (+0,95°), ⟨C_fit, P⟩ = +0,0561. s = −1: ρ 1,01886, δ_e 131,63° (−1,10°), ⟨C_fit, P⟩ = −0,0603.
  - ‖C_fit + sP‖² = 5,9999801707 für beide s: gleich der Summe der Eigenwerte², die der Massenfit festhält.
  - Die Ausrichtung übersteht das Nachfitten, die Energieauswahl nicht.
- **R2 (blind): erfüllt.** Massenebene ⟨C², P₃⟩ = +0,1720 ⇒ s = −1; Variante ‖(C + sP)²‖² ebenfalls s = −1 (33,95 gegen 30,51).
- **R3 (blind):** Zweig −δ_e (sin < 0) wählt s = +1, Lage +150°, außerhalb. Das Vorzeichen folgt dem hergeleiteten Zweig.
- **R4 (Bericht):** Für umlauffreie Kandidaten (W1, W2Δ, F1 unter (d4)) ist ⟨C, P⟩ = 0, keine Auswahl. Unter O± wählt das Prinzip für W1, W2Δ, F1 je
  +11,4° bzw. +11,9°, außerhalb. Nur der Einzelkantenstrom F3 landet in jeder Orientierung bei −30°: Das Prinzip macht die Orientierungsfrage aus
  H255 für F3 gegenstandslos.
- **R5:** F3 mit gewähltem Vorzeichen und eigener Stärke: θ₁₃ −1,10σ, θ₁₂ +0,14σ, θ₂₃ +1,44σ, δ_CP 101,15°, m_ββ 3,923/3,427 meV.
- **Nachträglich (nicht getestet):** Das gewählte Vorzeichen schiebt δ_e beim Nachfitten weiter vom Baumwert 135° weg (131,63° statt 133,68°).

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt):** ⟨C, j_ab⟩ = √2ρ sin δ_e für alle Kanten; Vorzeichenwahl bei festem Vakuum folgt aus c > 0 und sin δ_e > 0; Unabhängigkeit von
  der Orientierung (d4)/O± für F3; Gleichheit der Energien nach Massenfit (Tr H² = Σλ²).
- **Gesetzt:** Kopplung über ‖C + P‖² mit c > 0 (neu); F3 (Knotenkopie, aus H255).
- **Nicht blind:** B (von Hand vorab). Blind: R1–R3.

## Bilanz-Nachtrag (drittes „trägt teilweise“ in Folge zur selben Voraussetzung)
- H254: Bit c₂ gesetzt. H255: Bit ≠ L(e₈), Knotenkopie als Stärke und Lage. H256: Bit = Gegenumlauf zu sin δ_e, hergeleitet nur bei festem Vakuum.
- Die offene Wahl ist von „Vorzeichen von c₂“ über „Orientierung des Wörterbuchs“ zur **Frage gewandert, ob die Störung vor oder nach dem Massenfit
  ausgewählt wird**. Bei festen Massen (das Modell nimmt die Massen als Eingabe) kann keine Energie der Form ‖C + P‖² das Vorzeichen wählen.
- Ein echtes Minimum bräuchte eine Energie, die nicht nur vom Spektrum abhängt, also eine Kopplung an eine zweite Größe (z. B. an den neutralen Sektor
  oder an das Spinorfeld). Das ist dann eine neue Wirkung, kein Vorzeichenprinzip mehr.
- Empfehlung: den Strang hier ruhen lassen. Die Regel „Gegenumlauf“ als Lesart des Vorzeichens führen, die Knotenkopie als Setzung.

## Werkzeuge
Python (numpy/scipy), Wolfram exakt. Qiskit und HDL-Vergleich nicht einschlägig.

Vergeben: H256, k473. Nächste frei: H257, k474.
