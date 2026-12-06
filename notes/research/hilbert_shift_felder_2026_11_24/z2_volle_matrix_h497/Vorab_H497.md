# Vorab-Notiz H497 · Gilt die Begründung von Z2 (Frame-Tausch J_B, H386) auch für die volle Matrix M = C + P?

**Stand:** 06.12.2026, vor der Rechnung festgelegt. Teilweise nicht blind (K0 Kontrolle; zu K1 ist unten eine Erwartung notiert). Anlass: Der Autor
wählte am 06.12.2026 um 05:07 MEZ die Karte „Gilt Z2 für die volle Matrix? (H497)“. Hypothese, Kriterien, Vorwissen und Urteil: Fable. Rechnung,
Gegenprobe und Notizen: kleines Modell. Skript `k728_z2_volle_matrix_h497.py` (Python, sympy exakt, Sedenionen wie k505/k614), Gegenprobe
`k728b_gegenprobe.wl` (Wolfram).

## Frage
H496 hat gezeigt: Im vollen Modell der geladenen Leptonen (M = C(ρ, δ_e) + P, P = s·κ·(cos a·E₁ + sin a·E₂)) ist K = ⅔ der Massen gleichbedeutend mit
ρ² = 1 − κ²/3, also 3 = 3ρ² + κ² (Spurteil = gesamter spurfreier Teil). Die Begründungen von Z2 im Bestand reden aber vom Kernzustand beziehungsweise von
der ungestörten Form (ρ = 1). Trägt die Begründung aus H386 (J_B = L8·C tauscht auf dem Kern 1 gegen 1, K = ⅔ exakt) auch die Störung P mit, sodass
K = ⅔ für M folgt? Oder gibt sie K = ⅔ nur für C (ρ = 1), oder bricht P den Tausch?

## Vorwissen geprüft
- H386 (`z2_frame_tausch_h386/Ergebnis_H386.md`): J_B = L8·C ist auf dem Kern span{1, e₈} der Tausch [[0, 1], [1, 0]], auf 𝕊 Involution mit 8 gegen 8
  Eigenwerten (Kern 1 gegen 1, Richtungen 7 gegen 7); J_B G J_B⁻¹ = −G; K = ⅔ exakt im Fluss bei 1 gegen 1; Vorzeichen β > 0 gesetzt. P kommt nicht vor.
- H387–H392: Kompensator-Weggabel J_B gegen L8⁻¹R8, Strang Z2 vom Autor am 03.12. angehalten; mit der Karte vom 06.12. für diese eine Frage wieder aufgenommen.
- H471 (`ko_kontra_versatz_h471`): K = ⅔ − N/(3a²), N = a² − b² (Spur a, spurfreier Teil b des √m-Vektors); K = ⅔ ⇔ lichtartig. Umschreibung von Z2.
- H379, H380, r63.7: Ebene {1, U}, 45°; ungestörte Form.
- H261 (`staerke_anteil_h261`): Stärke κ = 4√(2/3)·sin(φ/2) (Versatz-Lesart); gesetzt bleibt „Massen sehen den Überlapp, Ströme den Anteil“.
- H264, H293, H295 (`woerterbuch_g2_h264`, `lage_generationen_h293`, `lage_vertraeglich_h295`): Kantenströme der θ₁₂-Störung sind Kommutatoren der
  Generationsfelder, Y_ab = ½[U_a, U_b], U_k = u(2πk/3 − δ, n_k); Lage (N) „keine Gerade“ ⇔ SÂ; L(e₈) = 2G = −R(e₈) auf Richtungen.
- H300 (`bilder_zusammen_h300`): eine Bahn U_k = τ^k U₀, Massen-Operator aus τ.
- H496 (`rho_folge_oder_fit_h496`): Spur(P) = 0, Spur(CP) = 0, Spur(M²) = 3 + 3ρ² + κ²; K5: keine Fundstelle nennt M = C + P.
- H495: bei ρ = 1 mit P verfehlen die Massen die Messung (m_τ +57σ).
- Kein Vorbefund zur Wirkung von J_B auf die Ströme Y_ab oder auf P gefunden (Suche nach „J_B“ zusammen mit „Kantenstrom“, „Y_ab“, „E1“, „P“ in den
  Ergebnis-Notizen; das kleine Modell wiederholt die Suche und trägt Fundstellen in `k728_fundstellen.md` ein; ein Fund, der die Frage schon beantwortet,
  wird vor der Rechnung gemeldet).
- Gesamtbild: These zu Koide/Leptonmassen (Z2), OP3-Bezug. Zurückgestellte Ideen: kein Auslöser.

