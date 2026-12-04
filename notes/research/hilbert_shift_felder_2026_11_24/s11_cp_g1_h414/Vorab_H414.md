# H414 · Folgt „N̂ reell“ (S11) aus einer antilinearen Symmetrie des Bestands (CP-Bedingung mit G = 1)? Vorab

04.12.2026, vor jeder Rechnung festgeschrieben. Auftrag: Marc, Karte „S11 als CP-Bedingung G = 1“ (Weggabel (b) aus H413).
Hypothese, Kriterium und Urteil schreibt das starke Modell. Katalog, Rechnung und Gegenprobe macht das kleine Modell.

## Ausgangslage
- **H413 (widerlegt):** S11 hat zwei Rollen.
  - **R1, Zweig:** Nur π/6 − φ erlaubt eine reelle Form.
  - **R2, Form:** Die reelle Lösung ist der Schnitt der 3- bis 4-dimensionalen Majorana-Familie mit der verallgemeinerten CP-Bedingung m = G m* Gᵀ bei G = 1 in der Platzbasis. Auf der übrigen Familie ändern sich θ₁₃, θ₁₂, θ₂₃ und δ_CP.
- **H8:** Die Cayley–Dickson-Involution p + qℓ ↦ p − qℓ wirkt auf dem Generationen-Triplett (e₄, e₅, e₆) antilinear als z ↦ X z̄ mit X = −1. Als CP-Bedingung gelesen, erzwingt sie eine reelle Massenform. Das war ein Test mit Hypothese (Urteil „Spannung“ mit den damaligen Daten), also eine Lesart: „CP der Neutrinos = Cayley–Dickson-Involution“.
- **k262:** Auf dem Realteil s des Tripletts ist die Massenform reell (Lesart B). Offen blieb, ob die Algebra den Träger festlegt.
- **k256:** Die Abbildung K∘S₀ hält die TM1-Spalte.
- **H327:** Die Feldgleichung hat vier Symmetrien:
  - 1;
  - Spiegelung aller Koordinaten, mit c ↦ −c;
  - C mit x₈ ↦ −x₈, θ ↦ −θ, G ↦ −G und c ↦ −c;
  - C mit x₀…x₇ gespiegelt, θ ↦ −θ, G ↦ −G, c fest.
  
  Die Konjugation K₀ ist keine Symmetrie.
- **S6 (H404):** i = sign(c)·R(e₈). Eine Symmetrie mit c ↦ −c dreht also das i um und wirkt antilinear.
- **Sektoren:** Re-Sektor (neutral) heißt c = 0, Im-Sektor (geladen) c = 1, als Lesart unter H99. H411: Real- und Imaginärteil bezüglich I trennen auf E₊ keine Ladung.

## Vorab-Analyse (nicht blind, auf Papier)
- **Folgt R1 aus R2?** Ist die reelle Form (R2) hergeleitet, folgt R1 von selbst. Bei π/6 + φ gibt es keine reelle Lösung (b² < 0, H173, H245), also bleibt nur π/6 − φ. S11 fiele dann ganz.
- **Was nötig ist:** eine antilineare Abbildung Θ mit zwei Eigenschaften.
  - Θ ist eine Symmetrie der Feldgleichung (oder folgt aus S1, S6, S8), keine zusätzliche Lesart.
  - Θ wirkt auf dem neutralen Generationen-Träger, in der Basis von N̂ (Platzbasis), als z ↦ G z̄ mit G = ±1. Eine Umphasung, die keine Messgröße ändert, ist erlaubt.
- **Mögliche Wege:**
  - Die Symmetrien aus H327 mit c ↦ −c sind unter S6 antilinear. Im Re-Sektor (c = 0) bricht nichts sie. Im Im-Sektor (c = 1) sind sie gebrochen; das passt zu „geladene Leptonen in der komplexen ℤ₃-Basis“ (k262).
  - Die Cayley–Dickson-Involution aus H8 ist vielleicht eine dieser Symmetrien, oder ihr Produkt mit einer.
