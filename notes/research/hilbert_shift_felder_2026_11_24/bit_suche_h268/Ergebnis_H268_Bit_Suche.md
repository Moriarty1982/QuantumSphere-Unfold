# Ergebnis H268 (k485): Das Vorzeichenbit noch einmal gesucht

**Datum:** 2026-11-29. **Vorab:** `Vorab_H268_Bit_Suche.md` (Commit 17d94ee). **Werkzeuge:** Python (Maschinerie k475/k482), Wolfram (k485b, A2 exakt).
**Urteil nach Vorab: widerlegt.** Die passenden Kombinationen haben nicht alle dieselben Winkel. Das Bit wurde nicht gefunden, aber genauer eingegrenzt.

## Befund
**S1 (blind, einzeln umgeklappt ab s = +1, s_b = +1, π = id, ohne K):**

| Umklappen | θ₁₂ | θ₂₃ | θ₁₃ | δ_CP | passt |
|---|---|---|---|---|---|
| Grundeinstellung | +0,07σ | +1,44σ | −1,22σ | +101,51° | ja |
| s → −1 | +6,37σ | +2,00σ | −22,07σ | +71,96° | nein |
| s_b → −1 | +1,55σ | +2,09σ | −25,36σ | −104,09° | nein |
| π → (0 2) | +1,55σ | +2,09σ | −25,36σ | +104,09° | nein |
| π → (0 1) (= Z11) | +0,22σ | +1,43σ | −0,98σ | +100,79° | ja |
| K an | +0,07σ | +1,44σ | −1,22σ | −101,51° | ja |

**S2 (blind, alle 24 Kombinationen):** 6 passen, alle mit s = +1:
- (s_b +1, id, K aus) und (s_b −1, (0 2), K an): δ_CP = +101,51°.
- (s_b +1, id, K an) und (s_b −1, (0 2), K aus): δ_CP = −101,51°. Diese vier haben exakt dieselben Winkel.
- (s_b +1, (0 1), K aus/an): δ_CP = ±100,79°, Winkel um bis zu 1·10⁻³ anders (Z11).

**Von den 12 Kombinationen mit s = −1 passt keine einzige** (θ₁₃ jeweils −22σ…−26σ oder θ₁₂ +5σ…+6σ).

**A2 (Wolfram, exakt):** conj C(ρ, δ) = C(ρ, −δ), conj P = −P (Ströme rein imaginär), die charakteristischen Polynome von C(ρ, δ) + sP und C(ρ, −δ) − sP
stimmen überein. Am Zahlenbeispiel: gleiche Eigenwerte, gleiche |V|², J → −J. Python bestätigt dasselbe am vollen Modell.

## Deutung
1. **Warum „widerlegt“:** Die Vorab-Liste ließ π = (0 1) (Zuordnung Z11) zu, obwohl H263/H265 sie schon ausgeschlossen hatten. Z11 passt ebenfalls, mit leicht
   anderen Winkeln. Das verletzt die Vorab-Bedingung „gleiche Winkel“. Das ist eine Schwäche der Vorab-Liste, keine neue Aussage über das Bit.
2. **Nachträglich, auf π ∈ {id, (0 2)} beschränkt:** gleiche Winkel, δ_CP in ±-Paaren. Das ist äußerlich das Muster „trägt teilweise“. Es bedeutet aber **nicht**,
   dass das Bit das Vorzeichen von δ_CP ist: Das δ_CP-Vorzeichen wird von K und von der σ-Äquivalenz (s_b mit π = (0 2), H265) getragen, und dabei bleibt s = +1.
3. **Was das Bit wirklich ist:** K bildet (δ_e, s) auf (−δ_e, −s) ab, bei gleichen Winkeln. Die Daten verlangen in allen 24 Fällen
   **s · sign(δ_e) = +1**: die Störung muss relativ zur Brannen-Phase des Ladungssektors richtig orientiert sein. Keine der diskreten Eingaben (s_b, π, K) kann diese
   relative Orientierung umdrehen. Das Bit ist also **physikalisch** (keine Konvention): die relative Orientierung zwischen der Brannen-Phase der geladenen
   Leptonen und dem Kopien-Wörterbuch. Die falsche Orientierung kostet θ₁₃ rund 22σ.
4. **A1** (nicht blind): Leck-Energie (42 sin²3θ) und ℤ₃-Gesetz sind unter der Spiegelung gerade und tragen nichts zur Wahl bei. Halbwinkel (H247) und Maske (H45)
   ändern die Orientierung nicht; sie gehen über s_b, π oder K in die Suche ein und sind dort erschöpft.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt):** die Konjugations-Identität A2; dass alle 24 Kombinationen auf zwei Klassen fallen (Winkel gleich bis auf δ_CP-Vorzeichen) plus Z11;
  dass s · sign(δ_e) = +1 unter allen Eingaben nötig ist.
- **Gesetzt (unverändert):** Wörterbuch Kopie ↔ Kante (H263), N̂ (H173), Anteil 2/3 (H261), δ_e > 0 als Modellwahl (H245).
- **Nachträglich:** die Beschränkung auf π ∈ {id, (0 2)} und die Deutung als relative Orientierung.

## Folgerung
Das Bit lässt sich mit den vorhandenen Bausteinen nicht wählen. Es ist jetzt scharf benannt: die relative Orientierung der geladenen Brannen-Phase gegen die
Kopien-Ströme. Ein Prinzip, das beide aus **einer** Drehung des Kopien-Kreises ableitet (H247: Brannen-Phase δ = θ/2 aus derselben Drehung wie die Kopien),
würde s · sign(δ_e) = +1 automatisch festlegen. Das ist eine Frage an die Feldgleichung (für Fable). Die Kette H263–H268 ist ausgeschöpft.
**Empfehlung: Strang ruhen lassen.** OP4 bleibt offen.
