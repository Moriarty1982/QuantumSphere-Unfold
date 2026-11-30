# Ergebnis H302 (k519): Der Zahlentreffer m_H = √γ_L · m_Z hat im Bestand keinen Grund und hängt am Renormierungsmaßstab

Stand 30.11.2026. Vorab-Notiz: `Vorab_H302_Higgs_Urrelation.md` (Commit b51f4b8, vor der Rechnung). Anlass: Entscheidung des Autors
„C dann B“ zur Weggabel aus H301. **Überwiegend nicht blind** (Treffer nachträglich, Teil B vorab überschlagen); blind war die
Zufallskontrolle B3.

Werkzeuge: Python (sympy, scipy), `k519_test_h302.py`; Gegenprobe Wolfram Language (NDSolve), `k519b_gegenprobe.wl`. Beide stimmen überein
(μ₀ auf 0,01 GeV, Polmassen auf 0,01 GeV). Qiskit nicht eingesetzt. Kein RUN_TAPE betroffen.

## Urteil
**Widerlegt** (nach der Vorab-Regel: weder H302a noch H302b erfüllt).
- **H302a nicht erfüllt.** Keine Struktur des Bestands liefert λ⁰ = (g⁰² + g′⁰²)/8.
- **H302b nicht erfüllt.** Am vorab festgelegten Maßstab M_Z gibt die Relation M_h = 119,58 GeV, 5,6 GeV unter der Messung (Fenster ±0,6 GeV).
- Der Treffer aus H301 bleibt ein Zahlentreffer auf Zufallsniveau und wird nicht weiter geführt. Register unverändert, OP1 offen.

## Befund

**A1 (exakt).** ½ Σ_a (g Φ†T^aΦ)² + ½ (g′ Φ†Φ/2)² = (g² + g′²)/8 · |Φ|⁴. Die Urrelation bedeutet: Das Potential im Ruhesystem besteht nur aus dem
Quadrat der Eichladungsdichten. Das ist die Struktur der D-Terme einer supersymmetrischen Eichtheorie (Vorwissen).

**A2 (Kandidaten des Bestands).**
| Kandidat | Ergebnis |
|---|---|
| (a) skalenfreies HC-Potential η(B − μ²A)² (k297) | Quartik längs der flachen Richtung exakt 0; Masse erst aus der Schleife, über die freie Kopplung κ (k303) |
| (b) Modell K mit geeichter Phase, A₀ ausintegriert | ohne Hintergrundladung A₀ = 0, kein Potential; mit Ladung n₀ ein Term n₀²/(4q²f²), keine Quartik |
| (c) Gewichts-Abbildung H82 | skaliert eine vorhandene Quartik (λ = Pλ⁰/K²), erzeugt keine |
| (d) W2 | μ und λ sind Eingaben |

Das eigene Higgs-Bild des Bestands (skalenfrei, Masse aus der Schleife) und die Urrelation (Quartik auf Baumniveau) schließen sich aus.

**B1, Maßstab.** Mit den gemessenen Massen gilt λ = γ_L (g₂² + g_Y²)/8 genau bei **μ₀ = 158,9 GeV** (mit führenden Zwei-Schleifen-Termen
159,0; M_t ± 0,29 gibt ± 0,2; der Fehler des Startwerts von λ gibt 156,4 bis 161,5). Dieser Maßstab ist keine Masse des Modells: Er liegt
zwischen M_h und M_t.

**B2, Vorhersage je Maßstab.**
| Maßstab μ* | M_h | Abweichung | nötiges λ⁰/(g⁰² + g′⁰²) statt 0,125 |
|---|---|---|---|
| M_W | 118,14 GeV | −7,06 | 0,1383 |
| **M_Z (Hauptmaßstab)** | **119,58 GeV** | **−5,62** | 0,1357 |
| M_h | 122,92 GeV | −2,28 | 0,1295 |
| M_t | 125,95 GeV | +0,75 | 0,1235 |
| v | 128,93 GeV | +3,73 | 0,1172 |

