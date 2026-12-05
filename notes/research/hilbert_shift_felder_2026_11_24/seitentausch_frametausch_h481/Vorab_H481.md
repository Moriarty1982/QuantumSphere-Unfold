# Vorab H481 · Wählt „fest unter Seitentausch und Frame-Tausch“ die Kern-Moden?

Datum 05.12.2026, vor der Rechnung festgeschrieben. Rechnung k712 (Python, numpy/sympy/mpmath), Gegenprobe k712b (Wolfram). Ordner
`seitentausch_frametausch_h481/`. Modell: Fable für Hypothese, Kriterium, Vorwissen und Urteil; Rechnung durch ein kleineres Modell.
Auftrag des Autors: 05.12.2026, 22:10 MEZ „weiter“ zur nächsten Frage aus H480.

**Blindheit: überwiegend nicht blind.** Aus H480 (K3c) ist bekannt, dass der Raum der Moden, deren Ladung der Seitentausch κ umkehrt, ab k = 2
größer ist als das Kern-Paar (n = 4: k + 1; n = 8, k = 2: 11). Aus H475 ist bekannt, dass Invarianz unter J_B, C, J_L und dem Kern-Stabilisator
den Kern nicht wählt (Stabilisator lässt k + 1 Moden), und aus H98, dass das Gewicht 2j + 1 mit γ_L = 2,1515 alle Fenster verfehlt. Erwartet wird
deshalb „nein“. Blind sind: die genaue Zerlegung nach Kern- und Richtungsladung, die Abhängigkeit von n (K2), der Schnitt mit dem Zentralisator
(K3), die β-Werte der sich ergebenden Zählungen (K4) und n = 16.

## Vorwissen geprüft
- **H480** (`horizont_seiten_h480/`): κ = Algebra-Inversion auf der Wand; κGκ⁻¹ = −G auf dem Kern, +G auf den Richtungen; J_B, C: −G überall;
  V₁ = Kern-Paar, V_k größer für k ≥ 2; die Kern-Moden sind Eigenvektoren von (J_B)⁻¹κ.
- **H474** (`gewicht_zwei_s1_h474/`): Gewicht 2 = J_B-Bahn {w₀^k, conj(w₀)^k}; J_B paart aber jede Ladungsstufe.
- **H475** (`nur_kern_zaehlt_h475/`): 15 Kombinationen von Invarianzen (J_L, J_B = ±1, Stabilisator, C) wählen den Kern für kein k ≥ 2; trennend ist
  nur |q| = 3k/2. Dort wurde κ (volle Konjugation) nicht geprüft und nur Invarianz „f fest“, nicht „Bild unter κ = Bild unter J_B“.
- **H476**: größte Ladung = Seite (1 + J)/2 des lichtartigen Randes, gesetzt. **H98**: Gewicht 2j + 1 verfehlt alle Fenster.
- Nicht gefunden: die Bedingung „bei fester Frequenz ist das Bild auf der anderen Seite der Frame-Partner“ als Auswahlregel.

## Hypothese
Eine Zählung von M, die unter dem Seitentausch κ und unter dem Frame-Tausch J_B zugleich fest ist, enthält je Grad nur die zwei Kern-Moden.
Genauer: Eine Mode f fester Frequenz (Eigenmode von 𝓛_G, S6) zählt genau dann, wenn ihr Bild auf der anderen Seite (κ_*f) bis auf eine Phase
ihr Frame-Partner (J_B*f) ist. Dann wäre C1 („nur Kern“) durch eine Bedingung aus S1, S6 und der Wand ersetzt.

## Aufbau
Wie k710/k704: Turm mit allen Wänden −1, n = 4, 8, 16, e = äußere Einheit, G = −½L(e) − R(e), C, J_B = L(e)C, κ = diag(1, −1, …, −1).
H_k = harmonische Polynome vom Grad k, lineares A wirkt als f ↦ f∘A⁻¹. G zerfällt in Kern- und Richtungsblock (H480 K3b); 𝓛_K und 𝓛_D sind
die Lie-Ableitungen längs des Kern- bzw. Richtungsblocks, 𝓛_G = 𝓛_K + 𝓛_D.
- **K1 (Ladungen, auf Papier erwartet):** 𝓛_K und 𝓛_D vertauschen; κ_* bildet (q_K, q_D) auf (−q_K, q_D) ab, J_B* auf (−q_K, −q_D). Folge: Für
  eine Mode fester Frequenz ist κ_*f ∝ J_B*f nur mit q_D = 0 möglich, und F_k := Raum, den diese Moden aufspannen, ist ker 𝓛_D auf H_k.
  Prüfen: F_k direkt (Eigenvektoren von (J_B*)⁻¹κ_* in den 𝓛_G-Eigenräumen) gegen ker 𝓛_D.
- **K2 (Auswahl, Kern der Frage):** D_k = dim F_k und Zerlegung nach q_K, für n = 4 (k ≤ 6), n = 8 (k ≤ 3), n = 16 (k ≤ 2).
  **Erfüllt**, wenn D_k = 2 und F_k = span{w₀^k, conj(w₀)^k} für alle geprüften k ≥ 1 und alle n.
- **K3 (mit Zentralisator, blind):** 𝔷 = {A ∈ so(n): A wirkt nur auf den Richtungen, [A, G] = [A, κ] = [A, J_B] = 0}. dim 𝔷 und
  S_k = dim{f ∈ F_k: 𝔷 annulliert f}. **Erfüllt**, wenn S_k = 2 für alle geprüften k ≥ 1.
- **K4 (Zahlen):** Zählung Σ_{k≥1} N(k)·x^(f(k)/f(1)) = 1 mit Casimir-Fläche, T wie im Register (2 Zustände bei j = ½), γ_L = −log₂ x, β; für
  N(k) = 2 (Kontrolle, 0,5494056), N(k) = D_k (je n, soweit eine Formel in k erkennbar ist; sonst die berechneten Werte mit Abbruch-Hinweis),
  N(k) = S_k, N(k) = k + 1. Fenster [0,549074; 0,549784]. **Erfüllt**, wenn eine Zählung außer N = 2 im Fenster liegt.
- **K5 (was trennt, Kontrolle):** in F_k die Dimension von (i) |q_K| = 3k/2, (ii) Moden ohne Abhängigkeit von den Richtungen, (iii) Moden,
  die in w₀ holomorph oder antiholomorph sind. Erwartet je 2 (drei Fassungen der verbleibenden Setzung).

## Urteil, vorab festgelegt
- **trägt:** K2 erfüllt. Dann ersetzt die Bedingung C1; ob sie aus dem Bestand folgt oder eine neue Setzung ist, wird getrennt beurteilt.
- **trägt teilweise:** K2 nicht erfüllt, aber K3 erfüllt (Kern mit Zentralisator gewählt) oder K4 erfüllt.
- **widerlegt:** K2, K3 und K4 nicht erfüllt.

## Seed-Liste
Stand 6 Zahlen, 1 Bit, 8 Setzungen. Senken könnte der Test den Teil C1 von S2 (nur bei „trägt“ und wenn die Bedingung aus S1, S6 folgt).
Sonst bleibt die Zahl gleich.

## Grenzen, vorab
Flacher Raum, nur das Muster mit allen Wänden −1; H_k numerisch (Toleranz 10⁻⁹) bis zu den genannten Graden. „Feste Frequenz“ meint Eigenmoden
von 𝓛_G; in entarteten Eigenräumen wird der aufgespannte Raum verglichen, nicht einzelne Vektoren.
