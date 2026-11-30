# Die Abhängigkeitskarte als neuronales Netz (k526, Erkundung)

Stand 30.11.2026, Register v5.7.0. **Erkundung, kein Test, keine Registeränderung.** Folgeauftrag des Autors zu k525: „Kann man versuchen,
daraus mal ein neuronales Netz zu machen?“

**Kurz:**
- **Die Karte ist jetzt ein Netz** (PyTorch, `k526_netz.py`). 13 Eingabeknoten führen über vier Schichten zu 25 Ausgaben, den Registerzeilen.
  Anders als in einem gewöhnlichen neuronalen Netz ist jede Schicht eine **feste Formel** des Modells, kein gelerntes Gewicht.
  Rückwärts liefert es alle Empfindlichkeiten exakt per automatischer Ableitung. Sie stimmen mit den Finite-Differenzen-Werten von k525 auf 5·10⁻⁷ überein.
- **Rückwärts gefragt (Erkundung):** Was würden die heutigen Messdaten von den Setzungen wollen?
  - Alle vier stetig verstellbaren Setzungen liegen **innerhalb 1σ** des Werts, den die Daten bevorzugen. Das sind β_sym, K = 2/3, Anteil 2/3 und Lage −30°.
  - Der größte Zug liegt am Anteil 2/3 (−0,76σ).
  - K ist durch m_τ auf **5·10⁻⁶** genau festgelegt und trifft 2/3 auf 0,43σ.
  - θ₂₃ (+1,4σ) lässt sich mit keiner der Setzungen verschieben; es ist durch die Struktur festgelegt.
- **Ein frei trainiertes kleines Netz** lernt die Karte aus 1500 Stichproben auf 10⁻⁴ genau. Seine Empfindlichkeiten weichen aber im Mittel 7 % ab,
  und es erfindet Abhängigkeiten, wo die Karte exakt keine hat. Ein Netz direkt an die Messdaten zu trainieren geht nicht: Es gibt nur etwa sechs Messwerte.

## 1. Aufbau des Netzes

| Schicht | Knoten | Inhalt |
|---|---|---|
| Eingabe | 13 | β_sym, K, φ, m_e, m_μ, m_τ, Δm²₃₁, Mischungsdaten (2 Faktoren), m_Z, Anteil λ, Lage a0, x (H176) |
| 1 Postulate | γ_L, γ_M, w | γ_L = (1+β²)/(1−β²), γ_M = γ_L ln2/(π√3), w = √(6K−2); wahlweise φ = π/12 − θ_e(m_e/m_μ, K) als Knoten |
| 2 Spektren | Brannen-Wurzeln, θ_e | 1 + w cos(δ + 2πk/3) je Sektor; θ_e implizit aus m_e/m_μ |
| 3 Matrizen | N̂, P, C(ρ,δ)+P | N̂(π/6 − φ); P = κ(φ)(cos a e₁ + sin a e₂) mit κ = 6λ√(2/3) sin(φ/2), a = −a0 − φ/2; ρ, δ implizit aus den Polmassen |
| 4 Eigen-Schicht | U_e, U_ν, PMNS | Eigenvektoren (eigh), V = U_e†U_ν, Winkel und δ_CP |
| Ausgabe | 25 | Registerzeilen wie in k525 |

**Implizite Knoten.** Das sind der Massenfit (ρ, δ), θ_e, ρ² in H102 und der Pin von κ in K2-min. Sie werden zuerst numerisch gelöst und dann
mit einem Newton-Schritt in den Rechengraphen gehängt. Am Lösungspunkt ergibt das genau die Ableitung nach dem Satz über implizite Funktionen.

**Prüfungen:**
- Vorwärtslauf gegen das Register: alle 25 Zeilen in der gedruckten Rundung.
- Autograd gegen k525: höchstens 5,0·10⁻⁷ Abweichung, also nur die Rundung der k525-Tabelle.
- Mit φ als Knoten gegen die totalen Elastizitäten von k525: 5,5·10⁻⁷.
- Ein ganzer Vorwärts- und Rückwärtslauf dauert etwa 0,2 s.

## 2. Inverse Frage (Erkundung, nicht blind)

Gefragt ist, welche Werte der gesetzten Größen die heutigen Daten bevorzugen würden. Das ist ausdrücklich **kein Nachjustieren** (Regel r80.1):
Es misst nur, wie stark die Daten an den Setzungen ziehen.

**Daten**, alle aus dem Bestand (k358, k370):
- m_W: PDG 2026.
- Ω_m: DESI DR2 BAO.
- sin²θ₁₂: JUNO 2026.
- sin²θ₁₃ und sin²θ₂₃: NuFIT 6.1.
- m_τ: PDG.