- **Gefahr:**
  - Es gibt mehrere antilineare Kandidaten (C, Cayley–Dickson-Involution, K∘S₀, J_B als i·z̄). Geben sie auf dem Träger verschiedene G, ist die Wahl eine Setzung.
  - Der Re-Sektor heißt nur als Lesart „c = 0“ (H99). Hängt der Schluss daran, ist R2 nur umbenannt.
- **Erwartung:** eher „trägt teilweise“: R2 folgt nur über die Lesart c = 0 oder über die Wahl unter mehreren Θ. Das ist eine Erwartung, keine Rechnung.

## Hypothese
„N̂ reell“ ist keine eigene Setzung. Eine antilineare Symmetrie Θ des Bestands ist im Re-Sektor exakt und wirkt auf dem neutralen Generationen-Träger als CP-Bedingung mit G = ±1 in der Platzbasis. Damit folgen R2 und daraus R1. Kandidaten:
- **(K1) Symmetrien der Feldgleichung (H327):** Die Symmetrien mit c ↦ −c sind unter S6 antilinear. Für jede: Wirkung auf dem Generationen-Triplett (e₄, e₅, e₆ bzw. die Kopienrichtungen aus H237/H247) und das induzierte G in der Platzbasis von N̂.
- **(K2) Cayley–Dickson-Involution (H8):** Ist sie eine Symmetrie der Feldgleichung (allein oder mit einer aus K1), oder nur eine Struktur der Verdopplung ohne dynamische Rolle? Induziertes G.
- **(K3) Eindeutigkeit:** Alle antilinearen Involutionen des Bestands, die die Feldgleichung und die Symmetrien aus k262 (ℤ₃ für die geladenen Leptonen, ungerades ℤ₂ A) respektieren. Geben sie alle dasselbe G bis auf eine messneutrale Umphasung?
- **(K4) Exaktheit im Re-Sektor:** Ist Θ dort ungebrochen? Hängt das an c = 0 (Lesart H99) oder an einer hergeleiteten Eigenschaft des neutralen Sektors (q = 0, Ladungsachse e₈, H409/H410)?

## Vorwissen geprüft
- H413 (`s3_s11_rand_h413/`, k641): zwei Rollen von S11, Familie und CP-Schar m = G m* Gᵀ, G = 1 gibt die reelle Lösung.
- H8 (`v4_8_0_r03_r12/llm/`, k26; K20.2 k25): Cayley–Dickson-Involution, X = −1, μτ-Spiegelung, TM1, θ₂₃ = 45°, δ = 90°/270°.
- k262 (`setzungen_k262/`): Träger s gegen z, reelle Massenform auf s, μτ-Spiegelung für jede reelle Form. k256 (`mischung/`): K∘S₀. k260, H131.
- H327 (`zeitrichtung_dtheta_h327/`, k554): vier Symmetrien der Feldgleichung, K₀ keine Symmetrie.
- H404 (S6, i = sign(c)·R(e₈)), H343, H345 (Uhr von G), H380 (Kern fair unter der Zeitumkehr C), H385 (J_B = i·z̄ auf dem Kern).
- H99, H168–H170 (Re/Im-Sektor als Real- und Imaginärteil derselben Form), H411 (Re/Im trennen keine Ladung auf E₊), H409/H410 (Ladungsachse e₈, Typ L).
- H173, H245, H357, H378 (Zweig, Rand b = 0, σ_Re = σ_Im).
- H237, H247 (Kopien, Spin-Lift, Generationen-Richtungen), H290 (ℂ ⊕ ℂ⁷).

## Test
- **A (nicht blind, exakt):**
  - Die reelle Lösung von N̂ (H173) ist genau der Fixpunkt von m ↦ G m* Gᵀ mit G = 1.
  - Mit G = −1 ergibt sich dasselbe.
  - Welche Umphasungen G = diag(e^{iα_k}) keine Messgröße ändern.
- **B (blind, Katalog):**
  - Jede antilineare Abbildung im Bestand (Cayley–Dickson-Involution, C, K∘S₀, J_B, Zeitumkehr unter S6, Ladungskonjugation H168/H169), mit Status (hergeleitete Symmetrie, Lesart, Struktur) und der Stelle, an der sie wirkt.
  - Wo der Bestand den Re-Sektor mit c = 0 oder mit q = 0 verknüpft, und mit welchem Status.
  - Wo der Bestand den Träger des neutralen Felds (s oder z) festlegt.
