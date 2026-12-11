# Heisenberg-Kompensator, neu entworfen: Bestandsaufnahme, Anforderungen, Entwurf

11.12.2026. Auftrag des Autors: den Heisenberg-Kompensator (HC) mit allem heutigen Wissen, auch den Fehlschlägen, von Grund auf neu
entwerfen. Der Autor hatte den Strang Z2 am 03.12.2026 angehalten; dieser Auftrag nimmt ihn für den Kompensator wieder auf.
Entwurf und Urteil: Fable 5.2. Der Test dazu ist H570 (`Vorab_H570.md`).

## 1 · Was im Bestand „Kompensator“ heißt

| Objekt | Definition | Fundstelle | Kennzeichen |
|---|---|---|---|
| ursprünglicher HC | C(f) = ½(f + Jf), A = ½(f − Jf), J² = 1 | v470, `prop:compensator`, `thm:hc-forcing-theorem` | führt frame-verschobene Darstellungen in einen gemeinsamen Kanal zurück |
| Frame-Kompensator | ½(1 + J_B), J_B = L8·C | r70, r83 (H297), 15 rechnende Stellen (H388) | antilinear, Rang 8, auf dem Kern σ_x |
| Kern-Projektor | ½(1 + J_L), J_L = L8⁻¹R8 | r79.1(c), r82 (−G² = 2C + ¼), 7 Stellen (H388) | linear, Rang 2, auf dem Kern die Identität |
| HC-Projektor der Wand | e₊ = ½(1 + j) | H311, H312 | nur mit ½ idempotent, gibt die Zwei in K = 2 |
| HC als Messung | nicht selektive Messung längs b_C, Gewichte (1 ± mz)/2 | r70, H359 (S10) | Gewichte aus Stromerhaltung beim Spalten |
| Kompensator-Feld | 𝓗_C = ρ[𝓜₁₆, P̂]†[𝓜₁₆, P̂] + σ R_C†R_C, ρ, σ ≥ 0, Abschluss R_C = 0 | v470/10, Z. 2255–2334 | positiv semidefinit, null bei exaktem Abschluss |
| Weil–Deligne-Lesart | N = A·X·C nilpotent, q = 3 aus Gewicht ½ | H564 | nur umbenannt |

## 2 · Anforderungen an jeden Kompensator (aus dem Bestand gesammelt)

- **A1 Zwei Hälften.** C + A = 1, C² = C, CA = 0 (v470). Die Zahl ½ ist durch Idempotenz erzwungen (H311).
- **A2 Frame-Tausch.** Gebaut aus einer Involution, die M und T tauscht und R, P fest lässt (S1, H297, r02.3).
- **A3 Kern.** Auf dem Kern span{e₀, e₈} wirkt er als σ_x (HC-Achse j, H312; Zustandswirkung der Monodromie, H551).
- **A4 Ein Objekt.** Frame-Kompensator und Kern-Projektor müssen aus einer Definition folgen (H388, H389).
- **A5 Transformationsregel.** Es muss gesagt sein, wie er sich unter dem Fluss e^{tG} verhält (Lücke aus H390).
- **A6 Beide Richtungen.** Keine eingebaute Einbahn; Einbahn ist eine Eigenschaft der Wand (s = 0, H312).
- **A7 Stabilität ohne freie Vorzeichen.** Was er auszeichnet, muss ein Minimum sein, ohne zusätzliche Vorzeichen oder
  Beschränktheitsbedingungen (Lehre aus H387: λ_H > 0, α₀ > g; aus H543, k799: Maximum statt Minimum).
- **A8 Ehrliche Buchführung.** Keine Zahl ohne Herleitung; Umbenennungen als solche kennzeichnen (H564, Bilanz H386–H390).

## 3 · Woran die bisherigen Versuche scheiterten

| Versuch | Ergebnis | Grund |
|---|---|---|
| H386/H387: Z2 über ausintegriertes 𝓗_C | trägt teilweise | Kanal (J_B gegen J_L), λ_H > 0 und α₀ > g gesetzt |
| H388: welches J? | trägt teilweise | Bestand benutzt zwei Objekte, 𝓗_C hängt an abstraktem J |
| H389: ein Objekt? | trägt teilweise | Klein-Gruppe {1, J_B, X = R8·C, J_L}; gleich nur am 45°-Strahl |
| H390: Symmetrie wählt Kanal? | widerlegt | keine Symmetrie von S, keine Transformationsregel für 𝓗_C im Bestand |
| H391/H392: Kopien, Kernblock D4 | trägt teilweise / Erkundung | nur 0° und 45° stationär, Vorzeichen bleibt |
| H416: Selbststabilisierung | widerlegt | invariante Funktionale können Bildpaare nicht trennen |
| H311/H312: HC und u² = 0 | teilweise / widerlegt | Zwei hergeleitet, u² = 0 nicht; HC läuft in beide Richtungen |
| H547/H551: Blattvertauschung und Kern | umbenannt / teilweise | „Kernstrahl eindeutig unter J_B“ ⇔ Z2 |
| H564: Weil–Deligne | nur umbenannt | q = 3 nur in der Alternativlesart ½ ln 3 |

Gemeinsamer Nenner: Der Kompensator wurde als **ein** Operator mit **einem** Kanal gesucht und dann in eine Potential-Rechnung
gesteckt. Beides erzeugt eine Wahl (Kanal, Vorzeichen), die der Bestand nicht trifft.

