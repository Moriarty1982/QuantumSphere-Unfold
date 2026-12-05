# Ergebnis H483 · Für M und T derselbe Frame-Zustand gibt es nur bei P, genau zwei je Spin; es sind aber nicht die Kern-Moden von C1

Datum 05.12.2026. Vorab `Vorab_H483.md` (Commit cf1f4b8, vor der Rechnung, unverändert). Rechnung `k714_fixpunkt_p_h483.py` → `k714_out.txt`
(Python, sympy exakt und numpy, 5 s), Gegenprobe `k714b_gegenprobe.wl` → `k714b_out.txt` (Wolfram, exakt: K1, K3(a), (c), (d) bis k = 4, K4 bis
k = 6, K5, K6; alle gemeinsamen Zahlen gleich; K2 nur in Python). Hypothese, Kriterium, Vorwissen und Urteil: Fable. Rechnung und Gegenprobe:
Sonnet-Subagent.

## Urteil: trägt teilweise
K1 bis K3 sind erfüllt, K4 und K5 nicht. Exakt gilt: Der Frame-Tausch J_B wirkt auf der Leiter als t ↦ 1/t, und ein Frame-Zustand ist nur
bei t = ±1 (Lichtpunkt P) für M und T derselbe; das sind zwei je Spin. Diese zwei sind aber die Spiegel-Enden (x₀ ± x_e)^k und keine
Kern-Moden von C1, und der Bestand verlangt nicht „derselbe Zustand“ statt „als Paar getauscht“.

## Befunde
| Teil | Befund | Status |
|---|---|---|
| K1 | Die Kern-Ebene trägt die Höhenlinie als projektive Gerade: Mit t = −x_e/x₀ geben i, j, k genau −2·(V_i, V_j, V_k) aus H285 (Reste 0; mit t = +x_e/x₀ hat die Dehnung das andere Vorzeichen). Die Einbahn mit festem Punkt t₀ ist N = (1, t₀)ᵀ(−t₀, 1), ihr Feld −(t − t₀)², ihr Kern in Sym^k genau (x_e − t₀·x₀)^k (k = 1 … 8). | erfüllt (nicht blind), mit Abweichung unten |
| K2 | Im Turm (n = 4, k ≤ 5; n = 8, k ≤ 3) wirkt J_B auf der Leiter S_k genau als Tausch x₀ ↔ x_e und κ als x_e ↦ −x_e, Phase 1, linear, Reste ≤ 3·10⁻¹⁵. | erfüllt (blind) |
| K3a | J_B ℓ^k ∝ ℓ^k genau für t = ±1, für jedes k = 1 … 8 (ggT der Minoren = (s − 1)(s + 1)): zwei feste Frame-Zustände je Spin, (x₀ ± x_e)^k. | erfüllt (nicht blind) |
| K3b | Auf ganz Sym^k hat J_B die Eigenräume ⌊k/2⌋ + 1 und ⌊(k + 1)/2⌋. „Fest unter J_B“ allein wählt also nicht; nötig ist „Frame-Zustand“. | blind, wie erwartet |
| K3c, d | Die drei Involutionen haben je zwei feste Frame-Zustände: κ → {0, ∞} (R und Gegenpol; weder harmonisch noch Welle ab k = 2), J_B → {±1} (P; lösen die Wellengleichung der Spiegel-Lesart, keine Eigenzustände der Drehung), κ·J_B → {±i} (w₀^k, conj(w₀)^k; harmonisch, Eigenzustände der Drehung mit ∓ik). | erfüllt |
| K4 | (x₀ ± x_e)^k liegt auf allen k + 1 Stufen der Drehung, Gewichte ∝ C(k, a)² (k = 2: 1/6, 2/3, 1/6). Keine feste Frequenz, S6 ist auf sie nicht anwendbar. Eine Zählung in der Spiegel-Lesart ohne die Drehung als Uhr führt der Bestand nicht. | nicht erfüllt (blind) |
| K5a | Das feste Paar {±1} und die Bahn-Paare {M, T}, {+i, −i}, {R, Gegenpol} geben alle zwei unabhängige Zustände je Spin und dieselbe Zählsumme β = 0,5494056. Die Zählung trennt sie nicht, und S1 („Frame-Gleichberechtigung (Tausch J)“) hat keinen Wortlaut, der „fest“ verlangt. | nicht erfüllt |
| K5b | {R, Gegenpol} als Wand gelesen (Kern von Schub und Drehung): 0 bei halbzahligem, 2 bei ganzzahligem Spin, β = 0,1975, außerhalb; Schub allein hat keine reelle Lösung. | Bahn scheidet nur in dieser Lesart aus |
| K6 | N = 2: 0,5494056; N = 2j + 1: 0,6044682. | Kontrolle bestanden |

