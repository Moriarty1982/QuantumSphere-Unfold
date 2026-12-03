# H393 · Gibt der Bestand eine Abbildung vom Kern span{1, e₈} auf die gerade Triaden-Ebene (s, e₃), unter der C zu S wird und der W-Vektor zum Koide-Zustand bei 45°? Vorab

03.12.2026, vor jeder Rechnung festgeschrieben. Auftrag: Marc nach Runde v5-r10 „weiter“, dann Karte „Abbildung Kern auf Triade“ und „dann fang damit an“
(Reihenfolge danach: triadische Austauschslots OP5, dann Mehrkern-Ablesung, falls dieser Schritt nicht trägt). Hypothese, Kriterium und Urteil: starkes
Modell. Katalog, Rechnung und Gegenprobe: kleines Modell.

## Ausgangslage
- H384: Der Kopplungsvektor des W-Vermittlers v = (s + e₃)/√2 (s = (A + B)/√2) ist der 45°-Zustand der geraden Triaden-Ebene; seine Spiegelung J_v hat
  die Form der Z2-Spiegelung L8·C, **wenn** man s ↔ 1, e₃ ↔ e₈, S ↔ C zuordnet. Diese Zuordnung steht nirgends (B3), sie ist gesetzt.
- H385: Kein Operator des Bestands wirkt auf beiden Ebenen als 45°-Spiegelung; eine Kopplung von Kern und Triade überträgt den Winkel nicht.
- `prop:triadic-two-probe` (`v470/10_sphaera_and_physics.tex:2160`): Ψ_△ = (Ψ₁, Ψ₂, Ψ_⊥), Ω_△ mit g_Y 𝒯₁₂ und χ 𝒯_{i⊥}; `prop:closure-equation`
  (Z. 2145): stabile Sondenzustände liegen im C₇-Sektor, 𝓗_C = Λ[𝓜₁₆, P̂_{C₇}].

## Hypothese
H393 fragt nach einer **Abbildung** (nicht einem gemeinsamen Operator wie H385): Jede Sonde Ψ_i ist selbst ein Feld auf 𝕊 mit eigenem Kernanteil. Gesucht ist
eine Abbildung, die der Bestand schon angibt oder die aus seinen Bausteinen ohne Wahl folgt, etwa
- **M1 (Kernanteile der Sonden):** Die gerade Ebene (s, e₃) ist das Bild des Kerns, wenn die Summe der zwei Sonden den 1-Anteil und die dritte Komponente den
  e₈-Anteil trägt (Ψ_⊥ ∝ L8·Ψ_s auf dem Kern, also 𝒯_⊥ wirkt wie i = L8);
- **M2 (Generationen):** Die Triade ist das Generationen-Tripel (H293/H300, U_k = τ^k U₀), und die Koide-Zerlegung „Gleichanteil gegen Schwankung“ (45° bei
  K = ⅔) ist die Zerlegung (s, e₃) der Triade;
- **M3 (C₇-Sektor/Abschluss):** Die Projektion P̂_{C₇} oder 𝓗_C bildet die Triade auf den Kern ab (oder umgekehrt) und setzt dabei C ↔ S.
Trägt eine davon, ist „W bei 45°“ dieselbe Aussage wie „Kern bei 45°“, und W braucht keine eigene Zuordnung.

## Vorwissen geprüft
H382 (`w_spinbilanz_triade_h382/`: ε = g, χ = √2 g, Rang-eins-Form, Gewichte ¼, ¼, ½), H383 (`w_rang_eins_vermittler_h383/`), H384 (`w_vektor_quelle_h384/`:
Bestandsoperatoren der Triade nur 0°/90°, Zuordnung gesetzt), H385 (`z2_w_gemeinsam_h385/`: kein gemeinsamer Operator, Kopplung überträgt Winkel nicht),
H293/H300 (Generationsfelder, τ-Bahn, Massen-Operator C(1, d), Elektron auf der g-festen Richtung), H380 (Kern 45° ⇔ fair unter C), H389–H392 (Klein-Gruppe,
D4 auf dem Kern), Erkundung W-Vermittler (`kern_hc_halb_h380/Erkundung_W_Vermittler.md`), `prop:triadic-two-probe`, `prop:closure-equation`,
`generation-coupling.tex:300`, `native-operator-link.tex:182`.

## Test
- **A (nicht blind):** Die bedingte Zuordnung aus H384 B3 als lineare Abbildung Φ: span{1, e₈} → span{s, e₃} hinschreiben; prüfen: Φ C Φ⁻¹ = S|gerade,
  Φ(L8·C)Φ⁻¹ = J_v, Φ(45°-Kernzustand) = v. Welche Abbildungen Φ (bis auf Vorzeichen, Drehung) erfüllen das; ist Φ eindeutig?
- **B1 (blind, Katalog):** Fundstellen im Bestand (`sources/research`, Notizen H293/H300/H382–H385, `generation-coupling.tex`, `native-operator-link.tex`), die
  Sonden Ψ₁, Ψ₂, Ψ_⊥ (oder Sondenkanäle, Austauschslots) mit Kernachsen, Generationen, Kopien oder dem C₇-Sektor verbinden. Je Fundstelle Datei:Zeile und
  welche Abbildung sie angibt.
- **B2 (blind, Rechnung):** Für jede Kandidaten-Abbildung aus B1 und für M1–M3: Ist sie im Bestand definiert (ohne neue Wahl)? Erfüllt sie A (C ↔ S, 45° ↔ v)?
  Für M2 konkret: Koide-Amplituden √m_k = 1 + √2 cos(δ + 2πk/3) in der Basis (Gleichanteil, Schwankung) und in der Basis (s, d, e₃) der Triade; welcher
  Zuordnung der Generationen zu A, B, C entspricht v, und ist K = ⅔ dort gleichwertig mit „W-Vektor bei 45°“?
- **C:** Ergebnis für W: braucht W noch eine eigene Zuordnung (Setzung) oder fällt es auf Z2 zurück?

## Kriterium
- **trägt:** Eine Abbildung, die im Bestand steht oder aus ihm ohne Wahl folgt, erfüllt A (C ↔ S und Kern-45° ↔ v). Dann ist die W-Wahl mit Z2 identisch,
  die Zuordnung Kern → Triade ist keine eigene Setzung mehr.
- **trägt teilweise:** Eine Abbildung erfüllt A nur mit einer benannten Zusatzwahl (etwa Reihenfolge der Generationen auf A, B, C oder Vorzeichen), oder sie
  steht im Bestand, erfüllt aber nur einen Teil (C ↔ S ohne 45° ↔ v oder umgekehrt).
- **widerlegt:** Keine Bestandsabbildung verbindet Kern und Triade, oder die vorhandenen erfüllen A nicht.

## Seed-Liste
W hat keinen eigenen Eintrag; die Zuordnung Kern → Triade (H384) ist eine Setzung außerhalb der Zählung. Bei „trägt“ entfällt sie, und W ist ausdrücklich
Teil von Z2. Seed-Zahl gleich in jedem Fall (Z2 bleibt).

## Werkzeuge
Katalog `k621_katalog.md`; Python `k621_test_h393.py` → `k621_out.txt` (Konstruktion wie `../w_vektor_quelle_h384/k612_test_h384.py` und
`../bilder_zusammen_h300/k517_test_h300.py`); Wolfram-Gegenprobe `k621b_gegenprobe.wl` → `k621b_out.txt`.
