# Vorab-Notiz H545: Der Dirac-Operator D₋ (H270) auf der geschlossenen Wand

**Stand:** 11.12.2026, vor der Rechnung festgelegt. **Teilweise nicht blind:** Teil a ist analytisch erwartet (Periode 2π von u_θ),
Teil c ist eine heuristische Erwartung ohne Rechnung, Teil b ist offen. Anlass: Frage des Autors vom 11.12.2026 („schau erstmal ob durch die
letzten arbeiten sich die op 2-4 lösen lassen“) und seine Wahl „OP2: Dirac-Operator auf der Wand“ auf der Entscheidungskarte.
Nummern: H545, k814 (gegen `origin/main` geprüft, keine offenen PRs). Modell für Hypothese, Kriterium und Urteil: Claude Fable 5.2
(Cloud-Thread); Ausführung der Rechnung: kleines Modell und Wolfram (Modellwahl-Regel vom 02.12.2026).

## Frage
OP2 verlangt einen Dirac-Operator D₋ auf dem J-antisymmetrischen Sektor mit (D3) β_sym als Spektralwert oder Versatz. H270 hat D₋ nativ gebaut
(Kompression des Dirac-Hamiltonians der Kopien-Feldgleichung) und für D3 den Versatz ½ gefunden, nicht β_sym. Die Wandkette (v5-r48 bis v5-r59)
gibt β als Schließzahl eines Rings: K·L = 2π·4 + τ₀ mit K = 2, L = 2π/β, τ₀ = −2 arctan(3/√2), also β₀ = 0,549417509080936.
Geprüft wird: Was sieht D₋, wenn man ihn auf diesen Ring setzt? Erkennt er die Schließgleichung, trägt er als Spinor-Operator ein zusätzliches π,
und wo steht β in seinem Spektrum?

## Vorwissen geprüft
- **H270 (k487), H274 (k491):** D₋ = A·L₀·A selbstadjungiert, J = −L(e₈)R(e₈) = −G² − 5/4 (gesetzt), D₋(θ₂) = S·D₋(θ₁)·Sᵀ mit S(θ) = exp(θG),
  S(2π) = −1, Versatz ½ auf dem Kopien-Kreis; „D3 = Rest von OP1“. Kein Ring, keine Schließbedingung geprüft.
- **H366:** Kopplung Kern–Richtungen B = C·H_θ(p)·(1−C), Rang 2 bei Querimpuls; nichts zum Ring.
- **H354/k581, k777, k781, k782, k784–k787, k789, k790, k793, k795:** Schließung K·L ≡ τ₀ (mod 2π), auf dem Blatt (mod π), eindeutig
  (w = 1, k = 4) im m_W-Fenster; k = 4 ist bisher über das Fenster ausgewählt (k777 P7, k793), nicht fensterfrei.
- **k792 (v5-r56):** additive Ring-Phase φ = π (S³-Spinor, L(2,1)-Skalar) verlangt k ∈ [4,4976; 4,5023], kein ganzzahliges k. Das ist eine Phasenbilanz
  ohne Operator; D₋ selbst wurde dort nicht benutzt.
- **Suche** nach „D₋“, „Dirac“ zusammen mit „Ring“, „Schließ“, „τ₀“ in `notes/research/` und `wiki/`: kein Test, der D₋ auf die Wandkette setzt.
  Die Runden v5-r44 bis v5-r78 nennen OP2 nicht.
- **Gesamtbild:** berührt OP2 und über D3 OP1 (These zur Herkunft von β_sym). **Zurückgestellte Ideen:** kein Auslöser trifft zu.

## Aufbau
Skript `k814_dirac_wand.py` (Python, numpy/mpmath), Ausgabe `k814_out.txt`; Gegenprobe `k814b_gegenprobe.wl` (Wolfram, exakt bzw. hohe Stellenzahl),
Ausgabe `k814b_out.txt`. Sedenionen per Cayley–Dickson wie k487, dieselben Definitionen:
L8 = L(e₈), R8 = R(e₈), G = −½·L8 − R8, S(θ) = exp(θG), J = −L8·R8, A = ½(1 − J), C = ½(1 + J), u_θ(q) = cos θ·q + sin θ·q·e₈,
Γ_n(θ) = L(u_θ(n)) für eine Einheitsrichtung n in Im 𝕆 (Indizes 1 bis 7).

