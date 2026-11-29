# Ergebnis H254 (k471): K₂-Term direkt am Spinorfeld der drei Kopien

**Datum:** 2026-11-29. **Vorab:** `Vorab_H254_K2_Spinorfeld.md` (Commit b74d63b, vor der Rechnung). **Rechnung:** `k471_test_h254.py` → `k471_out.txt`;
**Gegenprobe:** `k471b_gegenprobe.wl` → `k471b_out.txt` (Wolfram, eigener Cayley-Dickson-Aufbau, exakt und symbolisch in x; alle Werte stimmen auf 12 Stellen).
**Einstufung:** überwiegend nicht blind (Struktur von Hand vorab abgeleitet, so in der Vorab-Notiz ausgewiesen). Blind waren die Seiten B1, die
Richtungsunabhängigkeit B2, die Modellzahlen B3, B4 und B5.

Hinweis zum Ablauf: Die erste Fassung von k471 entstand in einem Thread, der vor dem Push abbrach. Das Skript wurde hier nach der Vorab-Notiz neu
aufgebaut; die Zahlen stimmen mit dem damals gemeldeten Zwischenstand überein (a = −122°, −32,27°, −31,13°, Faktor 2/3).

**Urteil nach Vorab:**
- **K₂ im Wortlaut (W2): widerlegt.** Lage a = −150° + δ_ν = −122,27° (umgekehrtes Vorzeichen +57,73°), beide außerhalb des Fensters [−40°, −18°];
  Stärke √6, also von der Ordnung 1.
- **Gesamt: trägt teilweise.** Die Stromvariante W1 (a = −30° − x = −32,27°) und die Antwort auf den Versatz W2Δ (a = −30° − x/2 = −31,13°) liegen
  im Fenster, aber **nur mit einem gesetzten Vorzeichenbit** (Vorzeichen von c₂ bzw. Reihenfolge im Kommutator). Mit der vorab festgelegten
  Reihenfolge (d5, Feld zuerst) liegen sie genau gegenüber (+147,73° bzw. +148,87°). Die Stärke stimmt bei W2Δ erst mit einem **nachträglichen
  Faktor 2/3**; bei W1 gar nicht.
- Eingefrorene Vorhersagen (Register v5.6.0) sind nicht berührt. OP4 bleibt offen, φ bleibt Messzahl.

## Befunde
| Kandidat (ν-Feld, Kern 45°, Gegenüber-Regel) | f_anti | a_W (d5) | a_W (Vz. gesetzt) | κ_W | κ*(a_W), Regel (iv) | κ_W/κ* | mit 2/3 |
|---|---|---|---|---|---|---|---|
| W2: K₂ im Wortlaut | 1 | −122,27° | +57,73° | √6 = 2,4495 | – | – | – |
| W1: Strom, erste Ordnung | 1 | +147,73° | **−32,27°** | √6 = 2,4495 | 0,064025 | 38,3 | 25,5 |
| W2Δ: Antwort auf den Versatz | 1 | +148,87° | **−31,13°** | 2√6·sin(x/2) = 0,09694 | 0,063541 | 1,526 | **1,017** |

- **A (nicht blind): f_anti = 1 für alle Kandidaten**, der Umlauf ist null. Jede Kopien-Amplitude der Form cos/sin(δ + 2πk/3) ist auf den Kanten
  umlauffrei, liegt also in G_anti.
- **Exakte Formen (Wolfram, symbolisch):** a(W2) = −150° + δ_ν, a(W1) = 150° − x, a(W2Δ) = 150° − x/2; κ(W2Δ) = 2√(3 − 3 cos x) = 2√6 sin(x/2).
  κ(W2Δ)/κ_iii(a) = (6 − √3 x − 3x²)/4 + …, also 3/2 im Grenzfall x → 0 (bei x = φ: 1,4817 gegen Regel (iii), 1,5256 gegen Regel (iv)).
- **Orientierung (d3):** Mit der anderen Zuordnung Kante ↔ Kopie spiegeln sich die Lagen (W1 +32,27°, W2Δ +31,13°, auch mit gesetztem Bit nicht
  im Fenster). Das Fenster braucht also Gegenüber-Regel **und** das gesetzte Vorzeichenbit.
- **Kernwahl (d1):** starrer Kern κ_s = cos 3δ − sin 3δ·e₈ gibt dieselben Kantenwerte wie der Kern bei 45°.
- **Kontrolle geladenes Feld Ψ_e:** −47,27° bzw. −46,13° (mit gesetztem Bit), außerhalb.
- **B1 (blind):** Die Vorzeichen der Kernanteile im Sedenionen-Produkt stimmen mit der Handrechnung: Jordan-Teil o_k, Kommutator −i·ô_k,
  ⟨e₈, A_Ψ w_k⟩ = −4b·o_k, K₂(Ψ, w_k) = 4b² + 4(1 − o_k²). Damit liegt W1 nach (d5) gegenüber dem Fenster, wie vorab von Hand erwartet.
- **B2 (blind):** Bei 200 zufälligen Richtungen p ist die Spannweite von a_W höchstens 10⁻¹², von κ_W 10⁻¹⁵. Richtungen q ⊥ p tragen nichts bei
  (Rest 3·10⁻¹⁶). Die volle Sedenionen-Form reduziert sich exakt auf ℍ_p.
- **N5:** K₂(Ψ_e, Ψ_ν) = 8(2 + cos Δ)·sin²(Δ/2) mit Δ = δ_ν − δ_e = π/12, unabhängig vom gemeinsamen Versatz (bei x = 0 und x = φ: 0,40424589).
  **K₂ trägt von sich aus keine Skala in φ.** Die Skala in W2Δ kommt allein aus der Differenz Vakuum minus Baum.