Die Vorhersage läuft über die elektroschwache Skala um 10,8 GeV. Der Baumwert 124,52 GeV aus H301 ist kein Wert an einem bestimmten
Maßstab, sondern die Rechnung ohne Schleifen. Am Maßstab M_t liegt die Vorhersage 0,75 GeV über der Messung, knapp außerhalb des Fensters;
M_t war nicht der vorab gewählte Maßstab und hat in der Urrelation keine Rolle.

**B3 (blind), Zufall.** Für 13,3 % der zufälligen β′ in [0,30; 0,80] (exakt 13,4 %: β′ zwischen 0,522 und 0,589) gibt es einen Maßstab
zwischen M_W und v, an dem die Relation exakt gilt. Dass für β_sym irgendein Maßstab passt, ist also nicht selten.

## Lesart
- Die Gewichts-Abbildung aus H82 ist klassisch und nennt keinen Maßstab. Jede Aussage der Form „Higgs-Masse aus einer Baumrelation“ ist auf
  etwa ±5 GeV unbestimmt, solange der Maßstab nicht aus dem Modell folgt. Ein Treffer von 0,5 % auf Baumniveau trägt deshalb nichts.
- Nachträglich gesehen, nicht verwendet: Am Maßstab M_Z wäre die Relation mit γ′ = 2,024 exakt, 1,2 % neben dem Hopf-Wert 2. Das ist ein
  weiterer Zahlenwert derselben Art und hängt am selben offenen Maßstab.

## Hergeleitet, gesetzt, nachträglich
| Größe | Status |
|---|---|
| Quadrat der Eichladungen gibt (g² + g′²)/8 | **hergeleitet** (exakt, Standardphysik) |
| Laufen von λ, g₂, g_Y, y_t; μ₀ und Vorhersagen je Maßstab | **gerechnet** (eine Schleife ab NNLO-Startwerten; zwei Werkzeuge) |
| Urrelation λ⁰ = (g⁰² + g′⁰²)/8 | **gesetzt** (H301), ohne Grund im Bestand |
| Hauptmaßstab M_Z | **gesetzt** vor der Rechnung |
| μ₀ = 158,9 GeV; γ′(M_Z) ≈ 2 | **nachträglich**, kein Befund |

## Bilanz der Setzungen (H301, H302)
H301 hat β_sym gegen m₀²/ω² getauscht und λ₀ frei gelassen. H302 hat geprüft, ob λ₀ an die Eichkopplung gebunden werden kann: Dafür fehlt
im Bestand der Grund, und zusätzlich wäre ein Maßstab zu setzen. Die Zahl der Setzungen ist in beiden Runden gestiegen, keine wurde
hergeleitet. Zwei Runden in Folge ohne Ertrag zum selben Ziel („Higgs-Zahl aus β_sym“); das Ziel selbst ist gesetzt (H301, Bilanz).

## Weiter
Wie vom Autor festgelegt folgt H303 (Hopf-Lücke als Massenterm, Modell K in der inneren Tiefe), mit eigener Vorab-Notiz. Der Strang
„Higgs-Masse aus β_sym“ ist damit abgeschlossen.

## Grenzen
- Laufen mit einer Schleife; die führenden Zwei-Schleifen-Terme ändern die Polmassen um höchstens 0,08 GeV. Schwellenkorrekturen stecken in
  den NNLO-Startwerten (Buttazzo et al., arXiv:1307.3536, dort M_W = 80,384 und α_s = 0,1184 als Bezug).
- M_t = 172,57 ± 0,29 GeV und α_s = 0,1180 aus Vorwissen (PDG), nicht nachgeschlagen; die Abhängigkeit ist klein (μ₀ ± 0,2 GeV).
- Lauf 1 zeigte in A2 (b) „A0 = []“ und die Grenzen von μ₀ in vertauschter Reihenfolge (`k519_out_lauf1_anzeige.txt`); nur die Anzeige ist
  berichtigt.
- Wolfram: Warnungen nur aus der Vorauswertung der Zählgleichung.

Vergeben: H302, k519 (k519, k519b). Nächste frei: H303, k520; Runde r86 (r85 durch PR #512 belegt).

## Dateien
`Vorab_H302_Higgs_Urrelation.md`, `k519_test_h302.py` (`k519_out.txt`, `k519_out_lauf1_anzeige.txt`), `k519b_gegenprobe.wl` (`k519b_out.txt`).
