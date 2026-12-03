# H386 · Folgt Z2 (Kern bei 45°) aus der Frame-Gleichberechtigung S1, also „Kern fest unter J_B“? Vorab

03.12.2026, vor jeder Rechnung festgeschrieben. Auftrag: Marc wählte nach H385 die Karte „H386: Z2 = Kern fest unter J_B?“.
Hypothese, Kriterium und Urteil: starkes Modell. Rechnung und Gegenprobe: kleines Modell.

## Vorwissen geprüft (entscheidend)
- **r63 (H148–H156, `notes/research/v4_10_0_r62_r63/`, Runde `rounds/v4100_r63_round.tex`):** K = ⅔ ⇔ θ = π/4 (hergeleitet). Der Tausch
  J: ψ ↦ U ψ̄ (Materie- ↔ Tachyon-Frame, antilinear, r64: J_B-Typ) hat π/4 als einzigen Fixpunkt; für jedes J-symmetrische quartische Potential
  ist π/4 stationär, die Krümmung dort ist 2(2a − b). **Das Vorzeichen von 2a − b ist nicht gesetzt** (r63.2). r63.3: Es folgt aus der Feldgleichung
  nur mit „skalenfrei“ und „die Skala soll entstehen“ (κ < 0, Kondensation); mit ungleichen Komponentenzahlen (1 gegen 2) verschiebt der Fluss
  K auf 0,667–0,678 (Median 0,672), mit 1 gegen 7 auf 0,697. r63.7: μ_A² = μ_B² nicht aus der Algebra, nur aus J; J ist Isometrie, kein
  Automorphismus ⇒ **Postulat der Frame-Gleichberechtigung (S1)**.
- H317 (Tausch fest ⇔ Kern 45° bzw. u² = 0), H322 (X_T = S(π/3)C kehrt G um; als Symmetrie des ganzen Feldes gibt er den Baum, m_e = 0;
  eingeschränkte Fassung T1), H380 (Z2 ⇔ Kern fair unter C; Zeitumkehrungen T(a, b), Feldregel wählt keine), H385 (auf dem Kern L8·C = J_B = i·z̄).
- r16.1 (`v4100-post-release-layers.tex:2141`): T und J_B sind antilinear und haben dieselben Eigenstrahlen bis auf eine Phase.
- r83.4 (H297): J_B tauscht M und T, hält P fest; Kompensator ½(1 + J_B) teilt alle Frames ½ : ½; C_T und C_HC unterscheiden sich um 45°.
- H359 (S10): HC-Gewichte (1 ± mz)/2. Seed-Liste: Z2, S1, S10.

## Fragestellung
Die Seed-Liste führt Z2 neben S1, weil r63 aus S1 nur „π/4 stationär“ bekommt, nicht „π/4 Minimum“, und weil ungleiche Komponentenzahlen den Punkt
verschieben. H386 prüft, ob der Bestand seit r63 diese zwei Lücken schließt.

## Teil A (nicht blind)
A1: Das J aus r63 (ψ ↦ U ψ̄) eingeschränkt auf den Kern span{1, e₈} gleich J_B = L8·C (H385)? Fixachse 45°.
A2: Antilinear: Jeder Strahl hat einen J_B-festen Vertreter (Phase). Der Inhalt von Z2 ist die Phase des Kerns relativ zur Ablese-Zeitumkehr C.
A3: Krümmung 2(2a − b) bei π/4 für das allgemeine J-symmetrische quartische Potential auf dem Kern reproduzieren.

## Teil B (blind)
- **B1 · Symmetrie der Feldregel:** Ist J_B (als L8·C auf ganz 𝕊 fortgesetzt, und als r63-J) eine Symmetrie der Feldregel ψ′ = Gψ bzw. von D_θ,
  bis auf t ↦ −t (J G J⁻¹ = ±G; Lösungen auf Lösungen)? Gilt das auf dem Kern allein, auf Kern ⊕ Richtungen, auf ganz 𝕊?
- **B2 · Vorzeichen von 2a − b aus Bestandsgrößen:** Für die natürlichen J-symmetrischen quartischen Invarianten auf dem Kern aus dem Bestand
  (|z|⁴; ⟨z, G² z⟩²; ⟨z, C z⟩²; ⟨z, J_B z⟩²; ⟨√m, R_KD √m⟩² aus H380; das Quadrat der HC-Gewichtsdifferenz aus H359; die Hopf-/Kern-Größen aus
  H288) je a, b und Vorzeichen von 2a − b. Ist eine davon ohne Wahl die Potentialform des Bestands?
- **B3 · Komponentenzahlen:** r63 hatte 1 gegen 2 (bzw. 1 gegen 7). Im heutigen Kernbild (H237/H247, Kern = span{1, e₈}, Richtungen = Im 𝕆 ⊗ ℂ ohne
  e₈) welche Zahlen stehen gegeneinander? Bei 1 gegen 1: verschwindet die Verschiebung von K im Fluss aus r63.3 (Rechnung mit derselben Methode
  wie k333 für n = 1 gegen 1)?
- **B4 · Zustand statt Gesetz:** Gibt es im Bestand eine Aussage, die den Kern zum Zustand „gemeinsamer Teil von M und T“ (Bild von ½(1 + J_B))
  oder zum Lichtpunkt P macht? Fundstellen oder „keine“.

## Kriterium
- **trägt:** B1 (J_B Symmetrie der Feldregel auf dem Kern) und B2 (eine Bestands-Potentialform ohne Wahl mit 2a − b > 0) und B3 (keine Verschiebung).
  Dann folgt Z2 aus S1; Z2 fällt (Seed-Zahl sinkt um eins).
- **trägt teilweise:** Mindestens eine der zwei Lücken schließt sich (B3 ohne Verschiebung, oder B1 hält), das Vorzeichen bleibt eine Wahl. Z2 wird
  zu „S1 + ein Vorzeichen“; Zahl gleich, Eintrag Z2 wird umgeschrieben.
- **widerlegt:** J_B ist keine Symmetrie der Feldregel auf dem Kern, das Vorzeichen bleibt offen und die Verschiebung bleibt. Z2 = T1 unverändert.
Erwartung: trägt teilweise.

## Seed-Liste
Kann Z2 senken (nur bei „trägt“).

## Werkzeuge
Python/SymPy `k614_test_h386.py` → `k614_out.txt` (B3 numerisch wie k333); Wolfram-Gegenprobe `k614b_gegenprobe.wl` → `k614b_out.txt`.
