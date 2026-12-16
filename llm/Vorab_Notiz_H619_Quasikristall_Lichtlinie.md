# Vorab-Notiz H619 (k892): Quasikristall aus Zeit und Licht – die Naht-Kreuzungen der Lichtlinie auf der Spirale der Kette

**11.12.2026, vor der Rechnung festgeschrieben.** Nummer H619 / k892 gegen main und offene Zweige geprüft: frei (in AGENTS.md/Uebergabe.md nur als „nächste freie Nummern“ geführt).

## Frage

Trägt die Folge der Naht-Kreuzungen der Lichtlinie auf der Spirale der Kette eine **quasiperiodische Ordnung** – einen Quasikristall aus Zeit (Windung = Zeitschritt) und Licht (Lichtlinie)?

## Aufbau (aus Vorbefunden, nichts Neues gesetzt)

- Spirale der Kette: Ring (k, s) als Windung k mit k + s·c Zellen, Zelle = Ganghöhe π (H572/H573). Nahtwinkel τ₀ mit cos τ₀ = −7/11, c = τ₀/2π ≈ −0,359781… (Vorzeichenkonvention H555); Niven ⇒ c irrational.
- Lichtlinie: auf der Schlauchfläche (a = 0) sind die lichtartigen Richtungen genau die Niveaulinien von θ (H555a); die Lichtlinie des Bestands: Δθ/2π = p(k + c) + q·z, z = Windung (H555b). Windung = Zeitschritt (H573a: ℓ_{k+1} − ℓ_k = 1, Periode n in k).
- Naht: θ ≡ 0 mod 2π. Naht-Kreuzung in Windung z, wenn ||{z·c}|| < ε (Abstand zur Naht).
- Reduktion: Die Folge der Naht-Kreuzungen ist die Rückkehr-Folge der **irrationalen Rotation** R(x) = {x + c} auf dem Kreis (x = θ/2π mod 1), Start x₀ = 0.

## Vorwissen geprüft

- H555 (k824, v5-r79): Lichtlinie = Niveaulinien von θ auf a = 0 (lichtartig); wegen irrationalem c schließt sich keine Kurve (b widerlegt); 450 Vergleiche kein Treffer (c).
- H573 (k846, v5-r86): Windung = Zeitschritt, ℓ_{k+1} − ℓ_k = 1 (a erfüllt, exakt) – Zeit-Bezug der Windung.
- H576 (k849, v5-r87): 42 Klammerungen Grad 6 – separater Kandidat (Klammerraum), hier **nicht** getestet.
- Gazeau & Sliżewska, arXiv:2610.26975 (Vorwissen, PR #947): vier inequivalente Klammerregeln (RLLR/LRRL u. a.), Hopf S⁷→S⁴, Spin(9) – möglicher diskreter Rahmen, hier **nicht** getestet; nur Abstract-Ebene.
- Steinhaus-Dreier-Satz (Three-Distance Theorem): externe Mathematik, Theorem: n Punkte einer irrationalen Rotation erzeugen Lücken von höchstens 3 Längen. Gilt als nicht blind.
- OP5-Kristallverbund (`op5_pairing_readout_2026_11_18/Verbund.md`): effektives Modell, native Kopplungsregel fehlt – dieser Test baut nicht darauf auf.

## Vorab-Kriterien

- **H619a (nicht blind, exakt):** c = arccos(−7/11)/2π ist irrational (Niven) ⇒ die Rotation R(x) = {x+c} ist nie periodisch ⇒ die Lichtlinie schließt sich nie; die Kreuzungsfolge hat keine Periode in z.
- **H619b (nicht blind, Dreier-Satz + numerisch bis N):** Für N = 10 000 Windungen nehmen die Abstände (in Windungen) aufeinanderfolgender Naht-Rückkehren (ε = 10⁻⁶) höchstens **3 verschiedene ganzzahlige Werte** an.
- **H619c (blind):** Quasikristall-Charakter der Kreuzungsfolge: (i) die ≤3 Abstände sind genau die Beträge |q_j·c − p_j| der CF-Näherungsbrüche von c (Selbstähnlichkeit, CF(c) = [0; 2, 1, 3, 1, 1, 6, …]); (ii) niedrige Diskrepanz: D_N = max über Intervalle I von |#{n≤N: {n·c}∈I}/N − |I|| wächst höchstens wie O(log N/N) (numerisch für N = 10³, 10⁴); (iii) Licht + Zeit: Lichtlinie lichtartig (H555a), Windung = Zeit (H573a).
- **Verdict-Regel:** „trägt“, wenn a und b erfüllt und c(i)+(ii) erfüllt; „trägt teilweise“, wenn a und b erfüllt, aber c nur teilweise; „widerlegt“, wenn a oder b nicht erfüllt.

## Messgrößen und Fenster (festgelegt vor der Rechnung)

- c auf 30 Stellen: c = arccos(−7/11)/2π. Naht-Dicke ε = 10⁻⁶. N = 10 000 Windungen. Rückkehr: min({z·c}, 1−{z·c}) < ε. Abstände in ganzen Windungen.
- CF(c) bis 20 Glieder; Näherungsbrüche p_j/q_j; Lücken = |q_j·c − p_j|.
- Diskrepanz D_N numerisch über 1000 gleichverteilte Intervalle.

## Seed-Bezug und Buchführung

Kein Seed-Eintrag ist direkt bedroht (Restannahmen der Wandkette: Drehsinn H540, k = 4 u. a. bleiben Fenster). Seed-Liste bleibt 6 Zahlen, 1 Bit, 8 Setzungen, sofern das Urteil kein „trägt“ auf einen Eintrag liefert. OP1–OP5 offen. Register v5.13.0 unverändert.

## Werkzeuge und Kontrollen

Hauptrechnung Python (`k892_test_h578.py`, Ausgabe `k892_out.txt`), Gegenprobe Wolfram Language (`k892b_gegenprobe.wl`, Ausgabe `k892b_out.txt`: ContinuedFraction, Lücken, Diskrepanz, Irrationalität). Qiskit nicht einschlägig. HDL/MMA-Vergleich nicht anwendbar (RUN_TAPE unverändert).

## Grenzen (festgehalten vorab)

- Nur die Rückkehr-Folge auf dem Kreis (1-dim. Rotation); die volle Lichtlinie auf der Schlauchfläche (2-dim.) wird nicht abgetastet.
- Naht-Dicke ε = 10⁻⁶ ist eine Wahl; ε-Sweep 10⁻³…10⁻⁸ als Kontrolle.
- H576 (Klammerraum) und Gazeau-Klammerregeln sind eigene Folgetests (ggf. H579).


**Umnummerierung (15.12.2026):** ursprünglich als H578/k851 festgeschrieben (Vorab-Commit dac52812, 11.12.2026; PR #948 gemergt). Nach dem Merge war H578/k851 auf main anderweitig belegt (v5-r90, festgeschrieben als H578/k851), daher umnummeriert auf H619/k892 (nächste freie Nummern laut Uebergabe 15.12.2026); Rechnung k578 → k892. Inhalt unverändert.
