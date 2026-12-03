# H380 · Ist der Kernanteil ½ (Kern bei 45°, Z2) die faire Hälfte eines HC des Bestands? Ergebnis

03.12.2026. Vorab-Notiz: `Vorab_H380.md` (vor der Rechnung committet, 613efd1). Hauptrechnung Wolfram (`k608_kern_hc.wl` → `k608_out.txt`),
Gegenprobe Python mit Qiskit (`k608b_gegenprobe.py` → `k608b_out.txt`).

**Urteil nach Vorab: trägt teilweise.** Der HC des Bestands, der die Koide-Ablesung teilt, ist die Zeitumkehr C. Seine zwei Hälften auf dem Kern sind
genau die zwei Achsen 1 und e₈, und es gilt exakt: **K = ⅔ ⇔ der Kern ist unter der Zeitumkehr fair (½ : ½).** Der Bestand erzwingt diese Fairness
aber nicht. Reell erzwingen kann sie nur eine **zweite Zeitumkehr**, deren feste Achse um 45° gegen die von C gedreht ist; das ist der Tausch X_T bzw.
das eingeschränkte Postulat (T1) aus H322 in neuer Form. Die komplexen Erzeuger (L(e₈), G) teilen fair, aber nur ihre komplexen Eigenvektoren
1 ∓ i·e₈ (der Faktor i aus H318). Seed-Zahl gleich. Teil A und die Rolle von X_T waren auf Papier absehbar (**nicht blind**); blind waren die
vollständige Wortliste B1, die Familie der Zeitumkehrungen B3 und die Zahlen in B2.

## Befunde

| Teil | Befund |
|---|---|
| A HC der Ablesung | Auf dem Kern ist C = diag(1, −1) (ebenso die volle Konjugation K). Für z = cos κ + e₈ sin κ: w± = ½(1 ± cos 2κ), fair genau bei κ = 45°, 135°. Im Wurzelraum ⟨x, R_KD x⟩ = (3/2) cos 2κ und K − ⅔ = (tan²κ − 1)/6. Der „Kernanteil ½“ aus H379 ist also dieselbe Aussage wie „Kern fair unter der Zeitumkehr“. |
| B1 Wörter | 422 Wörter der Länge ≤ 3 aus L8, R8, G, J, C, K, ψ, S(π/6), S(π/3), X_T lassen den Kern fest und antikommutieren dort mit C; 13 verschiedene Kernblöcke. Sieben sind Drehungen (L8, G, S(π/3), L8·L8·G, L8·G·G, G·G·G, G·G·S(π/3)) ohne reelle Eigenachse (Eigenvektoren 1 ∓ i·e₈). Sechs sind Spiegelungen (X_T, L8·C, G·C, C·G, G·G·X_T, G·X_T·G), alle mit fester Achse 45°/135°, alle von der Form „Drehung mal C“. |
| B1b ganze Felder | X_T, L8·C, R8·C und J·C sind Involutionen auf ganz 𝕊, kehren G um und lassen J fest, wie C selbst. Feste Achsen (Kern, Richtungen, in allen sieben Ebenen gleich): X_T (135°, 165°), L8·C (45°, 135°), R8·C (45°, 45°), J·C (0°, 90°). |
| B3 Familie | Alle T(a, b) = exp(a L8 + b R8)·C sind Involutionen mit T G T = −G (symbolisch; 20 Zufallspunkte, Rest ≤ 5·10⁻¹⁶). Auf dem Kern Spiegelung an (a + b)/2, in den Richtungen an (b − a)/2. Die Feldregel ψ′ = Gψ zeichnet also keine Zeitumkehr aus; die Ablesung benutzt C (a = b = 0). Kern bei 45° ist eine Bedingung (a + b = π/2). In der Spin-Lift-Familie S(t)·C (b = 2a) zieht sie die Richtungen auf die Bäume π/12 + nπ/6 (15°, 45°, …, 165°; so schon H322). Der Datenpunkt (Kern 45°, δ = π/12 − φ) liegt in der Familie bei (a, b) = (0,5632; 1,0076), b/a = 1,789; dafür gibt es im Bestand keine Lesart. |
| B2 Schritte | Aus dem C-festen Anfang 1: S(t)·1 = cos(3t/2) − e₈ sin(3t/2). 45° bei t = π/6, also bei der festen Gleichung D_π/6 aus H322 (halber Kopienschritt), gewählt. Die Stoßgrößen geben 47,21° (t = ½ ln 3), 31,47° (Drehung um ½ ln 3), 38,66° (tan κ = ⅘), 40,17° (tan κ = 2β/(1 + β²)), 26,57° (tan κ = ½). 45° nur bei der Zuordnung tan κ = m mit m = 1 (voller HC, Lichtpunkt); diese Zuordnung ist ad hoc. |
| C Daten | cos²κ = 0,50000331 ± 7,6·10⁻⁶, w₊ − ½ = 3,3·10⁻⁶ (0,43σ), κ = 44,99981°. Der Datenkern ist unter der Zeitumkehr fair, so gut wie gemessen. |