- **B4 (blind):** −κ·j₀₁ ohne Abzug des Umlaufs gibt dieselbe PMNS-Matrix wie κ·X(−30°) (Rest 6·10⁻¹⁶). Der Umlauf fällt im Massenfit heraus.
- **B5 (blind):** Der Kopie-Kopie-Block ⟨w_k, A_ν w_l⟩, als Ladungsbasis gelesen, liegt nur zu 22,6 % in G_anti. Diese Lesart trägt nicht.

**B3 (blind in den Zahlen): volles Modell mit Regel (iv)** („θ₁₃ = H207-Wert“, H252):
| Lage | θ₁₂ | θ₂₃ | δ_CP | J | m_ββ (+++/Vorzeichen) |
|---|---|---|---|---|---|
| −30,00° (Referenz H252) | 0,30497 (+0,21σ) | 0,49458 (+1,45σ) | 100,94° | 0,03253 | 3,919 / 3,422 meV |
| −32,27° (W1, Vz. gesetzt) | 0,30376 (+0,02σ) | 0,49460 (+1,45σ) | 101,78° | 0,03240 | 3,900 / 3,404 meV |
| −31,13° (W2Δ, Vz. gesetzt) | 0,30437 (+0,12σ) | 0,49459 (+1,45σ) | 101,36° | 0,03246 | 3,910 / 3,413 meV |

- W2Δ mit eigener Stärke κ_W (ohne 2/3): θ₁₃ +7,8σ, θ₁₂ −1,4σ. Mit 2/3·κ_W: θ₁₃ −1,22σ, θ₁₂ +0,07σ, θ₂₃ +1,44σ, δ_CP 101,5°.
- W1 mit eigener Stärke √6 (auch mit 2/3): kein Massenfit.
- Die drei Lagen −30°, −31,13°, −32,27° unterscheiden sich in θ₁₂ um weniger als 0,2σ. Die Daten trennen sie nicht.

## Was a = −30° bedeutet (Rückwärtssuche, nicht blind, exakt)
- G_anti ist genau der Raum der **Kantenströme ohne Umlauf** in der Ortsbasis: e₁ = (−j₀₁ + j₁₂)/2, e₂ = (j₀₁ + j₁₂ − 2j₀₂)/(2√3), Umlauf
  U = j₀₁ + j₁₂ + j₀₂ ⊥ G_anti. Die sechs Kantenrichtungen ±j_ab liegen auf den Halbschritten ±30°, ±90°, ±150°.
- **a = −30° heißt: ein Strom auf der einzelnen Kante (0,1).** Mit Regel (iii) ist die ganze θ₁₂/θ₁₃-Störung P₀₁ = −i·√2·tan x = −0,05600 i;
  das ist bis auf die Drehung um i der Wert √2·o₂ = −√2·sin x = −0,05596 der Kopie 2 (Regel (iv): −0,05150 i).

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt, zweifach gerechnet):** f_anti = 1 für jede Kopien-Amplitude; die Lagen −150° + δ_ν, 150° − x, 150° − x/2; κ(W2Δ) = 2√6 sin(x/2);
  K₂ zwischen den Sektoren hängt nur an π/12; Reduktion auf ℍ_p für jede Richtung p.
- **Widerlegt:** K₂ im Wortlaut als Quelle von Lage und Stärke.
- **Gesetzt (neu, nur für diesen Test):** (d3) Gegenüber-Regel Kante ↔ Kopie, (d4), (d5). Für das Fenster zusätzlich **ein Vorzeichenbit** gegen (d5):
  Vorzeichen von c₂ (in k290 frei) bzw. Reihenfolge Kopie vor Feld.
- **Nachträglich:** der Faktor 2/3 (Rahmenzerlegung u = (2/3)·Σ o_k w_k der drei Kopien). Mit ihm stimmt die Stärke von W2Δ auf 1,7 % (Regel (iv))
  bzw. −1,2 % (Regel (iii)). Er zählt nach der Vorab-Notiz nicht.
- Unverändert bleiben alle Setzungen aus H246–H252, insbesondere `theta13-fixed-by-phi` und `copy-index-labeling`.

## Einordnung
- Die Lage −30° war in H249–H252 eine Halbschritt-Setzung. W2Δ liefert dafür einen Mechanismus: die Antwort des K₂-Terms auf den gemeinsamen Versatz,
  verschoben um −x/2. Offen sind dabei genau zwei Dinge: das Vorzeichenbit und der Faktor 2/3.
- Der Faktor 2/3 ist der Kehrwert des Rahmenfaktors 3/2 dreier Vektoren im 120°-Abstand (Σ w_k w_kᵀ = (3/2)·P auf ℍ_p). Ob er aus einer Variation des
  K₂-Terms nach den Kopien-Amplituden (duale Rahmenbasis) folgt, ist ein eigener Test.
- Das Vorzeichenbit entspricht der Wahl L(e₈) gegen R(e₈) aus H251; ob beide dieselbe Wahl sind, ist offen.
- Regel „Bilanz der Setzungen“: H252 trug teilweise (grob), H253 war widerlegt, H254 trägt teilweise. Das sind keine zwei aufeinanderfolgenden
  „trägt teilweise“ zur selben Voraussetzung; trägt der nächste Test zum Vorzeichen oder zur Stärke wieder nur teilweise, ist vorher eine Bilanz fällig.

## Werkzeuge
Python (numpy/scipy) für Sedenionen und Massenfit, Wolfram für die exakten Kernanteile und die symbolischen Formen in x. Qiskit und HDL-Vergleich sind
nicht einschlägig (keine Schaltung, kein endlicher Auswahlablauf).

Vergeben: H254, k471. Nächste frei: H255, k472.
