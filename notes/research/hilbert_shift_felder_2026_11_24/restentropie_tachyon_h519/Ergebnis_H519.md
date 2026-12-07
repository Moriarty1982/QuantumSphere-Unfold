# Ergebnis H519: Zählt eine der beiden Zählungen die Restentropie im Tachyon-Sektor? Teil B: zwei Horizonte

**07.12.2026.** Vorab-Notiz `Vorab_H519.md` (Commit be1592f4, Ergänzung mit Abgrenzung zu H480 und Teil B Commit 21d27f6a, beide vor der
Rechnung). Hauptrechnung `k750_restentropie.py` (Python, mpmath, numpy), Ausgabe `k750_out.txt`; Gegenprobe `k750b_gegenprobe.wl`
(Wolfram-Kernel), Ausgabe `k750b_out.txt`. Beide Rechnungen stimmen auf alle ausgegebenen Stellen überein. Wolfram meldete zweimal
`Power::infy` während des Grenzwerts (Ergebnis exakt und davon unberührt) und im ersten Lauf einen Fehler in einer KB3-Zeile, der im
zweiten Lauf berichtigt ist (beide Läufe in `k750b_out.txt`).

## Urteil
- **Teil A (Restentropie im Tachyon-Sektor): widerlegt, nur Umbenennung.** K1 gilt (Identität), K2 ist nicht erfüllt, K3 hat keinen Treffer.
- **Teil B (zwei verschiedene Horizonte): widerlegt.** KB1 nicht erfüllt, KB2 und KB4 ohne Treffer, KB3 nur rückwärts bestimmt.
- Seed-Liste: **Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen).** Z1 bleibt gesetzt, OP1 offen, Register unverändert.

## Teil A: Befund

**K1 (Identität, nicht blind, exakt bestätigt).** Für die Leiter der Zählregel S2 (Gewicht 2, Fläche √(j(j+1)), alle Spins) ist die
Entropie je Fläche σ(x) = s/⟨a⟩. Am Zählpunkt (Z = 1) gilt σ(x_M) = x_M = 2πγ_M. Im eingefrorenen Grenzfall x → ∞ bleibt nur die Grundstufe
j = ½ mit ihren zwei Zuständen, und σ(∞) = ln 2/a(½) = 2 ln 2/√3 = 2πγ_T (Wolfram: `Log[4]/Sqrt[3]` auf beiden Seiten). Damit gilt

  γ_L = σ(Zählpunkt)/σ(eingefroren) = 1,8646998.

Die ABCK-Zahl ist also keine zweite Zählregel, sondern die **Restentropie je Fläche derselben Zählung** (Grenzwert des dritten Hauptsatzes).
Dazu die Zerlegung am Zählpunkt: s = ln 2 + H(p_j) = 0,6931 + 1,2707 = 1,9639 je Punktierung. Der Anteil ln 2 ist die Entropie des
Paars „2 je Spin“ (nach H474 S6-Mode und J_B-Partner), der Rest die Entropie der Spin-Leiter. ABCK enthält nur den Paar-Anteil.

**K2 (Zuordnung zum Dual-Frame T): nicht erfüllt.**
- (a) Register-Temperatur aus den Gewichten der Achse b_S (H297): R hat 1 : 0, also Θ = 0. M hat 0,768 : 0,232, also Δ/Θ = +1,1978
  (= −ln β_sym²). P hat Θ = ∞. T hat die Gewichte von M vertauscht, Δ/Θ = −1,1978. **Der eingefrorene Frame des Bestands ist R, nicht T.**
  T ist die Besetzungsumkehr von M (negative Temperatur vom selben Betrag), nicht der Nullpunkt.
- (b) Bündel-Modell aus `op1_entropy_count` mit dem Register von T: Die effektive Zustandszahl je Punktierung ist für T dieselbe wie
  für M (2^H → 2,404; Beteiligung → (1 + β²)/(1 − β²) = γ_L), nur mit dem größten Gewicht bei m = −j statt +j. T zählt hier wie M.
