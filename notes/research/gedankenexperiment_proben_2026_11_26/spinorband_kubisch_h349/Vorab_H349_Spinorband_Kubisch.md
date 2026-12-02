# Vorab-Notiz H349 (k576): Die gebogene Lichtlinie (x³-Bahn) als Band, an den äußeren Punkten zusammengeklebt

Stand 02.12.2026, vor der Rechnung. **Teilweise nicht blind** (siehe unten). Anlass: Autor 02.12.2026, 08:54–08:58 MEZ: „mal angenommen die gebogene
lichtlinie wäre ein spinorband, was an den äußeren punkten zusammengeklebt wird“, gemeint ist das linke Teilbild von
`/mnt/project-files/zwei-sonden-bild/kubisch_45_bild.png` (y = t³, Enden (−1, −1) und (1, 1)); „rechne das mal nach und zeichne es dann“.
Nummern: H349, k576 (gegen `main` und die offenen Thread-Zweige geprüft; k574 ist auf `main` vergeben).

## Vorwissen geprüft
- **H346 (k573):** reelle x³-Bahn; 45° nur mit fester Achsenskala; Ungeradheit gibt das J-Paar (oben E-, unten B-dominant).
- **H297/r83:** Achse „elektrisch/magnetisch dominant“ ist Konvention; J_B (Dualitätsdrehung) tauscht M und T.
- **r70.1:** Zustandskugel aus Bilinearen von (E, B): b_S = (E² − B²)/2u, b_C = E·B/u, b_3 = |E × B|/u.
- **H280/H283:** gedrehter Spiegel θ = K s, Spiegelrichtung mit Periode π; K = 2 ⇔ u² = 0 (Setzung); keine eigene Länge.
- **H309/H310:** Spinorband der Drei-Kopf-Maschine; Drehung 2π = voller Twist, Δ² = −1 (Burau t = −1); Spirale braucht Länge je Zelle + Naht.
- **H285:** J als Möbius-Abbildung auf der Höhenlinie; in den Skizzen uneinheitlich t ↦ −1/t (v3) und t ↦ 1/t (3D-Bild vom 02.12.).

## Modell
Kurve γ(t) = (t, t³), t ∈ [−1, 1]; Band = Kurve × Querfaser (die E/B-Ebene der Felder). Die Enden werden identifiziert, die Querfaser mit einer
Klebeabbildung g verklebt. Drei Klebungen: (G0) Verschiebung längs der 45°-Sehne (g = 1); (GS) Spiegelung E ↔ B (det −1, entspricht t ↦ 1/t);
(GD) Dualitätsdrehung E → B, B → −E (entspricht t ↦ −1/t, J_B aus H297).

## Hypothese H349
(a) Die verklebte Kurve ist an der Naht C¹, aber nicht C² (Krümmung springt im Vorzeichen); Gesamtdrehung der Tangente 0.
(b) Holonomie: G0 trivial (Ring); GS Ordnung 2, nicht orientierbar (Möbius); GD Ordnung 4 mit g² = −1. Auf der Zustandskugel (Bilineare) ist
GD eine Drehung um π; der Feldvektor (E, B) verhält sich gegenüber der Kugel wie ein Spinor (Drehwinkel auf der Kugel = 2 × Drehwinkel in der
E/B-Ebene). GD bildet die zwei Lichtrichtungen 45° und 135° der E/B-Ebene aufeinander ab.
(c) Eine gedrehte Spiegelwand (H280) längs der Schleife ist nur mit θ(S) ≡ π/2 mod π mit GD verträglich; das bindet K·S, nicht K. K = 2 folgt
nicht, solange keine Schleifenlänge S aus dem Bestand kommt.

## Entscheidungskriterien (vor der Rechnung)
- **K-1:** Tangentenwinkel an beiden Enden gleich (arctan 3), Krümmungen ±6/10^{3/2}; sonst (a) widerlegt.
- **K-2:** Matrizen: g_D² = −1, g_D⁴ = 1, g_S² = 1, det g_S = −1. Bilineare (b_S, b_C) unter g_D: Drehung der Kugel um π (Winkel doppelt). Sonst (b) widerlegt.
- **K-3:** Bedingung K·S = π/2 + nπ an der Liste (fest): S ∈ {½ ln 3; 1; β_sym; artanh β_sym; ln 3; π (Ganghöhe H283); Bogenlänge der x³-Kurve bei
  gleicher Achsenskala; Sehne 2√2}. K = 2 trifft, wenn |K − 2| < 0,01 für ein n ∈ {0, 1, 2}. Erwartet: kein Treffer außer Konvention (Bogenlänge
  und Sehne hängen an der Achsenskala, H346).
- **Gesamturteil:** trägt teilweise, wenn K-1 und K-2 wie erwartet und K-3 ohne Treffer (Spinorband-Struktur ja, keine Zahl); trägt, wenn K-3
  einen Treffer aus einer skalenfreien Länge gibt; widerlegt, wenn K-2 scheitert.

## Was nicht blind ist
K-1 und K-2 sind elementar und stehen fest. Blind ist nur der Listenvergleich in K-3.

## Werkzeuge
Python (numpy/sympy, k576), Wolfram (k576b) symbolisch für Krümmung, Holonomie und K-3. Zeichnung danach in `/mnt/project-files/zwei-sonden-bild/`.
Qiskit und HDL nicht einschlägig.