## 4 · Der neue Entwurf

**Definition (HC als Mittelung).** Sei λ := J_B = L8·C der Frame-Tausch von links, ρ := X = R8·C derselbe Tausch von rechts. Beide
vertauschen (H389) und erzeugen die Klein-Gruppe 𝒦 = {1, λ, ρ, λρ = J_L}. Der Heisenberg-Kompensator ist die Mittelung über 𝒦,

  E_𝒦(A) = ¼ Σ_{g ∈ 𝒦} g A g⁻¹,

also die bedingte Erwartung auf das, worin linker und rechter Frame-Tausch übereinstimmen („gemeinsamer Kanal“ des ursprünglichen HC).
Seine kleinsten Stücke sind die vier Charakter-Projektoren e_{ab} = ¼(1 + a·λ)(1 + ab·λρ), (a, b) = (Eigenwert von J_B, von J_L):

| Projektor | Rang | Bild |
|---|---|---|
| e₊₊ | 1 | 45°-Strahl des Kerns (Koide-Strahl) |
| e₋₊ | 1 | −45°-Strahl des Kerns |
| e₊₋ | 7 | reelle Form der Richtungen, J_B = +1 |
| e₋₋ | 7 | reelle Form der Richtungen, J_B = −1 |

Die alten Objekte sind Summen: Frame-Kompensator ½(1 + J_B) = e₊₊ + e₊₋, rechter Frame-Kompensator ½(1 + X) = e₊₊ + e₋₋,
Kern-Projektor ½(1 + J_L) = e₊₊ + e₋₊, HC-Projektor der Wand e₊ = e₊₊ auf dem Kern. Die Zerlegung 1 ⊕ 1 ⊕ 7 ⊕ 7 ist die Sprache
ℂ ⊕ ℂ⁷ (H290) in reeller Form.

**Abschluss statt Potential.** Der Bestand hat schon eine Abschlussgleichung: R_C = 0 ⇔ [𝓜₁₆, P̂] = 0, mit (1 − P̂)Ψ = 0. Entwurf:
𝓜₁₆ liegt in der Gruppenalgebra von 𝒦, P̂ ist der kleinste Projektor mit (1 − P̂)Ψ = 0, also der Strahl von Ψ. Dann heißt Abschluss:
Ψ liegt in genau einem der vier Blöcke. Der Defekt ist die Bestandsform

  𝓗_C(Ψ) = Σ_{g} a_g ‖[g, P_Ψ]‖²/2 = Σ_g a_g (|Ψ|⁴ − ⟨Ψ, gΨ⟩²), a_g ≥ 0 (ρ, σ ≥ 0 im Bestand),

ein Normquadrat: nie negativ, null genau bei Abschluss. Kein λ_H, kein α₀, und jede nichtnegative Mischung der Kanäle gibt auf dem Kern
dieselbe Lage (nur der reine J_L-Kanal ist flach).

**Transformationsregel.** Unter dem Fluss U_t = e^{tG} geht 𝒦 in 𝒦_t = U_t 𝒦 U_t⁻¹ über. J_L ist fest; λ und ρ drehen mit. Die Aussage
„Ψ ist Eigenzustand des Frame-Tauschs“ ist kovariant. Sie hat einen festen Sinn, wenn die Konjugation C in J_B = L8·C dieselbe ist, mit
der die Massen abgelesen werden („ein C“).

**Setzungen des Entwurfs, offen benannt.**
- **D1** Frame-Tausch wirkt von links und rechts gleichberechtigt (S1 zweiseitig). Ersetzt die Kanalwahl J_B gegen J_L.
- **D2** Der Abschluss-Sektor P̂ ist der Strahl des Zustands (kleinster Projektor). Neu. Mit größerem P̂ (etwa dem ganzen Kern) ist die
  Abschlussgleichung leer.
- **D3** Ein C: die Konjugation des Frame-Tauschs ist die der Ablesung.

**Was der Entwurf leistet und was nicht (vor der Rechnung, auf Papier).**
- Auf dem Kern: Abschluss ⇔ ±45° ⇔ K = ⅔; Defekt ∝ cos² 2θ ≥ 0. Das Vorzeichen-Bit β > 0 (H386), λ_H > 0 und α₀ > g (H387) werden
  nicht gebraucht. Dafür steht D2. Ob das mehr ist als die siebte Umbenennung desselben Bits, entscheidet H570.
- Auf den Richtungen: ein Feld u(θ, n) ist geschlossen bei θ = 45° + 90°·m, unabhängig von n. Die drei Generationsfelder
  U_k = u(2πk/3 − δ, n_k) aus H293 haben Defekte cos²(2δ + 2πk/3), ihr Produkt ist cos²(6δ)/16. Die Prüfgleichung aus H293 hat
  Rest² = cos² 6δ. Sie ist also genau dort lösbar, wo eines der drei Felder geschlossen ist. Ob das Struktur ist oder nur dieselbe
  Dreifachwinkel-Formel, ist offen; der Abschluss sieht die Lage (N)/(G) nicht, die Prüfgleichung schon.
- Keine Aussage zu β_sym, u² = 0, η, k = 4 (Wandkette). Der Entwurf berührt OP1 nicht.