## Aufbau
1. **Algebra-Seite (𝕊, wie k614 und k510):** Kern span{1, e₈}; J_B = L8·C; Generationsfelder U_k wie in H293 für Lage (N) (und zur Kontrolle (G));
   Kantenströme Y_ab = ½[U_a, U_b]. Zerlegung jedes Objekts in Kern- und Richtungsanteil und in die Eigenräume ±1 von J_B.
2. **Matrix-Seite (3×3, wie k727):** Zerlegung von Herm(3) in Spurteil (1), die Ebene der zyklischen Form (e^{iδ}T + e^{−iδ}T²) und den Rest; Lage von E₁, E₂.
3. **Wörterbuch:** die im Bestand vorhandene Zuordnung zwischen beiden Seiten (H264/H293/H295: Ströme ↔ σ·Y_ab; H300: Massen-Operator aus τ; r63.7: Ebene
   {1, U}). Das kleine Modell stellt fest, welche Zuordnung der Bestand für die Massenmatrix des vollen Modells tatsächlich angibt, und hält fest, wo eine
   Wahl nötig ist.
4. **Tausch auf dem vollen Zustand:** Ψ(ρ, δ, κ, a) sei das Bild von M auf der Algebra-Seite. Bestimmt wird die Menge der Zustände mit J_B Ψ = Ψ (bis auf
   die in H386 A2 zugelassene Phase) als Bedingung an (ρ, κ).

## Hypothesen und Kriterien
- **K0 (Kontrolle, nicht blind):** J_B auf dem Kern = [[0, 1], [1, 0]], 8 gegen 8 auf 𝕊, J_B G J_B⁻¹ = −G (H386); Spuren aus H496 K1. Reste exakt 0.
  Scheitert K0, ist der Lauf ungültig.
- **K1 (Ort von P):** Die Ströme Y_ab liegen (a) ganz in den Richtungen, (b) ganz im Kern oder (c) gemischt; und sie haben unter J_B eine feste Parität
  (+1, −1) oder keine. Erwartung (nicht blind, Vermutung von Fable): (a), weil [1, ·] = 0 und [e₈, n] eine Richtung ist. Gemessen wird exakt.
- **K2 (Bedingung des Tauschs für M):** Die Fixbedingung J_B Ψ = Ψ gibt genau eine von drei Formen:
  (i) 3 = 3ρ² + κ² (in der Normierung von H496), also K_M = ⅔;
  (ii) ρ = 1 für jedes κ, also K_C = ⅔ und K_M = ⅔ + κ²/9;
  (iii) keine Lösung mit κ ≠ 0 (P bricht den Tausch).
  Entscheidung nach exaktem Rest (sympy null) am Baum δ = π/12 und bei der gemessenen Phase δ = π/12 − φ; beide Fälle getrennt ausweisen.
- **K3 (Potential, blind):** Mit der J_B-symmetrischen Quartik aus H386 B2 (V = α|z|⁴ + β⟨z, Cz⟩², β > 0), fortgesetzt auf Ψ mit fest vorgegebenem
  P-Anteil (κ aus H261), liegt das Minimum bei (i), bei (ii) oder woanders. Schranke: Abstand zu ρ² = 1 − κ²/3 beziehungsweise zu ρ = 1 kleiner als
  10⁻⁹; liegt es woanders, wird der Wert berichtet. Lässt sich die Quartik nicht ohne zusätzliche Wahl auf den P-Anteil fortsetzen, wird das als
  Befund „Wahl nötig“ festgehalten und K3 zählt nicht.
- **K4 (Wahlen):** Liste aller Stellen, an denen das Wörterbuch oder die Normierung (Norm des Stromanteils gegen die Spurnorm, Faktor zwischen κ in M
  und der Norm von σ·Y) nicht aus dem Bestand folgt.

## Urteil, vorab festgelegt
- **trägt:** K2 gibt (i) und K4 nennt keine Wahl, die nicht schon in der Seed-Liste steht (K3 widerspricht nicht).
- **trägt teilweise:** K2 gibt (i) nur mit einer in K4 benannten Wahl (Wörterbuch oder Normierung); oder P hat eine feste J_B-Parität, aber die
  Normbedingung folgt nicht.
- **widerlegt:** K2 gibt (ii) oder (iii).
Was nicht folgt: Bei (ii) ist die Lesart „Z2 für M“ aus H496 nicht falsch gerechnet, sie hat dann nur keinen Grund aus H386; das Register bleibt in
jedem Fall unverändert. Das Vorzeichen β > 0 bleibt in jedem Fall gesetzt.

## Seed-Liste
Stand 6 Zahlen, 1 Bit, 8 Setzungen. Der Test könnte keinen Eintrag streichen (Z2 braucht weiter das Vorzeichen β > 0). Er kann die Anmerkung zu Z2 aus
H496 („für die volle Matrix nur gelesen“) aufheben (bei „trägt“) oder bestätigen.
