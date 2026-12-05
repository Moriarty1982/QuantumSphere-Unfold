# Ergebnis H437 · Sind die neutralen Felder die Kantenströme des geladenen Sektors?

Datum 04.12.2026. Vorab: `Vorab_H437.md` (Commit c9bde062, vor der Rechnung). Rechnung `k667_neutral_als_strom_h437.py` → `k667_out.txt`,
Gegenprobe `k667b_gegenprobe.wl` → `k667b_out.txt` (Commit 27a448e8; die .wl-Datei lief unverändert).

## Urteil: widerlegt

Nach dem Vorab-Kriterium: T1 hat Rest ≠ 0. Die Ströme der geladenen Felder sind nicht die Re-Felder. B2 bleibt. Seed-Liste gleich
(7 Zahlen, 2 Bits, 9 Setzungen).

## Befunde

**T1 Baum (x = 0, δ_I = π/12, g).** J_k = [U_{k+1}, U_{k+2}] liegt exakt in Feldform (Betrag 2, Phasen 2πk/3 + 2δ_I = +30°, +150°, −90°), aber in den
Richtungen n'_k = n_{k+1} × n_{k+2} = (e₆, −e₅, e₃) statt n_k = (e₁, e₂, e₄). Es gibt keinen Oktonionen-Automorphismus n_k → n'_k: Die Kopien
sind nicht assoziativ (Assoziator 2), die Ströme bilden ein assoziatives Tripel (Assoziator 0). Der volle Vergleich J gegen V hat deshalb Rest 1.
Nur mit einem bloßen Richtungsetikett P (orthogonal, kein Automorphismus) stimmen Phase und Betrag überein, und auch das nur für den
umgekehrten Re-Fluss (s_Re = −1, also −G): Der Re-Fluss trägt Phase −δ_ν, der Strom +δ_ν.

**T2 Klasse.** Mit P ist die Klasse eindeutig, j_Re = j_I (nur (g, s_Re = −1, j = 0) hat Rest 0). Das ist ein Phasenvergleich, keine algebraische Gleichheit.

**T3 Abweichung x.** Mit Feldphase δ_I(x) = (π/6 − x)/2 trifft die Lage Z01 exakt (da/dx = −½) und gibt genau s_b = +1 (sin δ_CP = −0,980); das
sind dieselben Felder wie H435 L1b. Die Verschiebung δ_I = π/12 − x/2 steht aber nicht im Bestand (x kommt nur im Re-Versatz δ_ν = π/6 − x vor,
H173) und zerstört den geladenen Sektor: Prüfgleichung 0 von 1344 lösbar (Rest |cos 6δ_I| = 0,118 bei φ), Kettenbaum K = 0,694 statt ⅔. Die
verschobene Kette ist eine eigene Feldfamilie, nicht der geladene Sektor. Unter +G, S6, g kein exakter Partner; j = 2 Nachbar im Toleranzband wie H434.

**T4 Fallen.** (a) [U_{k+2}, U_{k+1}] = −J_k: Lage um 180° gedreht, kein Fit; g legt die Reihenfolge nur mit der Setzung „Kommutator zyklisch in
g-Folge“ (H263/H264) fest. (b) Antikommutator identisch 0. (c) Kopie k ↔ Kante k: Lage Z01 + 120°, kein Fit. (d) Klasse um 120°: j_Re = j_I folgt mit.

## Hergeleitet, gesetzt, nachträglich
- Hergeleitet: Die Ströme der geladenen Felder liegen auf einer Fano-Geraden (assoziatives Tripel), die Kopien nicht. Das ist die Lage-Unterscheidung
  aus H293/H295: Generationen in Lage „keine Gerade“ (N, ⇔ SÂ) haben Ströme in Lage „Gerade“ (G). Neutrale Felder als Ströme geladener Felder
  vertragen sich daher nicht mit SÂ, wenn beide Sektoren dieselbe Lage haben sollen.
- Gesetzt bleibt: Ebenen-Zuordnung je Sektor und Klasse j im Re-Sektor (B2), wie nach H435.
- Nachträglich: Der Phasenvergleich trägt nur mit −G im Re-Sektor; das ist die Spiegel-Kette aus H434, die S6 ausschließt.
- Annahmen der Rechnung: H430-Klasse als j_I = 0 auf Feldphasenebene; s_Im = +1 für S8; Z01 aus den Amplituden der Ströme. Nur in Python:
  s_b/B2 (k525-Modell), Prüfgleichung über 1344 Fälle, Textsuche. Nicht blind gegenüber den Daten.

## Bilanz B2 (H426–H437)
Zwölf Tests. Hergeleitet: sign(c) kein eigenes Bit (H426), Klasse des geladenen Sektors (H430), Ausschluss des exakten Partners durch +G und S6
(H434), Z01 auf Stromebene (H435), Ströme geladener Felder liegen auf einer Geraden (H437). Offen bleibt genau: Ebenen-Zuordnung je Sektor und
Klasse j im Re-Sektor. Jeder Versuch, sie aus dem Bestand zu gewinnen, hat sie umbenannt oder den Im-Sektor gebrochen. B2 ist messbar über das
Vorzeichen von sin δ_CP (Basis −0,980, Nachbar +0,982).
