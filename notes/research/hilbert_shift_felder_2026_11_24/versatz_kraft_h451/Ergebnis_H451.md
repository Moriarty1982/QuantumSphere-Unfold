# Ergebnis H451 (k681): Folgt die Versatz-Lesart (Kopplung an Δo) aus S3 und der Anteils-Lesart von Z4?

**Datum:** 2026-12-05. **Vorab:** `Vorab_H451.md` (Commit 92cae0c3, unverändert). Python (k681) und Wolfram (k681b, exakt) stimmen.
**Urteil nach der Regel der Vorab-Notiz: trägt** (K1–K4 erfüllt), mit zwei Vorbehalten (siehe „Vorbehalte“). P(o_Baum) = 0 ist die Form, in der S3 eingeht (Hypothese der Vorab-Notiz); K4 zeigt, dass ohne sie der Baum um mindestens 20σ verletzt ist. Kraft und Knotenkopie weichen erst in dritter Ordnung ab; unter der linearen Anteils-Lesart (Z4) sind sie ausgeschlossen. Ob B1 entfällt, entscheidet der Autor.
**Nicht blind:** das Ergebnis stand analytisch weitgehend vorab fest (Fourier-Gehalt, Schur, Darstellungstheorie); die Notiz ist eine Bereinigung der Buchführung, keine neue Herleitung.

## Befund (mit Zahlen)
- **A (K1 erfüllt).** Kraft F(δ) = 6 sin 6δ · ∂o/∂δ enthält exakt nur die 5. und 7. Harmonische (F_k = −3[cos(5δ − 2πk/3) − cos(7δ + 2πk/3)]; Wolfram: Koeffizienten
  n = 0–4, 6, 8 symbolisch 0, n = 5, 7 Betrag 3 je Komponente); Anteil von n = 0, 1 an F gleich 0, also keine affine Darstellung M·o + b (o hat nur n = 0, 1). Kleinste Quadrate
  M·o(δ) + b auf [0, 2π) (1440 Punkte): Rest F RMS 3,0 (relativ 1,0, ganze Energie), Knotenkopie N = (π/6 − δ)·∂o/∂δ|_Baum (Sägezahn, alle Harmonischen, Energieanteil n ≤ 1: 0,808) RMS 0,80 (relativ 0,63);
  Kontrolle Δo: Rest 1,4·10⁻¹⁵. Lokal auf π/6 ± 0,2: max. Rest F 6,4·10⁻¹, N 5,3·10⁻⁴ (beide > 10⁻⁶). **Aber:** lokal skaliert der Rest mit w³ (Exponent 2,87–3,00 für F, 3,00 für N): F = 36·N + O(x²), und beide sind am Baum
  bis auf Terme dritter Ordnung in x (Stärke) affin in o. Bei x = φ (Intervall ±0,0396) bleibt max. Rest F 5,6·10⁻³ (relativ 2,6·10⁻³), N 4,1·10⁻⁶ (relativ 6,9·10⁻⁵). „Nicht affin“ gilt formal (Kriterium > 10⁻⁶), numerisch ist der Unterschied zu Δo klein (Lage 1,1°, H261).
- **B (K2 erfüllt in Lesart (b), nicht in der strengen Lesart).** Unbekannte P(o) = A·o + b (A: 3×3, b ∈ G_anti), 12 Zuordnungen aus k475, Gleichungen A·S_c = M_t·A, A·R = M_s·A, P(o_Baum) = 0:
  (b) A äquivariant, b frei (= −A·o_Baum): Rohdimension 1 (6 Zuordnungen) bzw. 2 (die anderen 6; der Zusatz ist der Singulett-Eingang, der auf Σ o = 0 nicht wirkt); **effektive Dimension (Funktionen auf dem Datenraum) 1 in allen 12**,
  und P(o_vac(x)) ∥ L(Δo(x)) (|1 − |cos|| ≤ 2,2·10⁻¹⁶ bei 5 Werten von x). Wolfram: dieselben Zahlen exakt. (c) nur A äquivariant (ohne Baumbedingung): effektive Dimension 1. **(a) streng (auch b invariant): effektive Dimension 0 in allen 12** (Rohdimension 0 bzw. 1, der Rest
  ist der Singulett-Eingang): ein fester Baum o_Baum ist unter der Kopien-S₃ nicht fest, der Abzug b = −A·o_Baum ist **nicht** äquivariant. Der Baum-Abzug ist also kein Ergebnis der Äquivarianz, sondern die zusätzliche Eingabe „kein Anteil am Baum“ (S3/x → 0).
  Zusatz: wird nur der Baum-Stabilisator S_b (o_k → −o_{1−k}) verlangt, ist der Raum 3-dimensional (effektiv) — Äquivarianz unter ganz S₃ ist es, die auf 1 reduziert.
- **C (K4 erfüllt).** P = λ·(2/3)·L(o_Baum) (ganzes o, Z01, H258-Normierung) bei x = 0 hat |P| = 1,633 (25,3 × κ(Δo) = 0,0646). Der Massenfit der geladenen Leptonen scheitert im Einzelstart-Weg (k525, wie H258/H261) in **24 von 24**
  (12 Zuordnungen × λ = ±1); ein eigener Mehrfachstart (72 Starts) findet je 8 Lösungen, mit denen der Baum nicht TM1 ist: Abweichung von TM1 (θ₁₃, θ₁₂, θ₂₃) für Z01 λ = +1 (+711σ, +20,6σ, +24,7σ), λ = −1 (+711σ, +78,6σ, +24,7σ); über alle 24 mindestens > 20σ, max. 1181σ;
  keine der 24 bleibt innerhalb 1σ von TM1. (TM1 selbst, P = 0, x = 0: sin²θ₁₃ = 0, sin²θ₁₂ = 1/3, sin²θ₂₃ = 1/2, δ_CP = 90°.) Vergleich H258 C5: ganzes o am Vakuum x = φ gibt ebenfalls > 20σ. Die Kopplung ans ganze o verletzt S3 (Baum = ungestört).