Gegenprobe (Python, Sonnet-Subagent, ohne Einblick in das Wolfram-Skript; Qiskit 2.6.2 nachinstalliert und der Lauf wiederholt): alle Befunde aus
A, B1, B1b, B3, B2 und C bestätigt. A: w± auf 10⁻¹⁶, ⟨x, R_KD x⟩ und K − ⅔ auch sympy-exakt; Qiskit: Kern als Qubit, Messung in der C-Basis,
p₀ = cos²κ (Rest 0), ½ : ½ bei π/4 und 3π/4. B1: 1110 Wörter, davon 422 mit festem Kern und Antikommutator mit C, 13 Blöcke (7 Drehungen ohne reelle
Achse, 6 Spiegelungen mit Achsen 45°/135°). B3: Achsen (a + b)/2 und (b − a)/2 auf 3·10⁻¹⁴ Grad; Datenpunkt b/a = 1,789174. C: identisch.
Ein Vorzeichen in B2 (S(t)·1 läuft für t > 0 zu −e₈) ändert nichts, da w₊ = cos²κ gerade ist.

## Einordnung

1. **Was gewonnen ist: eine klare Lesart von Z2.** Koide heißt im Bestand: Der Kern ist unter der Zeitumkehr unentschieden. Der HC, der hier teilt,
   ist nicht irgendein Projektor, sondern ½(1 ± C); seine Hälften sind genau die Größen, die die Ablesung √m_k ∝ cos κ + cos(δ + 2πk/3) sieht.
   Damit sind H247 (Kern bei 45°), H290 ((F/√2)³ = −1) und H379 (Kernanteil ½) dieselbe Aussage in einer vierten Form.
2. **Warum der Bestand die Fairness nicht liefert.** Fair unter C ist ein reeller Kern genau dann, wenn er Eigenvektor einer reellen Spiegelung ist, die
   auf dem Kern mit C antikommutiert. Im Bestand sind das nur Zeitumkehrungen T(a, b) mit a + b = π/2, also eine **zweite Zeitumkehr**, 45° gegen C
   gedreht. Die Feldregel unterscheidet die Zeitumkehrungen nicht (alle kehren G um). Dass der Kern unter einer anderen Zeitumkehr fest ist als der,
   mit der abgelesen wird, ist die Setzung; sie ist (T1) aus H322 in neuen Worten.
3. **Der Anfang HS(0) ist nicht fair.** HS(0) ist C-fest (κ = 0) und damit unter C ganz entschieden (w₊ = 1). Er ist fair nur für die Drehsinne
   (H324). Der Kern bei 45° ist für beide Teilungen fair (Drehsinne und C-Achsen); nachträglich: Er ist der eine reelle Zustand, der zu beiden
   Basen des Bestands „unverzerrt“ steht (dritte Pauli-Basis des Kern-Qubits, Eigenvektor von L8·C). Ein Grund, warum der Kern zu beiden
   unentschieden sein soll, steht nicht im Bestand.
4. **Der Faktor i bleibt.** Die einzigen Bestandsoperatoren, die ohne Wahl fair teilen, sind die Drehungen L(e₈) und G; ihre Eigenvektoren sind
   1 ∓ i·e₈. Reell wird daraus der Koide-Kern (1 ± e₈)/√2 nur mit dem Faktor i aus H318 („t = it“). Das ist der angehaltene Strang.

