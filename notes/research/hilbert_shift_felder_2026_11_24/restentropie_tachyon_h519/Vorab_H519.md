# Vorab-Notiz H519: Zählt eine der beiden Zählungen die Restentropie im Tachyon-Sektor?

**07.12.2026, vor der Rechnung festgeschrieben.** Auftrag: Marc, „moment zählen die eine evtl. die restentropie im tachyon sektor?“
(07.12.2026, 01:10 UTC), im Anschluss an H518 (PR #832) und die Literatur-Notiz (PR #831). Nummern gegen `origin/main` und offene Zweige
geprüft: H519 und k750 frei (einziger weiterer Zweig `claude/project-thread-co2g5b` ist alt und in main enthalten).
Hauptrechnung `k750_restentropie.py` (Python, mpmath), Ausgabe `k750_out.txt`; Gegenprobe `k750b_gegenprobe.wl` (Wolfram), Ausgabe `k750b_out.txt`.
Werkzeugwahl: Zustandssummen einer Leiter mit einer Unbekannten und ihre Grenzwerte; Python für die Zahlen, Wolfram für die exakten
Grenzwerte (Limit x → ∞) und die unabhängige Nullstellensuche. Qiskit ist nicht geeignet (keine Schaltung, keine Messsimulation).

## Hintergrund
γ_L = γ_M/γ_T = 1,8646998 mit γ_M = 0,237533 (Zählregel S2 = Domagala–Lewandowski/Meissner: Gewicht 2, Fläche a(j) = √(j(j+1)), alle Spins)
und γ_T = ln 2/(π√3) = 0,127384 (ABCK: nur j = ½, Gewicht 2; im Bestand die „T-Regel“). Die T-Regel hat keinen datenfreien Grund
(`op1_t_rule_2026_11_18/`), die Literatur hält ABCK für eine Unterzählung, und H518 hat gezeigt, dass keine zulässige Zählung sie ersetzt.
Marcs Idee: ABCK (oder die Differenz DL − ABCK) ist keine konkurrierende Zählung, sondern die **Restentropie** (Entropie, die übrig
bleibt, wenn die Anregungen eingefroren sind), und sie gehört zum Tachyon-Sektor (Dual-Frame T, jenseits des Lichtpunkts P).

Schreibweise: x = 2πγ, Zustandssumme der Leiter Z(x) = Σ_j 2·e^{−x a(j)}, Besetzung p_j = 2e^{−x a(j)}/Z, mittlere Fläche ⟨a⟩,
Entropie je Punktierung s(x) = ln Z + x⟨a⟩, Entropie je Fläche σ(x) = s/⟨a⟩. Die Zählgleichung S2 ist Z(x_M) = 1, also σ(x_M) = x_M.

## Vorwissen geprüft
- `v4_10_0_r09/Erkundung_Zaehlregel_Prinzip.md` (P2) und `v4_10_0_r10/Erkundung_Bruecke_P2_Unruh.md`: Die Lesart „T sitzt am Boden und
  erreicht nur die kleinste Anregung“ gab es schon (Grund G1 der T-Regel). Sie **trägt in der damaligen Form nicht**: Über das lokale erste
  Gesetz und die Unruh-Temperatur zählen M und T gleich; die Tachyon-Abbildung vertauscht mit dem Boost und lässt das Vakuum fest. Nötig
  wäre „ein T-Zustand, der bezüglich des Boosts nicht thermisch ist (etwa Temperatur null)“. H519 ist genau diese Stelle, neu gefasst
  als Restentropie. Neu gegenüber r10 sind die Register-Temperatur aus H297 und die Zerlegung der Entropie.
- `op1_t_rule_2026_11_18/`: fünf Gründe für die T-Regel, keiner datenfrei; die Dimensionsleiter ist für T im Kreis.
- `op1_entropy_count_2026_11_17/`: aus dem Registerzustand folgt für R eine Zählung von 1 je Spin, für P alle 2j + 1; für M folgt
  „2 je Spin“ nicht (effektive Zahl 2,40 bzw. Beteiligung 1,865).
- H297/r83 und H518 (K3): Alle Frames sind in derselben Achse b_S diagonal, Gewichte R 1 : 0, M 0,768 : 0,232, P ½ : ½, T 0,232 : 0,768.
- H121: J_B lässt jedes Spektrum fest. H472: M und T lesen bei jedem Gewicht w dieselbe Fläche. Ein eigenes T-Spektrum ist damit ausgeschlossen;
  H519 setzt deshalb am **Zustand** (Temperatur der Leiter) an, nicht am Spektrum.
- H358: Der erste Term der Zählregel ist p_½ = 2^(1−γ_L) = 0,5492; kein schiefer erster Stoß. H494: Selbstbezug bekannt seit H166a.
- H474: Die 2 in „2 je Spin“ ist das Paar aus S6-Mode und J_B-Partner (hergeleitet); gesetzt bleibt „M zählt nur den Kern“.
- H361: Der Turm trägt Spins nur bis 3.
- H480 Teil E (k711): Tachyon am Horizont, nur Erkundung, keine Zählung. Stichworte „Restentropie“, „dritter Hauptsatz“ und
  „Nullpunkt-Entropie“ kommen im Repo nicht vor; „negative Temperatur“ nur in OP5-Notizen ohne Bezug zur Zählung.
- Zurückgestellte Ideen I1–I6: keine berührt die Restentropie.

## Hypothese H519
Die ABCK-Zahl γ_T ist die Restentropie je Fläche der S2-Leiter (Grenzwert x → ∞), und der Bestand ordnet diesen Grenzwert dem Dual-Frame T
zu, ohne dass „T zählt nur j = ½“ eigens gesetzt werden muss. Variante: Nicht ABCK, sondern die Differenz DL − ABCK ist eine eigene
Entropie (Leiter ohne Grundstufe oder Anteil der Anregungen).

## Kriterien
- **K1 (Identität, nicht blind):** lim_{x→∞} σ(x) = ln 2/a(½) = 2πγ_T, also γ_L = σ(x_M)/σ(∞); dazu die Zerlegung
  s = ln 2 + H(p_j) (Paar-Entropie + Leiter-Entropie). Steht analytisch fest; wird exakt (Wolfram) und numerisch bestätigt.
- **K2 (Zuordnung, entscheidend):** Eine Bestandsgröße ordnet T den eingefrorenen Zustand der Leiter zu. Geprüft werden vier Wörterbücher:
  (a) Register-Temperatur aus den Gewichten der Achse b_S (H297): p₋/p₊ = e^{−Δ/Θ}; welcher Frame liegt bei Θ = 0?
  (b) Bündel-Modell aus `op1_entropy_count` mit dem Register von T: effektive Zustandszahl je Punktierung (Shannon, Beteiligung) für T gegen M.
  (c) Modularfluss/Unruh (r10): unverändert übernommen, keine neue Rechnung.
  (d) Temperatur-Umkehr auf der Leiter (x ↦ −x) mit dem Abschnitt j ≤ 3 des Turms (H361): Gibt es eine Zählung, und welche Stufe bleibt?
  K2 ist erfüllt, wenn mindestens ein Wörterbuch T (und nicht R, M oder P) auf x → ∞ der Leiter abbildet, ohne neue Setzung.
- **K3 (Zahlen, blind bis auf Überschlag):** Fenster: relative Abweichung ≤ 8,5·10⁻⁴ (entspricht |Δβ| ≤ 3,5·10⁻⁴ über γ_L).
  (a) γ_exc aus 1 = Σ_{j≥1} 2e^{−2πγ a(j)} gegen γ_M − γ_T = 0,110149 und gegen γ_T.
  (b) Anteile am Zählpunkt x_M: ln 2/s, H(p_j)/s, p_½, Flächenanteil der Grundstufe p_½ a(½)/⟨a⟩, gegen die feste Zielliste
      {1/γ_L, 1 − 1/γ_L, β_sym, β_sym², 1/(1 + β_sym²), β_sym²/(1 + β_sym²)}.
  (c) Tachyon-Abbildung der Fläche (a ↦ i·a): kleinster Abstand |Z(ε + i y) − 1| für ε → 0⁺ auf y ∈ (0, 4π); eine reelle Lösung y und ihr
      Verhältnis zu x_M bzw. x_T gegen {γ_L, 1/γ_L, 1}.
  Look-elsewhere: (a) 2, (b) 4 × 6 = 24, (c) 3 Vergleiche, zusammen 29; Fensterbreite 1,7·10⁻³ relativ, Zufallserwartung rund 0,05 Treffer.
- **Urteil:** **trägt**, wenn K1 und K2 erfüllt sind (die T-Regel folgt dann aus S2 und dem Bestand). **Trägt teilweise**, wenn K1 gilt und
  K2 nur mit einer benannten neuen Setzung erfüllt ist, die schwächer ist als „nur j = ½“, oder wenn K3 einen Treffer mit Bestandsgrund hat.
  **Widerlegt (nur Umbenennung)**, wenn K1 gilt, aber alle Wörterbücher in K2 den eingefrorenen Zustand einem anderen Frame zuordnen oder
  T wie M zählen lassen, und K3 keinen Treffer hat.

## Was vorab feststeht (nicht blind)
- K1 ist eine Identität: Für x → ∞ bleibt nur die Grundstufe j = ½ mit zwei Zuständen, s → ln 2, ⟨a⟩ → √3/2.
- K2 (a): Aus den Gewichten 1 : 0 folgt Θ = 0 für R, nicht für T; T hat die Gewichte von M vertauscht, also Θ_T = −Θ_M. Die Erwartung ist,
  dass (a) gegen die Zuordnung spricht. (b) ist unter m ↦ −m symmetrisch, T sollte wie M zählen. (c) spricht nach r10 dagegen.
- K3: p_½ = 0,5492 ist bekannt (H358, kein Treffer im Fenster von β_sym: Abstand 2,4·10⁻⁴ absolut, 4,4·10⁻⁴ relativ; **liegt damit im
  hier gewählten Fenster**, ist aber kein neuer Befund und zählt nicht). Im Kopf überschlagen: γ_exc ≈ 0,17, ln 2/s ≈ 0,35, H/s ≈ 0,65;
  erwartet wird kein Treffer. Blind ist nur (c) und die genaue Lage von (a), (b).
- Erwartetes Urteil vor der Rechnung: widerlegt (nur Umbenennung), mit K1 als sauberer Umschreibung der T-Regel.

## Seed-Liste
Senken könnte der Test die gesetzte T-Regel hinter Z1 (β_sym hängt an S2 und an „T zählt nur j = ½“; die T-Regel hat keinen eigenen
Eintrag, sie steckt in Z1). Bei „trägt“ folgte β_sym aus S2 allein, Z1 fiele weg. Stand vorher: 6 Zahlen, 1 Bit, 8 Setzungen.

## Ergänzung vor der Rechnung (07.12.2026, 01:16 UTC): Abgrenzung zu H480 und Teil B (zwei Horizonte)

### Abgrenzung zum Vorwissen (Hinweis des Koordinators)
- H480 (PR #759): „eine Zählung liest die Außenseite, die andere die Innenseite des Horizonts“. Herleitung widerlegt (Inversion gibt
  Casimir ↔ glatt nur bei s = ±1), Darstellung trägt (Seitentausch κ, „Gewicht 2“ = Mode + Bild auf der anderen Seite). Teil E: Die
  Tachyon-Querung ist η ↦ η + iπ/2 = Tachyon-Abbildung = Viertelphase aus H472, T liest dabei **dieselbe Fläche**; dagegen stehen H412, H76,
  H436, H442. H481: „fest unter Seitentausch und Frame-Tausch“ wählt 2j + 1 Moden (β = 0,6045). H482: an der lichtartigen Wand ruhen genau
  zwei Enden je Spin. H47/r64: zwei Zählungen am selben Horizont (Definition von γ_L).
- **Was an H519 neu ist:** H480–H482 und H518 haben nach einer zweiten **Menge von Zuständen** (Seite, Frame, Basis) oder einem zweiten
  **Spektrum** gesucht. H519 lässt Zustände und Spektrum gleich (eine Leiter, S2) und fragt nach einem zweiten **thermischen Zustand**
  derselben Leiter: eingefroren (x → ∞) gegen den Zählpunkt (Z = 1). Neu sind die Register-Temperatur je Frame (K2 a), die Zerlegung
  s = ln 2 + H(p_j) und die Zahlen in K3. Nicht neu ist die Lesart „T am Boden“ (P2/G1, r09/r10); K2 (c) übernimmt deren Befund.
  Fällt K2, ist H519 ausdrücklich eine Umbenennung der T-Regel und wird so geführt.

### Teil B (Auftrag Marc 07.12.2026, 01:14 UTC, „ja“): Stehen die zwei Zählungen für zwei verschiedene Horizonte?
Frage: Kann das Verhältnis γ_L für zwei verschiedene Horizonte stehen, etwa Schwarzloch-Horizont (DL) gegen kosmischen
(de-Sitter-)Horizont (ABCK)? Bezug im Bestand: der de-Sitter-Augenblick des OP5-Originals (t = ½, H = 2/3, Ḣ = 0; Punkt 48 der Erkundung,
Runde v5-r34), der nur aus der Wahl der Anfangsdaten folgt.

**Vorwissen geprüft (Teil B):** Im Repo keine Zählung an einem kosmologischen Horizont (`lambda_drehrate_2026_11_24/`, r59 und
`op3_string_relaxation_backward` nennen den de-Sitter-Horizont nur als Skala). r10: Die Zählgleichung ist eine Unruh-Statistik, der Abstand
fällt heraus. Literatur (aus dem Gedächtnis, in der Ergebnis-Notiz zu belegen): Der Rahmen der isolierten Horizonte von Ashtekar, Baez,
Corichi, Krasnov gilt auch für kosmologische Horizonte, mit **demselben** γ; mit Λ > 0 hat die Chern–Simons-Theorie endliches Niveau k und
die Spins sind auf j ≤ k/2 beschränkt.

**Kriterien Teil B:**
- **KB1 (Struktur):** Der Bestand oder der Rahmen der isolierten Horizonte gibt für einen kosmologischen Horizont eine andere Zählregel als
  für einen Schwarzloch-Horizont, und zwar „nur j = ½“.
- **KB2 (Abschnitt, blind):** Zählung mit Spin-Abschnitt 1 = Σ_{j ≤ j_max} 2e^{−2πγ a(j)} für j_max = ½, 1, …, 10. j_max = ½ ist ABCK
  selbst (Identität, nicht blind). Treffer: γ_M/γ(j_max) im Fenster von γ_L (relativ 8,5·10⁻⁴) für ein j_max > ½, insbesondere für den
  Abschnitt des Turms j_max = 3 (H361). Dazu: Welches Niveau k bräuchte ein Horizont, damit nur j = ½ bleibt (k = 1), und welche Fläche
  hat er?
- **KB3 (Schwarzschild–de Sitter):** Für die Familie mit zwei Horizonten (Parameter μ = M/M_Nariai ∈ (0, 1)) werden die Werte μ bestimmt,
  bei denen A_c/A_b = γ_L bzw. T_b/T_c = γ_L gilt. Das zählt nur, wenn der Bestand μ festlegt; sonst heißt der Wert „rückwärts bestimmt“.
- **KB4 (de-Sitter-Augenblick, Zahlen):** Größen {H, 1/H, H², π/H² (Entropie A/4 in den Einheiten des Laufs)} mit H = 2/3 gegen
  {γ_L, x_M, x_T, γ_M, γ_T, β_sym} und deren Kehrwerte; 4 × 12 = 48 Vergleiche, Fenster relativ 8,5·10⁻⁴, Zufallserwartung rund 0,03.
  Vorab im Kopf gesehen: 1/H = 1,5 liegt 0,5 % neben x_M = 1,4925 (außerhalb des Fensters). Die Einheiten des OP5-Laufs und die der
  Zählgleichung sind nicht aufeinander abgebildet; ein Treffer wäre deshalb nur ein Hinweis.
- **Urteil Teil B:** trägt, wenn KB1 erfüllt ist; trägt teilweise, wenn KB2 für j_max = 3 trifft oder KB3 mit einem vom Bestand
  festgelegten μ; widerlegt sonst. Erwartung: widerlegt (derselbe Rahmen, dasselbe γ; Abschnitt j_max = 3 ändert γ nur um rund 0,5 %).

**Seed-Liste (Teil B):** wie Teil A; betroffen wäre die T-Regel hinter Z1.
