# H428 · Legt die Massen-Zuordnung der Kopien den Zweig B2 fest? Ergebnis

04.12.2026. Vorab: `Vorab_H428.md` (Commit c5eacb25). Rechnung `k658_zweig_masse_h428.py` → `k658_out.txt`, Gegenprobe `k658b_gegenprobe.wl`
→ `k658b_out.txt` (Commit 0d33bb32).

**Urteil: widerlegt.** Die Massen können B2 nicht festlegen. B2 ist exakt die Ort-Spiegelung R(0 ↔ 2) zusammen mit der komplexen Konjugation
K, und unter dieser Abbildung sind alle Massen der Plätze gleich. Beide Bijektionen (id und (0 2)) passen zu jeder Massenablesung. Seed-Liste
gleich (7 Zahlen, 2 Bits, 9 Setzungen).

## Was die Rechnung zeigt
- **T1 (exakt, Python und Wolfram):** R·N̂(b)·R = N̂(−b), R·C(ρ, δ)·R = C(ρ, −δ), R·E₁·R = E₁, R·E₂·R = −E₂. Daraus P(π − a) = −R·P(a)·R und
  C + P(π − a) = conj(R·(C + P(a))·R). Also gilt (s_b −1, a → 180° − a) ≡ (s_b −1, π = (0 2), K aus) ≡ (s_b +1, id, K an): gleiche Eigenwerte,
  gleiches |V|² (4·10⁻¹⁶), V_B2 = Rephasierung von conj(V), J → −J. Der Zweig B2 ist damit die Abbildung R∘K auf dem Flavor-Modell.
- **T2:** Im Kettenzustand (c > 0, δ = +15°, S8) stimmen die Massenränge der Plätze und der Kopien überein (e ↔ Kopie 2, μ ↔ Kopie 1,
  τ ↔ Kopie 0). Bei φ = 0, ρ = 1, P = 0 ist das Spektrum der Plätze exakt das der Kopien, {(3 + √3)/2, (3 − √3)/2, 0}. Die Eigenwerte der
  Plätze sind aber im Basiszweig und im B2-Zweig identisch. Es unterscheidet sich nur das Ortsprofil der Eigenvektoren (Spiegelbild), und das
  liegt nahe der Gleichverteilung (0,29–0,36). Eine Zuordnung nach dem größten Gewicht ist keine Lesart des Bestands, setzt π_Kette = id voraus,
  ist zirkulär und trennt nur mit 1,0461 gegen 1,0444. Sie zählt nicht.
- **T3:** Unter dem Spiegel (c, δ) ↦ (−c, −δ), k ↦ −k bleiben Eigenwerte und Ortsprofil gleich. sin δ_CP bezüglich der Zeit-Einheit bleibt
  −0,980, wie in H427.
- **T4:** Keine Abgleich-Wahl dreht allein B2 um. Rang gegen Brannen-Index (j = k statt j = k + 1) erzeugt eine zusätzliche Z₃-Verschiebung
  der Bijektion, keinen Wechsel zwischen id und (0 2). Lage (G) ändert nichts. s oder sign δ_e einzeln umgedreht verfehlt die Winkel.

## Urteil nach der Vorab-Regel
In der festgelegten Reihenfolge geprüft. **widerlegt:** Beide Bijektionen sind mit allen Massenablesungen verträglich (T2), weil B2 = R∘K
das Spektrum erhält (T1). Das verschärft H272 A1: Keine Größe, die nur Massen sieht, kann B2 festlegen.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet:** B2 = R(0 ↔ 2)∘K exakt; das Spektrum ist unter B2 invariant; die Massenränge der Kopien (H422) passen zu den Plätzen.
- **Nachträglich:** Die Brannen-Indizes der Plätze passen mit der Verschiebung j = k + 1 (mod 3) zu den Kopien, nicht mit j = k. Das ist eine
  Z₃-Konvention zwischen Index und Kopie, kein Bit der Seed-Liste, aber noch nicht erklärt.
- **Gesetzt bleibt:** B2.

## Seed-Liste
Gleich (7/2/9). B2 präziser: „H428: B2 = Ort-Spiegelung R(0 ↔ 2) mit Konjugation K; spektrum-invariant, also durch keine Massenablesung
festzulegen.“

## Offen und mögliche nächste Schritte
- Festlegen kann B2 nur eine Größe, die unter R∘K ungerade ist. Kandidat ist das Wörterbuch „Kopie k ↔ Kante gegenüber Ort k“ (H263/H264)
  zusammen mit der Zeitorientierung der Kette (H425–H427). R dreht die zyklische Orientierung der Orte, K das i und damit nach S6 die
  Zeit-Einheit. Ob die Kette eine Orientierung der Orte vorgibt, ist ungeprüft.
- Die Z₃-Verschiebung j = k + 1 zwischen Brannen-Index und Kopie.
- H418–H428 sind noch in keiner Companion-Runde (nächste v5-r19).