- **C (blind, rechnend):**
  - (K1), (K2): Für jede Symmetrie aus H327 und die Cayley–Dickson-Involution prüfen:
    - Vertauscht sie mit D_θ bzw. G (Restnorm)?
    - Ist sie unter i = sign(c)·R(e₈) antilinear?
    - Wie wirkt sie auf dem Generationen-Träger, und welches G ergibt sich in der Platzbasis von N̂?
    - Ist G = ±1 bis auf messneutrale Umphasung?
  - (K3): Suche über die Automorphismen und Antiautomorphismen von 𝕊, die die Feldgleichung erhalten (bis auf c ↦ −c), mit den Symmetrien aus k262 verträglich sind und antilinear wirken. Für jede das G und die Messgrößen (sin²θ₁₃, sin²θ₁₂, sin²θ₂₃, δ_CP) bei δ = π/6 − φ. Liefert jede Lösung dieselben Werte?
  - (K4): Wirkung von Θ auf den Term c·G. Ist Θ für c = 0 ungebrochen und für c = 1 gebrochen? Prüfen, ob die Neutralität aus H409/H410 (Ladungsachse e₈) dasselbe leistet wie c = 0, ohne die Lesart H99.
  - **R1:** Mit dem gefundenen G zeigen, dass nur π/6 − φ eine invariante Lösung hat, und zwar mit den Brannen-Eigenwerten und gleicher Diagonale.
- **D:** Tabelle Kandidat × (Symmetrie der Feldgleichung? | antilinear unter S6? | G in der Platzbasis | ungebrochen im Re-Sektor wegen … | Status).

## Kriterium
- **trägt:** Alle vier Bedingungen sind erfüllt. S11 fällt dann ganz weg, die Seed-Liste sinkt auf 8 Setzungen.
  - Eine antilineare Symmetrie der Feldgleichung (hergeleitet, keine Lesart) ist im neutralen Sektor ungebrochen, aus einer hergeleiteten Eigenschaft dieses Sektors.
  - Sie wirkt dort als G = ±1 bis auf messneutrale Umphasung.
  - Alle verträglichen Kandidaten geben dieselben Messgrößen.
  - R1 folgt (nur π/6 − φ invariant).
- **trägt teilweise:** Eine der folgenden Lagen tritt ein. S11 wird dann auf diesen Rest umbenannt, die Zahl bleibt gleich.
  - Die Realität folgt nur über eine bestehende Lesart: Re-Sektor = c = 0 (H99), CP = Cayley–Dickson-Involution (H8) oder Träger s (k262).
  - Es bleibt ein diskreter Rest: Zwei Kandidaten geben verschiedene G mit verschiedenen Messgrößen, und die Wahl ist ein Bit.
- **widerlegt:** Eine der folgenden Lagen tritt ein. S11 bleibt dann wie nach H413.
  - Keine antilineare Symmetrie des Bestands ist im neutralen Sektor ungebrochen.
  - Die vorhandenen geben dort G ≠ ±1, also eine nicht reelle Form mit anderen Messgrößen.
  - Die Cayley–Dickson-Involution ist keine Symmetrie der Feldgleichung, und keine andere Abbildung tritt an ihre Stelle.

## Seed-Liste
Ziel ist S11. Bei „trägt“ fällt sie weg: **7 Zahlen, 2 Bits, 8 Setzungen**. Erwartet: gleich, **7 Zahlen, 2 Bits, 9 Setzungen**. Bei „trägt teilweise“ mit diskretem Rest wird S11 durch ein Bit ersetzt; die Zahl der Einträge bleibt gleich.

## Werkzeuge
- Katalog `k642_katalog.md`.
- Python `k642_test_h414.py` → `k642_out.txt`.
- Wolfram-Gegenprobe `k642b_gegenprobe.wl` → `k642b_out.txt` (exakt: Fixpunkte von G, Vertauschung der Kandidaten mit G, induzierte G, invariante Lösungen bei π/6 ± φ).
- Qiskit nicht vorgesehen (keine Schaltung).
