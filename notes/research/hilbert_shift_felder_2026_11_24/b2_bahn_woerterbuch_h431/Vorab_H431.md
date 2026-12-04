# H431 · Legt das Bahn-Wörterbuch den Zweig B2 fest? Vorab

04.12.2026, vor der Rechnung festgeschrieben. Auftrag: Marc wählt auf der Entscheidungskarte „B2 gegen Bahn-Wörterbuch (H431)“ (Weggabel nach
H430). Hypothese, Kriterium und Urteil schreibt das starke Modell, Rechnung und Gegenprobe das kleine. Nummern H431, k661 (gegen `origin/main`
und offene Zweige geprüft).

## Vorwissen geprüft
- **H428:** B2 = R(0 ↔ 2)∘K auf dem Flavor-Modell, exakt: R·N̂(b)·R = N̂(−b), R·C(ρ, δ)·R = C(ρ, −δ), R·E₁·R = E₁, R·E₂·R = −E₂. Spektrum
  invariant, Massen legen B2 nicht fest.
- **H430:** Bahn-Wörterbuch T ↔ g (T = D·S·D⁻¹, D = diag(1, −1, 1)), Elektron auf der g-festen Richtung (H174), U_k = τ^k U₀ mit τ = ψ∘g, S8.
  Es legt die Z₃-Klasse von δ_e fest. T ↔ g⁻¹ (die Ortsspiegelung R) ist durch die Bahn mit Ortsreihenfolge (H263/H300) ausgeschlossen, ändert
  aber allein die Klasse nicht. Im B2-Zweig sind δ_e und Klasse gleich, nur sin δ_CP gespiegelt.
- **H173:** N̂ = {{1, b, c}, {b, 1, −b}, {c, −b, 1}}, c = −√2 sin(δ_ν + π/6), b² = cos δ_ν (cos δ_ν − √3 sin δ_ν)/2. Es ist nur b² festgelegt,
  „beide Vorzeichen von b gerechnet“. Das Vorzeichen s_b kommt bisher von außen.
- **H263/H264:** P aus Kantenströmen [u_a, u_b], Kopie k ↔ Kante gegenüber Ort k, Lage a = −30° − x/2 (Z01). Das globale Vorzeichen der Ströme
  ist ein anderes Bit (s ⇔ SÂ ⇔ S4) und dreht a um 180°, nicht auf 180° − a.
- **H268/H272:** s_b allein umgedreht verfehlt die Winkel. Erst zusammen mit a → 180° − a (bzw. π = (0 2)) ergibt sich der Spiegelzweig.
- **Vorab-Analyse (auf Papier):** Wenn N̂ und P beide über dasselbe Bahn-Wörterbuch aus den Feldern gebaut werden (N̂ aus dem Re-Sektor wie C aus
  dem Im-Sektor), dann ist R auf beiden ausgeschlossen, und s_b und a hängen am Feld. K ist über S8 an das i des Feldes gebunden. Offen ist, ob
  N̂ überhaupt als Operator aus g, ψ, τ mit der Phase δ_ν = π/6 − x geschrieben werden kann, oder ob N̂ eine andere Form hat (H173 baut N̂ aus dem
  Spektrum, nicht aus dem Feld). Das entscheidet die Rechnung.

## Hypothese
Das Bahn-Wörterbuch (T ↔ g, Ortsreihenfolge aus der Bahn, Elektron auf der g-festen Richtung, S8) baut N̂ aus dem Re-Sektor-Feld und P aus den
Kantenströmen mit einem festen Vorzeichen von b und einer festen Lage a. Damit ist der Zweig (s_b, a) und so B2 festgelegt.

## Tests
Rahmen: `versatz_woerterbuch_h430/k660_klasse_woerterbuch_h430.py`, `zweig_b2_masse_h428/k658_zweig_masse_h428.py`, `bilder_zusammen_h300/`
(k517), `mischung_h173/k368_test_h173.py`, `kopie_kante_h263/`, `woerterbuch_g2_h264/`, `k525_modell.py`. Basis: c > 0, Lage (N), Kettenbaum,
S8, Datenklasse aus H430.
- **T1 N̂ aus dem Feld:** Lässt sich N̂(δ_ν) als Operator in der Ortsbasis aus g, ψ, τ (und D) mit der Re-Baum-Phase δ_ν = π/6 − x schreiben, wie
  C(1, d) aus H300? Wenn ja: welches Vorzeichen von b ergibt sich, exakt? Wenn nein: was fehlt (Form, Rotation, Basiswechsel)?
- **T2 P aus dem Feld:** Die Kantenströme der Kettenfelder mit der Ortsreihenfolge aus der Bahn (H263/H264) bilden. Welche Lage a kommt heraus,
  −30° − x/2 oder 180° − (−30° − x/2)? Hängt das am globalen Strom-Vorzeichen (s) oder an der Ortsreihenfolge?
- **T3 Zweig:** Aus T1 und T2 den Zweig (s_b, a) und sin δ_CP bezüglich der Zeit-Einheit bestimmen. Passen die Winkel? Welches δ_CP?
- **T4 Alternativen:** Jede Wahl, die T1 oder T2 offen lassen (Vorzeichen der Wurzel, Strom-Vorzeichen, Konjugation von N̂, Re-Sektor mit g oder
  g⁻¹), einzeln umdrehen. Ist sie mit dem Bestand verträglich, und dreht sie B2 allein um?
- **Gegenprobe Wolfram:** T1 und T3 exakt im kanonischen Fall (e₁, e₂, e₄).

## Urteil (vor der Rechnung festgelegt, in dieser Reihenfolge geprüft)
- **widerlegt:** Beide Zweige sind mit dem Bahn-Wörterbuch verträglich (T4 findet eine verträgliche Wahl, die nur B2 umdreht), oder N̂ lässt
  sich nicht über das Wörterbuch aus dem Feld bauen (T1 negativ), sodass s_b frei bleibt. B2 bleibt. Netto 0.
- **trägt:** T1 und T2 legen (s_b, a) eindeutig fest, T4 schließt jede Alternative durch den Bestand aus, und die Winkel passen. Dann folgt B2
  aus dem Wörterbuch, S8 und schon gezählten Einträgen. Bits 2 → 1. Das δ_CP, das herauskommt, wird ohne Nachjustieren berichtet. Gegenüber den
  Daten (schwache Präferenz für 258,5°) und H125 ist der Test nicht blind.
- **trägt teilweise:** Der Zweig ist festgelegt, aber nur mit einer neuen Lesart, die nicht im Bestand steht (etwa eine neue Bauvorschrift für N̂
  aus dem Feld). B2 ist dann umbenannt, nicht hergeleitet. Netto 0.

## Welcher Eintrag könnte sinken
B2 (Bits 2 → 1), nur beim Urteil „trägt“.

## Werkzeuge
Python `k661_b2_bahn_h431.py` → `k661_out.txt`; Wolfram `k661b_gegenprobe.wl` → `k661b_out.txt`. Qiskit nicht einschlägig.
