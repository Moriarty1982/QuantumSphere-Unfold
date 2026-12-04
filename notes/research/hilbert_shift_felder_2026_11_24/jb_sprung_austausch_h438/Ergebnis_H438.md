# Ergebnis H438 · Der Sprung J_B als Austausch zwischen Materie-Frame und Dual-Frame

Datum 04.12.2026. Vorab: `Vorab_H438.md` (Commit 34c5baf7, vor der Rechnung). Rechnung `k668_jb_sprung_h438.py` → `k668_out.txt` (Python, sympy,
Qiskit-Kontrolle), Gegenprobe `k668b_gegenprobe.wl` → `k668b_out.txt` (Wolfram über MCP), Commit 93dbb52f. Python und Wolfram stimmen in allen Zahlen
und Matrizen überein (symbolische Nullreste 0; Lint-Hinweise ohne Rechenfehler).

## Urteil: widerlegt (nach Vorab-Regel: K3 und K4 verfehlt)

Der Sprung J_B ist ein echter Austausch (K1, K2): Er ist aus Bestandsoperationen zusammengesetzt, und zwischen M und seinem J_B-Partner T gibt er Impuls
von der einen Sonde an die andere (actio = reactio), bei gleicher Energie jeder Sonde. Er legt aber weder das Vorzeichen der Kraft fest (es hängt an der
freien Lage des Flusses zur Verbindungslinie, K3) noch eine Skala (alles ∝ u, Rate frei, K4).

## Antwort auf die Frage des Autors
1. **Was ist der Sprung J_B?** Auf der Kugel der Feldzustände (mit Vorzeichen des Flusses) eine Drehung um π um die b_C-Achse, also stetig erreichbar.
   Auf den Feldern gilt exakt J_B(M) = D ∘ Schub(2η_M)(M), η_M = artanh β_sym: erst den Beobachter so weit schieben, dass sich sein Fluss umkehrt
   (Geschwindigkeit 2β/(1 + β²) = 0,844041 c, dieselbe Zahl wie die Relativgeschwindigkeit ±β aus H319), dann die unsichtbare Dualitätsdrehung D aus H436.
   Der sichtbare Teil des Sprungs ist also kinematisch: die Umkehr der Bewegung von M gegen das Ruhesystem des Feldes.
2. **Ist er ein Austausch?** Ja, wenn die zweite Sonde der J_B-Partner von M ist (so definiert H297/r83 den Dual-Frame T). Das Paar M + T hat Gesamtfluss null.
   Beim gemeinsamen Sprung gibt A den Impuls −b_3·u ab und B nimmt +b_3·u auf (b_3 = 0,844041), Energie je Sonde fest. Nach Sprung und Rücksprung ist der
   Nettoimpuls null. Ist die zweite Sonde dagegen das D-Bild von M (gleicher Fluss), bleibt der Gesamtimpuls nicht erhalten.
3. **Sieht M das nicht?** Doch, schon in erster Ordnung im Verweilanteil f: E-Anteil −f/γ_L, Kraft auf ruhende Ladung relativ −f, Fluss (1 − 2f)·S_M.
   Unsichtbar ist er nur im Zeitmittel des Impulses (Sprung und Rücksprung heben sich auf).
4. **Zieht er an oder stößt er ab?** Beides möglich. Der Impuls längs der Verbindungslinie ist −b_3·u·cos ϑ (ϑ = Winkel zwischen Fluss und Verbindungslinie):
   anziehend für ϑ > 90°, abstoßend für ϑ < 90°, null bei 90°. Der Bestand legt ϑ nicht fest.
5. **Gibt er eine Skala?** Nein. Impuls je Sprung b_3·u/c, Kraftdichte Γ·b_3·u mit gesetzter Rate Γ, keine Länge (r56, H283).

