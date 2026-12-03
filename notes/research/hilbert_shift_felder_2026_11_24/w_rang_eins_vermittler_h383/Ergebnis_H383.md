# H383 · Liefert der Bestand die Rang-eins-Form −g + 4g|v⟩⟨v| des W-Vermittlers? Ergebnis

03.12.2026. Vorab `Vorab_H383.md` (d1c5213). Hauptrechnung k611 (Python/SymPy, `k611_test_h383.py` → `k611_out.txt`), Gegenprobe k611b
(Wolfram, tatsächliche Evaluator-Ausgabe in `k611b_out.txt`; im abgelegten `.wl` sind die Annahmen für μ, Δ, z nachgetragen, dieser Stand ist
nicht eigens neu gelaufen). Rechnung von einem kleinen Modell, Hypothese, Kriterium und Urteil vom starken Modell.

**Urteil: trägt teilweise.** Rang eins ist im Bestand nativ: ein einzelner gelückter komplementärer Modus (`native-operator-link.tex:204–250`)
gibt immer einen Rang-eins-Vermittler λ|b⟩⟨b| auf der Triade. Sein Kopplungsvektor b ist im Bestand aber frei („no native values of μ, Δ or the
triadic matrix elements“). Die Auswahl b ∝ v = (1, 1, √2)/2 braucht eine Zusatzregel, und die naheliegende (axiale Neutralität) steht nicht im
Bestand. Schärfer: Für jeden symmetrischen Rang-eins-Vermittler ist die W-Kanalbedingung allein schon b₃² = 2b₁², also genau die axiale
Neutralität. Die Zusatzregel ist damit eine **Umbenennung** der W-Bedingung, keine unabhängige Begründung. Seed-Liste: **gleich**.

## Kontrolle (exakt 0, Python und Wolfram)
H382-Block H = −g·I + 4g|v⟩⟨v|, Spektrum {3g, −g, −g}, Gewichte ¼, ¼, ½.

## A · P1 und P2 (nicht blind)
Rang eins mit w = (a, a, b): g = λa², χ = λab, ε = λ(b² − a²). Kanalrest χ² − g(3g − ε) = −2a²λ²(2a² − b²).
- **P1 (stärker als vorab formuliert):** schon das Kanalverhältnis (3g, −g) bei z = 3g erzwingt b² = 2a². Mit χ = √2 g folgt b = +√2 a, also w ∝ v.
- **P2:** Σ wᵢ² sᵢ = 2a² − b² = 0 ⇔ b = ±√2 a. Dieselbe Bedingung wie P1.
- Vorzeichen: w′ = (1, 1, −√2)/2 ⊥ v gibt χ = −√2 g, dieselbe Struktur bis auf die Phase von C. Ohne w₁ = w₂ ist a₁² + a₂² = b² ein Kegel, nicht eindeutig.

## B · Katalog des Bestands (blind)
| Eintrag | Rang auf der Triade | w | axialer Transfer | w ∝ v |
|---|---|---|---|---|
| (i) H147-Skalar, gleiche Kopplung | 1 | (1,1,1)/√3 | +⅓ | nein (Kanalrest −2λ²) |
| (ii) einzelner gelückter Modus | 1 | frei | 2a² − b² | nur bei gewähltem b = √2 a |
| (iii) U_C7, P = Sondenebene | 1 | e₃ | −1 | nein (nur ε, kein g, χ) |
| (iv) U_HC | – | Strafe auf H_C, kein Triadenoperator; [H_W, \|v⟩⟨v\|] = 0 folgt aus W, erzeugt es nicht | – | – |
| (v) Selektor C aus #628 und C² | 2 | Anteile mit w₃ = 0 | – | nein |
| (vi) HC-Projektor ½(1 + j) | – | Triade nicht als j-Eigenräume im Bestand | – | – |
| (vii) Torsions-/Axialbilinear | 2 | wie (v), F(t)·C | – | nein |

Die gleich gekoppelte Lesart von (ii) (#627) fällt auf (i) zurück. Fundstellen je Eintrag in `k611_out.txt`.

## C · Axiale Neutralität als Regel? (blind)
- Keine Regel im Bestand erzwingt axiale Neutralität des **Vermittlers**. OP5_Vector_Torsion und OP5_Triadic fordern verschwindende axiale
  Raumquelle nur für die **Anfangsdaten** (u†u = s·I₂).
- Dynamik mit Start u₀ = v und symmetrischem w: d²⟨S⟩/dt²(0) = −2√2·ab(b² − 2a²)λ². ⟨S⟩ ≡ 0 für alle t auf drei Zweigen: w ∝ v, w ⊥ v
  (b = −√2 a) und den S-erhaltenden w₃ = 0 bzw. w₁ = w₂ = 0. 2000 zufällige symmetrische und 2000 allgemeine w ohne weitere Treffer.
- Mit anderen Phasen des spinbilanzierten Startzustands erreicht max|⟨S⟩| auch für w = v den Wert 1. Die Neutralität gilt nur für den Zustand
  in Phase mit v. Die Vorab-Vermutung „⟨S⟩ ≡ 0 genau für w ∝ v“ ist damit **nicht** richtig.

## Hergeleitet / gesetzt / nachträglich
- Hergeleitet: Rang eins aus einem einzelnen gelückten Modus; W ⇔ b² = 2a² ⇔ axial neutraler Kopplungsvektor (für symmetrisches w).
- Gesetzt bleibt: der Kopplungsvektor b (bzw. χ/g_Y = √2 aus H382) und das Vorzeichen von b₃.
- Nachträglich: P1 braucht nur die Kanalbedingung; die Zweige w ⊥ v und w₃ = 0 in Teil C.

## Bilanz H381–H383 (Regel nach zwei „trägt teilweise“)
- H381 (widerlegt): Koframe legt ε nicht fest.
- H382 (teilweise): Spinbilanz legt ε = g_Y fest, Lücke wandert auf χ/g_Y = √2.
- H383 (teilweise): √2 ⇔ Rang eins durch v ⇔ axial neutraler Vermittler; Rang eins ist nativ, der Vektor nicht.
- Die offene Wahl ist in drei Runden nur umformuliert worden (ε, dann χ/g, dann der Vektor b). Das Ziel „W-Kanalverhältnis (3g, −g)“ ist selbst
  gesetzt (Arbeitspunkt z = 3g aus H379/H380). Empfehlung: Strang „Kopplungen des W-Vermittlers“ anhalten oder eine native Quelle für den
  Kopplungsvektor eines einzelnen Modus suchen (etwa ein Modus, der an die Spin-Komponenten mit Clebsch-Gewichten koppelt).
