# H395 · Trägt die dritte Triadenkomponente Ψ_⊥ den Kern span{1, e₈}? Vorab

03.12.2026, vor jeder Rechnung festgeschrieben. Auftrag: Marc, Karte „H395: Trägt Ψ_⊥ den Kern?“ (nach H394). Hypothese, Kriterium und Urteil: starkes
Modell. Rechnung und Gegenprobe: kleines Modell.

## Ausgangslage
- H394: Der W-Punkt (ε = g, χ = √2 g, Spektrum {3g, −g, −g}) folgt genau dann, wenn Ψ_⊥ einen zweidimensionalen Träger hat und alle vier Moden paarweise
  gleich mit g gekoppelt sind (Ω + g = g·J₄). Gesetzt dort: dim Ψ_⊥ = 2, Kopplung innerhalb von Ψ_⊥ gleich g, gleiche Kopplung von A und B an beide Komponenten.
- Kern span{e₀, e₈}: J_B = L8·C = X = σ_x (H386, H389), C = diag(1, −1), L8 = 90°-Drehung, J_L = 1, G = Drehung um −3t/2; Gruppe D4, offenes Bit Z2 =
  Vorzeichen von 2a − b (Minimum bei 0° oder 45°) (H386–H392).
- H393: keine Bestandsabbildung des Kerns auf die Ebene (s, e₃). Diese Frage ist anders: Ψ_⊥ selbst, nicht die Ebene (s, e₃), soll der Kern sein.
- H382: Die dritte Sonde ist spin-umgeklappt (A↑, B↑, C↓), T_⊥ ∝ σ_x gesetzt.

## Hypothese
Ist Ψ_⊥ der Kern, dann ist die Kopplung innerhalb von Ψ_⊥ ein Kernoperator. Ist dieser g·J_B|Kern = g σ_x, dann
- hat der Gleichzustand p = (e₀ + e₈)/√2 (der Kern-45°-Zustand) den Eigenwert +g, also ε = g ohne Spinbilanz;
- entkoppelt der 135°-Zustand (e₀ − e₈)/√2 mit −g (die Entartung −g des W-Spektrums);
- verlangt Invarianz von Ω unter J_B (auf A, B trivial fortgesetzt), dass der Kopplungsvektor von A, B an den Kern ein Eigenvektor von σ_x ist, also ∝ (1, 1)
  (W-Punkt) oder ∝ (1, −1) (dann ε = −g, kein W-Punkt). Die Wahl zwischen beiden wäre dann genau das Bit Z2 (45° gegen 135°).
Trägt das, ist W dieselbe Wahl wie Z2, und die Setzung „dim Ψ_⊥ = 2“ entfällt.

## Vorwissen geprüft
H382 (Spinbilanz, ε = g), H383 (Rang eins, Vektor v), H384 (Zuordnung C ↔ S gesetzt), H385 (kein gemeinsamer Operator), H386–H392 (Klein-Gruppe
{J_B, X, J_L}, D4 auf dem Kern, Z2), H393 (keine Abbildung Kern → (s, e₃); Φ = ±1 Konvention), H394 (n = 2, K₄), `native-operator-link.tex:181–185`
(Kanaldimension > 1 erlaubt, nicht festgelegt), `analysis/HC_Triadic_Intertwiner_Classification.md` (Hilfsmodell Kanaldimension 2), H380 (Kern 45° ⇔
fair unter C), H300/H392 (auf dem Kern ψ = 1, Kopien geben ±1).

## Test
- **A (nicht blind):** Ψ_⊥ = span{e₀, e₈}. Für jeden Kernoperator des Bestands als ⊥–⊥-Block (g·J_B, g·X, g·C, g·J_L, g·(iL8) mit i = L8, g·G-Erzeuger)
  das volle 4×4-Ω mit A, B (A–B-Kopplung g, Kopplungsvektor w = (w₀, w₈) gleich für A und B): Spektrum, gerade Reduktion (ε, χ), W-Punkt ja/nein.
- **B (blind):** Symmetrieforderungen an w aus dem Bestand: Invarianz von Ω unter J_B, X, C, J_L, unter der Kern-D4 und unter dem Fluss U_t (t ∈ πℤ, H392).
  Welche w lässt jede Forderung zu, und welche davon geben den W-Punkt? Ist die Restwahl genau das Bit Z2 (45° gegen 135°) oder eine andere?
- **B2 (blind):** Betrag: Was legt fest, dass die ⊥–⊥-Kopplung gleich g (der A–B-Kopplung) und |w| = g ist? Prüfen, ob eine Bestandsforderung (etwa
  J_B-Invarianz der ganzen Vier-Moden-Matrix, Vertauschung A ↔ e₀, B ↔ e₈ als Frame-Tausch, S₄ der vier Moden) die Beträge gleichsetzt.
- **B3 (blind):** Spin-Lesart: Ist der Kern-Doppelzustand mit dem Spinpaar der dritten Sonde aus H382 (C↑, C↓, T_⊥ ∝ σ_x) verträglich, also σ_x (Spin) ↔
  J_B (Kern)? Gleiche Spektren und gleiche Gewichte ¼, ¼, ½?
- **C:** Tabelle Forderung × (lässt w zu | W-Punkt | Restwahl | im Bestand?).

## Kriterium
- **trägt:** Eine Bestandsforderung (Symmetrie) legt mit Ψ_⊥ = Kern den ⊥–⊥-Block als g·J_B und w ∝ (1, ±1) fest, die Beträge gleich g, und die Restwahl
  ist genau das Bit Z2. Dann ist W mit Z2 identisch; „dim Ψ_⊥ = 2“ und χ/g = √2 sind keine eigenen Setzungen mehr.
- **trägt teilweise:** Die Richtungen (σ_x-Block, w ∝ (1, ±1), Restwahl = Z2) folgen, aber mindestens eine Gleichheit der Beträge (⊥–⊥ = g oder |w| = g) bleibt
  gesetzt; oder „Ψ_⊥ = Kern“ selbst bleibt eine Zuordnung ohne Fundstelle bei sonst vollständiger Struktur.
- **widerlegt:** Kein Kernoperator als ⊥–⊥-Block gibt den W-Punkt, oder die Symmetrieforderungen lassen w frei (Kegel) bzw. schließen (1, 1) aus.
Hinweis: „Ψ_⊥ = Kern“ ist in jedem Fall eine Annahme dieses Tests; das Urteil sagt, was unter ihr folgt.

## Seed-Liste
Könnte senken: keinen gezählten Eintrag direkt (W hat keinen). Bei „trägt“ wird W Teil von Z2 (Eintrag Z2 bleibt). Zahl in jedem Fall gleich.

## Werkzeuge
Python `k623_test_h395.py` → `k623_out.txt` (Kernkonstruktion wie `../kernblock_z2_h392/k620_kern.py` bzw. `../ein_kompensator_messung_h389/`);
Wolfram-Gegenprobe `k623b_gegenprobe.wl` → `k623b_out.txt`. Kein Qiskit (keine Schaltung).
