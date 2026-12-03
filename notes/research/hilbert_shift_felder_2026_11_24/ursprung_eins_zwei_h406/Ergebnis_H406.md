# H406 · Haben die Gewichte L : R = 1 : 2 in der Ladung Q und im Erzeuger G einen gemeinsamen Ursprung? Ergebnis

03.12.2026. Die Vorab-Notiz `Vorab_H406.md` (199f509) wurde vor der Rechnung committet.

Dateien:
- Katalog: `k634_katalog.md`, mit Tabelle D in 13 Zeilen.
- Rechnung: `k634_test_h406.py` → `k634_out.txt`.
- Wolfram-Gegenprobe: `k634b_gegenprobe.wl` → `k634b_out.txt`. Rückgabewert Null, nur Lint-Warnungen des Evaluators.

Python und Wolfram stimmen in allen gemeinsamen Größen überein. Qiskit kam nicht zum Einsatz.

## Urteil: trägt

Beide Teile des Vorab-Kriteriums sind erfüllt: (i) und (ii)(b).

- **(i) Der Betrag hat einen gemeinsamen Ursprung (nicht blind, exakt).**
  - Auf span{1, e} gilt L = R, auf e^⊥ gilt L = −R.
  - Für Q verlangt das Ladungsspektrum 0, ⅓, ⅔, 1 mit den Dimensionen 1, 3, 3, 1 genau |α + β| = 3 und |α − β| = 1. Das ergibt α : β ∈ {1 : 2, 2 : 1}.
  - Für G gibt die Aufspaltung Kern : Richtungen = 3 : 1 dieselben zwei Geraden. Mit dem Vorzeichen −3 : +1 aus H267 bleibt nur β = 2α.
  - Beide haben die Form ½·L(e)(1 + 2J_e). Das gilt exakt für e₇ auf 𝕆 und für e₈ auf 𝕊.
  - **Nachträglich, stärker als vorab erwartet:** Auf 𝕆 ist die Ladung selbst ein Operator vom Typ G. Mit G₈ := −½L(e₇) − R(e₇) gilt nach Schur auf dem Fock-Raum G₈ = −i(N − 3/2), also **Q(e₇) = ½ − (i/3)·G₈** (Rest 0, Wolfram exakt). Die Furey-Leiter α_a sind Eigenoperatoren von G₈. Die Ladung ist also auf 𝕆 dieselbe Konstruktion wie der Erzeuger G auf 𝕊, nur mit e₇ statt e₈. Das 1 : 2 hat in beiden denselben Ursprung.
- **(ii)(a) Keine Bestandskonstruktion verbindet die Hände (blind).**
  - Q entsteht aus der Furey-Leiter, also nur aus Linksmultiplikation (r34, V490:4752–4764). Die Form mit L und R aus r35.1(d) ist ein Fit dieses Q.
  - D_θ hat L-Symbole. Beide sind also L-gebunden, aber nicht durch dieselbe Konstruktion.
  - Es gibt keine Bestandsabbildung 𝕆 → 𝕊 mit e₇ → e₈. Die Einbettung erhält e₇. Ein Automorphismus scheidet aus, weil die Stabilisatoren von e₇ und e₈ verschiedene Dimension haben (8 gegen 14).
  - In r65 stehen Ladung (Q^L) und Familie (R_x) sogar auf verschiedenen Händen.
- **(ii)(b) Kein Ergebnis hängt an der relativen Hand (blind).** Damit ist das Kriterium erfüllt.
  - Q(e₈), auf dem die relative Hand aus H405 beruhte, wird außerhalb von H334/H405 nirgends benutzt. Die Berichtigung v5-r04.26 sagt selbst, dass Q(e₈) nicht der Ladungsoperator des Bestands ist.
  - Mit der Bestandsladung Q(e₇) hängt kein Ergebnis an der relativen Hand zu D_θ. Die Anomalie-Auswahl hängt nur an Q und J. Spiegelt man nur D_θ, ändert sich nichts.
  - Q(e₇) als Operator auf 𝕊 hat keine Identität mit G ([Q(e₇)_𝕊, G] ≠ 0).
  - Die Ladung auf 𝕊, Q_* = Q^L_{e₈} (r13.1, r65), lässt den Typ L oder R ausdrücklich offen: „No criterion of H162 separates the types“. Auch dort benutzt also kein Ergebnis die Hand.