- (c) Modularfluss und Unruh-Temperatur (r10, übernommen): M und T sehen dieselbe KMS-Temperatur; ein T-Zustand bei Temperatur null
  ist im Bestand nicht vorhanden.
- (d) Temperatur-Umkehr auf der Leiter (x ↦ −x), mit dem Abschnitt j ≤ 3 des Turms (H361): Z ≥ 12 > 1 für alle x ≤ 0, es gibt keine
  Zählung; für x → −∞ bliebe die oberste Stufe j = 3 (γ = 0,0318, Verhältnis 7,46), nicht j = ½.
Kein Wörterbuch bildet T auf den eingefrorenen Zustand ab. „T liest die Restentropie“ ist gleichbedeutend mit „T zählt nur j = ½“
(x → ∞ ⇔ nur die Grundstufe) und damit dieselbe Setzung in anderer Schreibweise.

**K3 (Zahlen): kein Treffer.**
- (a) Leiter ohne Grundstufe (nur j ≥ 1): γ_exc = 0,173252. Die Differenz γ_M − γ_T = 0,110149 ist das nicht (Verhältnis 1,573);
  γ_exc/γ_T = 1,360.
- (b) Anteile am Zählpunkt: ln 2/s = 0,35295, H(p_j)/s = 0,64705, Flächenanteil der Grundstufe 0,36143. Keiner liegt bei einem Ziel
  der Liste (nächster Abstand 16 %). p_½ = 0,549161 liegt 4,5·10⁻⁴ (relativ) neben β_sym; das ist der bekannte Wert 2^(1−γ_L) aus H358
  und war vorab ausgenommen.
- (c) Tachyon-Abbildung der Fläche (a ↦ i·a): Die Abel-Summe Z(ε + iy) kommt auf (0, 4π) der Eins nie näher als 0,31 (bei y = 7,81,
  stabil für ε = 10⁻² bis 10⁻³). Es gibt keine Zählung mit imaginärer Fläche.

**Die Variante „Differenz DL − ABCK“** trägt ebenfalls nicht: Bei gleicher Fläche ist ABCK nicht ein Teil des DL-Zustands, sondern die
Entropie eines anderen Zustands (alle Punktierungen in der Grundstufe, also mehr Punktierungen). Am Zählpunkt selbst ist der Paar-Anteil
ln 2/s = 0,353 und nicht 1/γ_L = 0,536. Die Differenz ist deshalb keine Entropie eines Teilsystems.

## Teil B: Befund

- **KB1 (Struktur): nicht erfüllt.** Der Rahmen der isolierten Horizonte gilt nach Ashtekar, Baez und Krasnov (gr-qc/0005126) ausdrücklich
  auch für kosmologische Horizonte, mit demselben γ; S = A/4 gilt für beide (Gibbons–Hawking). Die Zählgleichung ist eine Unruh-Statistik,
  in der der Abstand und damit die Art des Horizonts herausfällt (r10). Der Bestand hat keine eigene Zählung an einem kosmologischen
  Horizont. (Literaturstelle aus dem Abstract zitiert, Volltext nicht erneut geprüft.)
- **KB2 (Spin-Abschnitt): kein Treffer außer der Identität.** Ein Horizont mit Λ > 0 hat endliches Chern–Simons-Niveau k und Spins j ≤ k/2.
  Die Zählung mit Abschnitt gibt γ(j_max) = 0,1274 (½), 0,2018 (1), 0,2314 (2), 0,2363 (3), 0,2375 (5). Der Abschnitt des Turms j ≤ 3 (H361)
  ändert γ nur um 0,53 % (γ_M/γ = 1,0053). ABCK entsteht nur bei j_max = ½, also k = 1. Das ist ein Horizont von der Größe einer
  einzigen Punktierung (Planck-Fläche), nicht der kosmische Horizont, dessen Niveau bei rund 10¹²² liegt. Die Richtung ist also umgekehrt
  zu der Idee: Wenn überhaupt, gehört ABCK zum kleinstmöglichen Horizont.
