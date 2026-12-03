# H382 · Legt die Spinbilanz der OP5-Triade die Kopplungen des W-Vermittlers fest? Ergebnis

03.12.2026. Vorab `Vorab_H382.md` (0596ec9). Hauptrechnung k610 (Python/SymPy, `k610_test_h382.py` → `k610_out.txt`), Gegenprobe k610b
(Wolfram, tatsächliche Ausgabe `k610b_out.txt`), Nachtrag k610c (`k610c_rang_eins.py` → `k610c_out.txt`). Rechnung von einem kleinen Modell,
Hypothese, Kriterium und Urteil vom starken Modell.

**Urteil: trägt teilweise.** Ein stationärer, symmetrischer, spinbilanzierter Zustand der spin-umklappenden Triade legt ε = g_Y fest (für jedes χ).
Damit wandert die Lücke von W auf das eine Verhältnis χ/g_Y = √2. Kein Kandidat des Bestands gibt √2. Dynamisch (Axialspin null für alle t)
wird ε = g_Y nur mit der Zusatzbedingung A ≡ B ausgezeichnet. Die spin-umklappende Dreierkopplung ist selbst gesetzt. Seed-Liste: **gleich**.

## Kontrollen (exakt 0, Python und Wolfram)
ε = 0, χ = g: {2g, −g, −g}; ε = 2g, χ = g: H(1,1,2) = 3g(1,1,2); Schur des geraden Blocks g + 2χ²/(z − ε), Differenzkanal −g;
(3 : −1) bei z = 3g ⇔ χ² = g(3g − ε).

## A · Spin-diagonale Kopplung (nicht blind)
u†u ∝ I₂ bleibt unter H ⊗ I₂ erhalten (1e-15) und legt keine Sondengewichte fest (z. B. (0,82, 0,33, 0,84) bei ε = 0). Wie in #628/H381.

## B · Spin-umklappende Triade, Eigenzustand (nicht blind)
Im invarianten Raum (A↑, B↑, C↓): H(1,1,√2)/2 − (g + √2χ)(1,1,√2)/2 = (0, 0, (ε − g)/√2) ⇒ **ε = g für jedes χ**, Axialspin null, z = g + √2χ.
Mit dem W-Arbeitspunkt z = 3g: **χ = √2 g**. Dann Spektrum {3g, −g, −g}, Schurquotient (3g, −g), Rang(H − 3g) = 2. Andere gerade Eigenzustände
haben S = 0 nur bei ε = g; der antisymmetrische hat S = 1. Ausnahme: auf der Entartungskurve χ² = g(g + ε) mischen sich antisymmetrischer und
gerader Zustand; diese Kurve schneidet die W-Kurve χ² = g(3g − ε) **nur** bei (ε, χ) = (g, √2 g).

## C · Spinbilanz für alle t (blind)
S(t) ≡ 0 verlangt genau einen geraden Eigenzustand plus beliebige Beimischung des antisymmetrischen. Kreuzstrom (1 + 3m)/(4(1 − m)) mit
m = −|g − ε|/(2R), R = √(((g − ε)/2)² + 2χ²); er verschwindet nur auf |g − ε| = χ. Für alle anderen (ε, χ) gibt es Lösungen (988/990 Rasterpunkte,
2 Fehlschläge vermutlich Entartungspunkte). ε = g wird nur mit A ≡ B ausgezeichnet (dann Kreuzstrom ¼); χ = √2 g wird nicht ausgezeichnet.
Im vollen 6-dim Raum ist S ≡ 0 für alle (ε, χ) trivial erfüllbar (ψ₂ = ψ₁).

## D · Kandidaten für χ/g (blind)
| Kandidat | χ/g | ε/g | √2? |
|---|---|---|---|
| (i) gleiche Norm pro Sonde | 1 | 2 (über W) | nein |
| (i) gleiche Norm pro normierter Summe | 1/√2 | 2,5 (über W) | nein |
| (ii) HC mit gleichen Hälften auf (s, p) | frei | 1 | nur über W |
| (iii) Virial V₁₂ = V_⊥ bei ε = g | 1/(2√2) | 1 | nein; allgemein z = 3g/2, unvereinbar mit 3g |
| (iv) Spur gerade Ebene | 2 | −1 | nein |
| (iv) Spur ganze Triade | √3 | 0 | nein |
| (v) gleiche Kreuzströme | 2 | −1 | nein |

Nachträglich zu (ii): Die HC-Fairness auf der geraden Ebene gibt dasselbe ε = g wie die Spinbilanz.

## Nachträglich (k610c)
Am W-Punkt ist der Triadenblock exakt **Ω_△ = −g I + 4g |v⟩⟨v|** mit v = (1, 1, √2)/2, also ein Rang-eins-Vermittler durch genau den
spinbilanzierten Zustand (Gewichte ¼, ¼, ½), verschoben um −g. Gleichwertig: Spektrum {3g, −g, −g} (Entartung des antisymmetrischen Kanals mit
einem geraden). Das ist eine kompakte Umformulierung der beiden Bedingungen (ε = g, χ = √2 g), keine Herleitung.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet:** ε = g aus stationärer symmetrischer Spinbilanz; χ = √2 g aus W; Entartungs- und W-Kurve schneiden sich nur dort.
- **Gesetzt:** spin-umklappende Dreierkopplung (T_i⊥ ∝ σ_x), Stationarität bzw. A ≡ B, Zuordnung der Triade zum W-Vermittler (#627), z = 3g.
- **Offen:** χ/g_Y = √2 (kein Kandidat des Bestands), gemeinsame Ablesung.

## Grenzen
Symmetrische Reduktion (Ω₁ = Ω₂ = 0, T = 1 bzw. σ_x); keine Raumabhängigkeit, kein Koframe; Raster C mit 990 Punkten. Keine Schaltung, kein Qiskit.

## Weggabel (für den Autor)
(a) Ruhen; H382 in die nächste Runde v5-r10 (Empfehlung, wenn kein Grund für die Rang-eins-Form in Sicht).
(b) H383: Ist die Rang-eins-Form Ω_△ + g = 4g |v⟩⟨v| nativ, etwa als Schließungsfunktional Λ[M₁₆, P] oder als Vermittler durch den
spinbilanzierten Zustand (Projektor-Struktur wie der HC ½(1 + j))?
(c) Die zweite Lücke von W: gemeinsame Mehrkern-Ablesung.
