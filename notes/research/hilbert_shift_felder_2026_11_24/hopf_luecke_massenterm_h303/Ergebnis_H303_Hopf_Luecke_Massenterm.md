# Ergebnis H303 (k520): Die Hopf-Lücke ist die Wirkung einer Drehung in der Tiefe, nicht einer Masse; eine Zahl folgt daraus nicht

Stand 30.11.2026. Vorab-Notiz: `Vorab_H303_Hopf_Luecke_Massenterm.md` (Commit add5445, vor der Rechnung). Anlass: Entscheidung des Autors
„C dann B“ zur Weggabel aus H301; dies ist B. **Zum großen Teil nicht blind** (Teil A und die erste Ordnung von B1 standen vorab auf
Papier); blind waren die Kurve γ_L(μ), die Liste Q und die Zufallskontrolle.

Werkzeuge: Python (sympy, mpmath mit 30 Stellen), `k520_test_h303.py`; Gegenprobe Wolfram Language mit eigener Herleitung in
Polarvariablen, `k520b_gegenprobe.wl`. Beide stimmen in allen gemeinsamen Aussagen und Zahlen überein. Qiskit nicht eingesetzt (keine
Schaltung). Kein RUN_TAPE betroffen.

## Urteil
**Trägt teilweise** (nach der Vorab-Regel: A2 und A3 gelten exakt, keine Zahl folgt ohne neue Setzung).
- Die Zählgleichung enthält einen Term mit der Form eines Massenterms: a(j)² = (j + ½)² − ¼. Er hat das Vorzeichen eines negativen
  Massenquadrats und ist genau die Wirkung einer Phasendrehung längs der Tiefe mit 2q = ½.
- Die Rollen sind gegenüber der Vermutung aus H301 vertauscht: Der Hopf-Wert ist der Fall ohne Drehung, nicht der masselose Fall.
- 2 − γ_L und β_sym folgen daraus nicht. Register unverändert, OP1 offen, β_sym bleibt Zählpostulat.

## Befund

**A1 (exakt).** j(j+1) = (j + ½)² − ¼. Mit n = j + ½ = |G| (H288) ist die Casimir-Fläche a = √(n² − ¼).

**A2 (exakt, zwei Werkzeuge).** Modell K mit Phasengradient längs einer Raumrichtung s, Φ = (v/√2) e^{iqs}:
- Hintergrund: λ₀v² = −m₀² − q² =: A. Das verlangt m₀² < −q², also einen von vornherein negativen Massenterm.
- Dispersion der Schwankungen: (ω² − k² − 2A)(ω² − k²) = 4q²k² (in H301 stand rechts 4ω_rot²ω²).
- Statische Lösungen e^{−κs}: **κ² = m_h² − (2q)²** mit m_h² = 2A.
- Schall längs s: **c_∥² = 1 − 2q²/A = κ²/m_h²**. Stabil (Landau) genau für 2|q| < m_h.

**A3 (exakt).** Wörterbuch D3: m_h = j + ½, 2q = ½. Dann ist κ = a(j) = √(j(j+1)), c_∥² = j(j+1)/(j + ½)², und der zugehörige
Lorentz-Faktor ist 1/√(1 − c_∥²) = 2j + 1, die Dimension der Darstellung. Die Mode j = 0 hat κ = 0 und c_∥ = 0: Die Punktierung ohne
Fläche sitzt genau an der Landau-Schwelle. Jeder Summand e^{−2πγ a(j)} der Zählgleichung ist dann der Abfall einer Mode über die Tiefe 2πγ.

**A4, Vergleich der zwei Wörterbücher.**
| | D1 (H301, Drehung in der Zeit) | D3 (hier, Drehung in der Tiefe) |
|---|---|---|
| Beziehung | γ_L = 2 − m₀²/ω² | a² = n² − (2q)² |
| Hopf-Wert γ_L = 2 | m₀ = 0, Drehung läuft | q = 0, keine Drehung (Spektrum j + ½) |
| unser Wert 1,8647 | m₀²/ω² = 0,1353 | 2q = ½ (Spektrum √(j(j+1))) |
| Massenterm m₀² | positiv, Ablesung macht ihn negativ | muss negativ gesetzt werden |

In D3 ist die Lücke die Drehung selbst. Die Lesart 1 aus H301 („das negative Massenquadrat ist eine Ablesung“) überträgt sich nicht: Für
eine Drehung im Raum braucht Modell K das negative Massenquadrat als Eingabe.