1. **Ring.** Koordinate ℓ ∈ [0, L), L = 2π/β (k581 (i)). Die Spiegelrichtung dreht mit der Rate K = 2 (H280, H283), im Feldraum also θ(ℓ) = K·ℓ.
   Ringrichtung n: jede der sieben Basisrichtungen einzeln und 20 zufällige Einheitsrichtungen (Saat 814). Querimpulse und k₈ sind null.
2. **Operator.** H_Ring = ½{ iΓ_n(Kℓ), −i∂_ℓ }, D₋,Ring = A·H_Ring·A. Im mitgedrehten Rahmen ψ = S(Kℓ)χ ist das
   H(p) = p·iΓ_n(0) + (K/2)·{Γ_n(0), G} (Herleitung: ∂_ℓΓ = K·S[G, Γ₀]Sᵀ), D₋(p) = A·H(p)·A auf den 14 Richtungen.
3. **Naht.** Schnitte erfüllen ψ(ℓ + L) = ε·S(τ₀)·ψ(ℓ) mit ε = ±1 (die zwei Spin-Lifts der Klebung). Im mitgedrehten Rahmen: χ(L) = ε·S(τ₀ − K·L)·χ(0).
4. **Schließpunkte.** K·L = 2πk + τ₀ für k = 3, 4, 5, 6, also β_k = 2/(k + τ₀/2π); k = 4 ist der Ausgang der Wandkette, k = 3, 5, 6 sind Kontrollen.

Kontrollen V0 (Schranke 1e-12, sonst Abbruch): Γ-Clifford-Relationen und J wie k487; Γ_n(θ) = S(θ)Γ_n(0)S(θ)ᵀ; [A, S] = [A, G] = 0; H(p) hermitesch;
die Formel aus 2 gegen eine direkte Diskretisierung von H_Ring (Fourier-Kollokation, 64 Punkte, Abweichung der zehn kleinsten Beträge unter 1e-8).

## Frame und Versatz
- Werkzeug: Energien, Frequenzen (Matrixzeile `energien_frequenzen`, Rechen-Frame R, Status Standard). Die Rechnung läuft ganz in Wandeinheiten im
  Wandsektor; verglichen werden nur Eigenwerte des Operators untereinander und mit β₀, kein Messwert. Eine Übersetzung nach M wird nicht benutzt.
- β₀ ist die Schließzahl der Wandkette (Hopf-Schicht r/R = β, k581 (i)), nicht der Registerwert 0,5494056 des Zählpostulats (Z1). Die zwei Zahlen werden
  nicht gleichgesetzt; der Abstand 2,2·10⁻⁵ relativ bleibt stehen. Das m_W-Fenster wird nur zitiert (Bestand, k358), nicht neu ausgewertet.
- Offene Wahl: Spin-Lift ε der Naht (Teil b). Tachyon-Abbildung und Zeitumkehr kommen nicht vor.

## Hypothesen und Kriterien
- **H545a (Schließung als Eindeutigkeit des Operators; nicht blind):** Die Koeffizienten von D₋,Ring sind über die Naht genau dann eindeutig,
  Γ_n(K(ℓ + L)) = S(τ₀)Γ_n(Kℓ)S(τ₀)ᵀ, wenn K·L ≡ τ₀ (mod P), wobei P die kleinste positive Periode von θ ↦ S(θ)·A·Γ_n(0)·A·S(θ)ᵀ zusammen mit
  θ ↦ S(θ)·C·Γ_n(0)·A·S(θ)ᵀ ist. **Erfüllt**, wenn P = 2π (Rest unter 1e-12, für alle Richtungen n): dann ist die Schließgleichung der Wandkette
  exakt die Bedingung, dass D₋ auf dem Ring existiert, ohne additives π. **Nicht erfüllt**, wenn P = π oder P = 4π; dann werden das Gitter und die
  Treffer im m_W-Fenster [0,54907; 0,54978] berichtet.