## Hergeleitet, gesetzt, nachträglich

| Aussage | Status |
|---|---|
| K = ⅔ ⇔ Kern fair unter der Zeitumkehr C (w₊ = w₋) ⇔ ⟨√m, R_KD √m⟩ = 0 | **hergeleitet** (exakt, nicht blind) |
| Bestandswörter mit reeller fairer Achse: nur „Drehung mal C“, Achse 45° | **hergeleitet** (B1 blind) |
| Zeitumkehrungen T(a, b): Zwei-Parameter-Familie, Feldregel wählt keine | **hergeleitet** (B3 blind) |
| Kern unter einer zweiten Zeitumkehr (45° gegen C) fest, also Z2 | **gesetzt**, unverändert (= T1 aus H322) |
| Spin-Lift-Zeitumkehr mit Kern 45° ⇒ Richtungen auf den Bäumen | **hergeleitet** (bestätigt H322) |
| Kern bei 45° = zu beiden Basen des Bestands unverzerrt | **nachträglich** (Lesart) |
| Datenkern fair auf 0,43σ | **rückwärts bestimmt**, nur Verträglichkeit |

## Folgen

- **Seed-Liste:** Zahl gleich (7 Zahlen, 2 Bits, 11 Setzungen). Bei Z2 wird vermerkt: gleichbedeutend mit „Kern fair unter der Zeitumkehr“; erzwungen
  nur durch eine zweite Zeitumkehr (45° gegen C, = T1), der Bestand wählt keine (H380).
- Register v5.9.0 unverändert. OP1 und OP4 offen; kein OP berührt außer über Z2.

## Bilanz der Setzungen (H379 und H380 in Folge „trägt teilweise“ zu Z2)

- **H379:** K = ⅔ und λ = ⅔ aus demselben ebenen Rahmen; K = λ ⇔ θ = 45°. Gesetzt blieb der Kernwinkel.
- **H380:** Kernwinkel 45° ⇔ Kern fair unter der Zeitumkehr; erzwungen nur durch eine zweite Zeitumkehr. Gesetzt bleibt, welche Zeitumkehr den Kern festhält.
- **Frühere Schritte zu Z2:** H247 (aus den Daten), H290 ((F/√2)³ = −1), H317 (Tausch Drehung ↔ Schub), H322 (T1: Kern tauschfest), H318 (Faktor i).
- **Wohin die offene Wahl gewandert ist:** von „warum 45°“ über „warum tauschfest“ (H317/H322) und „warum Kernanteil ½“ (H379) zu „warum ist der Kern
  unter einer anderen Zeitumkehr fest als der, mit der abgelesen wird“. Es ist durchgehend dieselbe eine Wahl, ein Winkel zwischen zwei Achsen.
- **Ist das Ziel selbst gesetzt?** Nein. K = ⅔ ist ein Messwert (0,43σ). Die Frage entsteht aber in der gewählten Zerlegung „Kern in der Ebene (1, e₈),
  Ablesung über Re z“. In der komplexen Zerlegung (Drehsinne) ist jeder reelle Kern fair; dort heißt dieselbe Wahl „Faktor i“.
- **Empfehlung:** Strang „Grund für 45°“ anhalten. Sechs Formen derselben Setzung, kein Grund im Bestand. Ein Weg weiter bräuchte eine neue Zutat, die
  zwei Zeitumkehrungen gegeneinander festlegt (etwa eine Ablesung, die selbst eine Zeitumkehr ist), und die gibt es im Bestand nicht.

## Werkzeuge und Grenzen

Wolfram (Cloud-Kern) exakt für A, B1 (Wörter symbolisch), B1b und die Familienformel in B3; Zufallspunkte und B2, C numerisch. Python unabhängig;
Qiskit für den Kern als Qubit (Messung in der C-Basis). Grenzen: Wörter nur bis Länge 3 aus der genannten Erzeugermenge; Zeitumkehrungen nur in der
Familie exp(a L8 + b R8)·C (ob es weitere gibt, die G umkehren, ist nicht geprüft); die Zuordnungen in B2 (tan κ = m usw.) sind
Vorschläge, keine Größen des Bestands.