Frei verstellt werden β_sym, K, λ und a0. φ läuft dabei als Knoten aus m_e/m_μ und K mit.

| | gesetzt | von den Daten bevorzugt | Abstand |
|---|---|---|---|
| β_sym (Zählregel) | 0,5494056 | 0,549427 ± 0,000177 | −0,12σ |
| K (Postulat J) | 0,66666667 | 0,66666446 ± 0,0000051 | +0,43σ |
| Anteil λ (H261) | 0,6667 | 0,709 ± 0,056 | −0,76σ |
| Lage a0 (H263) | 30° | 28,2° ± 11,4° | +0,16σ |

- **χ²:** am Registerpunkt 4,03 bei 6 Daten; bestmöglich 2,25.
- **Reste danach:** Ω_m +0,51σ und θ₂₃ +1,41σ bleiben. θ₂₃ hängt an keiner der vier Setzungen merklich (Elastizitäten ≤ 0,013).
  Seine Lage ist durch die Struktur festgelegt, also durch die Ein-Feld-Form und N̂. Ein Netz kann sie nicht wegschieben.
- **Korrelationen:** Nur λ und a0 sind korreliert (+0,72), denn beide stellen die Störung ein. β und K sind von allem anderen unabhängig.

**Einzelne Daten** (je eine Setzung frei, Gegenprobe in Wolfram):
- m_W allein: β = 0,549429 ± 0,000177.
- Ω_m allein: β = 0,5454 ± 0,0079.
- m_τ allein: K = 0,66666446 ± 0,0000051.

m_W ist für β 45-mal schärfer als Ω_m.

**Zwei Lesarten für m_τ:** H102 gibt über β 1777,134 MeV (+2,27σ), Koide gibt über K 1776,969 MeV (+0,43σ). Das Netz zeigt, dass beide
Lesarten an verschiedenen Postulaten hängen. Sie können nicht beide exakt gelten, ohne dass sich β oder K bewegt.

![Zug der Daten](k526_zug.png)

## 3. Frei trainiertes Netz als Vergleich

Ein gewöhnliches MLP (13 → 64 → 64 → 25, tanh) lernt die Karte aus Stichproben: 1500 zum Lernen, 300 zum Testen. Die Eingaben streuen ±2 % um
den Registerpunkt, K nur ±2·10⁻⁴, weil φ so stark an K hängt.

| Größe | Ergebnis |
|---|---|
| Werte | mittlerer relativer Testfehler 1,1·10⁻⁴, höchstens 2,1·10⁻³ |
| Große Empfindlichkeiten (\|E\| > 0,1, 45 Stück) | im Mittel 7,1 % daneben; schlimmster Fall m₁ nach K (11,1 gegen 0,69 daneben) |
| Exakte Nullen (226 Stück) | das MLP gibt im Mittel \|E\| = 1,9·10⁻³, erfindet also schwache Abhängigkeiten |

**Lesart:** Ein frei trainiertes Netz kann die Karte schnell nachahmen, etwa als Ersatz für viele Wiederholungsrechnungen. Es weiß aber nicht,
welche Kanten fehlen, und seine Ableitungen sind ungenauer als die der Karte selbst.

Direkt an Messdaten trainiert wäre es unterbestimmt: Es gibt etwa sechs Messwerte, aber Tausende Gewichte. Ob die Daten mehr Struktur zeigen
als die Karte, lässt sich so nicht prüfen. Deshalb ist das nicht gemacht.

## Hergeleitet / gesetzt / nachträglich

- **Hergeleitet:**
  - das Netz als exakte, differenzierbare Fassung der Karte;
  - die impliziten Ableitungen;
  - die Zugstärken in Abschnitt 2.
- **Gesetzt:** nichts Neues.
- **Nachträglich / nicht blind:** Die bevorzugten Werte in Abschnitt 2 sind aus heutigen Daten gerechnet. Sie sind keine Vorhersage und kein
  Vorschlag zur Änderung. Das Register v5.7.0 bleibt so, wie es veröffentlicht ist.

## Werkzeuge, Prüfungen, Grenzen

**Werkzeuge:**
- PyTorch 2.15 in float64/complex128 für Netz, Autograd und MLP.
- scipy für die numerischen Wurzeln.
- Wolfram (`k526b_gegenprobe.wl`, `k526b_out.txt`) für die Einzelanpassungen W1–W3. Die Werte stimmen. Zwei fehlerhafte Wolfram-Läufe sind vermerkt.
- Die Gradienten sind zusätzlich gegen k525 geprüft (Python-FD, Wolfram k525b).

**Nicht verwendet:** Qiskit und HDL; sie sind nicht einschlägig.

