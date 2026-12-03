# H391 · Fällt die Restgruppe t = kπ/3 des Flusses (H390) mit der Kopien-Symmetrie ℤ₃ (H237/H241/H300) zusammen? Ergebnis

03.12.2026. Vorab `Vorab_H391.md` (2a6e643). Hauptrechnung k619 (Python, `k619_test_h391.py` → `k619_out.txt`), Katalog `k619_katalog.md`, Gegenprobe k619b
(Wolfram exakt über den Evaluator, `k619b_out.txt`). Rechnung von einem kleinen Modell, Hypothese, Kriterium und Urteil vom starken Modell. Python und
Wolfram stimmen in allen Punkten überein.

**Urteil: trägt teilweise** (Kriterium „die Gruppen stimmen nur auf dem Kern überein“). Der Fluss trägt die Kopien-Symmetrie: **U_{2π/3} = −ψ** permutiert
die drei G₂-Kopien zyklisch, U_{4π/3} = ψ⁻¹, und {±ψ^k} = ℤ₃ × ℤ₂ mit ℤ₂ = Spinor-Vorzeichen −1 = U_{2π}. Das steht so schon im Bestand (r77.2 (A), H247,
`v4100-post-release-layers.tex:10934–10942`). Die Restgruppe der J_B-Quartik ist aber auf ganz 𝕊 **nur t ∈ πℤ**, nicht kπ/3: Die Angabe kπ/3 aus H390
gilt nur für den Kernblock. Die beiden Gruppen (πℤ gegen 2πℤ/3) schneiden sich nur in U = ±1. Seed-Liste: **gleich**.

## A · Spektrum (nicht blind)
G: ±3i/2 auf dem Kern, ±i/2 (je 7-fach) auf den Richtungen, G = −I/2 mit I = R8|Richtungen (dieselbe ℂ-Struktur wie Kopien H237 und ψ H300). Relative
Phase Richtung gegen Kern exakt +t; U_{2π} = −1, U_{4π} = 1.

## B1 · Fluss und Kopien (blind, exakt)
| t | roher Fluss U_t | Kopien |
|---|---|---|
| π/3 | Ordnung 12, Kern um −π/2 gedreht, kein ψ^a·(±1, ±C, ±J_B, ±X, ±J_L) | verlässt die Kopien |
| 2π/3 | **−ψ** | V1 → V2 → V3 → V1 |
| π | U² = −1 | verlässt die Kopien |
| 4π/3 | **ψ⁻¹** (Automorphismus) | V1 → V3 → V2 → V1 |
| 2π | −1 | fest |
Mit der Zerlegung e^{−αL8}U_t (Kern fest) ist jeder Schritt t = kπ/3 ein Automorphismus ψ^{±1} oder 1; mit der reinen Kernzerlegung nur t = 4π/3.
C, J_B und X invertieren den Fluss (C U_t C = U_{−t}) und ψ (C ψ C = ψ⁻¹): zusammen eine Diedergruppe; J_L vertauscht mit ψ.

## B2 · Restgruppe gegen Kopiengruppe (blind)
Wegen {J_B, G} = 0 gilt U_tᵀ J_B U_t = J_B U_{2t}; die J_B-Quartik ist also auf 𝕊 genau bei t ∈ πℤ invariant (±J_B). Die Kopien bleiben als Menge genau bei
t ∈ 2πℤ/3 fest. Keine Gruppe enthält die andere; Schnitt 2πℤ (U = ±1). Nur auf dem Kern ist 2πℤ/3 Untergruppe von πℤ/3. **Berichtigung zu H390:** dort
„Restgruppe t = kπ/3“ ist eine Kernaussage; auf ganz 𝕊 ist es kπ.

## B3 · Bestand (blind)
Der Bestand zeigt den stetigen Kopienkreis (S(θ) führt die Gleichungen aller Kopien ineinander über, r77.2), ℤ₆ = ℤ₃ × ℤ₂ als Automorphismen (r77.2 (A)),
ℤ₃-XOR (r76.5), S₃ der Kopien als Restsymmetrie nur für Mischungsmuster (v4100:7602/7619). Keine Stelle sagt, dass Feldregel oder Wirkung den stetigen
Fluss auf die Kopien bricht.

## Hergeleitet / gesetzt / nachträglich
| Aussage | Status |
|---|---|
| U_{2π/3} = −ψ, U_{4π/3} = ψ⁻¹, Kopien zyklisch | hergeleitet (exakt), im Bestand schon r77.2 (A) |
| Restgruppe der J_B-Quartik auf 𝕊 = πℤ, Kopiengruppe = 2πℤ/3, Schnitt ±1 | hergeleitet (blind, exakt) |
| H390 „kπ/3“ nur Kernaussage | Berichtigung (nachträglich) |
| C, J_B, X spiegeln den Fluss: Diedergruppe mit ψ | hergeleitet (Nebenbefund) |
| Brechung des Flusses auf die Kopien | nicht im Bestand |

## Bilanz H386–H391
Die offene Wahl (Vorzeichen β → Kanal J_B → Symmetrie der Kernphase) ist ein Bit geblieben. H391 zeigt, dass sie sich nicht an die Kopien-Symmetrie
anhängen lässt: Was die J_B-Quartik festhält (t ∈ πℤ, Spinor-Vorzeichen), ist eine andere Untergruppe des Flusses als die, die die Kopien festhält. Sechs Runden
in Folge haben das Bit nur umbenannt oder eingegrenzt; der Wert ⅔ ist seit H386 nicht angepasst.

## Folgen
- **Seed-Liste:** Zahl gleich. Z2-Zeile: „Restgruppe der J_B-Quartik auf 𝕊 = πℤ (nicht kπ/3, Berichtigung zu H390), schneidet Kopiengruppe 2πℤ/3 nur in ±1 (H391)“.
- **Weggabel bei Marc:** (a) Strang Z2 anhalten, H382–H391 als Runde v5-r10 einbauen (Empfehlung, mit Berichtigung zu H390); (b) Kernblock allein
  weiterverfolgen (auf dem Kern ist ℤ₃ ⊂ Restgruppe); (c) zurück zu OP5.
