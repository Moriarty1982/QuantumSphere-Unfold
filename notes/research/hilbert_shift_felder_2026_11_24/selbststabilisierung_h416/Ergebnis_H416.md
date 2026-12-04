# H416 · Will sich das System selbst stabilisieren, und legt ein Stabilitätsprinzip mehrere Seed-Einträge zugleich fest? Ergebnis

04.12.2026. Vorab `Vorab_H416.md` (9777145). Hauptrechnung k644 (Python, `k644_test_h416.py` → `k644_out.txt`), Gegenprobe k644b (Wolfram über den
Evaluator, `k644b_gegenprobe.wl` → `k644b_out.txt`). Rechnung und Gegenprobe vom kleinen Modell, Hypothese, Kriterium und Urteil vom starken Modell.
Python und Wolfram stimmen überein. Wolfram hat die Klassenmittel über alle 1344/336 Konfigurationen und die Schleife über die 36 Darstellungen nur
stichprobenweise geprüft. Qiskit nicht eingesetzt.

**Urteil: widerlegt.**
- In keiner Zelle der Tabelle wählt ein Funktional die Daten.
- Die einzige Zelle mit einer Wahl ist der Abschluss (F1) bei S4. Er wählt (G), also gegen die Daten, wie aus H298 erwartet (nicht blind).
- Teil A: Der Seed-Zustand ist unter der Bestandsdynamik neutral stabil, aber kein Attraktor.
- Seed-Zahl: **gleich** (7 Zahlen, 2 Bits, 9 Setzungen).

## Teil A · Bestandsdynamik (nicht blind, exakt)
- G hat auf 𝕊 die Eigenwerte ±3i/2 (je einmal, Kern) und ±i/2 (je siebenmal, Richtungen), charakteristisches Polynom (1 + 4x²)⁷(9 + 4x²)/65536.
- D_θ + cG ist für jedes geprüfte θ und c = ±1 reell antisymmetrisch. Python: max |Re| ≤ 2·10⁻¹⁵. Wolfram: exakt antisymmetrisch.
- Die Linearisierung am Seed-Zustand (Kern 45° mit U_k bei π/12, Lagen (N) und (G)) hat nur Multiplikatoren vom Betrag 1 (Abweichung ≤ 4·10⁻¹¹,
  Schrittweite).
- **Folge:** Der Fluss erhält jede Norm. Eine Störung des Seeds kreist, sie klingt aber nicht ab. Der Seed ist stabil im neutralen Sinn, „selbst
  stabilisierend“ im Sinn eines Attraktors ist er nicht. Ein Attraktor braucht eine Dämpfung, und diese ist nicht im Bestand.

## Teil B · Dämpfungen mit vom Bestand festgelegtem Vorzeichen (blind)
Ausgang je Zelle nach Vorab: wählt Daten / wählt gegen Daten / entscheidet nicht. Werte: Mittel der beiden Alternativen, kleiner = stabiler.

| Eintrag (Daten-Wahl) | F1 Abschluss | F2 Energie aus S6 | F3 Strom-Defekt aus S10 |
|---|---|---|---|
| Z2 (45° gegen 0°) | 0 / 0, entscheidet nicht | 1,5 / 1,5, entscheidet nicht | 0 / 0, entscheidet nicht |
| S4 ((N) gegen (G)) | 24 / ≈ 0 (≤ 1,6·10⁻²⁹), **wählt gegen Daten** | 0,75 / 0,75, entscheidet nicht | 0 / 0, entscheidet nicht |
| S11-Zweig (σ_Re = σ_Im gegen ≠) | 42 / 42, entscheidet nicht | 1,5 / 1,5, entscheidet nicht | 0 / 0, entscheidet nicht |
| B2 (sin δ_CP < 0 gegen > 0) | 12 / 12, entscheidet nicht | 0,75 / 0,75, entscheidet nicht | 0 / 0, entscheidet nicht |

- **F1 bei S4:** In (N) ist der Abschluss-Defekt bei allen 1344 Konfigurationen exakt 24. In (G) ist er bei allen 336 null (exakter Abschluss).
  Die Max-Norm wie in H298 gibt dasselbe.
- **F2:** H = R8·G ist 3/2 auf dem Kern und ½ auf allen Richtungen, ohne Kopplung zwischen Kern und Richtungen. Auf Zuständen gleicher Norm mit gleichem
  Kern- und Richtungsanteil ist die Energie deshalb fest; sie sieht weder Winkel noch Lage.
