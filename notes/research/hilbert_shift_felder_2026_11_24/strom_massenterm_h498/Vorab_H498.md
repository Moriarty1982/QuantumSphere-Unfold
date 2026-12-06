# Vorab-Notiz H498 · Legt der Bestand fest, wie die Störung P (Kantenstrom) in die Massenmatrix kommt? Additiv oder als Drehung?

**Stand:** 06.12.2026, vor der Rechnung festgelegt. Teilweise nicht blind (K0 Kontrolle; K1 steht analytisch fest, siehe unten). Blind sind K2 bis K4.
Anlass: Der Autor wählte am 06.12.2026 um 05:26 MEZ die Karte „Regel Strom zu Massenterm? (H498)“. Hypothese, Kriterien, Vorwissen und Urteil: Fable.
Rechnung, Gegenprobe und Notizen: kleines Modell. Skript `k729_strom_massenterm_h498.py` (Python, sympy exakt, mpmath, numpy; Bausteine aus
`notes/research/abhaengigkeiten_modellgroessen_k525/k525_modell.py`), Gegenprobe `k729b_gegenprobe.wl` (Wolfram).

## Frage
H497 hat offen benannt: P ist als Kantenstrom definiert (H261, H263, H264), wird im vollen Modell aber additiv in die Massenmatrix der geladenen Leptonen
gesetzt (M = C(ρ, δ_e) + P, k525 `full_model`, `solve_charged`). Eine Regel Strom → Massenterm steht nirgends. Hypothese: Die Ströme sind im Bestand
Erzeuger (H264: j_ab ↔ σ·[u_a, u_b] als Lie-Homomorphismus). Ein Erzeuger wirkt auf einen Operator durch Konjugation. Dann wäre die volle Massenmatrix
M_D = e^{iX} C(1, δ) e^{−iX} mit einem aus P bestimmten X, und die additive Form C + P wäre ihre erste Ordnung. M_D hat exakt das Spektrum von C:
ρ = 1 und K = ⅔ gelten dann für C und für die volle Matrix zugleich, und die Frage „Kern aus C oder aus M“ (H496, H497) entfällt.

## Vorwissen geprüft
- H246 (`theta12_z3_h246`): G = rein ℤ₃-geladener Störraum (dim 6), G_anti ⊂ G (dim 2) enthält K₂; eine Störung, die mit T kommutiert (Klasse 0),
  lässt die Eigenvektoren unverändert; Klasse-0-Anteile fangen Skala und ρ auf. Daraus folgt (nicht blind): P ∈ G_anti steht senkrecht auf allen
  zirkulanten Matrizen span{1, T, T²}, also auf dem Kommutanten von C.
- H496: Spur(P) = 0, Spur(CP) = 0 (zwei der drei Orthogonalitäten), Spur(M²) = 3 + 3ρ² + κ²; ρ² = 1 − κ²/3 gleicht die zweite Ordnung aus.
- H495: bei ρ = 1 mit additivem P sind die Massen 2 bis 14 Prozent falsch (passt zu einer Verschiebung zweiter Ordnung κ² gegen den kleinen Eigenwert 0,04).
- H264 (`woerterbuch_g2_h264`): Ströme ↔ Kommutatoren, „nur Vorzeichen σ, Lie-Homomorphismus“, als Lesart gesetzt. H293/H295: Prüfgleichung der Ströme.
- H300 (`bilder_zusammen_h300`): Massen-Operator C(1, d) = 1 + (1/√2)(e^{Id}g + (e^{Id}g)⁻¹) auf dem Spann der drei Richtungen, I = −2G; ohne P;
  T3: der Umlaufstrom erzeugt die ℤ₃ nicht.
- H261: Stärke κ = 4√(2/3) sin(φ/2) aus der Versatz-Lesart (ein Versatz ist eine Verschiebung, also eine Drehung um φ; das spricht für die Konjugation,
  ist aber dort nicht so benannt). H263: Lage a = −30° − φ/2.
- H208, H246: ρ = 1 ± 10⁻³ beziehungsweise ρ = 0,999 genannt, ohne Deutung.
- H497: kein Wörterbuch für M = C + P; Ströme ganz in den Richtungen.
- Suche nach einer schon vorhandenen Konjugations- oder Drehungsform der geladenen Massenmatrix („e^{iX}“, „Konjugation“, „isospektral“, „Drehung von C“,
  „U C U†“) in den Notizen zu H174–H176, H207, H208, H246–H269: Das kleine Modell wiederholt die Suche gründlich und trägt die Fundstellen in
  `k729_fundstellen.md` ein. Beantwortet ein Fund die Frage schon, wird das vor der Rechnung gemeldet.
- Gesamtbild: Mischung der Leptonen und Koide (Z2), OP3 und OP4. Zurückgestellte Ideen: kein Auslöser.

