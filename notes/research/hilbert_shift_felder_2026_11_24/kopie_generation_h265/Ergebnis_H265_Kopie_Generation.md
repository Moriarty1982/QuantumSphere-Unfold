# Ergebnis H265 (k482): „Kopie = Generation“ und das Vorzeichenbit

**Datum:** 2026-11-29. **Vorab:** `Vorab_H265_Kopie_Generation.md` (Commit 99989ea). **Urteil nach Vorab: trägt teilweise** (T2 nicht erfüllt, T3 erfüllt).
Python (k482) und Wolfram (k482b) stimmen. **Zum Vorzeichenbit: Ein neues Prinzip ist nötig.**

## Befund
- **T1:** Alle 6 Bijektionen π (Ort k → Kopie π(k)) sind umlauffrei und je eine der 12 Zuordnungen aus H258. Im Fenster liegen genau zwei:
  π = id (Z01, −31,13°) und π = (0 1) (Z11, −28,87°).
- **T2 nicht erfüllt:** Die Fenster-Bijektionen sind nicht die N̂-verträglichen (π(1) = 1: id und (0 2)), sondern die mit π(2) = 2, also die mit der
  Knotenkopie-Regel H255 verträglichen (nachträglich erkannt). Die Schnittmenge beider Bedingungen ist **genau π = id**: N̂ (H173) und Knotenkopie (H255)
  zusammen legen „Kopie = Generation“ eindeutig fest, und das ist Z01. π = (0 2) (N̂-verträglich) liegt bei +31,13° bzw. −148,87° und ist mit den Daten
  unverträglich (θ₁₃ −25σ bzw. θ₁₂ +5σ).
- **T3 erfüllt (exakt):** [s_b = −1, π = id] ≡ [s_b = +1, π = (0 2)] und [s_b = −1, π = (0 2)] ≡ [s_b = +1, π = id]: gleiche Winkel (Rest 10⁻¹⁵), δ_CP mit
  umgekehrtem Vorzeichen (σ-Spiegel). Die Restwahl, die N̂ offenlässt (π(0) ↔ π(2)), ist also dasselbe wie das Vorzeichen s_b von N̂ zusammen mit
  δ_CP → −δ_CP. Bei s_b = +1 passt nur π = id zu den Daten (δ_CP = +101,5°); bei s_b = −1 nur π = (0 2) (δ_CP = −101,5°).
- **T4 (nicht blind, exakt):** C01 C12 C20 = r³/(2√2)·e^{−3iδ}. Die Kernphase des Ladungssektors ist −3δ_e, genau die Kernphase des Feldes unter L(e₈)
  (H251). Liest man das Flavor-i als +e₈, passt der Ladungssektor zu L(e₈); mit −e₈ zu R(e₈). Die Abbildung i ↔ ±e₈ und die Wahl L/R sind also **eine** Wahl.

## Vorzeichenbit: neues Prinzip nötig
Das Bit der θ₁₂-Störung ist die Multiplikationsrichtung des Kopien-Kommutators (H264). T4 bindet i ↔ +e₈ an L(e₈), legt aber nicht fest, ob der
Kopien-Strom mit derselben oder der entgegengesetzten Richtung multipliziert. H251/H255/H259 zeigen: Die Daten verlangen den Gegensinn zur L(e₈)-Kernphase.
Kein Element des bisherigen Modells erzwingt das. **Kandidat für Fable:** eine Händigkeitsregel, nach der Kopien-Ströme (Flavor-Übergänge) mit der zur Masse
(Kern) entgegengesetzten Multiplikationsrichtung erzeugt werden; physikalisch wäre das die Linkshändigkeit der schwachen Ströme. Das ist nur ein Vorschlag,
nicht geprüft.

## Hergeleitet / gesetzt / nachträglich
- **Hergeleitet:** Klassifikation der 6 Bijektionen (Lagen, Umlauffreiheit); σ-Äquivalenz π(0) ↔ π(2) ≡ s_b-Umkehr mit δ_CP-Spiegel; Kernphase −3δ_e exakt.
- **Gesetzt (unverändert):** N̂-Platzierung und s_b = +1 (H173), Knotenkopie (H255), Orientierung (Bit).
- **Nachträglich:** dass die Fenster-Bijektionen genau die Knotenkopie-verträglichen sind.
- **Folge:** „Kopie = Generation“ ist keine neue Setzung, sondern folgt aus N̂ (H173) und der Knotenkopie (H255) zusammen; ohne die Knotenkopie wählen die
  Daten zwischen id und (0 2).

## Werkzeuge und Grenzen
Python (k475-Maschinerie mit umgestelltem s_b), Wolfram exakt für Lagen und Kernphase. Qiskit und HDL nicht einschlägig.
