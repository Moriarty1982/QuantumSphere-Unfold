# H411 · Folgt „geladenes Lepton im Kern“ (Rest von CT-003) aus der Massenwand oder der Koide-Lage? Vorab

03.12.2026, vor jeder Rechnung festgeschrieben. Auftrag: Marc, Karte „Geladenes Lepton im Kern prüfen“ (Weggabel (b) aus H410).
Hypothese, Kriterium und Urteil schreibt das starke Modell. Katalog, Rechnung und Gegenprobe macht das kleine Modell.

## Ausgangslage
- **H410 (trägt teilweise):** Unter S6 (i = I := sign(c)·R(e₈) auf dem Ein-Teilchen-Raum E₊) tragen nur Q^L_{±e₈} den Inhalt einer Generation. Der Typ L ist damit hergeleitet.
- Übrig ist ein physikalisches Bit. Entweder liegt e⁺ (q = 1) im Kern span{1, e₈} mit |G| = 3/2 und ν (q = 0) auf span{e₇, e₁₅} mit |G| = ½, oder umgekehrt.
- Gemeinsames Umdrehen von sign(c) und Achse ist Konvention. CT-003 heißt jetzt „geladenes Lepton im Kern“ und ist nur durch die Lesart in H247 gestützt.
- **H375:** Mit G als ortsabhängiger Masse (Jackiw–Rebbi, Γ₈G = ½ + J) bindet der Antikink genau den Kern (Rate 3/2), der Kink genau die 14 Richtungen (Rate ½). Der Kern trägt dort kein Teilchenetikett.
- **H247, H379, H380:** Koide- bzw. Brannen-Ablesung. Die Massenwurzeln √m_k ∝ cos κ + cos(δ + 2πk/3) setzen sich aus einem Kernteil (Winkel κ, Z2: 45°) und einem Richtungsteil (Brannen-Phase δ) zusammen. Die Ablesung gilt im Im-Sektor (geladen, c = 1) und im Re-Sektor (neutral, c = 0), nach H170 als Imaginär- und Realteil derselben Form G = −(s + iv)².

## Vorab-Analyse (nicht blind, auf Papier)
- Auf dem Kern gilt L(e₈) = R(e₈), also G = −(3/2)R(e₈). Auf span{e₇, e₁₅} gilt L(e₈) = −R(e₈), also G = −½R(e₈). Auf den farbigen Richtungen gilt nach H290 ebenfalls G = −½·(Zeit-Einheit).
- Damit ist G auf E₊ (bei c > 0) gleich −|G|·i: Der Kernzustand hat die Ruhe-Rate 3/2, alle sieben übrigen Zustände (der zweite neutrale Zustand und 6 farbige) die Rate ½.
- Die zwei Wahlen (Q^L_{+e₈} bzw. Q^L_{−e₈} bei festem sign(c)) gehen ineinander über, wenn man auf E₊ die Kernlinie mit der Linie in span{e₇, e₁₅} tauscht. Dieser Tausch vertauscht nicht mit G. Das Bit ist also bezüglich G physikalisch, wie in H410.
- **Erwartung zu (K2), Ruhe-Rate als Masse:** Liest man |G| als Ruhemasse, ist der Kernzustand der schwerste der ganzen Generation, schwerer als u und d̄. Das widerspricht beiden Wahlen, sobald die Quarks mitzählen. Nur unter den Leptonen allein (ν leichter als e) wählt es „e⁺ im Kern“. Diese Ordnung ist eine Messgröße.
- **Erwartung zu (K1), Wand:** Die G-Wand sieht nur |G|, nicht die Ladung. Sie bindet den Kernzustand und die sieben übrigen Zustände an verschiedene Wände, unabhängig von der Wahl. Eine Auswahl ergibt sich nur, wenn eine Konsistenzbedingung des Bestands an die Ladung der Wandzustände geknüpft ist (etwa ganzzahlige oder verschwindende Ladung der Wand nach Jackiw–Rebbi). Ob es eine solche Bedingung im Bestand gibt, ist offen.
- **Erwartung zu (K3), Koide/Brannen:** Das Massenwurzelfeld mischt den Kern mit Kopienrichtungen ψ^k e₇. Ob es auf E₊ unter einer der beiden Wahlen ein reiner Ladungszustand ist, ist nicht auf Papier klar.
- **Gesamterwartung:** eher „widerlegt“. Das ist eine Erwartung, keine Rechnung.