## Aufbau
C₀ = C(1, δ₀) mit δ₀ = 2π/3 + π/12 − φ (Klasse der Messung, wie `START_D`), P = s·κ·(cos a·E₁ + sin a·E₂) mit κ, a, s wie im Register (H261 V1, H263 Z01, s = +1).
1. X sei die hermitesche Matrix senkrecht zu span{1, T, T²} mit i[X, C₀] = P (eindeutig, wenn die Eigenwerte von C₀ verschieden sind).
2. M_D = e^{iX} C₀ e^{−iX} (Drehungsform), M_A = C(ρ, δ_e) + P mit ρ² = 1 − κ²/3 und δ_e aus der Kubik (additive Form, H496).
3. Mischung: U_e aus M_D beziehungsweise M_A, Neutrino-Seite unverändert (`Nhat`, `mixing` aus k525), Winkel mit `angles`.
4. Algebra-Seite (wie k728/k510): die Ströme σ·Y_ab als Operatoren auf dem Spann der drei Richtungen (H300), durch ad und durch Linksmultiplikation.

## Hypothesen und Kriterien
- **K0 (Kontrolle, nicht blind):** Die additive Form gibt die Registerwerte (sin²θ₁₂ 0,30405, sin²θ₁₃ 0,02180, sin²θ₂₃ 0,49449, |δ_CP| 101,5°) und
  den Seed-Fit aus H496 (ρ = 0,9993036858, δ_e = 132,637564°) wieder. Scheitert K0, ist der Lauf ungültig.
- **K1 (nicht blind, exakt):** P steht senkrecht auf 1, T, T² (Spurform); X existiert und ist eindeutig; ‖M_D − (C₀ + P)‖ ist von zweiter Ordnung
  (Verhältnis zu κ² beschränkt, geprüft an κ, κ/2, κ/4); M_D hat exakt das Spektrum von C₀ (K = ⅔, ρ = 1).
- **K2 (blind): Ist X ein Strom?** Zerlegung von X nach G_anti = span{j_ab}, G_sym und Rest. Kriterium: X liegt ganz in G_anti (Rest exakt 0) oder nicht;
  der Anteil außerhalb wird als Normquadrat-Bruchteil angegeben.
- **K3 (blind): Mischung in der Drehungsform.** Die vier Größen aus M_D gegen das Register. Kriterium „gleichwertig“: jede Abweichung kleiner als ein
  Zehntel der Mess-Unsicherheit der Größe (σ aus k525 und den dort genannten Quellen; für δ_CP 1°). „Verträglich“: alle Größen bleiben in demselben
  Fenster wie beim Register (Abstand zur Messung höchstens 2σ, δ_CP im selben Quadranten). Sonst „nicht verträglich“. Zusätzlich berichtet: dieselben
  Größen, wenn statt X ⊥ Kommutant der Stromanteil von X allein exponiert wird (falls K2 einen Rest zeigt).
- **K4 (blind): Regel im Bestand.** (a) Textprüfung: Gibt eine Notiz an, wie P in die Massenmatrix kommt (additiv, als Drehung oder gar nicht)?
  (b) Algebra: Stimmen auf dem Spann der drei Richtungen die Operatoren ad(σ·Y_ab) oder L(σ·Y_ab) (projiziert) bis auf einen gemeinsamen Faktor mit den
  Matrizen j_ab überein (Rest exakt 0), und reproduziert die Konjugation des H300-Operators mit exp(Σ x_ab·ad σY_ab) die Matrix M_D (Rest < 10⁻¹²)?

## Urteil, vorab festgelegt
- **trägt:** K2 ohne Rest (X ist ein Strom), K3 „gleichwertig“ oder „verträglich“, und K4(b) erfüllt. Dann folgt die Drehungsform aus H264 (Ströme als
  Erzeuger) und H300 (Massen-Operator) ohne neue Wahl, und Z2 gilt für C und die volle Matrix zugleich.
- **trägt teilweise:** K1 erfüllt und K3 mindestens „verträglich“, aber K2 mit Rest oder K4(b) nicht erfüllt (die Drehungsform ist möglich, folgt aber
  nicht aus dem Bestand); oder K2 und K4(b) erfüllt, aber K3 „nicht verträglich“.
- **widerlegt:** K3 „nicht verträglich“ und K2 oder K4(b) nicht erfüllt.
Sollte ein Fall auftreten, den diese Regel nicht vorsieht, wird das offen gesagt und nach dem Sinn der Frage entschieden (folgt eine Regel aus dem Bestand
oder nicht).

Was nicht folgt: Auch bei „trägt“ ändert der Test das Modell nicht. Ob das volle Modell künftig die Drehungsform benutzt, entscheidet der Autor; das
Register v5.11.0 bleibt eingefroren, eine Änderung von Zahlen wäre Sache einer neuen Fassung. Die Stärke κ (H261) und die Lage a (H263) bleiben gesetzt.

## Seed-Liste
Stand 6 Zahlen, 1 Bit, 8 Setzungen. Der Test kann keinen Eintrag streichen. Er kann die Anmerkung zu Z2 („für die volle Matrix nur gelesen“, H496/H497)
auflösen, wenn die Drehungsform trägt.