- **KB3 (Schwarzschild–de Sitter): nur rückwärts bestimmt.** Das Flächenverhältnis der zwei Horizonte ist γ_L bei μ = M/M_Nariai = 0,96458,
  das Temperaturverhältnis bei μ = 0,75009. Der Bestand nennt am de-Sitter-Augenblick keine Masse, μ ist frei.
- **KB4 (de-Sitter-Augenblick H = 2/3): 0 Treffer von 48.** Am nächsten liegt 1/H = 1,5 bei x_M = 1,4925 (0,5 % daneben, vorab gesehen).

## Nachträglich gesehen (zählt nicht)
- μ = 0,75009 liegt 1,2·10⁻⁴ neben ¾ (bei μ = ¾ wäre T_b/T_c rund 1,8·10⁻⁴ neben γ_L). Das war kein Vergleich der Vorab-Notiz, der Bestand
  hat keinen Grund für μ = ¾, und unter den einfachen Brüchen, die man nachträglich ansehen kann, ist ein solcher Abstand nicht selten.
  Ohne eigenen Test mit Nullmodell ist das kein Befund.
- Die Beteiligung des Bündel-Modells geht für M und T exakt gegen γ_L = (1 + β²)/(1 − β²). Die Zahl 1,865 steht schon in der Tabelle von
  `op1_entropy_count`; es ist die Definition von γ_L durch β_sym, keine zweite Bestimmung.

## Was hergeleitet, gesetzt, umbenannt, nachträglich ist
- **Hergeleitet (exakt bzw. zwei unabhängige Rechnungen):** γ_T = Restentropie je Fläche der S2-Leiter; γ_L = σ(x_M)/σ(∞);
  s = ln 2 + H(p_j); Register-Temperaturen der Frames (R bei null, T = −M); T zählt im Bündel-Modell wie M; γ(j_max); die Werte in K3.
- **Gesetzt wie bisher:** S2, und dass T den eingefrorenen Zustand liest (bisher „T zählt nur j = ½“).
- **Nur umbenannt:** T-Regel als „Restentropie“. Der Gewinn ist allein sprachlich: Die Zahl γ_T braucht keine zweite Zählregel, die in
  der Literatur als Zählfehler gilt, sondern nur einen zweiten Zustand der zulässigen Zählung. Die Zuordnung zu T bleibt ohne Grund.
- **Nachträglich:** μ ≈ ¾, Beteiligung = γ_L.

## Berichtigungen
- Vorab-Notiz K3: Das Fenster war so gewählt, dass der bekannte Wert p_½ (H358) hineinfällt; er war vorab ausdrücklich ausgenommen.
- Skript: Der erste Lauf war mit 4·10⁶ Summanden je Rasterpunkt in K3c zu langsam angesetzt und wurde abgebrochen (keine Ausgabe
  verwendet); in KB2 hat die erste Fassung der Ausgabe auch γ/γ_T gegen γ_L geprüft, was für große j_max nur die Konvergenz gegen DL
  zeigt. Die Ausgabe prüft jetzt nur das Kriterium der Vorab-Notiz (γ_M/γ). Zahlen unverändert.

## Einordnung
Marcs Idee hat eine saubere Form: ABCK ist die Restentropie der zulässigen Zählung, und γ_L ist das Verhältnis „Entropie je Fläche am
Zählpunkt zu Restentropie je Fläche“. Sie scheitert an der Zuordnung. Der Bestand kennt einen eingefrorenen Frame, aber das ist der
Ruheframe R, und der Dual-Frame T ist dort die Besetzungsumkehr des Materie-Frames, nicht dessen Nullpunkt. Die Lesart „T am Boden“
(r09/r10) ist damit zum zweiten Mal an derselben Stelle gescheitert. Auch zwei verschiedene Horizonte helfen nicht: Die Zählung
unterscheidet Horizonte nicht, und der einzige Horizont, der nur j = ½ zulässt, ist der kleinstmögliche.
Neu und möglicherweise brauchbar ist die Beobachtung aus K2 (a): T hat im Register eine negative Temperatur vom Betrag der Temperatur
von M. Ob das mit dem Phantom-Anfang (w < −1) aus H516 zusammenhängt, ist ungeprüft.
