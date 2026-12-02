# Ergebnis H350 (k577): Casimir-Brücke an der Naht – Planck-Spalt (H304) und Masse aus M (H301) zugleich

Stand 02.12.2026. Vorab-Notiz: `Vorab_H350_Casimir_Bruecke.md` (Commit 0b1d454, vor der Rechnung). **Teilweise nicht blind** (K-1 elementar,
Größenordnung von K-2 überschlagen; blind waren die genauen Werte und K-3).

## Urteil
**Widerlegt** nach der Vorab-Regel: Planck-Spalt und Masse aus M zugleich geben allein keinen zulässigen Austauschterm. Die Idee I8 bleibt bestehen,
braucht aber eine Zutat mehr: eine Unterdrückung um mindestens den Faktor 14 bzw. 80 im Exponenten (siehe unten).

## Befund
**K-1 (Naht).** J (w ↦ −1/w) ist unitär mit Determinante 1, also eine Drehung der Sphäre; Abstände ändern sich nicht (2000 bzw. 500 Zufallspaare,
Abweichung ≤ 1,3·10⁻¹⁵). Der Spalt ist von der M-Seite und der T-Seite gleich lang. Nach H304 sind die Planck-Längen beider Seiten aber verschieden
(L1: ℓ_T = 1,3655 ℓ_M; L2: ℓ_T = 0,7323 ℓ_M). „Eine Planck-Länge von beiden Seiten“ geht nur mit einem zusätzlichen Schub an der Naht,
η = ¼ ln γ_L = ½ artanh(β_sym²) = 0,155775, den J nicht enthält.

**K-2 (Stärke).** g² = exp(−2 m ε) mit ω = 1/ℓ und ε = ℓ (die einzige absolute Wahl):

| Masse | M-Seite | T-Seite L1 | T-Seite L2 |
|---|---|---|---|
| m₀ = √(2 − γ_L) ω = 0,3678 ω | 0,479 | 0,366 | 0,583 |
| m_gap = 2ω cosh(artanh β_sym) = 2,394 ω | 8,3·10⁻³ | 1,4·10⁻³ | 3,0·10⁻² |

Alle Fälle liegen weit über der Cassini-Schranke 3,4·10⁻⁵. Nötig wäre ω·ε ≥ 13,99 (Cassini) bzw. 81,58 (r50) für m₀ und ≥ 2,15 bzw. 12,54 für m_gap.
Der Bestand legt ω·ε nicht fest; die Wahl ω = 1/ℓ_P ist zu schwach unterdrückt.

**K-3 (blind, Liste fest).** Ein Treffer: Die r50-Schwelle für m_gap (12,5371) liegt 0,23 % unter 4π (12,5664). Erwartete Zufallstreffer etwa 0,18
(32 Vergleiche, ±1 %). Zudem ist r50 eine obere Schranke, keine Messung: Der Treffer heißt nur, dass bei ω·ε = 4π der Term genau an der Schranke
läge. **Kein Befund**, nur notiert. Keine Hierarchiezahl (ln(M_Pl/v) = 38,4 usw.) trifft eine Schwelle.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet:** J ist eine Isometrie; Zusatzschub η = ½ artanh(β_sym²) als Bedingung für gleiche Planck-Spalte; die acht Stärken; die Schwellen.
- **Gesetzt:** Spalt = Planck-Länge (A2, Lesart des Autors von H304); Feldmasse aus H301 (m₀ oder m_gap; H301 hat c_s = β_sym gesetzt); Austausch als
  Yukawa-Überlapp e^(−2mε) (A4); ω = 1/ℓ als einzige absolute Wahl.
- **Nachträglich:** keine.

## Was übrig bleibt (für I8)
Die Kombination wäre zulässig, wenn ω·ε im Bereich ≥ 14 (Cassini) bzw. ≥ 82 (r50) für m₀ läge, also wenn der Spalt einige zehn Schwingungen von M
lang ist oder M langsamer als die Planck-Frequenz dreht. Der Zusatzschub η = ½ artanh(β_sym²) an der Naht ist eine neue, klar benannte Größe; ob er aus
der Feldgleichung folgt, ist offen. I8 bleibt zurückgestellt; Auslöser jetzt: eine nicht gesetzte Zahl für ω·ε.

## Werkzeuge und Grenzen
Python (`k577_test_h350.py`, `k577_out.txt`), Wolfram Language unabhängig (`k577b_gegenprobe.wl`, `k577b_out.txt`; nur Warnungen zu Hilfssymbolen;
ein erster Aufruf scheiterte am Dienst, „Service Unavailable“, und wurde wiederholt). Qiskit und HDL nicht einschlägig. Grenzen: Austausch nur als
Yukawa-Faktor, keine volle Casimir-Rechnung mit Spalt (die masselose Casimir-Energie fällt nur als Potenz und unterdrückt noch schwächer); R und P
tragen nach H304 keine Planck-Länge.
