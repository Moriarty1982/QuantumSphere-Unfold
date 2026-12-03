# H390 · Wählt eine Symmetrie der Feldwirkung den Kanal des Kompensator-Felds 𝓗_C in der Klein-Gruppe {J_B, X, J_L}? Vorab

03.12.2026, vor jeder Rechnung festgeschrieben. Auftrag: Marc nach H389 „dann arbeite da weiter“ (Karte „H390: links-rechts wählt Kanal?“).
Hypothese, Kriterium und Urteil: starkes Modell. Katalog, Rechnung und Gegenprobe: kleines Modell.

## Ausgangslage (H387–H389)
J_B = L8·C (Frame-Tausch links), X = R8·C (rechts), J_L = L8⁻¹R8 = J_B·X bilden eine Klein-Gruppe. Auf dem Kern gilt J_B = X = σ_x, J_L = 1
(H389). Die Weggabel für 𝓗_C ist auf dem Kern also binär: **einseitiger Tausch** (J_B oder X, induzierte Quartik mit Minimum bei 45°, K = ⅔) oder
**zweiseitiges Produkt** J_L (flach). H386: J_B G J_B⁻¹ = −G; H389: [J_L, G] = 0 (r79.1(b)).

## Hypothese
Die Feldwirkung (`thm:variational-form`, `10_sphaera_and_physics.tex` um Z. 2040–2300) hat Symmetrien, unter denen der Kopplungsterm γ Ψ̄ 𝓗_C Ψ und der
Strafterm U_HC invariant sein müssen. Kandidaten: (S-a) der Fluss der Feldregel e^{tG} (Zeitverschiebung), (S-b) die Phase e^{αL8} (äußere komplexe Einheit,
„globale Phase“ laut Status zu `prop` HH⊗ℂ → U(1)×SU(2), Z. 536), (S-c) e^{αR8} (innere Einheit), (S-d) die Zeitumkehr der Ablesung C bzw. J_B selbst.
Ein einseitiger Kanal (J_B, X) antikommutiert mit L8 bzw. R8 bzw. G und bricht damit die zugehörige stetige Symmetrie; J_L vertauscht mit allen dreien.
**Erwartung:** Ist der Fluss e^{tG} (oder die Phase e^{αL8}) eine Symmetrie der Wirkung und transformiert 𝓗_C nicht mit, ist nur der zweiseitige Kanal J_L
erlaubt, und die Quartik ist flach: der Kompensator legt Z2 dann **nicht** fest. Transformiert 𝓗_C mit (Kovarianz), bleibt der einseitige Kanal erlaubt, aber
dann ist die Lage bei 45° eine spontane Wahl auf einer Goldstone-Bahn, nicht eine feste Lage.

## Vorwissen geprüft
H386 (J_B G J_B⁻¹ = −G, mit t ↦ −t), H387 (Kanaltabelle), H388 (Katalog der Kompensator-Stellen, Verweiskette von 𝓗_C), H389 (Klein-Gruppe, X = R8·C,
Gleichheit nur am 45°-Strahl), H380 (Kern 45° ⇔ fair unter Zeitumkehr), H247/r79.1 (Brannen δ = θ/2, [J, G] = 0), v4.9.0-r34/r35 (Ladung braucht äußere
und innere Einheit), Status zu `prop` HH⊗ℂ → U(1)×SU(2) (Z. 536: „it erzeugt eine globale Phase“), H290/H291 (Messbarkeit im Kern: nur geschlossene
Phasensummen; was messbar ist, ist das, was die diagonalen Automorphismen fest lassen).

## Test
- **A (nicht blind):** Aus H389: auf dem Kern J_B = X = σ_x, J_L = 1; Weggabel auf dem Kern binär.
- **B1 (blind, Katalog):** Welche Symmetrien nennt oder benutzt der Bestand für die Feldwirkung und ihre Terme (D_μ, Ω, U_HC, Potential)? Insbesondere: Ist der
  Fluss der Feldregel (e^{tG} oder Zeitverschiebung) eine Symmetrie der Wirkung? Ist die globale Phase e^{αL8} (oder e^{αR8}) eine? Wie transformiert 𝓗_C
  laut Bestand (invariant, kovariant, gar nicht angegeben)? Datei:Zeile je Fundstelle.
- **B2 (blind, Rechnung):** Für jeden Kanal M ∈ {J_B, X, J_L, C_B, C_L, ½(1 + X)} und jede Symmetrie U ∈ {e^{tG}, e^{αL8}, e^{αR8}, C, J_B, X, J_L}: ist
  ⟨Ψ, M Ψ⟩ invariant (U^T M U = M), kovariant (U^T M U wieder im Kanal) oder gebrochen? Auf 𝕊 und auf dem Kern. Auf dem Kern zusätzlich: wie wirkt e^{tG}
  auf θ (Drehung um 3t/2?), und ist die induzierte Quartik des J_B-Kanals unter dem Fluss konstant?
- **C:** Zusammenführen: Welche Kanäle lässt die im Bestand stehende Symmetrie zu, unter welcher Transformationsregel für 𝓗_C?

## Kriterium
- **trägt (entscheidet):** Der Bestand legt eine Symmetrie der Wirkung und die Transformationsregel von 𝓗_C fest, und genau ein Kanaltyp (einseitig oder
  zweiseitig) ist damit verträglich. Die Weggabel ist dann ohne Setzung entschieden (in welche Richtung auch immer).
- **trägt teilweise:** Die Symmetrie steht im Bestand, die Transformationsregel von 𝓗_C aber nicht (oder umgekehrt); die Entscheidung folgt nur unter einer
  benannten Zusatzannahme.
- **widerlegt:** Der Bestand nennt keine Symmetrie der Wirkung, die einseitige und zweiseitige Kanäle trennt, oder alle Kanäle sind unter den genannten
  Symmetrien gleich verträglich.

## Seed-Liste
Könnte Z2 senken (bei „trägt“ zugunsten J_B) oder Z2 auf eine andere Quelle verweisen (bei „trägt“ zugunsten J_L: Kompensator scheidet als Quelle aus).
Sonst Zahl gleich.

## Werkzeuge
Katalog `k618_katalog.md`; Python `k618_test_h390.py` → `k618_out.txt` (Konstruktion wie `../ein_kompensator_messung_h389/k617_test_h389.py`);
Wolfram-Gegenprobe `k618b_gegenprobe.wl` → `k618b_out.txt`.
