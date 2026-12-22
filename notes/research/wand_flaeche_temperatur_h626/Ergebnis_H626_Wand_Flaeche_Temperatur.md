---
test: H626
blind: partial
not_blind: [Teil a (Zählgleichung = Unruh-Statistik steht in r10; Entropie je Fläche 2πγ), Differenz durch Summe je Fläche = β² ist die Definition von β_sym (H625, Zählform r67), vorab im Kopf überschlagen: s_T = ln 2; s_W = (3/2) ln 3; (s_W − s_T)/(s_W + s_T) ≈ 0,408; tanh d = ½; tanh(d/2) ≈ 0,268; tanh(πd/2) ≈ 0,698; 1 − 1/√γ_L ≈ 0,268]
---

# Ergebnis H626 (k901): Trägt die Wand u² = 0 mit Fläche und Unruh-Temperatur die Nettozählung β²?

**Stand:** 22.12.2026. Vorab-Notiz `Vorab_H626_Wand_Flaeche_Temperatur.md` (Commit 17b89c8, vor der Rechnung). Rechnung
`k901_test_h626.py` → `k901_out.txt` (Python: mpmath 30 Stellen, sympy für W; 25 PASS, 1 FAIL, der FAIL ist das Kriterium b).
Gegenprobe `k901b_gegenprobe.wl` → `k901b_out.txt` (Wolfram über MCP: exakte Summen für T und W, FindRoot für M und P, Tabellen
unabhängig; alle Werte gleich auf die gedruckten 15 Stellen, Reste in Teil a unter 10⁻²⁵). Wahl des Autors vom 22.12.2026 (Karte „Wand
mit Fläche und Temperatur“). Modell: Claude Fable 5.2 (Cloud-Thread) für Hypothese, Kriterien und Urteil; Bestandssuche, Rechnung und
Gegenprobe Subagenten (Sonnet).

## Urteil

**Nur umbenannt (nach Wortlaut der Vorab-Regel).** a erfüllt, b nicht erfüllt, c nicht erfüllt.

- Die Wand lässt sich mit Bestandsmitteln mit Fläche und Temperatur ausstatten (Punktierungen der Zählfläche, lokale Unruh-Temperatur,
  Energie je Punktierung γ a/ℓ). Alle Zählungen sind dann Gleichgewichte mit freier Energie null.
- β² erscheint auch an dieser Wand **nur als Differenz durch Summe der Entropien je Fläche**, also als Definition von β_sym. Keine Größe
  je Punktierung und keine thermische Form der Tiefe trifft (0 von 48, 0 von 64 ohne Identitäten).
- Der Bestand gibt der zweiten Seite weder das umgekehrte Vorzeichen noch die Summe als Bezug. r10.2 sagt im Gegenteil, dass M und T
  dieselbe (positive) KMS-Temperatur sehen, und r63/r64, dass beide γ zur selben Fläche gehören.

## Teil a: Aufbau (erfüllt, nicht blind)

Σp = 1 für T, M, P und W; s_X = −Σ p ln(p/g) = 2πγ_X⟨a⟩_X für alle vier (Reste unter 10⁻²⁵); s_T = ln 2; für die Tiefenzählung W exakt
⟨k⟩ = 3/2 und s_W = (3/2) ln 3; (σ_M − σ_T)/(σ_M + σ_T) = β² (Identität).

| Zählung | γ | ⟨a⟩ je Punktierung | Entropie je Punktierung s |
|---|---|---|---|
| T (nur j = ½, Gewicht 2) | 0,127384023140948 | 0,866025 (= √3/2) | 0,693147 (= ln 2) |
| M (alle j, Gewicht 2) | 0,237532957965921 | 1,31584784200241 | 1,96385499609293 |
| P (Gewicht 2j + 1) | 0,274066858232830 | 1,46026430164549 | 2,51459390180837 |
| W (Tiefe, Faktor 3^(−k)) | 0,349699 (= ln 3/π, lineare Fläche) | 0,75 | 1,647918 (= (3/2) ln 3) |

## Teil b: β² aus der Wand (nicht erfüllt)

Ziel β² = 0,301846558334633, Toleranz 5·10⁻⁴.

| Familie | Werte | Treffer | nächster Wert, der keine Identität ist | Zufallsanteil |
|---|---|---|---|---|
| b1 Bezug und Vorzeichen je Fläche | 20 | 1, nur Differenz/Summe (Identität) | σ_T/(σ_M + σ_T) = 0,349077 (Abstand 0,047) | 0,5 % |
| b2 je Punktierung (blind) | 48 | 0 | s_T/(s_W + s_T) = 0,296082 (Abstand 0,0058) | 8,9 % |
| b3 thermische Formen der Tiefe | 66 | 2, beide vorab als Identität markiert | tanh(η/2) = 0,299313 (Abstand 0,0025) | 5,9 % |
| b4 gemischte Frames (blind) | 786 | 1: tanh²(πη/2)·e^(−η) = 0,302300 (Abstand 4,5·10⁻⁴) | – | 55 % |

Der eine Treffer in b4 liegt knapp innerhalb der Toleranz in einer Familie, in der ein zufälliges Ziel in 55 % der Fälle getroffen
wird; nach der Vorab-Regel (Zufallsanteil unter 1 %) zählt er nicht, und er ist auch in der Sache kein Befund. Keine weitere, nicht
vorab markierte Identität (Prüfung auf 10⁻²⁰).