## Befunde in Zahlen (β = 0,5494056)
- **T1:** u = 2(|p|² + |q|²) ohne Kreuzterm, S = −2 p × q, E² − B² = 4 p·q, E·B = |p|² − |q|² (p = (E + B)/2 J_B-gerade, q = (E − B)/2 J_B-ungerade). Energie
  hat keinen Interferenzterm, der Fluss ist reiner Interferenzterm von geradem und ungeradem Anteil. Für E·B = 0 ist |ψ| (Winkel p, q) gleich dem
  Frame-Winkel θ (R 0°, M 57,57°, P 90°, T 122,43°, Gegenpol 180°), das Vorzeichen von ψ ist das des Flusses.
  Auf der Kugel mit Vorzeichen (alle det +1): J_B = diag(−1, 1, −1) (π um b_C), D = diag(−1, −1, 1) (π um b_3), T und Parität = diag(1, −1, −1) (π um b_S),
  R_α = Drehung 2α um b_3, J_B = T ∘ D. Qiskit: J_B = RY(π), D = RZ(π), T = RX(π).
  Stetiger Weg M → J_B(M): über P und den Gegenpol (reines B, S = 0) oder über R (S = 0) und das Nullfeld mit umgekehrtem Fluss. Jeder Weg kreuzt S = 0
  oder P. Schübe erreichen nur b_S > 0 (R, M, M'); M' = (b_S, 0, −b_3) bei Rapidität 2η_M mit u' = u.
- **T2:** Fall 1 (B = J_B(M)): ΔS_A = −0,844041 ẑ, ΔS_B = +0,844041 ẑ, Summe 0. Fall 2 (B = D(M)): ΔS_A = ΔS_B = −0,844041 ẑ, Summe springt um −1,688.
  Verweilanteil f = 0,01 / 0,1 / 0,5: E-Anteil 0,762777 / 0,714512 / 0,5 (statt 0,768140), |F| 0,867685 / 0,790261 / 0,5 (statt 0,876436).
- **T3:** ΔS_A·ê = −0,844041 cos ϑ: ϑ = 0° −0,844, 60° −0,422, 90° 0, 120° +0,422, 180° +0,844. Startet A in J_B(M), kehrt sich das Vorzeichen um.
- **T4:** |ΔS|/u = 2β/(1 + β²) = sin θ_M = b_3 (nicht 2/γ_L; cos θ_M = 1/γ_L). Dimensionslos: β, b_i, |ΔS|/u, f; ∝ u: S, ΔS, σ; ∝ Γ: Kraftdichte.
- **T5:** δ(1/β) = β²·δ(β) exakt (δ_M/δ_T = 1/β² = 3,312942), aber nur bei γ_PPN = 1 und aus der Form 1/v² + 1, nicht aus J_B. J_B bildet die Sonden
  (|B|/|E| = β ↔ 1/β) aufeinander ab, nicht die Ablenkungen.

## Kriterien
| | Ergebnis |
|---|---|
| K1 Platz | **erfüllt:** J_B = D ∘ Schub(2η_M) auf den Feldern; π-Drehung um b_C auf der Kugel |
| K2 Austausch | **erfüllt** für das J_B-Paar (M, T = J_B(M)): Impuls entgegengesetzt gleich, Energie je Sonde fest, netto null nach Rücksprung. Nicht für (M, D(M)) |
| K3 Vorzeichen | **verfehlt:** −cos ϑ, Lage des Flusses zur Verbindungslinie frei, dazu Startzustand |
| K4 Skala | **verfehlt:** Rate Γ gesetzt, keine Länge |

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet** (exakt, zwei Werkzeuge): Zerlegung nach J_B (Energie ohne, Fluss nur mit Interferenzterm); J_B = D ∘ Schub(2η_M); J_B als π-Drehung um b_C;
  Impulsbilanz des J_B-Paars; Sichtbarkeit −f/γ_L.
- **Gesetzt** (wenn man den Austausch annimmt): Rate Γ (Zahl), Lage ϑ (Bit oder Winkel), Verweilanteil f.
- **Nachträglich (nicht in der Vorab-Notiz):** Die Schub-Geschwindigkeit des Sprungs 2β/(1 + β²) = 0,844041 ist die Relativgeschwindigkeit der Frames ±β (H319)
  und zugleich der Impuls je Sprung b_3. Der stetige Weg kreuzt in beiden Richtungen einen Punkt mit S = 0 bzw. das Nullfeld (Vorab vermutete nur R oder
  Gegenpol). Fall 2 erhält den Impuls nicht; der Austausch braucht den J_B-Partner, also die Konvention V1 aus H297.
- **Nicht blind:** T1-Algebra (eine Zeile) und J_B: q ↦ −q. Blind waren der Fall 2, der Verweilanteil, T3 und T5.

## Bilanz H436, H438 (Strang „Leck M ↔ T“)
H436 widerlegt, H438 widerlegt. Gesetzt kam nichts dazu. Hergeleitet: Das stetige Leck ist die Dualitätsdrehung (unsichtbar, auch im Fluss); der Sprung J_B ist
D plus die Umkehr der Bewegung von M und tauscht Impuls b_3·u zwischen M und seinem Partner T. Die offene Wahl ist gewandert: von „gibt es eine Kopplung“
zu „welche Rate Γ und welche Lage ϑ“. Beides ist keine Zahl des Bestands, und eine Rate braucht eine absolute Einheit, die der Bestand nicht hat (r56).
Das Ziel (Skala für Λ) ist eine gesetzte Eingabe des OP5-Negativ-Schlusses.

## Seed-Liste
Zahl gleich (7 Zahlen, 2 Bits, 9 Setzungen). Kein Eintrag fällt weg. Ein angenommener Austausch brächte eine Zahl (Γ) und eine Lagewahl (ϑ); nicht übernommen.