## Hypothese
„Geladenes Lepton im Kern“ folgt aus einem hergeleiteten Ergebnis des Bestands, ohne Messwerte und ohne Lesart. Kandidaten:
- **(K1) Massenwand (H375, H376):** Die G-Wand auf E₊ mit Ladung. Ladungen der gebundenen Zustände an Kink und Antikink, Jackiw–Rebbi-Ladung der Wände (±½·Σq der Nullmoden) und des Wandpaars, je für beide Wahlen. Gewählt ist nur, was eine Bedingung des Bestands für genau eine Wahl erfüllt.
- **(K2) Ruhe-Rate (S6, H375):** |c|·|G| als Ruhe-Energie der Ein-Teilchen-Zustände, verglichen mit der Massenordnung je Generation (Leptonen allein und mit Quarks).
- **(K3) Koide- und Sektorablesung (H247, H379, H380, H170):**
  - Ladungsinhalt des Massenwurzelfelds (Kernteil plus Kopienrichtungen) auf E₊ unter beiden Wahlen.
  - Ob der Im-Teil der Form aus H170, gelesen mit i := I (S8, ℂ-lineares Wörterbuch), unter einer Wahl der Ladung q = 1 entspricht.

## Vorwissen geprüft
- H410 (`vorzeichenbit_s6_h410/`, k638, Katalog k638_katalog.md), H409, H408, H407, H404 (S6).
- H375 (`massenwand_nullmode_h375/`, k603), H376 (Wandpaar), H374.
- H247 (`spin_lift_kreis_h247/`, k464: Kern 3/2, Richtungen ½, Lesart „geladenes Lepton : Down-Quark“), H288 (|G| = j + ½), H290 (G auf ℂ⁷ = −i/2, Kern −3i/2).
- H379 (`zwei_drittel_h379/`), H380 (`kern_hc_halb_h380/`, K = ⅔ ⇔ Kern fair unter C), H384, H318, H392.
- H99, H168, H169 (σ-Parität, Ladungskonjugation als Lesart), H170 (`delta_h170/`, Re/Im derselben Form).

## Test
- **A (nicht blind, exakt):**
  - G auf E₊ für beide sign(c): Ruhe-Raten je Zustand (Kern, span{e₇, e₁₅}, farbig) bestätigen.
  - Den Tausch der zwei neutralen Linien auf E₊ angeben und zeigen, dass er nicht mit G vertauscht.
- **B (blind, Katalog):**
  - Wo verlangt der Bestand eine Bedingung an die Ladung von Wandzuständen (Jackiw–Rebbi-Ladung, Ganzzahligkeit, Neutralität)?
  - Wo verknüpft er Im-/Re-Sektor (H99, H168–H170) mit einem Ein-Teilchen-Zustand oder mit dem Kern?
  - Wo benutzt er eine Massenordnung (geladen schwerer als neutral) als Eingabe?
  - Je Fundstelle Status (hergeleitet, gesetzt, Lesart, Erkundung).
- **C (blind, rechnend):**
  - (K1): Wandzustände der G-Wand auf E₊ mit ihren Ladungen; Jackiw–Rebbi-Ladung je Wand und Wandpaar; je Wahl und sign(c).
  - (K2): Rangfolge der Ruhe-Raten gegen die gemessene Massenordnung je Generation (PDG-Mittelwerte; Neutrinos nach H227), je Wahl.
  - (K3): Zerlegung des H247-Feldes F(θ) (Kern plus Richtungsteil, mit Kern bei 45°) und der H170-Teile auf E₊ in Ladungsräume unter beiden Wahlen. Gewicht je Ladung q.
- **D:** Tabelle Kandidat × (Wahl „e⁺ im Kern“ | Wahl „ν im Kern“ | wählt? | Status der Grundlage).

## Kriterium
- **trägt:** Ein Kandidat wählt genau eine der zwei Wahlen aus einem hergeleiteten Bestandsergebnis, ohne Messwert und ohne Lesart. Kein anderer Kandidat wählt die Gegenwahl. CT-003 entfällt ganz.
- **trägt teilweise:** Wählen kann nur eine Lesart oder eine qualitative Messeingabe (etwa „Neutrino leichter als geladenes Lepton“ mit |G| als Ruhe-Rate). Diese Wahl muss mit dem übrigen Bestand verträglich sein, auch mit den Quarks. CT-003 wird auf diese Lesart umbenannt.
- **widerlegt:** Eine der folgenden Lagen tritt ein:
  - Kein Kandidat wählt.
  - Die wählenden Kandidaten widersprechen einander oder den Daten (etwa die Massen-Lesart, sobald die Quarks mitzählen).
  - CT-003 bleibt dann wie nach H410.

## Seed-Liste
Kein Seed-Eintrag betroffen (CT-003 ist ein Gegenterm). Erwartet: **gleich, 7 Zahlen, 2 Bits, 9 Setzungen.** Bei „trägt“ verliert das Gegenterm-Register einen Platzhalter.

## Werkzeuge
- Katalog `k639_katalog.md`.
- Python `k639_test_h411.py` → `k639_out.txt`. Bausteine aus `../vorzeichenbit_s6_h410/k638_test_h410.py`.
- Wolfram-Gegenprobe `k639b_gegenprobe.wl` → `k639b_out.txt`.
- Kein Qiskit (keine Schaltung, kein Messproblem).