**Grenzen:**
- Die Ableitungen sind lokal.
- An Knicken (m_ββ min, Sortierungen) ist nur eine Seite definiert.
- Die Fehler sind als gaußisch angenommen, für θ₂₃ als einseitiger Fehler.
- Diskrete Setzungen (SÂ, N̂, Zweige) sind im Netz Schalter ohne Gradienten; ihre Wirkung steht in k525, Abschnitt 4.

**Status:** Kein Status ändert sich, OP1 bis OP5 bleiben offen.

## Dateien und Nummern

- `k526_netz.py`: das Netz.
- `k526_netz_pruefen.py` → `k526_out.txt`, `k526_inverse.json`, `k526_jacobi_autograd.npy`.
- `k526c_ersatznetz.py` → `k526c_out.txt`.
- `k526d_grafik.py` → `k526_zug.png`.
- `k526b_gegenprobe.wl` → `k526b_out.txt`.

Vergeben: k526, k526b, k526c, k526d.

## Nachtrag k527: β_sym gesucht (Erkundung, 30.11.2026)

Frage des Autors: „Was passiert, wenn man unsere gemessenen Werte aus der Natur als gesuchte Ausgabe einsetzt und β_sym variabel und gesucht setzt?“

**Aufbau.** β_sym ist die einzige freie Größe, alle anderen Eingaben bleiben wie im Register. Das Netz wird rückwärts gelöst: Welches β gibt
jede Messung genau wieder? Skript `k527_beta_gesucht.py`, Ausgabe `k527_out.txt`, Grafik `k527_profil.png`. Die Wolfram-Gegenprobe
(`k527b_gegenprobe.wl`, `k527b_out.txt`, dazu k526b W1/W2) stimmt.

| Messung (über welche Zeile) | β, das sie verlangt | Zählpostulat 0,5494056 | ½ ln 3 = 0,5493061 |
|---|---|---|---|
| m_W, PDG 2026 (H15) | 0,549429 ± 0,000182 | −0,13σ | −0,67σ |
| m_τ, PDG (Lesart H102 über γ_M) | **0,549257 ± 0,000065** | **+2,27σ** | +0,75σ |
| Ω_m, DESI DR2 (H96) | 0,5454 ± 0,0079 | +0,50σ | +0,49σ |
| Ω_m, Planck 2018 (H96) | 0,5612 ± 0,0062 | −1,90σ | −1,92σ |
| sin²θ₁₂, JUNO 2026 (Lesart H9) | 0,5448 ± 0,0057 | +0,81σ | +0,79σ |
| sin²θ₁₂, NuFIT 6.1 (Lesart H9) | 0,5494 ± 0,0060 | 0,00σ | −0,02σ |

**Was β trägt:**
- Nur zwei Messungen legen β wirklich fest: m_τ über H102 (±0,000065) und m_W (±0,00018).
- Ω_m und θ₁₂ sind 30- bis 100-mal schwächer.
- Planck und DESI widersprechen sich in Ω_m (2,0σ). Das ist bekannt und hat mit dem Modell nichts zu tun.

**Gemeinsamer Wert:**

| Auswahl | β | χ²/FG | Zählpostulat | ½ ln 3 |
|---|---|---|---|---|
| alle sechs Messungen | 0,549277 ± 0,000062 | 5,3/5 | +2,1σ | +0,5σ |
| ohne Planck | 0,549276 ± 0,000062 | 1,6/4 | +2,1σ | +0,5σ |
| ohne m_τ (H102) | 0,549432 ± 0,000182 | 4,5/4 | −0,15σ | −0,7σ |
| ohne Planck und H102 | 0,549422 ± 0,000182 | 0,9/3 | −0,09σ | −0,6σ |

**Lesart:**
- Die Messungen widersprechen sich nicht. m_W und m_τ (H102) liegen 0,9σ auseinander, das χ² ist unauffällig.
- Mit H102 rückt der gemeinsame Wert näher an ½ ln 3 (0,5σ) als an das Zählpostulat (2,1σ). Das kommt allein von m_τ über H102, also von
  m_τ in der Lesart 3θ_e = π/4 − γ_M/2.
- Ohne H102 bevorzugt m_W das Zählpostulat leicht.
- Daraus folgt keine Entscheidung zwischen den beiden Werten:
  - H102 ist selbst eine gesetzte Lesart.
  - Die exakte Koide-Lesart braucht für m_τ kein β und liegt bei +0,43σ.
  - Die beiden Kandidaten liegen nur 1,0·10⁻⁴ auseinander, 0,55 m_W-σ.
  - ½ ln 3 war nachträglich gefunden (H271).
- Trennen wird erst eine genauere m_W-Messung: Die Kandidaten liegen 4,3 MeV auseinander. Ebenso trennt eine genauere m_τ-Messung, falls H102 gilt.
- Das Register bleibt beim Zählpostulat (Regel r80.1). Das ist eine Lageerkundung, kein Test.