**B1, Familie a_μ(j) = √((j + ½)² − μ²).**
| μ | γ_L(μ) | (2 − γ_L)/μ² |
|---|---|---|
| → 0 | 2 | (7 − 8 ln 2)/3 = 0,484941 (exakt, nicht blind) |
| 0,1 | 1,995131 | 0,486882 |
| 0,3 | 1,954709 | 0,503239 |
| 0,5 | 1,864700 | 0,541201 |

In Modell K ist 2 − γ_L exakt proportional zu m₀². In der Zählgleichung wächst der Koeffizient bis μ = ½ um 11,6 %. Das lineare Gesetz
aus D1 gilt in der Zählgleichung also nicht; ein von μ unabhängiges Ω² gibt es nicht. Nötig wäre Ω²(½) = 1,847743.

Vorab feste Liste für Ω² (zehn Werte, Fenster ±0,003 in γ_L): neun liegen außerhalb. **Ω² = γ_L** liegt im Fenster: 2 − γ_L = 1/(4γ_L)
hat die Lösung γ_L = 1 + √3/2 = 1,866025 (Abstand +0,0013), β = 0,549699, m_W = 80,3742 GeV (+1,5σ gegen PDG 2026 nach H271; im 2σ-,
nicht im 1σ-Fenster). Das ist ein Listentreffer, kein Befund: Er folgt nicht aus D3, das lineare Gesetz, auf dem er steht, gilt in der
Zählgleichung nicht, und bei zehn Listenwerten mit einem Fenster von 0,006 auf einer Spanne von etwa 0,26 sind rund 0,2 Treffer zu
erwarten. Nachträglich gelesen heißt er (γ_L − 1)² = ¾ = a(½)².

**B2 (blind), Liste Q.** Neun Mittelwerte über die Gewichte p_j der Zählgleichung (mittlere Schallgeschwindigkeit, mittlere Fläche,
mittlere Dimension und andere) gegen neun Ziele aus β_sym: **kein Treffer** (kleinste Abweichung 6,5 %). ⟨c_∥²⟩ = 0,8257, ⟨a⟩ = 1,3158,
⟨2j+1⟩ = 2,8432.

**B3 (Kontrolle).** 4,25 % der zufälligen β′ haben mit derselben Liste mindestens einen Treffer.

**Nachträglich gesehen, nicht verwendet.**
- Ω²(½) = 1,847743 liegt 8,9·10⁻⁶ neben 2 cos(π/8) = 1,847759. Keine Identität (γ_L wäre 1,864701 statt 1,864700, Abstand 1,2·10⁻⁶,
  bei 12 gerechneten Stellen).
- Das Gewicht der kleinsten Punktierung p_½ = 2^(1−γ_L) = 0,549161 liegt 4,5·10⁻⁴ neben β_sym. Bekannt aus H165 und r67, dort schon als
  Zufall geführt.

## Lesart
1. **Die Lücke hat eine Herkunft, aber keine neue.** Die −¼ ist dieselbe Zahl wie in −G² = 2C + ¼ (H288): das Quadrat des Gewichts ½
   im Spin-Lift. H303 zeigt, dass sie in einem Feldmodell als Drehung der Phase längs der Tiefe wirkt (Ganghöhe 2π/q = 8π Tiefeneinheiten
   in den Einheiten, in denen m_h = j + ½ ist). Das ist eine zweite Schreibweise von H288, kein Grund für die Casimir-Fläche.
2. **Hopf ist der ruhende Fall.** Ohne Drehung gilt das glatte Spektrum und γ_L = 2 exakt (k245). Die Abweichung unseres Werts vom
   Hopf-Wert misst in dieser Lesart, dass die Phase längs der Tiefe dreht.
3. **Schwelle bei j = 0.** Die Drehrate ½ ist genau die kritische für die niedrigste Mode. Das passt zur Schwellen-Lesart aus H301
   (dort: β_sym als Landau-Geschwindigkeit), ist aber eine andere Größe und liefert β_sym nicht.

