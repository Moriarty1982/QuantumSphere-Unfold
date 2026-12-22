# Vorab-Notiz H631: Folgt aus der Bauregel der Störung P, welche Zahl die neutrale Form N̂ trägt?

**Stand:** 22.12.2026, vor der Rechnung festgelegt. Wahl des Autors vom 22.12.2026 (Karte „Trägt N̂ dieselbe Zahl wie P“, Folgetest
aus H630).
Nummern: H631, k906 (gegen main 5f0a906 und die jüngsten Remote-Zweige geprüft), Runde voraussichtlich v5-r148.
Modell: Claude Fable 5.2 (Cloud-Thread) für Hypothese, Kriterien und Urteil; Bestandssuche durch einen Subagenten (Sonnet, nur lesend);
Rechnung, Gegenprobe und Notizen durch Subagenten (Sonnet) und Wolfram.

**Blindheit (offen gesagt):** überwiegend nicht blind. Nicht blind: Teil a (die Bauregel P ∥ L(Δo) mit Δo = o(π/6 − x) − o(π/6)
steht in H261/H451, c = √2·o_k in H263; dass P und N̂ dann dieselbe Variable tragen, sieht man vor der Rechnung), Teil c (alle
Zahlen der Ein-Zahl-Varianten stehen in H630, Fassung b2) und die Erwartung zu Teil d (H630 e fand keine Bestandsstelle). Blind:
Teil b (Zahl und Stabilität der Fixpunkte der Abbildung x ↦ x_C(x), geschlossene Form) und die Größe der Regelverletzung in Teil a3.

## Frage

Im vollen Modell ist M = C(ρ, δ_e) + P und der Re-Sektor trägt N̂(π/6 − x). H630 ließ offen, ob in N̂ der Versatz x_A (Phase der
Massen) oder x_C (Phase von C allein) steht, und rechnete auch gemischte Fassungen (P mit x_A, N̂ mit x_C; dort geht der θ₁₃-Zug
von −1,22 auf −0,06). Frage: Legt die Bauregel von P fest, (1) dass P und N̂ dieselbe Zahl tragen, und (2) welchen Wert diese Zahl
hat, ohne Neutrino-Daten?

## Vorwissen geprüft

- H261 (trägt): „Massen sehen den Überlapp o_k (N̂ unverändert), Ströme den Anteil c_k = ⅔·o_k“. H451 (trägt mit Vorbehalten):
  P ∥ L(Δo), Δo = o(π/6 − x) − o(π/6), o_k = cos(δ + 2πk/3); π/6 ist der Re-Baum; P(o_Baum) = 0 ist zusätzliche Eingabe (= S3).
  H263: in N̂ ist c = l_min − 1 = √2·o_k. H254: κ als „Antwort auf den Versatz“.
- Code `abhaengigkeiten_modellgroessen_k525/k525_modell.py`: in `full_model` steht x an drei Stellen (κ, Lage a = −a₀ ∓ x/2, N̂ über
  π/6 − x), alle dieselbe Variable `p["phi"]` = 0,0395773407; `mixing(P, x_nu, …)` erlaubt getrennte Werte, k905 nutzte das (b1).
- H630 (widerlegt): Ein-Zahl-Fassungen (b2) χ² = 6,72 (x_A), 3,44 (x_C), 3,56 (x_S = 0,0413848, Selbstkonsistenz), 3,54 (M_Z);
  gemischte Fassungen (b1) 3,06 / 2,92 / 3,70. H496: ρ² = 1 − κ²/3; „P hängt von φ ab, φ nicht von (ρ, δ_e)“; keine Quelle sagt,
  ob Z2 an C oder an M gelesen wird. H497 (widerlegt): kein Wörterbuch für M = C + P.
- H221/r73.4 (gemeinsame Drehung, ohne P), H273 (gemeinsamer Versatz ist Setzung), H207 (κ = tan x, alte Stärkeregel, Datenabgleich),
  H253 (Kommutator, widerlegt), H269 (eine Drehung, widerlegt), H446–H449 (Prüfgleichung im Re-Sektor exakt nur bei x = 0, legt
  keinen Wert fest), H498/H499 (Drehungsform nur im Im-Sektor).
- Kein früherer Test fragt, ob die Bauregel die Gleichheit oder den Wert festlegt (H630 nennt genau das als Folgetest).
- Ruhend und nicht berührt: Herleitung des Werts von φ (r74) und Z2.

## Aufbau (gesetzt, mit Herkunft)

Bauregel R_P (H261, H451): P = λ·c_N·L(Δo(x)) mit Δo(x) = o(π/6 − x) − o(π/6), λ = ⅔ (Z4), Normierung c_N so, dass
κ = λ·6√(2/3)·sin(x/2) (k525). N̂(π/6 − x) nach k525 (K = ⅔). Abbildung F: x ↦ x_C(x) = π/12 − δ_e(x) (mod 2π/3, wie `x_C_of`
in k905), wobei (ρ, δ_e) an die geladenen Massen angepasst werden, wenn P mit x gebaut ist. x_A ist die Phase der Massen bei K = ⅔
und hängt nicht von x ab.

## Frame und Versatz

