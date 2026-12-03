# H383 · Ist die Rang-eins-Form des Triadenblocks nativ? Vorab-Notiz

03.12.2026, vor der Rechnung. Auftrag: Karte des Autors „H383: Rang-eins-Form nativ?“ (nach H382). Rechnung k611 (Python), k611b (Wolfram).
Seed-Eintrag: **Z2** nur mittelbar (W braucht zusätzlich die gemeinsame Ablesung). Ziel: die Kopplungslücke von W (ε, χ/g_Y) schließen oder ausschließen.

## Frage
H382 (nachträglich): Am W-Punkt (ε = g_Y, χ = √2 g_Y) ist der Triadenblock Ω_△ = −g + 4g |v⟩⟨v| mit dem spinbilanzierten Zustand
v = (1, 1, √2)/2 (Gewichte ¼, ¼, ½; A↑, B↑, C↓). Gibt es im Bestand einen Vermittler, der den Block als Rang-eins-Form durch v erzeugt?

## Vorüberlegung (nicht blind, vor der Rechnung auf Papier)
- **P1:** Für jeden Block λ|w⟩⟨w| + c mit w₁ = w₂ (Sondentausch) gilt: g = λw₁², χ = λw₁w₃, ε (relativ zu den Sonden) = λ(w₃² − w₁²).
  Die W-Bedingungen ε = g und χ = √2 g gelten **genau dann**, wenn w ∝ v. Die Verschiebung c ist nur der gemeinsame Energienullpunkt.
- **P2:** Ein symmetrischer Kopplungsvektor (w₁ = w₂), der beim Austausch keinen Axialspin überträgt (Σ wᵢ² sᵢ = 0 mit s = (+1, +1, −1)),
  ist bis auf Normierung **eindeutig** v. Also: „ein einziger, axial neutraler Vermittler“ ⇔ W-Kopplungen.
Die Frage wird damit: Hat der Bestand (a) eine Rang-eins-Vermittlung der Triade und (b) eine Regel, die sie axial neutral macht?

## Vorwissen geprüft
- H382 (`w_spinbilanz_triade_h382/`): ε = g_Y aus stationärer Spinbilanz; χ/g_Y = √2 offen; Kandidaten (gleiche Normen, HC-Hälften, Virial, Spur,
  Kreuzströme) geben √2 nicht; Rang-eins-Form k610c.
- H381, #627, #628: Koframe legt ε nicht fest; Rang-2-Kreuzblock; Selektor C = σ_x/4 ⊕ 0; Vektortorsion braucht verschwindende axiale Raumquelle;
  minimale Dirac-Kopplung hat auf den Vektoranteil der Torsion null Projektion.
- H147 (`generationszahl_h138/Ergebnis_H147_Rest_als_Graviton.md`), H344: neutraler masseloser Skalar mit gleicher Kopplung an alle Kopien (Rang eins
  durch (1, …, 1)).
- Companion `native-operator-link.tex`: Prop. `v480:native-schur-mass` und `v480:native-flat-gap-mass` (Elimination eines gelückten Komplements,
  V = μB, Gram Q = B*B), Prop. `v480:generation-unitary-dilation` (Gram frei); `thm:variational-form` (U_C7 = λ_C‖(1−P)Ψ‖², U_HC = λ_H‖H_C − Λ‖²);
  `prop:closure-equation` (H_C = Λ[M₁₆, P]); `analysis/HC_Closure_Load_Stability.md` (Λ = 0 bei exakter Schließung).
- `analysis/OP5_Triadic_Conserved_Density_Test.md`, `OP5_Boosted_Triad_And_Coframe_Feedback.md`: Triade mit Spinbilanz, Gewichte ¼, ¼, ½ (A₀ = B₀ = √(n₀/4) u↑,
  C₀ = √(n₀/2) u↓) — dieselben Gewichte wie v, dort als Zustand, nicht als Kopplung.
- Keine frühere Notiz fordert einen axial neutralen Vermittler (Suche „axial neutral“, „axialneutral“, „rank-one“, „Rang eins“ in `analysis/`, `notes/research/`).

## Teile
- **A (nicht blind).** P1 und P2 exakt beweisen (SymPy und Wolfram).
- **B (blind).** Katalog der Vermittler des Bestands, je effektiver Triadenblock (explizit oder per Schur), Rang und Vektor:
  (i) H147-Skalar, gleiche Kopplung; (ii) ein einzelner gelückter Komplementmodus (`v480:native-flat-gap-mass`, eine Mode, Kopplungsvektor aus dem
  Bestand, falls festgelegt); (iii) U_C7-Strafterm mit P = Sondenebene bzw. ganze Triade; (iv) U_HC mit minimalem Λ (Kommutator [M, P]) auf der Triade;
  (v) Selektor-Kopplung C = σ_x/4 ⊕ 0 aus #628 und ihr Quadrat; (vi) HC-Projektor ½(1 + j) auf die Triade gehoben (H311); (vii) Vermittler über die
  Spinbilanz-Bilinearform der #628-Torsion (axiale Quelle). Je Eintrag: Rang, Vektor, Axialspin-Übertrag Σ wᵢ² sᵢ, ob w ∝ v.
- **C (blind).** Gibt es eine Bestandsregel, die den Vermittler axial neutral macht (Torsion vom Vektortyp koppelt nicht an axiale Ströme; Erhaltung
  des Gesamt-Axialspins unter dem Austausch)? Prüfen: Kommutiert λ|w⟩⟨w| mit dem Axialspin S = diag(1, 1, −1) nur für spezielle w? Bleibt ⟨S⟩ = 0
  unter der Dynamik genau für w ∝ v?
- **Kontrolle.** H382-Block bei (ε, χ) = (g, √2 g) = −g + 4g|v⟩⟨v| (Nullrest), Spektrum {3g, −g, −g}.

## Kriterien (vor der Rechnung)
- **trägt:** Ein Vermittler des Bestands gibt ohne neue Regel Rang eins durch v (dann folgen ε = g_Y und χ = √2 g_Y, die Kopplungslücke von W ist zu).
- **trägt teilweise:** Der Bestand hat eine Rang-eins-Vermittlung, aber w ∝ v folgt erst mit einer benannten Zusatzregel (z. B. axial neutral), oder
  umgekehrt; Lücke auf diese Regel verschoben.
- **widerlegt:** Kein Vermittler des Bestands ist Rang eins auf der Triade, oder alle Rang-eins-Vermittler haben w ≠ v, und keine Regel macht sie axial neutral.

## Erwartung (offen)
P1, P2 auf Papier sicher. B: H147 gibt (1, 1, 1), also nicht v; ein einzelner Komplementmodus hat Rang eins, aber sein Vektor ist im Bestand nicht
festgelegt. Erwartet: **trägt teilweise** (Rang-eins vorhanden, Achsneutralität als Zusatzregel). Seed-Zahl gleich.

## Werkzeuge
Python/SymPy `k611_test_h383.py` → `k611_out.txt`; Wolfram `k611b_gegenprobe.wl` → `k611b_out.txt`. Keine Schaltung, kein Qiskit.
Hypothese, Kriterium, Urteil: starkes Modell; Rechnung und Notizen: kleines Modell.
