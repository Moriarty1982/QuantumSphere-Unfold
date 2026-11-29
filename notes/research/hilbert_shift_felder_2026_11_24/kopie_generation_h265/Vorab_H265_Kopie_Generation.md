# Vorab H265 (k482): „Kopie = Generation“ und das Vorzeichenbit (Flavor-i ↔ ±e₈)

**Datum:** 2026-11-29, vor der Rechnung committet. **Anlass:** Marc „weiter“ (09:07 MEZ) nach H264. Offene Punkte: (1) „Kopie = Generation“ begründen,
(2) eine Abbildung Flavor-i ↔ ±e₈ finden, die das Vorzeichenbit festlegt. Mit Opus. Nummern H265/k482 gegen `origin/main` (a98d41b) geprüft.
**Einstufung:** T1–T3 blind, T4 nicht blind.

## Vorwissen geprüft
- **H264/k481:** Kommutator zweier Kopien liegt in der dritten ⇒ für jede Bijektion π (Ort → Kopie) liegt auf der Kante gegenüber Ort k die Kopie π(k).
  Welche Kopien-Amplitude o_{π(k)} auf welcher Kante liegt, hängt also von π ab (6 Möglichkeiten). H263 nahm π = id.
- **H173/k370:** N̂ = [[1, b, c], [b, 1, −b], [c, −b, 1]], c = √2·o der Kopie mit kleinstem |l| (Winkel-Index 1) auf Kante (0,2) = gegenüber Ort 1;
  b symmetrisch in den beiden anderen Kopien, Vorzeichen s_b gesetzt (+1). N̂ legt also π(1) = 1 fest, aber nicht π(0) gegen π(2).
- **H255:** Knotenkopie (Index 2) auf Kante (0,1) ⇒ π(2) = 2 (gesetzt, gewählt für −30°).
- **H257/H258:** σ = (0↔2)∘K lässt C fest und kehrt s_b von N̂ um; Z11 enthält σ.
- **H251/H259:** Feld unter L(e₈): Kernphase −3δ; Daten im Gegensinn zur L(e₈)-Kernphase. **H245:** Zweigvorzeichen aus √m ≥ 0 und N̂ reell.
- **Zurückgestellte Ideen I1–I6:** kein Auslöser.

## Tests und Kriterien
- **T1 (blind):** Wörterbuch P = Σ_k s·Δo_{π(k)} j_{opp(k)} (gleichförmige Vorzeichen, H264) für alle 6 Bijektionen π und s = ±1: Lage, Fenster, Gleichheit mit
  Z01/Z11.
- **T2 (blind):** Sind die Fenster-Bijektionen genau die mit π(1) = 1 (also die mit N̂ verträglichen)?
- **T3 (blind):** Volles Modell (Anteils-Stärke H261): [N̂ mit s_b = −1, π = id] gegen [s_b = +1, π = (0 2)]: gleiche |V|-Winkel und entgegengesetztes δ_CP
  (σ-Spiegel)? Und [s_b = −1, π = id] gegen [s_b = +1, π = id]?
- **T4 (nicht blind):** Kernphase arg(C01 C12 C20) des Ladungssektors = −3δ_e (mod 2π). Dann passt i ↦ +e₈ zur L(e₈)-Kernphase −3δ (H251).
- **Urteil:** **trägt**, wenn T2 gilt (die Fenster-Bijektionen sind genau die N̂-verträglichen) und T3 die σ-Äquivalenz zeigt: dann ist „Kopie = Generation“ keine
  eigene Setzung, sondern bis auf die Restwahl π(0) ↔ π(2) die Platzierung aus N̂ (H173), und die Restwahl ist dasselbe wie Z01/Z11 bzw. s_b mit δ_CP-Spiegel.
  **Trägt teilweise**, wenn nur eines davon gilt. **Widerlegt**, wenn keines.
- Zu (2): Ergibt sich kein Prinzip, wird ehrlich gemeldet, dass ein neues Prinzip nötig ist, und die Lage des Bits beschrieben.

## Werkzeuge
Python (Maschinerie k475/k480), Wolfram exakt für T1-Lagen und T4. Qiskit und HDL nicht einschlägig.
