# Vorab-Notiz H525 (k757): Definiert der OP5-Lauf am de-Sitter-Augenblick eine Masse?

Stand 07.12.2026, vor der Rechnung. Auftrag des Autors (Karte „Masse am de-Sitter-Augenblick“ nach H523). Nummern: H524/k756 gehören dem
Erkundungs-Thread. Alles betrifft nur den OP5-Vergleichslauf (Drei-Moden-Lauf), nicht das QSC-Modell selbst; OP5 bleibt offen.

## Anlass
H523 nahm die Masse aus Ω_m = β² (H96) und fand keinen Fixpunkt. Offen blieb, ob der Lauf, der den de-Sitter-Augenblick hat
(Punkt 48: i u′ = [M + C/t³]u, M = σ_y ⊕ 0, C = diag(1, −1, 0)/4, a³ = J/t, Original u₁ = (2, −1 + i, 0)/√6, u₂ = e₃, t₀ = ½,
H = 2/3, Ḣ = 0), selbst eine Masse oder einen Materieanteil definiert, der μ = M/M_Nariai im Fenster von H519 gibt.

## Hypothese
**H525:** Eine vom Lauf am de-Sitter-Augenblick definierte Größe gibt, als Materieanteil f in der Hubble-Kugel gelesen
(μ = (3√3/2)·f, wie M1 in H523; die Kopplung κ fällt dabei heraus), μ im Fenster [0,7498; 0,7504] (nötig f = 0,28871 ± 0,0001).

## Seed-Liste
Könnte senken: Z1 bzw. S2, nur beim Urteil „trägt“ und nur zusammen mit einer Zuordnung Horizonte ↔ Frames (in H523 K3 nicht gefunden).
Erwartung: gleich (6 Zahlen, 1 Bit, 8 Setzungen).

## Vorwissen geprüft
- Punkt 47/48 der Erkundung `erkundung_flache_frames_sonden_2026_12_06/` (`k_desitter.py`, `k_desitter_out.txt`), Runde v5-r34:
  J, J′, J″ = 1/12, 1/3, 1 am Original; Ḣ = 0 ist die Kurve tan 2χ = 2 sin φ/cos²φ in der Familie
  u₁ = (cos χ, e^{iφ} sin χ, 0); das Original liegt durch Wahl der OP5-Notiz darauf. Dort ist keine Masse definiert.
- H516: w_eff = −1 − 2Ḣ/(3H²) aus a³ = J/t (ρ_vac = 0); nach t = ½ steigt w_eff schnell (0,6: 5,19).
- Wiki Forschungsstand (Einstein–Cartan-Erkundung): Π_Sonden − ρ_vac = 1/(κt²); κ ist im Bestand nicht festgelegt.
- H522: Besetzungsumkehr ist in dieser Familie eine exakte Symmetrie von (H, Ḣ).
- H523, H519 Teil B, k754: Zielwert μ_T = 0,75009, Fenster wie oben; Katalog aus Ω_m ohne Treffer.
- OP5-Anleitung, „Bereits beantwortet“: kein Eintrag zu einer Masse am de-Sitter-Augenblick (Suche nach „Masse“, „Nariai“, „Hubble“).

## Kriterien
- **K1 (Zerlegung Staub + Λ, nicht blind):** Ω_m(t) = −2Ḣ/(3H²) (= 1 + w_eff). Am de-Sitter-Augenblick ist Ω_m = 0 schon aus Ḣ = 0;
  geprüft wird nur die Rechnung. Erwartung: der Lauf definiert dort die Masse null.
- **K2 (Größen am Original bei t = ½, nicht blind, im Kopf gerechnet):** Besetzung der zweiten Mode in u₁ (1/3), dieselbe über beide
  Spalten (1/6), J (1/12), Energieanteil des Terms M an E = u₁†(M + C/t³)u₁ (erwartet ½). Erwartete μ: 0,866; 0,433; 0,217; 1,30. Kein Treffer erwartet.
- **K3 (Zeit im Original, blind):** Der Lauf wird ab t = ½ integriert. Gesucht sind die Zeiten t*, an denen μ₁(t) = (3√3/2)·Ω_m(t) bzw.
  μ₂(t) = (3√3/2)·Ω_m√(1 − Ω_m) den Wert 0,75009 annimmt. Treffer, wenn t* (relativ 10⁻³) mit einer ausgezeichneten Zeit des Laufs
  zusammenfällt: Ende der Beschleunigung (w_eff = −⅓), w_eff = 0, Ende der Expansion (H = 0), oder Maximum von a.
- **K4 (Kurve Ḣ = 0 der Familie, blind):** Längs der Kurve wird gesucht, wo eine der K2-Größen f = 0,28871 gibt. Treffer, wenn der
  Punkt (relativ 10⁻³) mit einem ausgezeichneten Punkt zusammenfällt: Original (φ = 3π/4), Extremum von H oder E längs der Kurve, H = 0.

## Urteil
- **trägt:** Treffer in K3 oder K4 und die Größe ist ohne Wahl definiert. **trägt teilweise:** Treffer, aber die Größe oder der Punkt ist gewählt.
- **widerlegt:** kein Treffer; dann gilt K1: Der Lauf definiert am de-Sitter-Augenblick keine Masse (Materieanteil null).

## Offenlegung
K1 und K2 stehen vor der Rechnung fest (nicht blind). Blind sind K3 und K4. Zufallserwartung K3/K4: rund 8 + 12 Vergleiche mit Fenster
2·10⁻³, also etwa 0,04. Das Ziel μ ≈ ¾ ist bekannt.

## Werkzeuge
Python (sympy exakt für K1/K2, numpy/scipy für K3/K4), Wolfram als Gegenprobe (NDSolve für K3, exakt für K2).
