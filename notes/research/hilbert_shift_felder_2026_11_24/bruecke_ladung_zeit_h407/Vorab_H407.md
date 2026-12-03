# H407 · Verbindet der Turm die Ladung und den Zeit-Erzeuger so, dass das ℂ-lineare Wörterbuch (S8) folgt? Vorab

03.12.2026, vor jeder Rechnung festgeschrieben. Auftrag: Marc, Karte „Brücke Q = ½ − (i/3)·G prüfen“ (nach Runde v5-r12).
Hypothese, Kriterium und Urteil schreibt das starke Modell. Katalog, Rechnung und Gegenprobe macht das kleine Modell.

## Ausgangslage
- **H406 (nachträglich):** Auf 𝕆 ist die Ladung ein Operator vom Typ G.
  - Mit G₃ := −½L(e₇) − R(e₇) gilt auf dem Fock-Raum G₃ = −i(N − 3/2), also Q(e₇) = ½ − (i/3)·G₃.
  - Die Furey-Leiter α_a sind Eigenoperatoren von ad G₃.
  - G₃ ist der Verflechter der Paare (e_a, e_a e₇), so wie G = G₄ := −½L(e₈) − R(e₈) der Verflechter der Verdopplung 𝕊 = 𝕆 ⊕ 𝕆e₈ ist.
  - Eine Bestandsabbildung 𝕆 → 𝕊 mit e₇ → e₈ fehlt. Die Einbettung erhält e₇, und ein Automorphismus scheidet aus.
- **S8 (ℂ-lineares Wörterbuch, H295):** Das i der Brannen-Phase ist das i der Flavor-Algebra.
  - Auf den Richtungen gilt L(e₈) = 2G = −R(e₈).
  - Mit I = ±2G für beide ist σ = ℓ.
  - Die gemischte Paarung (Phase mit I, Algebra mit −I) dreht σ. Sie entspricht einem antilinearen Wörterbuch.
- **Zwei i im Bestand (H343, H404):**
  - das äußere, abstrakte i der Ladung;
  - die Zeit-Einheit I = sign(c)·R(e₈) = −sign(c)·G/|G| in 𝕊.
  - Die Gleichsetzung „Ladungs-i = I als Operator auf 𝕊“ trägt der Bestand nicht (H343).
- **Ladung auf 𝕊 (r13.1, r65):**
  - Q^L_u = P₀(½ − (i/2)L_u)P₀ + ⅔P₃ + ⅓P₃̄ und ebenso Q^R_u, für u ∈ Im H_n, H_n = span(1, e₇, e₈, e₁₅).
  - Q_* = Q^L_{e₈}.
  - Spektrum 0 (2), ⅓ (6), ⅔ (6), 1 (2).
  - Der Typ L oder R bleibt offen und unbenutzt (r65.4, H406).

## Vorab-Analyse (nicht blind)
- ½ − (i/3)·G hat auf ℂ ⊗ 𝕊 das Spektrum 0 (1), ⅓ (7), ⅔ (7), 1 (1): Kern ±3i/2, Richtungen je 7 mal ±i/2.
  - Das ist nicht das Spektrum von Q_*, also gibt es **keine direkte Identität Q_* = ½ − (i/3)·G**.
  - Auch Q(e₈) = ½ − (i/3)·G ist nach v5-r04.26 nicht die Bestandsladung.
  - Die Brücke kann auf 𝕊 also nur sektorweise oder über eine Turm-Regel bestehen, nicht als Gleichheit.
- **Was die Brücke für S8 leisten müsste:**
  - Die Brannen-Phase ist eine komplexe Phase. Ihr i ist das äußere i.
  - Die Flavor-Algebra benutzt 2G.
  - Vertauscht eine Bestandsladung mit G und ist G auf jedem Ladungssektor ein festes Vielfaches des äußeren i, dann ist auf diesem Sektor das äußere i gleich ± dem Operator 2G, mit einem Vorzeichen, das die Ladung festlegt.
  - Liegen Phase und Flavor-Algebra auf demselben Sektor, wäre das Wörterbuch damit ℂ-linear, ohne eigene Wahl.
  - Die gemischte Paarung entspräche dann dem Lesen auf dem konjugierten Sektor (Q → 1 − Q, Ladungskonjugation).

