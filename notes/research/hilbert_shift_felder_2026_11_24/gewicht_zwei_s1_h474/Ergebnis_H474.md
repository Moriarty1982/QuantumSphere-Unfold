# Ergebnis H474 · Gewicht 2 aus S1 (Frame-Tausch J_B) und S6

Datum 05.12.2026. Vorab: `Vorab_H474.md` (Commit 3350799, vor der Rechnung, unverändert). Rechnung `k704_gewicht_zwei_s1_h474.py` → `k704_out.txt`
(Python/sympy, 2 s). Gegenprobe `k704b_gegenprobe.wl` → `k704b_out.txt` (Wolfram, exakt; gleiche Werte). Modell: Opus.

**Umbenennung (05.12.2026, nach der Rechnung):** zuerst als H473/k703 festgeschrieben (Commit 3350799); die Nummer war parallel im Thread „Zeitpfeil“ vergeben (PR #747). Inhalt, Kriterien und Ergebnis unverändert, nur Nummer, Ordner- und Dateinamen auf H474/k704 geändert.

## Urteil: trägt teilweise
Die Zahl 2 hat jetzt eine Herleitung. Die Regel, dass M nur die Kern-Moden zählt, bleibt gesetzt.
Die Zahl 2 ergibt sich auf zwei Wegen, die zusammenpassen:
1. Auf dem 2-dimensionalen Kern gibt es je Grad k ≥ 1 genau zwei harmonische Moden, w₀^k und conj(w₀)^k. Ein vom Spin unabhängiges Gewicht
   gibt es nur, wenn der Kern 2-dimensional ist.
2. S6 wählt eine der beiden, und der Frame-Tausch J_B (S1) gibt die andere dazu.
Offen bleibt der Rest von C1: Warum zählt M nur Moden, die allein vom Kern abhängen? J_B paart nämlich jede Ladungsstufe, nicht nur die
extremale.

## Befunde
| Kriterium | Befund | Status |
|---|---|---|
| K1 | J_B G J_B⁻¹ = −G exakt in Dimension 4, 8, 16; J_B² = +1, orthogonal; auf dem Kern [[0,1],[1,0]]. | erfüllt (nicht blind) |
| K2 | J_B w₀^k = i^k·conj(w₀)^k (k = 1…5 in Dimension 4, k = 1…3 in Dimension 8). Die zwei Extremalen bilden eine J_B-Bahn der Länge 2. | erfüllt (nicht blind) |
| K3 | Ladungen −3ik/2 und +3ik/2, also entgegengesetzte Frequenzen bezüglich der Zeit von G. Positive Frequenz (S6) wählt genau eine, welche, hängt an sign(c). | erfüllt |
| K4 | Harmonische Polynome vom Grad k nur in (x₀, x_e): Dimension 1 bei k = 0, sonst 2 (k = 1…6), aufgespannt von Re und Im w₀^k, also genau die Extremalen aus H363. | erfüllt (blind) |
| K5 | Dimension auf ℝ^m: m = 1: 1, 1, 0, …; m = 2: 1, 2, 2, 2, …; m = 3: 2k+1; m = 4: (k+1)². Ein Gewicht, das für alle Spins gleich ist, gibt es nur bei m = 2. | erfüllt (blind) |
| Folge K1 | Weil J_B G umkehrt, hat jede Ladung q ein J_B-Bild mit −q (Grad 2 in Dimension 4: Ladungen 0, ±i, ±2i, ±3i). S1 ergibt also Paare auf jeder Stufe, nicht „nur das extremale Paar“. | Grenze |

## Einordnung
- **Was jetzt hergeleitet ist.** Gewicht 2 heißt: die harmonischen Moden des Kerns. Der Kern span{1, e} ist 2-dimensional (Bestand), und auf einer Ebene gibt
  es je Grad genau zwei harmonische Moden, z^k und z̄^k. Das ist Meissners „Vorzeichen von m“ (m = ±j). S6 und S1 setzen das Paar aus einer
  Mode und ihrem Tauschbild zusammen. Bei k = 0 gibt es nur eine Mode (die Konstante), passend zu Fläche 0 bei Spin 0 (H472 D).
- **Was gesetzt bleibt.** C1 heißt jetzt „M zählt die Moden auf dem Kern“. H363 hat schon gezeigt, dass „Kern-Moden“ und „größte G-Ladung“
  dasselbe sind. Die Wahl, nur den Kern zu zählen, kommt aus keiner der geprüften Bestandsregeln, auch nicht aus S1 (J_B paart alle Stufen).
  Damit ist C1 umbenannt, aber nicht hergeleitet.
- **Verbindung zu H471/H472.** Der Kern ist dieselbe Ebene (1, J), in der K = ⅔ der lichtartigen Richtung entspricht. Zählregel und Koide lesen
  also beide den Kern: S2 seine harmonischen Moden, Z2 die Lage des √m-Vektors darin.

## Hergeleitet, gesetzt, nachträglich
| Aussage | Status |
|---|---|
| J_B kehrt G um; J_B w₀^k = i^k conj(w₀)^k | hergeleitet (exakt) |
| Gewicht je Spin = dim H_k(Kern) = 2 für alle k ≥ 1; konstant nur bei Kern-Dimension 2 | hergeleitet (exakt) |
| S6 wählt eine Mode, S1 gibt die zweite | hergeleitet unter S1, S6 |
| M zählt nur die Kern-Moden (C1) | gesetzt (umbenannt) |

## Seed-Liste
Die Zahl bleibt gleich (6 Zahlen, 1 Bit, 8 Setzungen). Vermerk bei S2: Die Zahl 2 in C1 ist hergeleitet (harmonische Moden des 2-dimensionalen Kerns,
J_B-Bahn unter S1/S6). Gesetzt bleibt „nur der Kern“.

## Grenzen
Nur das Muster mit allen Wänden −1. Die Ladungen und J_B auf den Moden sind symbolisch geprüft (Dimension 4 bis k = 5, Dimension 8 bis k = 3). In
Dimension 16 ist nur K1 als Matrixidentität geprüft. S6 ist als Vorzeichenregel der Frequenz eingesetzt und nicht neu gerechnet.
