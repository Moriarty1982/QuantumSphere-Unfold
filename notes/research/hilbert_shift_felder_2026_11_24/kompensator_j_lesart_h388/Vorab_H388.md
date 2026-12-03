# H388 · Welches J meint der Heisenberg-Kompensator ½(1 + J) im Bestand: J_B oder L8⁻¹R8? Vorab

03.12.2026, vor jeder Rechnung festgeschrieben. Auftrag: Marc wählte nach der offenen Weggabel zu H387 die Karte „H388: Lesarten im Bestand prüfen“.
Hypothese, Kriterium und Urteil: starkes Modell. Katalog, Rechnung und Gegenprobe: kleines Modell.

## Ausgangslage
H387: Ausintegriert gibt der Heisenberg-Kompensator 𝓗_C eine anziehende Quartik. Mit J = J_B (Frame-Tausch, antilinear, auf dem Kern L8·C) liegt ihr
Minimum exakt bei 45° (K = ⅔); mit J = L8⁻¹R8 (r79.1(c), auf dem Kern die Identität) ist sie flach. Der Bestand nennt beide „Kompensator“:
- `prop:compensator` (`sources/research/parts/v470/10_sphaera_and_physics.tex:413`): C(f) = ½(f + Jf), „Materie f und ihr Tachyon-Bild Jf“, Projektion auf
  K₃ = e₁e₂, Produkt z × J_B z = 2E × B.
- r79.1(c) (`v4100-post-release-layers.tex:11599`): C = ½(1 + J), J = L8⁻¹R8 (+1 auf dem Kern, −1 auf den 14 Richtungen) = Projektion auf den Kern.
- r83 (H297): C_HC = ½(1 + J_B), gemeinsamer Teil von M und T, Frames je ½ : ½.
Der Begriff kommt in rund 570 Zeilen in `sources/research` vor.

## Hypothese
Die Stellen, an denen der Bestand mit dem Kompensator **rechnet** (nicht nur nennt), lassen sich je einer Lesart zuordnen, weil ihre Aussagen nur unter
einer Lesart stimmen. Erwartung: Die alten Stellen (v4.7.0 Physik-Block, Hardy-Raum, Lichtpunkt als Kompensator) und r83 sind J_B-artig (Frame-Tausch,
antilinear, Bild = Lichtpunkt/gemeinsamer Teil); r79 ist eine eigene, später eingeführte Kern-Projektion mit demselben Buchstaben.

## Vorwissen geprüft
H387, H386, H385, H380 (Ordner unter `notes/research/hilbert_shift_felder_2026_11_24/`); r63/r64 (r64: „J aus r63 ist antilinear, J_B-Typ, nicht z ↦ iz“);
r16.1 (T und J_B antilinear, gleiche Eigenstrahlen bis auf Phase); r83.4–r83.6 (H297); r79.1(c); Seed-Liste Z2, S1.

## Test
- **A (Katalog, blind):** Alle Stellen in `sources/research` mit „compensator“ (und deutsche Notizen „Kompensator“ unter `notes/research`, nur
  Ergebnis-Notizen) sammeln. Je Stelle: Datei:Zeile, Runde/Abschnitt, wie J dort definiert ist (explizit, per Verweis, gar nicht), ob dort gerechnet
  wird (eine überprüfbare Aussage: Eigenwerte, Bild, Gewichte, Produkt, Ort). Nur Stellen mit überprüfbarer Aussage gehen in B.
- **B (Rechnung, blind):** Für jede überprüfbare Aussage prüfen, ob sie mit J = J_B, mit J = L8⁻¹R8, mit beiden oder mit keinem stimmt (Python; wo nötig
  auf 𝕊 bzw. auf dem in der Stelle genannten Träger: Hardy-Raum, Frame-Doublet (E, B), ℂ ⊗ 𝕆, 𝕊). Ergebnis als Tabelle.
- **C:** Für das Feld 𝓗_C der Feldwirkung (`thm:variational-form`, `def` um Z. 2040): Auf welche Stellen verweist es, und in welche Gruppe aus B fällt
  es dadurch?

## Kriterium
- **trägt (entscheidet):** Jede überprüfbare Kompensator-Aussage, auf die sich 𝓗_C stützt, stimmt nur unter einer Lesart. Die Weggabel ist dann durch den
  Bestand entschieden (keine Setzung). Ist es J_B, gilt H387 ohne Wörterbuch-Setzung.
- **trägt teilweise:** Der Bestand benutzt zwei verschiedene Objekte unter demselben Namen (Gruppen trennen sich sauber), aber 𝓗_C lässt sich keiner
  Gruppe eindeutig zuordnen; oder die Zuordnung gelingt nur über Verweisketten ohne Rechnung. Ergebnis: zwei Namen, Weggabel bleibt für 𝓗_C.
- **widerlegt:** Die überprüfbaren Aussagen unterscheiden die Lesarten nicht (stimmen mit beiden) oder widersprechen sich innerhalb einer Gruppe.

## Seed-Liste
Senkt nichts direkt. Entscheidet der Bestand für J_B, verliert Z2 die Wörterbuch-Setzung (Rest: λ_H > 0, α₀ > g).

## Werkzeuge
Katalog `k616_katalog.md`; Python `k616_test_h388.py` → `k616_out.txt`; Wolfram-Gegenprobe der rechnenden Fälle `k616b_gegenprobe.wl` → `k616b_out.txt`.