## Hypothese
Der Turm trägt eine Regel, die das äußere i der Ladung an die Algebra-Einheit G bindet. Dafür müssen drei Dinge gelten:
- (i) **Turm-Regel:** Der Verflechter einer Verdopplungsstufe A_n = A_{n−1} ⊕ A_{n−1}u hat in Dimension 8 und 16 die eindeutige Form G_u = −½L(u) − R(u) (H288).
  - Auf 𝕆 ist e₇ eine solche Verdopplungseinheit, verträglich mit dem Bestandsturm ℍ′ ⊂ 𝕆 ⊂ 𝕊.
  - Q(e₇) = ½ − (i/3)·G_{e₇} ist dann „Ladung = Erzeuger der Stufe 3“, G = G_{e₈} ist „Zeit = Erzeuger der Stufe 4“.
- (ii) **Sektorweise Bindung auf 𝕊:** Eine Bestandsladung auf 𝕊 (Q_*, Q^L_u oder Q^R_u mit u ∈ Im H_n, oder eine Turm-Fortsetzung von Q(e₇)) vertauscht mit G. Auf jedem ihrer Ladungssektoren, mindestens auf denen, die die Brannen-Felder und Kantenströme tragen (Richtungen, H293/H295), ist G ein festes Vielfaches des äußeren i.
- (iii) **Kein Spielraum:** Damit sind die Phase der Brannen-Felder und das Flavor-i auf demselben Sektor durch die Ladung gebunden. Die gemischte Paarung verlangt einen Schritt, den der Bestand ausschließt, etwa das Lesen eines Feldes auf dem konjugierten Sektor bei festgehaltenem Ladungstyp.

## Vorwissen geprüft
- H406 (`ursprung_eins_zwei_h406/`, Katalog k634 B3 Punkt 4: G₃, Schur, Partner-Reihenfolge ↔ i → −i).
- H405 (relative Hand, K-Spiegelung), H404 (Polar-Einheit I = sign(c)R(e₈), zwei i).
- H343 (Ladungs-i ≠ I als Operator auf 𝕊), H342 (Wörterbücher), H295/H293 (S8, σ = ℓ, Kantenströme, L(e₈) = 2G auf Richtungen).
- H288 (Gewicht ½ eindeutig ab Dimension 8; in Dimension 4 zweites Gewicht frei), H267 (−3 : 1), H345 (G Erzeuger von D_θ).
- r13.1 (V4100:1655 ff.), r65.1–r65.4 (V4100:8672–8735; Q^L_u, Q^R_u, H_n, P₀/P₃/P₃̄, Typ offen).
- r34/r35 (V490:4752 ff., 4885; Furey-Leiter, Fit von Q).
- v5-r04.26 (Q(e₈) ist nicht die Bestandsladung).
- k253 (`../hs4/` bzw. `k253_cayley_dickson_turm.py`, Feldregel und Ableitungsalgebra im Turm), k452 (Turm als Folge von Wänden, Vorzeichen g = ℓ² je Wand).
- H138–H148 (drei Oktonion-Kopien), H239/H240 (Nullteiler).

## Test
- **A (Turm-Regel, teilweise nicht blind, exakt):**
  - Für ℍ ⊂ 𝕆 (mit e₇ als Verdopplungseinheit, ℍ′ ⊥ e₇ eine Quaternion-Teilalgebra) und für 𝕆 ⊂ 𝕊 (Einheit e₈) die Verflechter-Gleichung [X, L(x)] = L(x·u) für x ∈ Im A_{n−1}, [X, L(u)] = 0 lösen: im Ansatz span{L(u), R(u)} und im vollen Raum der Operatoren (Dimension der Lösungsmenge, antisymmetrische Lösungen).
  - Prüfen, ob e₇ mit dem Bestandsturm (Basis aus k253 bzw. der Bestandseinbettung 𝕆₀ ⊂ 𝕊) eine Verdopplungseinheit ist, und für welche ℍ′.
  - Bestätigen: Q(e₇) = ½ − (i/3)·G_{e₇} auf ℂ ⊗ 𝕆; in Dimension 4 ist die Lösung nicht eindeutig.