## Hergeleitet, gesetzt, nachträglich
| Größe | Status |
|---|---|
| a² = n² − ¼; Abfallrate κ² = m_h² − (2q)² und c_∥² = κ²/m_h² im Modell K | **hergeleitet** (exakt, zwei Werkzeuge) |
| Lorentz-Faktor 2j + 1; j = 0 an der Schwelle | **hergeleitet** innerhalb von D3 |
| erste Ordnung (7 − 8 ln 2)/3; Kurve γ_L(μ) | **gerechnet** |
| Wörterbuch D3: m_h = j + ½ je Mode, 2q = ½ | **gesetzt** (ein Turm von Lücken; Modell K hat nur eine) |
| negatives m₀² in D3 | **gesetzt** (nötig, nicht erklärt) |
| Zählregel (M alle j, T nur j = ½, Gewicht 2) | **gesetzt** wie im Bestand; von D3 nicht berührt |
| Ω² = γ_L, 2 cos(π/8), 2^(1−γ_L) | Listentreffer beziehungsweise **nachträglich**, kein Befund |

## Bilanz der Setzungen (H301 bis H303)
| Test | Urteil | gesetzt | hergeleitet | wohin die offene Wahl gewandert ist |
|---|---|---|---|---|
| H301 | widerlegt als Quelle | Modell K, c_s = β_sym | −μ² als Ablesung; Hopf-Wert skalenfrei | β_sym ↔ m₀²/ω² = 2 − γ_L; λ₀ frei |
| H302 | widerlegt | λ⁰ = (g⁰² + g′⁰²)/8, Maßstab M_Z | Urrelation = Quadrat der Eichladungen | Maßstab; kein Grund für die Urrelation |
| H303 | trägt teilweise | D3 (m_h = j + ½, 2q = ½), m₀² < 0 | κ² = m_h² − (2q)²; γ = 2j + 1; Schwelle bei j = 0 | Casimir- gegen glatte Fläche ↔ Drehung ja oder nein |

Keine der drei Runden hat eine Setzung des Bestands ersetzt. Die offene Wahl von OP1 steht nach H303 dort, wo sie nach H288 stand:
Warum zählt M mit der Casimir-Fläche und nicht mit |G| = j + ½. Das Ziel („Higgs-Sektor liefert β_sym oder eine Higgs-Zahl“) war selbst
gesetzt (H301). Die Frage entsteht nicht nur in einer gewählten Zerlegung: Die −¼ steht unabhängig vom Modell K in der Zählgleichung.

## Weggabel (Entscheidung des Autors)
1. **Strang anhalten (Empfehlung).** Die Idee „Higgs-Feld als Ablesung“ ist mit H301 bis H303 durchgeprüft; H301 bis H303 bleiben als
   Notizen stehen.
2. **Companion-Runde r86** aus H301 bis H303 (negatives Ergebnis mit den exakten Beziehungen des rotierenden Feldes), ohne Änderung am
   Register.
3. **Drehung in der Tiefe direkt an der Feldregel prüfen.** Blinde Frage: Gibt die Feldregel ψ′ = uψ mit dem Spin-Lift G als Erzeuger von
   sich aus Abfallraten √(j(j+1)) (dann wäre die Casimir-Fläche Folge) oder j + ½? Das berührt den offenen Grund der Zählregel direkt,
   ist aber nach H288 (K3 nicht erfüllt) eher nicht zu erwarten.

## Grenzen
- Modell K ist ein Spielzeugmodell; D3 ordnet jeder Mode j ein eigenes K zu. Ein einzelnes Feld mit dem ganzen Turm ist nicht gebaut.
- Die Familie a_μ ist eine von mehreren möglichen Verbindungen zwischen glatter und Casimir-Fläche.
- Die Trefferschätzung für die Liste in B1 (rund 0,2) ist überschlagen, nicht ausgezählt.
- Lauf 1 des Skripts gab den Schall-Grenzwert als `oo*sign(...)` aus (falscher Zweig im Grenzübergang, `k520_out_lauf1_anzeige.txt`);
  berichtigt wurde nur diese Anzeige, alle Zahlen sind gleich.
- Wolfram: erster Aufruf lief in die Zeitgrenze; danach endliche Summe bis k = 300. Warnungen in `k520b_out.txt`, kein Wert betroffen.

Vergeben: H303, k520 (k520, k520b). Nächste frei: H304, k521; Companion-Runde r86 (r85 durch PR #512 belegt; vor Vergabe gegen `main`
und offene Zweige prüfen).

## Dateien
`Vorab_H303_Hopf_Luecke_Massenterm.md`, `k520_test_h303.py` (`k520_out.txt`, `k520_out_lauf1_anzeige.txt`), `k520b_gegenprobe.wl`
(`k520b_out.txt`).