**Abweichung vom Vorab (Wörterbuch).** Der an der Einbahn mit festem Punkt t₀ ruhende Zustand ist die Potenz der Linearform, die auf dem
Strahl t₀ verschwindet (x_e − t₀·x₀), nicht die Potenz der Form längs des Strahls. In der Schreibweise ℓ_s = x₀ + s·x_e ist s = −1/t₀. Die
Fixpunkt-Paare {±1}, {0, ∞}, {±i} und die Bahnen gehen dabei in sich über; kein Kriterium ändert sich.

## Antwort auf die Frage
1. **Ja, im engen Sinn.** Jeder Frame hat je Spin einen eigenen Zustand (den, der an seiner Einbahn ruht). Der Tausch J_B führt den von M in
   den von T. Derselbe Zustand für beide ist er nur am Lichtpunkt, t = ±1, und dort gibt es genau zwei: die k-ten Potenzen der beiden
   45°-Richtungen, also der Koide-Strahlen aus H479. „Zwei je Spin“ ist hier die Zahl der festen Punkte einer Spiegelung der Höhenlinie.
2. **Nein, im weiten Sinn.** Verlangt man nur, dass M und T zusammen dieselbe Auswahl treffen, genügt jedes Paar {t, 1/t}, auch {M, T} selbst.
   Jedes solche Paar gibt Gewicht 2 und dieselbe Zahl β. Die Zählsumme kann nicht sagen, wo gezählt wird.
3. **Die Kern-Moden von C1 sind ein drittes Paar.** w₀^k und conj(w₀)^k sitzen bei t = ±i. J_B vertauscht sie (H474), fest sind sie unter
   κ·J_B, dem Frame-Tausch zusammen mit dem Seitentausch. Das schärft H481: Unter den Frame-Zuständen erfüllt genau dieses Paar
   „κ-Bild = J_B-Partner“, für jeden Spin; H481 scheiterte, weil dort alle 2j + 1 Stufen zugelassen waren.
4. **Die drei Paare bilden ein Bild.** κ, J_B und κ·J_B sind die drei Spiegelungen einer Vierergruppe auf der Höhenlinie mit den festen
   Paaren {R, Gegenpol}, {P, P′} und {w₀, conj(w₀)}. C1 braucht das dritte (Drehung als Uhr, S6), Z2 über H479 das zweite (Spiegel-Lesart).

## Hergeleitet / gesetzt / nur umbenannt / nachträglich
- Hergeleitet (exakt): Höhenlinie = projektive Gerade der Kern-Ebene; J_B = Tausch x₀ ↔ x_e auf der Leiter, κ = x_e ↦ −x_e; feste
  Frame-Zustände der drei Involutionen; unter den Frame-Zuständen wählt „κ-Bild = J_B-Partner“ genau die Kern-Moden.
- Gesetzt: „gezählt wird ein Frame-Zustand“ (Fassung aus H482) und die Wahl des Paares. Für C1 ist das die Forderung „feste Frequenz“
  (Drehung als Uhr), für die P-Zustände „einzeln fest unter J_B“.
- Nur umbenannt: C1 als „die Frame-Zustände, die unter κ·J_B fest sind“ (gleich „Enden der Leiter“, H481/H482, und „größte Ladung“, H475).
- Nachträglich: das Bild der Vierergruppe mit drei Paaren (im Vorab nur als Erwartung in K3(c)); die Schärfung von H481 in Punkt 3.

## Seed-Liste
Zahl der Einträge **gleich** (6 Zahlen, 1 Bit, 8 Setzungen). C1 fällt nicht: S1 gibt zwei feste Frame-Zustände nur bei P, aber das sind
nicht die gezählten Kern-Moden, und S1 verlangt die feste Fassung nicht. Vermerk bei S2: Gewicht 2 = Zahl der festen Punkte einer Spiegelung
der Höhenlinie; C1 gehört zu κ·J_B, die Seiten aus H479 (Z2 unter D1) zu J_B.

## Grenzen
K2 nur n = 4 (k ≤ 5) und n = 8 (k ≤ 3), nur in Python. K3(d) in Wolfram bis k = 4, K4 bis k = 6. Kern-Dimensionen in K5(b) für k > 8 aus der
Eigenwertformel von k713. Wolfram-Hinweise `Symbol::undefined2` und eine `ComplexWarning` in Python ohne Folgen für die Werte. Die
Wolfram-Ausgabe ist aus der zweidimensionalen Darstellung in Zeilen übertragen. „Frame-Zustand“ ist eine Fassung, keine Regel des Bestands.

## Mögliche nächste Frage (nicht gerechnet)
Das P-Paar (t = ±1) und das Kern-Paar (t = ±i) unterscheiden sich um den Faktor i an x_e, also um die Viertelphase aus H472 (dieselbe Abbildung
wie zwischen den Lesarten D1 und DW in H479). Zu prüfen wäre, ob die Viertelphase J_B in κ·J_B überführt, sodass C1 und Z2 eine Aussage in
zwei Lesarten sind, und ob der Bestand eine der beiden Lesarten festlegt.