Alle Größen sind dimensionslose Formparameter der Massenmatrizen in der Generationsbasis, Rechen-Frame wie in k525 (Massen als
Projektionen, keine Übertragung zwischen M, T, P). Die Mischungswinkel werden wie in k525/k905 verglichen (dieselbe Behandlung wie
im Register; ob dort die Maske H45 enthalten ist, wurde in H630 nicht geprüft und wird hier nicht verändert). Ein gemeinsamer
Faktor ändert weder x noch die Fixpunkte. Übertragene Vergleiche werden nicht gerechnet, weil keine Größe zwischen Frames
verglichen wird; das ist eine Festlegung, kein Ergebnis.

## Kriterien

**a (Gleichheit, nicht blind).** Erfüllt, wenn exakt (sympy und Wolfram) gilt:
a1 ‖Δo(x)‖ = √6·sin(x/2) und daraus κ(x) wie in k525 bis auf die feste Normierung; die Richtung von Δo in der Ebene senkrecht zu
(1, 1, 1) ist die Lage a(x) aus k525 (bis auf die dort festen Vorzeichen `edge`, `s` und a₀);
a2 die Einträge von N̂(π/6 − x) sind Funktionen genau desselben Vektors o(π/6 − x) (c = √2·o_min, b aus der Differenz der beiden
anderen), also P = P[o_ν − o_Baum] und N̂ = N̂[o_ν] mit demselben o_ν;
a3 (blind in der Zahl) Regelverletzung der gemischten Fassung: ‖P(x_A) − P(x_C)‖/‖P(x_A)‖ und der Winkel zwischen beiden; berichtet.
Folge, wenn a1 und a2 gelten: Fassungen mit x_P ≠ x_N̂ (H630 b1) sind keine Stellungen der Bauregel.

**b (Wert aus dem Im-Sektor, blind).** F auf x ∈ [0; 0,2] mit Schritt 0,0005 und Nullstellensuche für F(x) − x. Erfüllt, wenn
alle drei gelten: b1 genau ein Fixpunkt x_S im Intervall; b2 |F′(x_S)| < 1 (anziehend); b3 x_S stimmt auf 10⁻⁸ mit einer
Zahl überein, die der Bestand schon führt und die ohne Neutrino-Daten bestimmt ist (x_A; oder die H496-Zahl 0,0413848, das wäre
dann nur die Bestätigung von H630 V_S, nicht blind). Zusätzlich berichtet: F(x_A) (= x_C), F′, und ob F(x) − x_A eine
geschlossene Funktion von κ(x) ist (Wolfram-Suche, höchstens Form α·κ² + β·κ⁴, exakt oder auf 10⁻⁹; nachträglich, kein Kriterium).

**c (Daten, nicht blind).** Mit Teil a zählen nur Ein-Zahl-Fassungen. Aus k905 (nachgerechnet): χ² und z_R für x_A, x_C, x_S, M_Z
in Fassung b2. Erfüllt, wenn der Abstand zwischen bester und schlechtester mindestens 4 ist und die beste z_R ≤ 2 hat. (Nach H630:
6,72 − 3,44 = 3,28, also voraussichtlich nicht erfüllt.) Zusatz, rückwärts bestimmt und so benannt: Minimum x* von χ²(x) über
x ∈ [0,035; 0,048] in der Ein-Zahl-Fassung mit 1σ-Bereich (Δχ² = 1).

**d (Bestand).** Erfüllt, wenn eine Bestandsstelle (über die oben genannten hinaus, gezielte Suche nach „gemeinsamer Versatz“,
„common offset“, „Z2 … C“, „Phase von C“, „Selbstkonsistenz“, „fixed point“ in notes/research und den Schichtdateien) festlegt,
an welcher Im-Größe der gemeinsame Versatz gelesen wird (Phase der Massen von M, Phase von C, Fixpunkt). Fundstellen wörtlich in
`k906_bestand.txt`.

## Urteil nach Wortlaut

- **trägt:** a, b und d erfüllt (Gleichheit und Wert folgen; dann könnte in S3 der Zusatz „gemeinsam“ auf die Bauregel
  zurückgeführt werden).
- **trägt teilweise:** a erfüllt und genau eines von b, d erfüllt.
- **nur umbenannt:** a erfüllt, b und d nicht erfüllt (die Gleichheit ist die Bauregel selbst, der Wert bleibt gesetzt).
- **widerlegt:** a nicht erfüllt.
c entscheidet das Urteil nicht, wird aber berichtet.

## Seed-Liste

Der Test könnte den Teil „mit gemeinsamem Versatz“ von S3 senken (auf H261/H451 zurückführen) und klären, an welcher Größe Z3
gelesen wird. Ein Eintrag fällt nur bei „trägt“; die Streichung bleibt Entscheidung des Autors. Erwartung: Zahl bleibt gleich
(6 Zahlen, 1 Bit, 8 Setzungen).

## Werkzeuge

Python (numpy, sympy, mpmath; `k906_test_h631.py`, Ausgabe `k906_out.txt`, Funktionen aus k525/k905 importiert oder wörtlich
übernommen), Wolfram Language als Gegenprobe (`k906b_gegenprobe.wl`, `k906b_out.txt`; exakte Identitäten a1, a2 und die Fixpunkte
unabhängig neu gelöst), `vergleich.json` mit höchstens 64 Dezimalwerten. Qiskit ist nicht geeignet (keine Schaltung). Messwerte
wie in k905 (NuFIT 6.1, nicht neu am Original geprüft).