- **B (blind, Katalog):**
  - Wo legt der Bestand das i der Brannen-Phase fest, und wo das i der Flavor-Algebra (H264–H267, H293, H295, H325)? Ist eines davon über die Ladung oder das äußere i definiert?
  - Liest der Bestand die Brannen-Felder und Kantenströme auf einem bestimmten Ladungssektor (Ladung der geladenen Leptonen, Im-Sektor c = 1), oder ohne Bezug auf eine Ladung?
  - Gibt es eine Bestandsabbildung, die Operatoren von 𝕆 auf 𝕊 hebt (Cayley-Dickson-Hebung, Kopien ψ, Einbettung) und dabei G_{e₇} auf G_{e₈} oder Q(e₇) auf eine Ladung auf 𝕊 abbildet?
- **C (blind, rechnend):**
  - [Q, G] für Q ∈ {Q_*, Q^L_u, Q^R_u: u ∈ {e₇, e₈, e₁₅} und Stichproben u ∈ Im H_n} sowie für die Kopienladungen ψ^k Q(e₇) ψ^{−k} (H140). Ebenso für G gespiegelt (KGK).
  - Für jede vertauschende Ladung die Eigenwerte von G auf jedem Ladungssektor: Ist G dort ein festes Vielfaches des äußeren i? Gesondert auf den Richtungen und auf den Sektoren, die die Generationsfelder und Kantenströme aus H293/H295 tragen.
  - Die Kantenströme K_a und die Generationsfelder U_k aus H295 (Lage N und G) auf die Ladungssektoren projizieren. Liegen Phase (exp(δI)) und Flavor-i auf demselben Sektor? Ändert sich σ, wenn man auf den konjugierten Sektor wechselt, und ist das genau die gemischte Paarung?
  - Turm-Hebung: Die natürliche Hebung von G_{e₇} (𝕆₀) nach 𝕊 (Wirkung auf 𝕆₀ ⊕ 𝕆₀e₈ nach der Cayley-Dickson-Regel) bilden und prüfen, ob sie mit G vertauscht, ob ½ − (i/3)·Hebung eine der Bestandsladungen ist und ob sie G sektorweise festlegt.
- **D:** Tabelle Weg × (Ladung vertauscht mit G? | G je Sektor festes Vielfaches von i? | Phase und Flavor-i auf demselben Sektor? | gemischte Paarung ausgeschlossen durch? | gesetzt oder hergeleitet).

## Kriterium
- **trägt:** (i) gilt, und es gibt eine Bestandsladung auf 𝕊 oder eine Bestands-Turmhebung von Q(e₇), für die (ii) und (iii) gelten, ohne neue Setzung.
  - Dann folgt das ℂ-lineare Wörterbuch aus Ladung und G.
  - S8 entfällt, und die Zahl sinkt von 9 auf 8.
- **trägt teilweise:** Die sektorweise Bindung (ii) gilt, aber das Vorzeichen hängt daran, auf welchem Ladungssektor (Q oder 1 − Q) Phase und Algebra gelesen werden, und der Bestand legt das nicht fest.
  - Dann ist S8 umbenannt in „Phase und Flavor-Algebra werden auf demselben Ladungssektor gelesen“, und die Zahl bleibt 9.
  - Ebenso, wenn (i) nur als formale Turm-Regel gilt und keine Bestandsladung auf 𝕊 sie fortsetzt.
- **widerlegt:** Keine Bestandsladung auf 𝕊 (und keine Turmhebung von Q(e₇)) vertauscht mit G, oder auf den Sektoren der Brannen-Felder und Kantenströme ist G kein festes Vielfaches des äußeren i.
  - Dann besteht die Brücke nur auf 𝕆.
  - S8 bleibt, die Zahl bleibt 9.

## Seed-Liste
Senken könnte der Test S8 (ℂ-lineares Wörterbuch): bei „trägt“ 7 Zahlen, 2 Bits, 8 Setzungen. Für Konventionen und Axiome gilt die Abgrenzung aus H404 und H405 unverändert. Eine Wahl, die kein Ergebnis benutzt, ist kein Eintrag (H406).

## Werkzeuge
- Katalog `k635_katalog.md`.
- Python `k635_test_h407.py` → `k635_out.txt`. Bausteine aus `../ursprung_eins_zwei_h406/k634_test_h406.py`, `../hand_konvention_h405/k633_test_h405.py` und `../lage_vertraeglich_h295/k512_test_h295.py`.
- Wolfram-Gegenprobe `k635b_gegenprobe.wl` → `k635b_out.txt`.
- Kein Qiskit: keine Schaltung, nur exakte Lineare Algebra.