- **D (Kontrolle erfüllt).** Z01 Versatz: Lage −31,133807°, κ = 0,06462531 (H261 V1: −31,1338°, 0,064625); Mischung θ₁₃ 0,02180 (−1,22σ), θ₁₂ 0,30405 (+0,07σ), θ₂₃ 0,49449 (+1,44σ), δ_CP 101,51° wie k478.

## Kriterien
| Nr. | Urteil | Zahl |
|---|---|---|
| K1 Kraft und Knotenkopie nicht affin in o(δ_Vak) | **erfüllt** (formal; numerisch am Baum nur O(x³)) | F: nur n = 5, 7, Rest RMS 3,0; N: Rest 0,80; lokal ±0,2: 6,4·10⁻¹ / 5,3·10⁻⁴ |
| K2 affine äquivariante P mit P(o_Baum) = 0: je Zuordnung eindimensional, gleich L(Δo) | **erfüllt** in Lesart (b) (A äquivariant, Baum-Abzug als Eingabe); streng (a) leer | eff. Dim. 1 in 12/12, ∥ L(Δo) auf 2·10⁻¹⁶ |
| K3 Textprüfung | **erfüllt** | siehe unten |
| K4 ganzes o verletzt S3 bei x = 0 | **erfüllt** | Einzelstart-Massenfit 24/24 scheitert; Mehrfachstart: > 20σ Abweichung von TM1 |
| D Kontrolle H261 V1 | erfüllt | −31,133807°, 0,06462531 |

**K3 (Text):** H261 (Vorab, Idee): Ströme sehen c_k = (2/3)·o_k, die Anteils-Lesart ist linear in o. Die Seed-Liste (Z4: λ = ⅔, „gesetzt ist die Anteils-Lesart (H379)“) führt keine Zeile „V = cos 6δ“ (nur in H261 Ergebnis als gesetzt für die Kraftlesart),
keine Zeile „Knotenkopie-Regel“ und keine „Kraft“ als Setzung; Suche nach „cos 6“ in `Seed_Liste.md`: kein Treffer. Die Versatz-Lesart braucht dagegen keine weitere Eingabe über Anteil (Z4), Baum (S3) und Ebene/Normierung (H258).

## Hergeleitet / gesetzt / nachträglich
- **Hergeleitet (nicht blind, vorab analytisch klar):** Fourier-Gehalt von F (5., 7. Harmonische), Äquivarianz-Raum (Schur: Dublett → Dublett eindimensional), Verletzung von S3 durch das ganze o (Betrag 25 × κ).
- **Blind/neu:** die Zahlen zum lokalen Rest (w³-Skalierung), die Dimension des affinen Raums je Zuordnung einschließlich der Ableitung, dass die strenge Äquivarianz leer ist, und die Mehrfachstart-Suche in C.
- **Gesetzt (bleibt):** Z4 (Anteils-Lesart, λ = ⅔), S3 (Baum als ungestörter Bezug, hier als P(o_Baum) = 0 eingesetzt), Z5/H263 (Zuordnung, Vorzeichen), H258-Normierung ‖L u‖ = 2 (Einzelkopie-Regel).
- **Nachträglich:** keine neue Einordnung.

## Vorbehalte
1. **P(o_Baum) = 0 ist eine zusätzliche Eingabe, nicht eine Folge der Äquivarianz** (Variante (a) leer). Sie ist die Form, in der S3 („Baum ungestört, Versatz gemeinsam“) in die Kopplung eingeht; sie steht in S3 und ist dort gezählt, nicht neu.
2. Kraft und Knotenkopie sind nur formal nicht affin: am Baum weichen sie von Δo erst in dritter Ordnung der Stärke ab (Lage bis 2,3°). Die Wahl Versatz statt Kraft/Knotenkopie ist daher eine Wahl der Form (affin, ohne weitere Eingabe), nicht der Zahl im Rahmen der Messgenauigkeit.

## Seed-Liste
**Zahl vorerst gleich** (7 Zahlen, 1 Bit, 9 Setzungen); streicht der Autor B1, dann 7 Zahlen, 0 Bits, 9 Setzungen. Vorschlag: B1 streichen (K5 aus H450 nachgeholt: die Δo-Lesart folgt aus Z4 und S3; die Ebene aus Z5/H258); 

## Bedeutung für B1 (H450 K5)
K5 ist nachgeholt: Die Δo-Lesart ist die einzige affine äquivariante Kopplung mit ungestörtem Baum (eindimensional je Zuordnung), B1 damit reine Doppelzählung zu Z5; Vorschlag: B1 streichen (Autor entscheidet).

## Werkzeuge und Grenzen
Python (numpy, k475-/k525-Maschinerie importiert; Mehrfachstart für den Massenfit ist eine lokale Erweiterung in k681, nicht Teil von k525) und Wolfram (exakt: Fourier-Koeffizienten, Rang der Gleichungssysteme für alle 12 Zuordnungen). Ausgaben: `k681_out.txt`, `k681b_out.txt`. Grenzen: Teil C nutzt die k525-Mischungsroutine ohne Neuabstimmung weiterer Eingaben; die σ-Werte bei Abweichungen von mehreren hundert σ sind nur als „weit außerhalb“ zu lesen; Teil A (lokal) hängt vom gewählten Intervall ab.
