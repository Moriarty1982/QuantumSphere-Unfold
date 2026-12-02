# Ergebnis H355 (k583): Die 2 der Zählregel ist ausgezeichnet und trägt ½ und 3; als die 2 der Wand ist sie nicht erkannt

**Datum:** 2026-12-02. **Vorab:** `Vorab_H355_Gewicht_Zwei.md` (Commit 14f087ad, vor der Rechnung).
**Urteil: trägt teilweise** (K1 und K3 erfüllt, K2 nicht; wie erwartet). **K1 war nicht blind** (von Hand hergeleitet, hier
nachgeprüft); blind waren Teil B und der Katalog in Teil C bis auf eine Zeile. OP1 bleibt offen, das Register bleibt beim Zählpostulat.

## Werkzeuge und Prüfungen
- `k583_test_h355.py` → `k583_out.txt` (Python: sympy für Teil A, mpmath mit 30 Stellen für B und C, Qiskit `quantum_info` für Teil D).
  Keine Warnungen. Eine erste Fassung brach in Teil B1 ab, weil der Wurzelsucher bei „Basis 4, Gewicht 2“ nicht konvergierte (dort ist
  γ_s = 1 und es gibt keine Tiefe); die abgelegte Fassung sucht die Wurzel erst mit Bisektion. Bis dahin gedruckte Zahlen blieben gleich.
- `k583b_gegenprobe.wl` → `k583b_out.txt` (Wolfram Language, symbolisch für Teil A, 30 Stellen sonst; Teil D ohne Qiskit nachgerechnet).
  Alle Zahlen stimmen. Eine Zeile der Gegenprobe war von Hand falsch eingesetzt und wurde berichtigt (in der Ausgabedatei vermerkt).
- HDL-Vergleich nicht einschlägig.

## Antworten auf die Fragen des Autors

**1. Ist es derselbe Faktor 2?** Ja. Das Zählpostulat (r67.P) benutzt zwei Zählformeln:
T zählt nur Spin ½: 2·exp(−2π γ_T·√3/2) = 1; M zählt alle Spins: Σ_j 2·exp(−2π γ_M √(j(j+1))) = 1. In beiden steht vorn die 2 für die
zwei äußersten Zustände m = ±j. Zusammen: Σ_k 2·2^(−γ_L c_k) = 1. Die 2 kommt in der Formel zweimal vor (als Gewicht und als Basis),
es ist aber eine Setzung: „zwei Zustände je Spin, in M und in T“.

**2. Zeichnet etwas im Bestand die 2 aus? (K1 erfüllt, exakt.)**
- Glatte Fläche, Gewicht w in M, u Zustände in T: Die Summe ist w q²/(1 − q) mit q = u^(−γ/2). Der Hopf-Wert (γ = 2) verlangt
  w = u(u − 1). Zählen M und T den Spin ½ gleich (w = u), bleibt 1/(u − 1) = 1, also **w = 2** als einzige Lösung.
- Überlapp-Schließung (r67.3) mit Gewicht w: w β²/(1 − β²) = 1 gibt β² = 1/(1 + w); der Hopf-Wert β² = ⅓ verlangt **w = 2**.
- Folge für die Zahlen der Wand: γ = 2 gibt das Portgewicht ½ = 1/γ und die 3 = γ + 1, also artanh ½ = ½ ln 3. **Die 2, das ½ und die
  3 sind eine Zahl.** Das ½ ist dasselbe, das H288 als Gewicht des Spin-Lifts G = −L(e₈)(½ + J) fand.

**3. Ist es die 2 der Wand (K = 2)? (K2 nicht erfüllt, 0 von 3 Punkten.)** Koppelt man die Verdrehung der Wand an das Gewicht
(K = w, u² = 1 − w²/4), so liegen Zählregel und Wand bei w = 3/2 um 0,337 auseinander; bei w = 3 und 4 gibt die Wand keine Zahl
zwischen 0 und 1 (1,09 und −9,05). Die Steigung des Abstands bei 2 ist −0,569, kaum anders als ohne Kopplung (−0,514). Die beiden
Zweien bewegen sich nicht gemeinsam. Das bestätigt H285 D3: Die Zählsumme enthält keine Größe für K.

Wo die 2 sitzt (B1): In allen drei Varianten geht der Abstand nahe 2 durch null (Gewicht und Basis zusammen 2,000194; nur Gewicht
1,999625; nur Basis 2,000128). Gewicht und Basis wirken dabei gegenläufig (Steigungen +0,266 und −0,779, zusammen −0,514). Das ist
dreimal dieselbe Nähe aus H271 und kein neuer Befund.

**4. Zwei Helizitäten, Teilchen und Antiteilchen (K3 erfüllt).**