- **H545b (Spinor-Vorzeichen; offen):** Auf H₋ ist das wirksame Randvorzeichen σ = ε·(−1)^k (aus S(2πk) = (−1)^k). Vorab festgelegte Kandidaten für
  einen Grund im Bestand: (i) Stetigkeit der Klebung, S(t·τ₀) für t ∈ [0, 1] an die Eins angeschlossen (gibt ε = +1); (ii) die Halbverschiebung der
  Monodromie auf dem Blatt (k781); (iii) der Versatz ½ auf dem Kopien-Kreis (H270 P5). ε gilt als **festgelegt**, wenn (i) bis (iii) dasselbe ε geben
  und keiner eine neue Wahl braucht; sonst als **gesetzt**. Berichtet wird das Spektrum für beide ε an allen vier Schließpunkten.
- **H545c (Ort von β im Spektrum; Erwartung heuristisch, nicht gerechnet):** Mit σ = +1 sind die Impulse p_m = m·β (m ∈ ℤ), mit σ = −1
  p_m = (m + ½)·β. Erwartung: Das Spektrum von D₋,Ring enthält die Werte ±|m·β − 1| (σ = +1), der kleinste Betrag am Ausgang k = 4 ist
  λ_min = 2β₀ − 1 = 0,098835018161872, also β₀ − ½ = λ_min/2. **Erfüllt**, wenn λ_min an allen vier Schließpunkten und für alle Richtungen n
  gleich min_m |m·β_k − 1| (bzw. mit m + ½ bei σ = −1) ist, Rest unter 1e-10. **In abgewandelter Form erfüllt**, wenn λ_min eine andere, für alle
  vier Schließpunkte und alle n gleiche geschlossene Funktion von β_k allein ist (im Skript aus höchstens den Formen |aβ − b| mit
  a ∈ {½, 1, 3/2, 2, 3}, b ∈ {½, 1, 3/2, 3} gesucht; Suchbreite 20 Formen, wird als Look-elsewhere-Zahl berichtet). **Nicht erfüllt** sonst
  (insbesondere bei Abhängigkeit von der Ringrichtung n).
- **Bericht ohne Kriterium:** Spektrum des Kern-Blocks C·H(p)·C (Ladung 3/2) und der vollen 16×16-Matrix; Nullmoden; Entartungen.
- **Kontrolle:** V0 wie oben. Bei k = 3 und k = 5 muss σ = −ε gelten (ungerades k), bei k = 4 und k = 6 σ = +ε; Abweichung macht den Lauf ungültig.

## Urteil, vorab festgelegt
- **trägt:** a und c erfüllt (c auch in abgewandelter Form) und ε nach b festgelegt.
- **trägt teilweise:** a und c erfüllt, ε bleibt gesetzt; oder a erfüllt und c nur für einen Teil der Richtungen bzw. Schließpunkte.
- **widerlegt:** a nicht erfüllt, oder das Spektrum hat keine exakte Beziehung zu β.
- Nur Umbenennung wird offen so genannt: Teil a allein ist erwartbar eine Umformulierung der Schließgleichung (Vektor-Drehung, Periode 2π) und
  zählt ohne c nicht als Fortschritt.

## Folge, vorab festgelegt
- **Seed-Liste:** Kein Eintrag kann durch diesen Test fallen. Z1 (β_sym über das Zählpostulat) bleibt; berührt wird nur die Alternativlesart der
  Wandkette. Erwartung: Zahl der Einträge gleich (6 Zahlen, 1 Bit, 8 Setzungen).
- **Bei „trägt“ oder „trägt teilweise“:** D3 von OP2 bekommt eine neue Fassung (β als Niveauabstand von D₋ auf der Wand, β − ½ als halbe Lücke,
  falls c wörtlich gilt). OP2 bleibt offen: J ist gesetzt, die Sondenkopplung fehlt, und die Wandkette hat ihre eigenen offenen Lesarten
  (Ganzzahligkeit, Minimalität, Bit H540, Träger-Lesart). OP1 bleibt offen.
- **Bei „widerlegt“:** D₋ aus H270 und die Wandkette haben keinen Anschluss; D3 bleibt wie in H270 beim Rest von OP1.
- Register v5.13.0 bleibt in jedem Fall unverändert. Ein Befund zu σ und geradem k (k = 4 als kleinstes gerades k mit β < 1) wäre nachträglich und
  nicht blind; er bekäme eine eigene Vorab-Notiz.