- **F3:** Mit den Gewichten (1 ± mz)/2 ist der mittlere Strom ein Martingal, der Defekt also identisch null (symbolisch, Wolfram). Das gilt für jedes
  m (geprüft β_sym, m_M, Kernstärke). S10 kann deshalb nichts auswählen, es ist erfüllt, wo immer es gilt.

## Warum die Dämpfungen nicht wählen (hergeleitet, nachträglich)
- Die Alternativen bei Z2, beim Zweig von S11 und bei B2 sind jeweils Bilder voneinander unter einer Symmetrie des Bestands: C bzw. J_B, Zeitumkehr
  (k552: C·S(θ) = S(−θ)·C). F1 und F2 sind unter diesen Symmetrien invariant (C·H·C = H). Ein invariantes Funktional hat auf einem Paar von
  Bildpunkten denselben Wert. **Ein Stabilitätsprinzip kann ein solches Bit nur wählen, wenn es die Symmetrie bricht, die die beiden Wahlen
  verbindet, und dieser Bruch wäre selbst die Setzung.** Das ist dieselbe Lage wie in H386/H387 (Vorzeichen von 2a − b, Kanal von 𝓗_C) und in H256
  (Energiegleichheit nach Nachfitten).
- Bei S4 verbindet keine Symmetrie (N) und (G); dort wählt der Abschluss, aber (G).

## Hinweise des kleinen Modells zur Eindeutigkeit (geprüft, ohne Einfluss auf das Urteil)
- Z2 als Kern allein (primär, nach H387/H392) ist flach. Als Strahl statt Gerade gäbe F1 den Defekt sin² a: 0 bei 0°, ½ bei 45°, also **gegen** die
  Daten. Gekoppelt an den Fluss (45° ↔ δ = π/12) gäbe F1 in (N) 24 bei π/12 gegen 18 bei δ = 0, ebenfalls gegen die Daten. Keine Lesart wählt 45°.
- S11: F1 hängt von der Phase ab (Re π/6 ± φ: 18,33; Im π/12 ± φ: 23,67), aber symmetrisch um den Baum, daher 42 gegen 42.
- B2: ausgewertet auf den 𝕊-Vertretern +θ und −θ (k552 A). Ob das die Frage nach dem Vorzeichen von δ_CP ganz trifft, ist eine Lesart. Am Urteil
  ändert es nichts, da hier keine Wahl entsteht.

## Hergeleitet / gesetzt / nachträglich
| Aussage | Status |
|---|---|
| Bestandsdynamik normerhaltend, Seed neutral stabil, kein Attraktor | hergeleitet (exakt), nicht blind |
| F2 und F3 flach auf allen vier Einträgen | hergeleitet (Struktur von R8·G; Martingal), blind gerechnet |
| F1 wählt bei S4 (G) | hergeleitet, nicht blind (H298) |
| Symmetrie-Argument: invariante Dämpfung kann Bildpaare nicht trennen | nachträglich |
| Eine Dämpfung, die die Daten wählt, bräuchte gesetztes Vorzeichen, Kanal oder Symmetriebruch | Folge, keine Rechnung |

## Seed-Liste
**Gleich: 7 Zahlen, 2 Bits, 9 Setzungen.** Kein Eintrag fällt weg, keiner kommt dazu. Notiz bei Z2, S4, S11 und B2: Keine Dämpfung mit
Bestandsvorzeichen wählt sie (H416).

## Bilanz und Weggabel
Seit H406 ist das der zehnte Versuch ohne Senkung (H407–H416). H416 zeigt eine gemeinsame Ursache für die vier Bits: Sie sind Paare von
Bildern unter Symmetrien des Bestands, und kein Prinzip, das diese Symmetrien achtet, kann sie trennen.
Mögliche nächste Schritte für Marc:
- **(a) Anhalten (Empfehlung):** Strang „Selbststabilisierung“ als widerlegt führen; H416 kommt in die nächste Runde v5-r16.
- **(b) Seed als Serviervorschlag ernst nehmen:** Die Bits ehrlich als Wahl eines Symmetriebruchs (wie spontane Symmetriebrechung) führen und
  prüfen, ob **ein** Bruch (etwa von C) alle vier zugleich festlegt. Das senkt die Zahl nur, wenn ein einziges Bit die vier ersetzt.
- **(c) Abschluss gegen Parität:** H298 wieder aufnehmen, d. h. prüfen, ob irgendein Befund den Abschluss der Generationen braucht.
