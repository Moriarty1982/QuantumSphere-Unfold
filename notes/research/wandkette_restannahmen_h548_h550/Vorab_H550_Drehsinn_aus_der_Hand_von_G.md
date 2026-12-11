# Vorab-Notiz H550: Folgt der Drehsinn der Wand (Bit H540) aus der Hand von G?

**Stand:** 11.12.2026, vor der Rechnung festgelegt. **Teilweise nicht blind:** Teil a ist analytisch erwartet, die Erwartung zu Teil c steht
unten; die Tabelle in Teil b ist offen. Anlass und Modelle wie H548. Nummern: H550, k819.

## Frage
H540 führt den Drehsinn s = ±1 als Bit (s = +1: K·L = 8π + τ₀, β = 0,5494175; s = −1: β = 0,4587). Heute wählt das m_W-Fenster. H546c fand: auf dem
Kern mit (i, j, k) = (L8, C, J_B) ist d(θ) = exp(−θ·L8/2) = S(θ/3) der Fluss von G; die Umkehr θ ↦ −θ entsteht gleich gut durch G ↦ −G und durch
ℓ ↦ −ℓ. S6 legt die Hand von G fest. Geprüft wird, ob s damit festliegt.

## Vorwissen geprüft
- **H352/H354:** τ₀ = ψ_A − ψ_B = −2 arctan(3/√2) ist die glatte Torus-Klebung (`ring_klebungen_3d_bild.py`, Fall c; Einlaufwinkel ∓arctan(3/√2));
  „Vorzeichen aus der Geometrie, Drehsinn gesetzt“.
- **k777:** Behauptung „Drehsinn folgt aus der Monodromie-Chiralität (w² = u gleichsinnig)“ unter der Vorab-Annahme „Spiegelrichtung = Faserphase“.
  **k787:** die konjugierte Familie erfüllt alle diskreten Identitäten; das Bit ist für die diskrete Maschine unsichtbar. **k788:** jeder volle
  Durchgang ist bit-blind, Träger ist die B−-Phasengeschichte, Messung V8.
- **H546:** in E2 kehrt die Umkehr der Reihenfolge σ_rel um; auf den Sedenionen wirken C und J_B gemeinsam (C·d(θ)·C = d(−θ)); „Hand und Umlaufsinn
  nicht trennbar“. **H547:** Deck gegen Kern 45° nur umbenannt.
- **S6, H404, H426:** positive Frequenz legt i = sign(c)·R(e₈) fest; sign(c) ist unter (c, δ) ↦ (−c, −δ) Konvention.
- **k780:** Σ = L(2,1) = RP³ = SO(3) ist der Frame-Raum; Ringkern = Faser über ∞.
- Kein Test im Bestand verfolgt die Vorzeichen von Kräuselung und Klebung gemeinsam unter den Symmetrien.

## Aufbau (Skript k819, Gegenprobe k819b in Wolfram)
- **a.** Schließgleichung K·L = 2πk + s·τ₀ unter ℓ ↦ −ℓ (Kräuselphase und Naht-Sprung wechseln beide das Vorzeichen): bleibt die Familie erhalten?
  Dann ist s das **relative** Vorzeichen von Kräuselsinn σ_K und Klebungssinn σ_τ, s = σ_K·σ_τ.
- **b.** Tabelle der Vorzeichen (σ_K, σ_τ, Hand von G, Hand der Hopf-Faserung) unter: ℓ ↦ −ℓ; Konjugation mit C; mit J_B; Tausch L(e₈) ↔ R(e₈);
  Spiegelung des S³ der Ring-Konstruktion (Lichtlinie (1,1) ↦ (1,−1)); G ↦ −G; (c, δ) ↦ (−c, −δ). Dazu τ₀ für die gespiegelte Linie aus der
  Geometrie von H352 neu rechnen (Einlaufwinkel) und d(θ), G auf dem Kern der Sedenionen (Konvention k498/k815).
  Für jede Operation: wechselt s, und lässt sie S6 (positive Frequenz bei festem G) fest?
- **c.** Wörterbuch: Sind die Fasern der Ring-Konstruktion die Bahnen von exp(t·L8) (dieselbe Einheit wie in d(θ) und G), und sagt der Bestand das
  (Fundstelle), oder ist die Zuordnung Ring-S³ ↔ Kern eine Lesart?

## Frame und Versatz
Rahmenfreie Wandalgebra, Kern der Sedenionen und die Geometrie der Ring-Konstruktion; kein Werkzeug mit Frame-Bezug. Das m_W-Fenster geht in kein
Kriterium ein.

## Hypothesen und Kriterien
- **H550a:** s ist relational (erfüllt, wenn ℓ ↦ −ℓ die Familie exakt erhält). Erwartung: erfüllt.
- **H550b:** Keine Operation der Tabelle, die S6 fest lässt und eine Symmetrie des Bestands ist, kehrt s allein um; s wechselt nur zusammen mit der
  Hand von G. Erfüllt, wenn die Tabelle das für alle sieben Operationen zeigt.
- **H550c:** Die Zuordnung „Hopf-Fasern der Ring-Konstruktion = Bahnen von L8“ steht im Bestand (Fundstelle). Erwartung: nicht belegt (Lesart).
- **Kontrolle V0:** β⁺ = 0,549417509080936, β⁻ = 0,458738627850603; d(θ) = S(θ/3) auf dem Kern (Rest ≤ 1e-12); C·d(θ)·C = d(−θ).
- **Urteil:** trägt = a, b, c erfüllt (s folgt aus S6, H540 entfällt als Bit der Kette); trägt teilweise = a und b erfüllt, c nur Lesart
  (s = Hand von G unter einem benannten Wörterbuch); widerlegt = eine Bestandssymmetrie kehrt s allein um und lässt S6 fest (das Bit bleibt).

## Folge, vorab festgelegt
- Trägt: Vorschlag an den Autor, H540 von „Bit“ auf „Folge von S6“ zu stellen; V8 würde dann S6 prüfen. Entscheidung beim Autor.
- Trägt teilweise: H540 bleibt, mit dem Vermerk „unter dem Wörterbuch … gleich der Hand von G“.
- Widerlegt: H540 bleibt eigenes Bit, vom Fenster vorläufig entschieden.
- **Seed-Liste:** Zahl kann nicht sinken (H540 ist kein Seed-Bit); B4 und S6 unberührt. OP1 bleibt offen.