Lesart der Ergebnisse: je Fläche unterscheiden sich die Zählungen nur durch γ, dann ist „netto durch Summe“ die Definition. Je
Punktierung kommen die mittleren Flächen dazu (⟨a⟩_M = 1,316 gegen √3/2), und die Nettoform gibt (s_M − s_T)/(s_M + s_T) = 0,478, nicht
β². Die Tiefenzählung W liefert mit T das nächste Verhältnis (0,296), ohne Treffer.

## Teil c: Bestand (nicht erfüllt)

- **c1 (zweite Seite mit umgekehrtem Vorzeichen und anderem γ):** nicht hergeleitet. H522 nennt die umgekehrte Register-Temperatur von
  T ausdrücklich eine Umbenennung („als Temperatur passt nur das Vorzeichen“). H596/H436: J_B kehrt die Wirkung um, die Energie nicht.
  r10.2 hält fest, dass M und T dieselbe KMS-Temperatur sehen. H480: die Zuordnung „eine Zählung außen, die andere innen“ ist als
  Herleitung widerlegt; der Seitentausch κ kehrt G nur auf dem Kern um. H519: der andere Zählwert gehört zum eingefrorenen Frame R, T
  zählt wie M.
- **c2 (Summe als Bezug):** steht nirgends. Der Bestand bildet über beide Seiten nur Mittel (H480), und r63/r64 legen beide γ auf
  dieselbe Fläche; r06.2 verlangt für ein gemessenes G je Frame das eigene γ (c = 1).

Der Bestand widerspricht der Nettozählung nicht ausdrücklich (kein Satz „beide Seiten zählen mit demselben γ“), deshalb nicht
„widerlegt“; r10.2 spricht aber gegen c1.

## Zusatz d (nicht im Urteil): Zeit

An einer lokalen Wand gibt Clausius nach r06.1 nur die Feldgleichung mit G_eff = G/c und Λ als Integrationskonstante. Ein einzelner
Faktor c ist dort nicht messbar; ein Materieanteil entsteht erst aus dem Verhältnis zweier Kopplungen, und das ist wieder die
Zählform aus r67. Keine Größe der Wand in diesem Aufbau (d, η, s_X, ⟨a⟩_X) hängt von a(t) ab, weil ℓ aus E/T herausfällt. Der
Widerspruch „zeitlose Zahl gegen Anteil heute“ (H323, H625 Zusatz d) bleibt.

## Frame und Versatz

Rechen-Frame: lokaler Beobachter an der Wand. Der gemeinsame Zeitfaktor auf Energie und Temperatur fällt aus E/T heraus (in der
Rechnung: ℓ kommt nicht vor). Der gemischte Vergleich (Energie und Temperatur aus verschiedenen Frames, Faktoren cosh η, γ_L, e^η und
Kehrwerte) ist als b4 gerechnet: 1 Treffer von 786 bei 55 % Zufallsanteil, Urteil unverändert. Lücke beim Dual-Frame T: kein
kinematischer Faktor; die Frage, ob J_B der T-Seite ein Vorzeichen der Entropie gibt, ist c1 und am Bestand mit „nein, nur umbenannt“
beantwortet. Beide Fälle (Summe, Differenz) stehen in b1.

## Hergeleitet, gesetzt, nachträglich

- **Hergeleitet (exakt bzw. 25 Stellen, nicht blind):** Teil a. **Hergeleitet (numerisch, blind):** s_M, s_P, ⟨a⟩_M, ⟨a⟩_P und die
  Tabellen b2–b4.
- **Gesetzt:** Wand trägt die Punktierungen der Zählfläche; Unruh-Temperatur und Energie γa/ℓ an der Wand; die Tiefenzählung W als
  vierte Zählung (H486: Summe, Intensität); die Listen der Formen; Toleranz.
- **Nur umbenannt:** „β² aus der zweiseitigen Wand“ = Zählform r67 = Definition von β_sym.
- **Nachträglich (kein Befund):** tanh(η/2) = (e^η − 1)/(e^η + 1) liegt 0,8 % unter β²; s_T/(s_W + s_T) = ln 2/(ln 2 + (3/2) ln 3)
  liegt 1,9 % darunter. Bei 134 Werten in [0; 3] sind solche Nähen zu erwarten.
- **Rückwärts bestimmt:** nichts.

## Zurückgestellte Ideen

I3 (Λ als Folge der Dunkle-Materie-Rechnung): berührt über die Zählform r67, kein neuer Auslöser. I4 (Kondensat), I7 (Attraktor): kein
Auslöser. I1 (zwei Stränge/Paarraum): nicht berührt.

## Seed-Liste

Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen). P6 und Z1 bleiben gesetzt.

## Grenzen

Spinsummen bei n = 400 abgeschnitten (Rest unter 10⁻²⁵). Die Familien sind endliche, vorab gewählte Listen; in b3 sind einige Formen
gleichwertig und doppelt gezählt (tanh(x/2) und (k − 1)/(k + 1) bei k = e^x). Die Wand ist hier ein Gleichgewicht ohne Fluss: ein
Aufbau mit zwei verschiedenen Temperaturen der Seiten und einem Wärmestrom (Entropieproduktion) ist nur über die Temperaturverhältnisse
in b3 gestreift, nicht als Dynamik gebaut. Kein gekrümmter Horizont (H480).

## Mögliche Folgetests (nicht begonnen)

- Wand mit Strom: zwei Seiten bei verschiedener Temperatur und ein stationärer Fluss; gibt die Stationarität ein Verhältnis ohne
  eingesetzte Definition? Braucht eine Regel, welche Seite welche Temperatur hat (im Bestand nur r10.2: gleich).
- T-c der Bestandsaufnahme: gleiches relatives Defizit bei δ_e und δ_ν.
- T-a: wählt eine globale Zählung k = 4 und den Drehsinn der Wandkette?
