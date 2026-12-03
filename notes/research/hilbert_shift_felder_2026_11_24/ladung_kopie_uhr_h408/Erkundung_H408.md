# H408 · Kann eine Ladung auf 𝕊 zugleich einer Kopie treu sein und mit der Uhr G vertauschen? (Erkundung, nicht blind)

03.12.2026. Auftrag: Marc, Karte „Spannung e₈ gegen e₇ prüfen“ (nach H407).

**Status: Erkundung, keine Vorab-Notiz.** Beim Aufsetzen der Vorab-Notiz stand das Ergebnis schon analytisch fest (Beweis unten, wenige Zeilen). Nach AGENTS.md („Nicht blind = offen sagen“) wird die Frage deshalb als Erkundung geführt und nicht als blinder Test. Die Rechnung `k636_*` bestätigt nur den Beweis und die Zahlen.

## Frage
r65.3(c) lässt die Ladungsachse als Setzung zwischen zwei Kriterien stehen:
- **e₈:** ψ-fest. Q_* = Q^L_{e₈} vertauscht mit ψ, und nach H407 auch mit G.
- **e₇ (und die zwei gedrehten Kopienachsen):** kopientreu. Q^L_{e₇} lässt ℂ ⊗ 𝕆₀ invariant und ist dort die oktonionische Ladung Q₈ einer Generation.

H407 fand nachträglich, dass die kopientreue Ladung quer zur Uhr G steht. Die Frage ist, ob irgendeine Ladung auf 𝕊 beides kann, auch außerhalb der Familie Q^{L/R}_u aus r65.

## Ergebnis: Nein, für jeden Operator, jede Kopie und beide Hände (Satz, nicht blind)

**Satz.** Sei 𝕆_k eine der drei Oktonion-Kopien in 𝕊 mit Ladungsachse u_k ∈ Im 𝕆_k und Q₈^(k) = ½ − (i/6)L(u_k) − (i/3)R(u_k) auf ℂ ⊗ 𝕆_k. Es gibt keinen Operator Q auf ℂ ⊗ 𝕊, der
1. ℂ ⊗ 𝕆_k invariant lässt und dort gleich Q₈^(k) ist, und
2. mit G = −½L(e₈) − R(e₈) vertauscht.
Dasselbe gilt mit KGK statt G (gespiegelte Uhr).

**Beweis.**
- Aus 2 folgt [Q, G²] = 0.
- G² ist auf ganz 𝕊 diagonal: −9/4 auf dem Kern span{1, e₈}, −1/4 auf den 14 Richtungen (H267, H404).
- Auf ℂ ⊗ 𝕆_k trennt G² also die Einheit 1 (Eigenwert −9/4) von Im 𝕆_k (−1/4), denn e₈ ∉ 𝕆_k.
- Aus 1 und [Q, G²] = 0 folgt deshalb, dass Q₈^(k) die Gerade ℂ·1 invariant lässt.
- Q₈^(k) lässt sie nicht invariant: Auf span{1, u_k} ist L(u_k) = R(u_k), also Q₈^(k) = ½ − (i/2)L(u_k), und L(u_k)·1 = u_k. Die Ladung mischt 1 und u_k (neutraler Zustand 1 + i u_k, r34/r65).
- Widerspruch. Für KGK gilt dasselbe, sofern K den Kern span{1, e₈} und die Richtungen je in sich abbildet (für die Konjugation des Bestands in der Rechnung zu prüfen): Dann hat (KGK)² = K G² K dieselbe Trennung −9/4 auf dem Kern, −1/4 auf den Richtungen, und der Beweis läuft wörtlich gleich. Beide Hände der Kopienladung (Q^L, Q^R) mischen 1 und u_k, der Beweis gilt also auch für sie.

**Folgerungen (aus dem Beweis):**
- Die Spannung aus r65.3(c) ist kein Mangel der Familie Q^{L/R}_u, sondern strukturell: Eine unter dem Fluss von G erhaltene Ladung kann keiner Kopie treu sein.
- Der Grund ist die Kern/Richtungs-Aufspaltung 3 : 1 von G (H267), also derselbe Grund, aus dem H406 den Betrag 1 : 2 hergeleitet hat. Die Uhr zeichnet die Einheit 1 gegen alle imaginären Richtungen aus; die oktonionische Ladung braucht eine imaginäre Richtung u_k, die mit 1 ein Paar bildet.
- Mit der Uhr verträglich ist eine Ladung nur, wenn ihr Paar zu 1 der Kern-Partner e₈ ist: genau die Achse e₈ (Q_* oder Q^R_{e₈}). Das stimmt mit H407 überein (nur Achse ±e₈ vertauscht mit G).
- **Lesart:** Ladungserhaltung unter der Zeitentwicklung von S6 wählt die Achse e₈. Die Achsenwahl aus r65.3 ist damit nicht mehr frei, sobald man verlangt, dass die Ladung unter dem Fluss von c·G erhalten ist. Ob das als Herleitung zählt, hängt daran, ob „Ladung ist erhalten“ eine eigene Setzung ist (siehe unten).

**Abgrenzung:** Vertauschen nur mit der Zeit-Einheit I = R(e₈) statt mit G ist mit Kopientreue verträglich (R(e₈)² = −1 trennt 1 nicht von Im 𝕆_k). Physikalisch ist aber [Q, G] = 0 die Erhaltung der Ladung unter der Zeitentwicklung; [Q, I] = 0 ist nur ℂ-Linearität bezüglich der Zeit-Einheit.

