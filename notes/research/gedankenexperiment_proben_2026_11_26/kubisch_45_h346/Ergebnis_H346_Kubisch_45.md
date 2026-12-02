# Ergebnis H346 (k573): Die x³-Bewegung mit 45° am Ende führt genau auf den Baum, φ folgt nicht

**Stand 02.12.2026.** Vorab-Notiz `Vorab_H346_Kubisch_45.md` (Commit 391d4df; großteils nicht blind, dort offengelegt). Skripte `k573_test_h346.py`
(Python, numpy/sympy/scipy; Ausgabe `k573_out.txt`), Gegenprobe `k573b_gegenprobe.wl` (Wolfram exakt; Ausgabe `k573b_out.txt`); alle gemeinsamen Zahlen
gleich. Qiskit nicht geeignet, kein HDL/MMA-Vergleich. Kein Guard berührt; OP1 und OP4 offen.

## Gesamturteil: **trägt teilweise** (wie vorhergesagt)

| Teil | Ergebnis | Urteil |
|---|---|---|
| K-a (reell) | Bahn y = k t³ ist ungerade ⇒ ein Punkt auf die elektrische, der andere auf die magnetische Seite (J-Paar). Der Endwinkel hängt an der Skala der senkrechten Achse: R1 (Sehne 45°) gibt Endtangente 71,57°, bei Achsenskala ½ bzw. 2 aber 56,31° bzw. 80,54°. Kein Bestandswinkel getroffen (71,57° liegt 1,04° neben arccos ⅓, 18,43° 3,43° neben 15°). | **trägt**: 45° ist in der reellen Skizze Konvention (Einheitenwahl wie c = 1), kein Inhalt |
| K-b (komplex) | Endrichtung 45° unter w = z³ ⇒ Anfangsrichtungen 15°, 135°, 255° (Abstand 120°: drei Generationen). Brannen bei δ = 15°: Massen exakt {0, 3 − 3√3/2, 3(2 + √3)/2}, K = ⅔, m_μ/m_τ = 7 − 4√3 = 0,0718 (+20,7 % gegen Daten), m_e = 0. Kern-Kubus (F/√2)³ = −1 genau bei 45° (H290 bestätigt). Gemessene Phase 12,732°, also 2,268° = 0,03958 rad neben 15° (= φ). | **trägt** (Baum), φ folgt nicht |

## Was das heißt
1. **Die x³-Bewegung ist die richtige Form, um auf 45° zu kommen, aber sie landet auf dem Baum.** Liest man „x³“ als dritte Potenz einer Phase, dann
   sind die drei Startrichtungen, die nach dem Kubus unter 45° laufen, genau 15° + k·120°. Das sind die drei Generationen am Im-Baum (H294, H322):
   Koide K = ⅔ stimmt, das Elektron ist masselos, μ/τ liegt 21 % daneben. Die Natur sitzt um φ = 2,27° neben diesem Punkt.
2. **Die 45° selbst stehen schon im Bestand:** (F/√2)³ = −1 genau dann, wenn der Kern bei 45° steht (H290). Deine Bewegung „dritte Potenz bis 45°“ ist
   damit dieselbe Aussage wie H290, nur als Bahn gezeichnet.
3. **In der reellen Skizze trägt der Winkel nichts.** Weil Zeitachse und E/B-Achse verschiedene Einheiten haben, kann man jede Bahn durch Umskalieren
   auf 45° bringen. Erst mit einer festen Einheit (c = 1, Minkowski-Lesart H318) hätte 45° Inhalt, dann wäre es der Lichtkegel. Die Ungeradheit von x³
   ist dagegen echt: Sie verteilt die zwei Punkte auf die zwei Seiten, wie der Tausch J (H324: ½ : ½).
4. **Bilanz:** Die neue Lesart benennt den Baum neu („Kubus-Bahn mit 45° am Ende“). Sie verschiebt die offene Zahl nicht; φ bleibt Messzahl
   (Ruheregel H290/H291). Sie liefert keine Abweichung vom Baum.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt):** Kubikwurzeln, Baum-Massen, K = ⅔, Skalenabhängigkeit des reellen Winkels.
- **Gesetzt:** dass „x³“ die dritte Potenz der Phase ist (Lesart K), und dass das Ende bei genau 45° liegt.
- **Nachträglich:** keine neuen Treffer; die Nähe 71,57° zu arccos ⅓ (1,04°) ist kein Treffer nach dem Vorab-Maß (0,1°).

## Möglicher Ausweg (für den Autor)
Eine Abweichung vom Baum gäbe es nur, wenn das Ende **nicht** genau bei 45° liegt, sondern um 3φ = 6,80° daneben (weil der Kubus den Winkel
verdreifacht). Ob irgendetwas im Bestand diesen Versatz liefert, ist die bekannte Frage nach φ (H290/H291: φ nur in Ladung 3/6 messbar, 3φ).
Empfehlung: nicht weiter verfolgen, solange kein neuer Baustein für φ kommt.

Vergeben: H346, k573, k573b. H347 ist dem Vorzeichen-Thread zugesagt; nächste Nummern vor Vergabe gegen main und offene Zweige prüfen.
