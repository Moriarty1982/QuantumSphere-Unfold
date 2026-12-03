# H384 · Ist der Kopplungsvektor des W-Vermittlers der Koide-Kern bei 45° (Z2) in der Triade? Vorab

03.12.2026, vor jeder Rechnung festgeschrieben. Auftrag: Marc wählte nach H383 die Karte „H384: Quelle für den Vektor“.
Hypothese, Kriterium und Urteil: starkes Modell. Rechnung und Gegenprobe: kleines Modell.

## Ausgangslage
H382/H383: Der W-Vermittler auf der Triade (A↑, B↑, C↓) braucht den Block H = −g·1 + 4g|v⟩⟨v| mit v = (1, 1, √2)/2. Rang eins ist nativ
(einzelner gelückter Modus), der Vektor v nicht. Die W-Kanalbedingung ist für symmetrisches w gleich der axialen Neutralität 2a² = b².

## Beobachtung (auf Papier, nicht blind)
1. Mit J_v := 2|v⟩⟨v| − 1 (Spiegelung mit fester Achse v) gilt **H = 2g(½ + J_v)**. Das ist die Form des Spin-Lift-Gewichts g = ½ + J aus H288
   (G = −L(e₈)(½ + J)); dort sind die Portgewichte auf ½(1 + J) und 1 − ½(1 + J) genau 3/2 und −½, also das W-Verhältnis 3 : −1.
2. In der geraden Ebene (s, e₃), s = (e₁ + e₂)/√2, ist v = (s + e₃)/√2, also der Zustand **bei 45°**. Der Axialspin S = diag(1, 1, −1) ist dort
   diag(1, −1). v ist damit fair unter S (½ : ½), wie der Koide-Kern unter der Zeitumkehr C (H380: K = ⅔ ⇔ Kern fair unter C).
3. Für v_κ = cos κ·s + sin κ·e₃ ist der W-Kanalrest ∝ cos 2κ, wie K − ⅔ ∝ (tan²κ − 1) in H380. J_v antikommutiert auf der geraden Ebene mit S,
   wie die „zweite Zeitumkehr 45° gegen C“ (T1 aus H322, H380).

Vermutung: Die offene Wahl des W-Vektors ist **dieselbe eine Wahl wie Z2** (Kern bei 45° bzw. T1), übertragen auf die Triade mit S in der Rolle von C.

## Vorwissen geprüft
- H380 (`kern_hc_halb_h380/Ergebnis_H380.md`): Z2 ⇔ Kern fair unter C; reell erzwingbar nur durch eine zweite Zeitumkehr T(a, b) mit a + b = π/2.
- H322 (T1), H288 (g = ½ + J, Ports 3/2 und −½, Rapidität ½ ln 3), H247/H267 (G = −3i/2 am Kern, −i/2 auf den Richtungen; G = −3:1 links).
- H382/H383 (`w_spinbilanz_triade_h382/`, `w_rang_eins_vermittler_h383/`), Erkundung `kern_hc_halb_h380/Erkundung_W_Vermittler.md` (3 : 1, Rang).
- Companion `prop:triadic-two-probe` (`sources/research/parts/v470/10_sphaera_and_physics.tex:2160`): Triade = zwei Sonden + orthogonale Komponente,
  keine Zuordnung zu Kern-Achsen 1, e₈.
- Seed-Liste: Z2 (K = ⅔) und S10 (HC-Strom). Der W-Vektor ist bisher kein Eintrag.

## Test
**A (nicht blind, Kontrolle der Beobachtung):** H = 2g(½ + J_v) exakt; Spektrum von ½ + J_v = {3/2, −½, −½}; v bei 45° in (s, e₃); Kanalrest
für v_κ als Funktion von κ (erwartet ∝ cos 2κ), Vergleich mit K(κ) − ⅔ aus H380; {J_v, S} = 0 auf der geraden Ebene.

**B (blind) · Gibt der Bestand J_v auf der Triade?**
- B1: Wörter der Länge ≤ 3 aus den Triadenoperatoren des Bestands: Sondentausch P₁₂, Axialspin S, Selektor C_sel = σ_x/4 ⊕ 0 (#628) und
  2C_sel·… normiert, Projektor auf die gerade Ebene, HC-Projektor-Paar des Bestands, falls auf der Triade definierbar. Welche Wörter sind reelle
  Involutionen, kommutieren mit P₁₂ und haben eine feste Achse in der geraden Ebene? Liste der Achsenwinkel. Liegt 45° (oder 135°) darunter?
- B2: Familie T(α) = Spiegelung der geraden Ebene an der Achse α (⊕ Vorzeichen auf der Differenz). Welche Bedingung des Bestands (Spinbilanz H382,
  Kanalverhältnis, Koframe #628, Erhalt von ⟨S⟩) wählt α? Erwartung: nur „fair unter S“ (= 45°/135°), also wieder T1-Form.
- B3: Gibt es im Bestand eine Abbildung der Kern-Ebene (1, e₈) mit C, L(e₈), G auf die gerade Triaden-Ebene (s, e₃) mit S, unter der
  W ↔ G-Form gilt (½ + J ↔ ½ + J_v)? Suche nach einer Fundstelle; falls keine, festhalten. Falls die Zuordnung s ↔ 1, e₃ ↔ e₈ gesetzt wird:
  Ist dann die Spiegelung, die den Koide-Kern festlegt (L8·C mit Achse 45°, H380), auf der Triade gleich J_v?

**C (blind) · Daten:** Mit dem Datenkern κ = 44,99981° (H380) den W-Kanalquotienten und den Restterm ausrechnen (nur Verträglichkeit).

## Kriterium
- **trägt:** Ein Bestandsoperator auf der Triade ist J_v (oder die Abbildung Kern → Triade mit C ↔ S steht im Bestand), sodass v ohne neue Regel
  aus Z2 folgt. W braucht dann keine eigene Setzung.
- **trägt teilweise:** A gilt exakt (W-Vektor = 45°-Zustand, J_v = zweite Spiegelung 45° gegen S), aber weder J_v noch die Abbildung Kern → Triade
  ist nativ. Die W-Wahl ist dann dieselbe Form wie Z2/T1, ohne Herleitung.
- **widerlegt:** A gilt nicht (kein 45°-Bild, Kanalrest nicht ∝ cos 2κ), oder B zeigt, dass ein Bestandsoperator eine andere Achse erzwingt.
Erwartung: trägt teilweise.

## Seed-Liste
Kein bestehender Eintrag kann fallen (der W-Vektor ist kein Eintrag). Bei „trägt“ oder „trägt teilweise“ entsteht für W **kein neuer** Eintrag,
falls die Wahl als Z2/T1 gezählt werden darf; das wird im Ergebnis begründet oder verworfen.

## Werkzeuge
Python/SymPy `k612_test_h384.py` → `k612_out.txt`; Wolfram-Gegenprobe `k612b_gegenprobe.wl` → `k612b_out.txt`.
