# Ergebnis H524: Der Umlauf mit Seitenwechsel am Start ist keine Drehung durch die Zeit aus den Kanten des Kreises

**07.12.2026. Vorab-Notiz `Vorab_H524.md` (Commit 1b7fc24). Skript `k756_seitenwechsel_start_h524.py`, Ausgabe `k756_out.txt`; Gegenprobe `k756b_gegenprobe.wl`,
Ausgabe `k756b_out.txt`; Nachtrag (nach der Rechnung) `k756c_wurzeln.py`, Ausgabe `k756c_out.txt`. Status: K1 nicht erfüllt, K2 nicht erfüllt ⇒ widerlegt.**

## Kontrollen (nicht blind, bestätigt)
- H_S = L_{k′} L_k L_{k′} R_k = diag(−1 auf e₀, e_k) = L_k R_k auf allen 42 Zwei-Index-Kreisen (Python und Wolfram).
- Wechsel an Kante j: H_j = B_j⁻¹ (L_a R_a) B_j für alle 4 Lagen und alle 42 Kreise (die −1-Paare aus Punkt 53 sind das transportierte Paar {e₀, e_a}).
- L(e_k)² = R(e_k)² = −1; 84 Diagonalen, 42 Assessoren, 14 Einheiten.

## Ergebnis
| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| K1: W_k (Vierteldrehung in der Ebene e₀, e_k) in G_c = ⟨L_k, L_{k′}, R_k, R_{k′}⟩ | 0 von 42 (G_c hat stets Ordnung 64) | alle 42 | nicht erfüllt |
| K2: Halbumlauf Y = L_{k′} R_k mit Y² = H_S | 0 von 42 | alle 42 | nicht erfüllt |
| Basis-Vorzeichen (200 Muster, Saat 524) | (K1, K2) = (0, 0) in allen 200 | gleich in allen | Urteil konventionsfest |

Beispiel (1, 10, 4, 15), k = 11, k′ = 14: Y² ist −1 auf zwölf Richtungen und +1 auf e₀, e₅, e₁₁, e₁₄; H_S ist −1 nur auf e₀, e₁₁.

**Urteil: widerlegt.**

## Nachtrag (nach der Rechnung)
- In G_c gibt es überhaupt kein g mit g² = H_S (0 von 42, Python und Wolfram). Die Drehung um π in der Ebene (e₀, e_k) hat also in der Gruppe der Kanten des Kreises keine
  „halbe“ Fassung; sie ist L_k R_k, aber weder L_k noch R_k ist eine Drehung in dieser Ebene (L_k² = −1 auf allen 16 Richtungen).
- Der Zentralisator von H_S in G_c hat 32 Elemente (Hälfte der Gruppe).
- Die Gruppe aller 30 Vierteldrehungen {L_a, R_a} ist größer als 300 000 Elemente; ob W_k dort liegt, ist offen (Abschluss abgebrochen, keine Aussage).
- Grenze: die Wurzel-Zählung ist nur in der Standard-Basis gerechnet, nicht über die 200 Vorzeichen-Muster.

## Lesart
- Der Umlauf mit Seitenwechsel am Start kehrt genau e₀ und e_k um; das ist exakt L_k R_k, die beidseitige Multiplikation mit der Kante e_k selbst. Er ist damit eine
  Spiegelung des Paares (e₀, e_k) „von beiden Seiten“, keine Drehung durch die Zeit, die aus den Kanten des Kreises in zwei gleichen Schritten entsteht.
- Marcs Regel „Zeitumkehr erlaubt, wenn per Drehung aufhebbar“ (Punkt 7) wird von den Kanten des Kreises nicht getragen: es gibt in G_c keine Vierteldrehung in der Ebene
  (e₀, e_k), die die Umkehr als doppelten Schritt erklärt. Ob eine größere Gruppe sie hat, bleibt offen.

## Seed-Liste
Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen). Register v5.11.0 unverändert, OP1–OP5 offen.

## Nachtrag (Punkt 55 der Erkundung, 07.12.2026)
Die offene Frage ist geklärt: die Gruppe aller 30 Vierteldrehungen hat Ordnung 2¹⁹, besteht nur aus vorzeichenbehafteten Verschiebungen e_j → ±e_{j⊕t} und enthält
weder W_k noch eine Quadratwurzel von H_S (`../k_grossgruppe.py`, Wolfram `../k_grossgruppe_b.wl`).