Die relative Hand, die nach H405 S5 tragen sollte, ist damit eine Eigenschaft der Erkundungsgröße Q(e₈). Ein Ergebnis braucht sie nicht. Nach dem Vorab-Kriterium entfällt S5, und **die Zahl der strukturellen Setzungen sinkt von 10 auf 9**.

## Hergeleitet / gesetzt / nachträglich
- **Hergeleitet:**
  - Der Betrag 1 : 2 folgt in Q und G aus der Aufspaltung 3 : 1 zwischen span{1, e} und e^⊥ mit dem Gewicht ½ (H288).
  - Auf 𝕆 gilt Q(e₇) = ½ − (i/3)·G₈.
  - Weder Q(e₈) noch Q(e₇) noch Q_* trägt ein Ergebnis, das an der relativen Hand zu D_θ hängt.
  - Die absolute Hand ist Konvention (H405).
- **Gesetzt:** nichts Neues.
  - Offen im Bestand bleibt der Typ L oder R von Q_* auf 𝕊 (r65). Das ist eine unentschiedene, aber unbenutzte Wahl und kein Eintrag.
  - Braucht ein späteres Ergebnis diesen Typ, kehrt sie als Eintrag zurück.
- **Nachträglich:**
  - Die Ladung ist auf 𝕆 der G-Operator zu e₇. Damit gibt es eine Brücke zwischen Ladung und Zeit-Erzeuger: Q − ½ ist (i/3) mal ein „G“, auf 𝕆 mit e₇ und auf 𝕊 mit e₈.
  - Der Bestand nutzt diese Brücke bisher nicht. Eine Abbildung e₇ → e₈ fehlt.
  - Die Spiegelleiter aus R allein gibt Q′_Kc und das Verhältnis 2 : 1. Ob die L-Bindung der Furey-Leiter eine eigene Wahl ist, bleibt offen. Nach (ii)(b) ist sie ohne Folgen.

## Seed-Liste
**Gesunken: 7 Zahlen, 2 Bits, 9 strukturelle Setzungen** (vorher 10).
- S5 entfällt. Seine Nummer bleibt stehen, mit dem Vermerk „entfallen (H406): G = Erzeuger von D_θ hergeleitet (H345), absolute Hand Konvention (H405), keine relative Hand zur Ladung von einem Ergebnis benutzt (H406)“.

## Grenzen
- Der Katalog stützt sich auf grep über Quellen, Notizen, Lean, Wiki und Paper. Nicht jede Fundstelle ist im Kontext neu gelesen.
- **Q_*:** Für Q_* auf 𝕊 ist „kein Ergebnis hängt an der Hand“ aus r65.4 übernommen („no criterion separates the types“) und hier nicht neu gerechnet.
- **Unteralgebren:** Die Suche nach Unteralgebren durch e₈ umfasst nur Paare von Basiseinheiten, und Aut(𝕊) = G₂ × S₃ ist als Standard angenommen.
- **Abgrenzung (b):** Das Urteil hängt an der vorab festgelegten Abgrenzung (b): Eine relative Hand, die kein Ergebnis benutzt, ist kein Eintrag. Wer sie trotzdem zählen will, kommt auf „trägt teilweise“, und die Zahl bleibt bei 10.

## Weggabel (für den Autor)
(a) **Runde v5-r12 bauen (Empfehlung):** Erkundung Seed-Liste, H404, H405 und H406 kommen in den Companion, mit Artikeln und Wiki. Die Seed-Liste ist in drei Tests von 11 auf 9 Setzungen gesunken. Das ist ein guter Stand zum Festschreiben.
(b) **Die Brücke Q = ½ − (i/3)·G weiterführen:** Prüfen, ob eine Abbildung e₇ → e₈ im Turm (HS(3) → HS(4)) Ladung und Zeit-Erzeuger verbindet. Das wäre ein Kandidat, um S8 (ℂ-lineares Wörterbuch: ein i für Phase und Algebra) anzugreifen.
(c) **Nächster Seed-Eintrag nach demselben Muster,** etwa S10 gegen S2/Z1 oder S3/S11 am Rand b = 0 (Katalog V4, V5).
