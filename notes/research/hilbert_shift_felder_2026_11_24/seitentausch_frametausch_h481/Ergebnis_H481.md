# Ergebnis H481 · „Fest unter Seitentausch und Frame-Tausch“ wählt die richtungsneutralen Moden, nicht den Kern

Datum 05.12.2026. Vorab `Vorab_H481.md` (Commit d8cf50e, vor der Rechnung, unverändert). Rechnung `k712_seitentausch_frametausch_h481.py` →
`k712_out.txt` (Python, numpy/mpmath, 42,5 s), Gegenprobe `k712b_gegenprobe.wl` → `k712b_out.txt` (Wolfram, exakt für n = 4, k ≤ 4, dazu die
Konjugationsrelationen für n = 4, 8 und die Zahlen aus K4; keine Abweichung; n = 8, 16, K3 und K5 nur in Python). Hypothese, Kriterium,
Vorwissen und Urteil: Fable. Rechnung und Gegenprobe: Sonnet-Subagent.

## Urteil: widerlegt
K2, K3 und K4 sind nicht erfüllt. Die Bedingung wählt die Kern-Moden nur bei Spin ½.

## Befunde
| Teil | Befund | Status |
|---|---|---|
| K1 | 𝓛_K und 𝓛_D vertauschen. κ kehrt die Kern-Ladung um und lässt die Richtungs-Ladung stehen, J_B kehrt beide um (Reste ≤ 4·10⁻¹⁵). Der direkt berechnete Raum F_k („Bild auf der anderen Seite = Frame-Partner, bei fester Frequenz“) ist in allen 11 Fällen genau ker 𝓛_D, also der Raum der richtungsneutralen Moden. | erfüllt (erwartet) |
| K2 | D_k = dim F_k. n = 4: 2, 3, 4, 5, 6, 7 (= k + 1, k ≤ 6), Kern-Ladungen −3k/2, −3k/2 + 3, …, +3k/2, je einfach. n = 8: 2, 11, 20. n = 16: 2, 51. F_k ist nur bei k = 1 das Kern-Paar. | nicht erfüllt |
| K3 | Zentralisator 𝔷 auf den Richtungen: Dimension 0 (n = 4), 3 (n = 8), 21 (n = 16). Mit ihm bleiben S_k = k + 1 Moden (n = 4: k ≤ 6; n = 8: 2, 3, 4; n = 16: 2, 3), dieselbe Ladungsleiter wie bei n = 4. | nicht erfüllt (blind) |
| K4 | N(k) = 2: β = 0,5494056 (Kontrolle). N(k) = k + 1: γ_L = 2,1515010, β = 0,6044682, außerhalb des Fensters. Für D_k bei n = 8, 16 keine geprüfte Formel, nicht gerechnet. | nicht erfüllt |
| K5 | In F_k je genau 2 Moden mit (i) |q_K| = 3k/2 und (ii) ohne Abhängigkeit von den Richtungen (alle n, k). (iii) „holomorph oder antiholomorph in w₀“ gibt 2 nur bei n = 4; bei n = 8, k = 2: 10, k = 3: 18; n = 16, k = 2: 50. | (i), (ii) wie erwartet; (iii) trennt nicht |

## Was das heißt
1. **Die Bedingung ist „keine Ladung auf den Richtungen“.** Weil der Seitentausch κ nur die Kern-Ladung umkehrt und J_B beide, sind κ-Bild und
   Frame-Partner einer Mode fester Frequenz genau dann gleich, wenn die Mode keine Richtungs-Ladung trägt. Das sind die Kern-Moden und dazu
   alle Moden, in denen die Richtungen nur neutral vorkommen.
2. **Mit dem Zentralisator kommt das volle Spin-Multiplett heraus.** Verlangt man zusätzlich Festigkeit unter allem, was mit G, κ und J_B
   vertauscht, bleiben je Grad k + 1 = 2j + 1 Moden mit den Kern-Ladungen −3j, …, +3j in Schritten von 3. Das ist die Entartung 2j + 1 der
   SU(2)-Zählung der Literatur. Ihr γ_L = 2,1515 ist das Paar, das schon in H98 alle Fenster verfehlt. Die zwei Kern-Moden sind die Enden
   dieser Leiter (m = ±j); das Register zählt nur sie.
3. **C1 bleibt gesetzt, in zwei gleichwertigen Fassungen.** Innerhalb der richtungsneutralen Moden trennen genau „größte Ladung“ (H475) und
   „hängt gar nicht von den Richtungen ab“. Die dritte Fassung (holomorph in der Kern-Koordinate) trennt ab n = 8 nicht.
4. **Was die Bedingung leistet.** Sie erklärt, warum die Leiter des Kerns die Schrittweite der Kern-Ladung hat und warum bei Spin ½ nichts zu
   wählen ist. Die Wahl „nur die Enden“ gegenüber „das ganze Multiplett“ ist genau der Unterschied Gewicht 2 gegen 2j + 1, und den entscheidet
   die Rechnung nicht.

## Hergeleitet / gesetzt / nur umbenannt / nachträglich
- Hergeleitet (exakt bzw. numerisch bis 10⁻⁸): F_k = ker 𝓛_D; D_k und S_k wie oben; S_k = k + 1 an allen geprüften (n, k).
- Blind: Zentralisator-Dimensionen, S_k, n = 16, K5 (iii). Nicht blind: D_k > 2 ab k = 2 (aus H480), β für 2j + 1 (aus H98; vorab auf 0,60
  überschlagen).
- Gesetzt wie bisher: C1 („nur größte Ladung je Grad“ = „Mode hängt nur vom Kern ab“), C2.
- Nur umbenannt: C1 als „von den 2j + 1 richtungsneutralen Moden zählen nur m = ±j“.
- Nachträglich: Die Gleichheit S_k = 2j + 1 mit der Literatur-Entartung ist nach der Rechnung bemerkt; geprüft ist nur die Zahl, keine
  Darstellungstheorie (ob die Leiter ein SU(2)-Multiplett des Bestands ist, vgl. H364).

## Seed-Liste
Zahl der Einträge **gleich** (6 Zahlen, 1 Bit, 8 Setzungen). Vermerk bei S2: „Seitentausch-Bild = Frame-Partner bei fester Frequenz“ wählt die
richtungsneutralen Moden; mit dem Zentralisator sind das 2j + 1 je Spin (β = 0,6045, außerhalb); C1 ist die Wahl der zwei Enden m = ±j.

## Grenzen
Flacher Raum, nur das Muster mit allen Wänden −1. n = 4 bis k = 6, n = 8 bis k = 3, n = 16 bis k = 2; S_k = k + 1 ist an diesen Fällen
geprüft, nicht allgemein bewiesen. Wolfram deckt n = 4 (k ≤ 4), die Matrixrelationen und K4 ab. Unbrauchbare Zwischenläufe (behoben, Kriterien
unverändert): im ersten Python-Lauf eine falsch gerichtete Bisektion in K4, im ersten Wolfram-Lauf ein geschütztes Symbol.

## Mögliche nächste Frage (nicht gerechnet)
Gewicht 2 gegen 2j + 1 ist jetzt die scharfe Form von C1. Offen ist, ob S6 (positive Frequenz) zusammen mit J_B aus der Leiter −3j … +3j genau
die Enden auszeichnet, etwa weil nur sie unter der Uhr von G eine einzige Frequenz je Grad tragen, die mit dem Grad wächst.