## Rechnung
Prüfrechnung zum Satz, keine neue Aussage. Python `k636_test_h408.py` → `k636_out.txt` (numpy, Bausteine aus k635/k633), Wolfram `k636b_gegenprobe.wl` → `k636b_out.txt` (exakt, Kopie 𝕆₀ und G, KGK, I-Kontrolle). Qiskit nicht eingesetzt (keine Schaltung, kein Messproblem). Kopien: 𝕆_k = span(e₀, ψ^k e_i), Achse u_k = ψ^k e₇; Varianten von Q₈^(k): beide Hände (½ − (i/6)L − (i/3)R und L↔R), direkt mit u_k und ψ^k-konjugiert, dazu ψ^k Q^L_{e₇} ψ^{−k} und ψ^k Q^R_{e₇} ψ^{−k} (je komprimiert auf ℂ ⊗ 𝕆_k).
- **a)** G² und (KGK)² sind diagonal (Abweichung 0), Diagonale −9/4 auf {e₀, e₈}, −1/4 auf den 14 Richtungen (Python 0.0 Abweichung, Wolfram exakt). (KGK)² = G² exakt. K = diag(1, −1, …, −1) bildet den Kern und die Richtungen je in sich ab ([K, P_Kern] = 0, exakt in beiden Werkzeugen). Zusatz: e₈ ∉ 𝕆_k (‖P_k e₈‖ = 0), also E_{−9/4} ∩ ℂ⊗𝕆_k = ℂ·1 für k = 0, 1, 2.
- **b)** Q₈^(k) lässt ℂ·1 nicht invariant: Mischung ‖(1 − |1⟩⟨1|)Q₈ e₀‖ = 1/2 und ⟨e₀|Q₈|e₀⟩ = 1/2 in allen 18 Fällen (3 Kopien × 6 Varianten; Python 0.500000, Wolfram exakt 1/2 für 𝕆₀). Das Leck aus ℂ ⊗ 𝕆_k heraus ist 0 bzw. ≤ 6·10⁻¹⁶ (die Varianten lassen ℂ ⊗ 𝕆_k invariant).
- **c)** Lineares System (256 komplexe Unbekannte; [Q, X] = 0, [Q, P_k] = 0, P_k Q P_k = Q₈^(k); 768 Gleichungszeilen): Für X = G und X = KGK, jede Kopie, jede Variante ist der Kleinste-Quadrate-Rest **2/√13 = 0.554700** (Python alle 36 Fälle; Wolfram exakt 2/√13 für 𝕆₀ und alle vier Varianten), Rang M = 256, Rang [M|b] = 257: keine Lösung. **Kontrolle** mit I = R(e₈) statt G: Rest ≤ 1.2·10⁻¹⁴ (Python, 18 Fälle; Wolfram exakt 0), Rang M = Rang [M|b] = 256, die Lösung erfüllt die drei Bedingungen mit Rest ≤ 1.9·10⁻¹⁴.
- **d)** Achse e₈: ‖[Q_*, G]‖ = ‖[Q^R_{e₈}, G]‖ = 3·10⁻¹⁶ (Python), exakt 0 (Wolfram); ebenso mit KGK. Vergleich Kopienachse: ‖[Q^L_{e₇}, G]‖ = 1, ‖[Q^L_{e₇}, KGK]‖ = 2, ‖[Q^R_{e₇}, G]‖ = 2, ‖[Q^R_{e₇}, KGK]‖ = 1 (beide Werkzeuge).
- **Übereinstimmung:** Python und Wolfram stimmen in allen gemeinsamen Größen überein. **Widerspruch zum Satz: keiner.** Der Satz, die Zahl der Mischung 1/2 und die Kontrollen (I, Achse e₈) bestätigen sich. Grenze unverändert: Treue nur im Sinn von r65.3(a); Wolfram nur für 𝕆₀ und G/KGK, Kopien 𝕆₁, 𝕆₂ nur in Python.

## Seed-Liste
**Gleich: 7 Zahlen, 2 Bits, 9 strukturelle Setzungen.**
- Die Achsenwahl e₈ / e₇ ist kein Eintrag der Seed-Liste. Sie steht im Gegenterm-Register (CT-003, r13.1).
- Nachträglich: Unter S6 (Zeit = Fluss von c·G) und der Forderung „Ladung ist erhalten“ ist die Achse e₈ erzwungen und Kopientreue ausgeschlossen. Ob CT-003 damit entfällt, ist eine Frage an den Autor (Weggabel a).
- S8 bleibt wie nach H407.

## Grenzen
- Der Satz ist nicht blind; die Rechnung bestätigt ihn nur.
- „Kopie treu“ ist hier im Sinn von r65.3(a) gelesen: invariant und gleich Q₈ auf ℂ ⊗ 𝕆_k. Eine schwächere Treue (etwa nur gleiches Spektrum oder Gleichheit bis auf Konjugation innerhalb der Kopie) ist nicht erfasst.

## Weggabel (für den Autor)
(a) **CT-003 prüfen (Empfehlung):** In einem kurzen Test mit Vorab-Kriterium klären, ob „Ladung ist unter dem Fluss von c·G erhalten“ aus S6 und dem Bestand folgt oder eine eigene Setzung ist. Folgt es, ist die Achse e₈ hergeleitet und CT-003 entfällt; sonst wird CT-003 umbenannt in „Ladung ist erhalten“.
(b) **Strang anhalten** und H407, H408 mit der Berichtigung zu H406 als Runde v5-r13 einbauen.
(c) Nächster Seed-Eintrag nach dem Muster von H404 bis H406.