| Zählung | β (Casimir, Regel des Bestands) | im Fenster der W-Masse | β (glatt) |
|---|---|---|---|
| Z1 Gewicht 2 für jeden Spin (Bestand) | 0,549406 | ja | 0,577350 (Hopf) |
| Z2 Gewicht 2j + 1 (massiv) | 0,604468 | nein | 0,632831 |
| Z3 Gewicht 4 (Helizitäten mal Teilchen/Antiteilchen) | 0,663965 | nein | 0,679340 |
| Z4 Gewicht 4, Basis 4 | 0,355018 | nein | 0,389192 |
| Z5 Gewicht 1 (eine Helizität) | 0,344031 | nein | 0,403297 |
| Z6 halbzahlige Spins 2j + 1, ganzzahlige 2 | 0,578805 | nein | 0,608100 |
| Z7 halbzahlige Spins 2, ganzzahlige 2j + 1 | 0,587006 | nein | 0,614916 |

Nur „genau zwei Zustände für jeden Spin“ passt. Das ist die Zählung eines masselosen Zustands (zwei Helizitäten ±j, unabhängig von j);
ein massiver Zustand hätte 2j + 1. Eine zusätzliche Verdopplung durch Antiteilchen passt nicht.

**Teil D (Qiskit, nicht blind).** Unter den J_z-Eigenzuständen von 2j symmetrisierten Qubits (Lesart C aus r66/r67.3) sind für
2j = 1 bis 6 genau die zwei äußersten Produktzustände; alle anderen sind verschränkt. „Gewicht 2 für jeden Spin“ ist in dieser Lesart
die Zahl der unverschränkten Zustände längs der Achse.

## Urteil nach den festen Kriterien
- K1 (Hopf-Wert zeichnet 2 aus): erfüllt, exakt, auf beiden Wegen.
- K2 (die 2 der Wand): nicht erfüllt.
- K3 (Katalog): erfüllt, nur Z1 im Fenster.
- **Trägt teilweise.**

## Hergeleitet, gesetzt, nachträglich

| Größe | Status |
|---|---|
| w = u(u − 1) für den Hopf-Wert; w = 2 bei w = u; β² = 1/(1 + w) in der Überlapp-Schließung | **hergeleitet** (symbolisch, zwei Werkzeuge) |
| ½ = 1/γ und 3 = γ + 1 als Folgen von γ = 2 | **hergeleitet** im glatten Paket |
| Zahlen des Katalogs Z1 bis Z7; Abstände in B1 und B2 | **hergeleitet** (zwei Werkzeuge) |
| genau zwei Produktzustände je Spin | hergeleitet (Lehrbuch, nachgeprüft) |
| Hopf-Wert als Ziel; „M und T zählen Spin ½ gleich“; glatte Fläche | **gesetzt** (Voraussetzungen von K1) |
| Casimir-Fläche im Register; s = 0 an der Wand zu M | Postulat bzw. Setzung, unverändert |
| „Gewicht 2 = zwei Helizitäten eines masselosen Zustands“ | **Lesart**, nicht hergeleitet |
| dass nur Z1 im Fenster liegt | Vergleich mit dem Fenster, **nachträglich** (Fenster selbst nachträglich) |

## Was das heißt
- Die Vermutung des Autors trifft zu: 2, ½ und 3 der Wand-Lesart hängen an der einen 2 der Zählregel. Im glatten Paket bleibt damit
  statt drei Zahlen eine Setzung („zwei Zustände je Spin“), und diese folgt aus dem Hopf-Wert, wenn M und T den Spin ½ gleich zählen.
- Für das Register (Casimir-Fläche) bleibt C1 ein Postulat. Gestützt wird die 2 dort nur dadurch, dass keine andere Zählung des
  Katalogs im Fenster liegt.
- Die 2 der Zählregel und K = 2 der Wand sind im Bestand zwei verschiedene Zweien: Die eine zählt Zustände, die andere ist die
  Verdrehung mit u² = 0. Ein gemeinsamer Ursprung ist nicht gezeigt.

## Weggabel (für den Autor)
1. **Prüfen, ob die zwei gezählten Zustände m = ±j die beiden Null-Richtungen n± der Wand sind (Empfehlung).** In H312 sind n₊ und n₋
   die zwei gegenläufigen Felder mit s = 0, und einseitig heißt null. Wären die gezählten Zustände genau diese, dann wären „Gewicht 2“
   und „s = 0 an der Wand“ eine Setzung statt zwei. Das ist ein klar umrissener Test (Wandalgebra auf dem symmetrischen Raum von
   2j Qubits, Eigenwerte von ad_e auf den Zuständen m).
2. Strang anhalten: Die Setzungen sind benannt, das Register ändert sich nicht.
3. Die Voraussetzung „M und T zählen Spin ½ gleich“ aus dem Bestand begründen (Tausch J der Frames).

## Festschreibung (unverändert, kein Nachjustieren)
Zählpostulat β = 0,5494056, m_W = 80,3615 GeV (Register). Lorentz-Lesart β = ½ ln 3, m_W = 80,3572 GeV (Alternativlesart).

## Folge
Register bleibt beim Zählpostulat. OP1 bleibt offen. Keine Companion-Runde aus diesem Thread.

## Vergeben
H355, k583, k583b. Nächste freie Nummern: H356, k584 (vor Vergabe gegen `main` und offene Zweige prüfen).
