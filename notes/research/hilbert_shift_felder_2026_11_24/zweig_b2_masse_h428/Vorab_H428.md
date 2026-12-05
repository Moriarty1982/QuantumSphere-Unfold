# H428 · Legt die Massen-Zuordnung der Kopien den Zweig B2 fest? Vorab

04.12.2026, vor der Rechnung festgeschrieben. Auftrag: Marc wählt auf der Entscheidungskarte „Grund für Zweig (s_b, a) suchen“ (Weggabel
nach H427). Hypothese, Kriterium und Urteil schreibt das starke Modell, Rechnung und Gegenprobe das kleine. Nummern H428, k658 (gegen
`origin/main` und offene Zweige geprüft).

## Vorwissen geprüft
- **H427:** B2 (s_b → −s_b mit a → 180° − a) dreht bei festem δ_e und festem Kettenbaum allein sin δ_CP um, gleiche Winkel. Der Kettenbaum
  (c > 0, δ = +15°) ist der Zustand, den der Fluss von G aus dem reellen Feld vorwärts erreicht.
- **H268 S2:** (s_b +1, π = id, K aus) und (s_b −1, π = (0 2), K an) geben dieselben Winkel und dasselbe δ_CP; (s_b −1, (0 2), K aus) gibt
  das gespiegelte δ_CP. **H265:** σ-Äquivalenz π(0) ↔ π(2) ≡ s_b-Umkehr mit δ_CP-Spiegel; Fenster-Bijektionen sind die mit π(2) = 2 bzw.
  die knotenkopie-verträglichen. **H347:** B2 = s_b mit a → 180° − a, Spiegelzweig. **H263/H264:** Kopie k ↔ Kante gegenüber Ort k aus der
  Produktregel; das globale Vorzeichen (Orientierung Kopie → Strom) ist ein anderes Bit (s, ⇔ SÂ ⇔ S4), es dreht a um 180°, nicht auf 180° − a.
- **H422:** Kopien-Lesart der Masse m_k ∝ 1 + √2 cos θ_k, θ_k = 2πk/3 − δ; im Fenster ist U₀ die schwerste. **H300:** Massen-Operator
  C aus τ. **H247:** Brannen-Phase δ = θ/2. **H416:** die B2-Alternativen sind Bilder unter einer Symmetrie des Bestands.
- **Arbeitsvermutung daraus:** B2 ist die Orientierung der Bijektion Ort → Kopie (id gegen (0 2)), also welche der beiden äußeren Kopien auf
  welchem äußeren Platz der Matrix sitzt. Die Kopien tragen nach H422 eigene Massen, die Plätze der Matrix ebenfalls (Eigenwerte von C).
  Passen nur eine der beiden Bijektionen zu beiden Massenordnungen, wäre B2 festgelegt.

## Hypothese
Die Massen-Zuordnung „Kopie k trägt die Masse ∝ 1 + √2 cos θ_k“ (H422) zusammen mit den Massen der Plätze im Matrixmodell (k525, δ_e aus S8
und der Kette) legt die Bijektion Ort → Kopie fest, und damit den Zweig B2.

## Tests
Rahmen: `k657_baum_dcp_h427.py`, `k657c_b2_zweig.py`, Modell `k525_modell.py`, `k482_test_h265.py` (Bijektionen), `k485`/H268 (K, s_b, π),
`k652_masse_generation_h422.py`. Basis: c > 0, Lage (N), Konvention (i), Kettenbaum δ = +15°, S8.
- **T1 Was B2 ist (exakt):** Zeigen oder widerlegen, dass (s_b −1, a → 180° − a) dieselbe Matrix U bis auf Rephasierung ergibt wie
  (s_b −1, π = (0 2)) bzw. wie (s_b +1, id) mit K. Die genaue Abbildung angeben.
- **T2 Massen-Abgleich:** Massen der drei Kopien im Kettenzustand (Kopien-Lesart) und Massen der drei Plätze im Matrixmodell (Eigenwerte von
  C(ρ, δ_e) + P, Zuordnung der Eigenvektoren zu den Plätzen wie in k525) ausgeben. Welche Bijektion Ort → Kopie ordnet gleiche Massenränge
  einander zu? Ist sie id, (0 2) oder eine andere? Welcher Zweig (s_b, a) und welches sin δ_CP folgt daraus, und passen die Winkel?
- **T3 Spiegel:** Dasselbe für (c, δ) ↦ (−c, −δ) mit k ↦ −k (H426). Bleibt die Folgerung für sin δ_CP bezüglich der Zeit-Einheit gleich?
- **T4 Freie Wahl:** Gibt es beim Abgleich eine Wahl, die nicht schon in der Seed-Liste steht (Zuordnung über Massenrang gegen über den
  Brannen-Index k der Eigenwerte 1 + √2ρ cos(δ_e + 2πk/3), Plätze nach |Eigenwert| oder nach Eigenvektor von T, Lage (G) als Kontrolle)? Jede
  einzeln umdrehen und notieren, ob sie die Bijektion und damit B2 allein umdreht.
- **Gegenprobe Wolfram:** T1 und T2 exakt im kanonischen Fall.

## Urteil (vor der Rechnung festgelegt, in dieser Reihenfolge geprüft)
- **widerlegt:** Beide Bijektionen (id und (0 2)) sind mit allen Massenablesungen verträglich, oder T4 findet eine Wahl außerhalb der
  Seed-Liste, die nur B2 umdreht. B2 bleibt ein eigenes Bit. Netto 0.
- **trägt:** Der Massen-Abgleich legt genau eine Bijektion fest, T4 ist leer, und die Winkel passen. Dann folgt B2 aus S3 (Kette), S8 und der
  Kopien-Lesart der Masse (H422, gehört zu S3). Bits 2 → 1. Welches δ_CP dabei herauskommt, wird ohne Nachjustieren berichtet. Kommt 101,5°
  heraus, steht es gegen die schwache Datenpräferenz (−2,69σ nach H347). Gegenüber den Daten ist der Test nicht blind.
- **trägt teilweise:** Der Abgleich legt die Bijektion nur zusammen mit einer neuen Lesart fest (etwa „Index statt Rang“), oder er legt sie
  fest, aber die Winkel passen nur mit K. B2 ist dann verschoben bzw. umbenannt. Netto 0.

## Welcher Eintrag könnte sinken
B2 (Bits 2 → 1), nur beim Urteil „trägt“.

## Werkzeuge
Python `k658_zweig_masse_h428.py` → `k658_out.txt`; Wolfram `k658b_gegenprobe.wl` → `k658b_out.txt`. Qiskit nicht einschlägig.
