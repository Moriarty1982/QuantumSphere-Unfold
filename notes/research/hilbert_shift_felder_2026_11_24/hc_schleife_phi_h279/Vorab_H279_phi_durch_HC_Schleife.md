# Vorab-Notiz H279 (k496): φ durch die HC-Schleife schicken

Stand 29.11.2026, vor der Rechnung festgeschrieben. Auftrag des Autors („versuchen wir es mal“, 29.11.2026): Folgt der gemeinsame Versatz
φ = x = 0,0395773 (einzige Messzahl des Leptonbilds) aus dem HC, also aus der HC-Schleife von k395/k396? Der φ-Strang ruht (28.11.); dieser
Ansatz ist ausdrücklich freigegeben. φ wird **nicht** angepasst.

Drei Fragen:
1. φ als Eingang der HC-Schleife: Welche Fixpunkte und Bahnen gibt es, landet etwas bei 0,0396, oder landet die Schleife mit φ als Eingang
   bei der Zahl des Modells (β_sym)?
2. Bricht der HC (Kollaps = Messung, nicht unitär) den Sektortausch φ ↔ π/4 − φ (H225) und verschiebt er das Minimum von π/8?
3. Bindet der HC die Sektoren (Gegenmittel zur Drift aus H273)?

## Vorwissen geprüft

- k395 (`renderschleife_k395/`): Runde = Drehung α, HC nicht selektiv, Teil-SWAP mit |+⟩; auf der HC-Achse b′ = (1 − x) cos 2α · b + x.
  L2 (x = (1 − b)/(1 + b), α fest) und L3 (zusätzlich tan²α = x) laufen nach b = ½ (Hopf-Punkt, α = π/6, β = 1/√3). Die Schleife vergisst
  den Startwert. L2 träfe 1/γ_L nur mit α = 25,617° (angepasst). HC auf dem Sektor-Qubit (Achse X) besetzt ν und e gleich stark.
- k396 (`beta_erwartungswert_k396/`): Störungen (unreines Reservoir, schwache Messung) ziehen den Fixpunkt **unter** ½; über ½ nur mit
  Gegenkopplung oder geänderter Regel (angepasst). Nachträglich p₁ = 2^(1−γ_L) ≈ β_sym (0,045 %).
- r70 (Companion): HC = Messung entlang b_C, C_HC = ½(1 + σ_x), nicht selektiv (b_S, b_C) ↦ (0, b_C); M bei b_C = 1/γ_L.
- H128 (`kollaps_h128/`): Kollaps beim Hilbert-Shift HS(4), Derivationen; betrifft die Familiensymmetrie, keinen Winkel. Kein φ-Bezug.
- H225 (`modulus_phi_h225/`): E(φ) = −(1 + w) + q[w |cos(π/4 − 3φ)| + |sin 3φ|]; Tausch V_Re(−δ; π/4 − φ) = V_Im(δ; φ) exakt; Minimum π/8;
  tan 3φ* = 1 + √2/w, für jedes w > 0 im Fenster (π/12, π/6).
- H226: tauschbrechende Terme geben x höchstens als lokales Minimum. H228 (`asymptote_phi_h228/`): Schleifen aus zehn **statischen**
  Winkelabbildungen (darunter B, U, G = Maske und Kontraktion mit β_sym, γ_L) ohne Treffer; Fluss zu π/8 nur Zwischenstand.
  **Abgrenzung:** H228 enthielt die Frame-Abbildungen, aber keine Messung, keine Austauschrunde und keine selbstjustierenden HC-Regeln.
  Die HC-Schleife war dort nicht drin. Teil A hier benutzt nur die k395-Runde mit ihren Regeln.
- H232: an jedem Gleichgewicht ist φ der Mittelwert der Sektor-Versätze; Daten φ* = 0,0415 ± 0,0011.
- H236: q → 0⁻ (q nur Vorzeichen der Zweigwahl), φ trägt den Versatz.
- H273 (PR #470, Zweig `claude/project-thread-vx1yvo`): freie Sektoren laufen nach φ_Im = π/12, φ_Re = π/6 (δ = 0, gleiche Spektren);
  Kraft auf Δ = φ_Re − φ_Im am Datenpunkt; gemeinsamer Versatz ist Setzung; ein Bindeterm cos 2(φ_Im − φ_Re) wäre ein neues Prinzip.
- H277 (`einbahn_h277/`, G5 ii): HC als Dephasierung friert den Wand-Fluss ein (Zeno).
- `notes/research/predictions/`: keine Notiz zu „φ aus HC“. Zurückgestellte Ideen: I7 (Attraktor) verwandt, Auslöser nicht erfüllt.

## Feste Zahlen

x = π/12 − 0,2222220470731 = 0,0395773, σ_φ = 7,8·10⁻⁷, Trefferfenster W₂ = x ± 1,56·10⁻⁶ (wie H228). x_ν = 0,04336 ± 0,00213 (H213).
β_sym = 0,5494056410, γ_L = 1,8646997646. m_W-Korridor (2σ, H271): β ∈ [0,549074; 0,549784]. Weites Fenster: |β/β_sym − 1| < 1 %.

## Teil A: φ in der HC-Schleife

**A1/A2 (nicht blind, analytisch absehbar).** Winkel-Schleife: aus φ wird der Drehwinkel α = a₀ + sφ (a₀ ∈ {0, π/24, π/12, π/8, π/6, π/4},
s = ±1); die Schleife L2 läuft zu ihrem Fixpunkt b*(α); der neue Winkel wird ausgelesen mit R1: tan²α′ = (1 − b*)/(1 + b*) oder R2:
cos 2α′ = b* (r70.2 d); φ′ = s(α′ − a₀). 24 Schleifen. Gesucht: Fixpunkte φ* in (0, π/4) und ihre Stabilität. Bei der Planung bemerkt:
b*(α) = 1/(1 + 2 sin α), und die Fixpunktbedingung hängt nicht von a₀ und s ab. Erwartet werden deshalb nur rationale Vielfache von π.

**A3 (blind).** φ als Störung der Schleife L3 (Regeln x = (1 − b)/(1 + b), α = arctan √x), sechs Varianten:
- V1 Reservoir um φ gedreht: b′ = (1 − x) cos 2α · b + x cos 2φ.
- V2± Drehwinkel versetzt: α = arctan √x ± φ.
- V3 HC-Achse um φ gekippt: Bloch-Vektor (v_x, v_z), Drehung um 2α, Projektion auf n = (cos 2φ, sin 2φ), Teil-SWAP mit (1, 0); b = v_x.
- V4± Austauschwinkel versetzt: θ = arcsin √x ± φ, Stärke sin²θ.
Ausgelesen wird der stabile Fixpunkt b*, umgerechnet β(b*) = √((1 − b*)/(1 + b*)) (b = 1/γ ⇔ β, also ein Ziel). Rechnung in Python, die Runde
zusätzlich als Qiskit-Schaltung (Dichtematrix) wie k395.

**Kontrolle (Look-elsewhere):** dieselben sechs Varianten für 2000 Zufallswerte φ ∈ [0,02; 0,06] (Generator 279). p = Anteil der Kontrollen
mit mindestens so vielen Treffern wie x.

## Teil B: Bricht der HC den Sektortausch?

**B0 (nicht blind, Satz):** Der Tausch Im ↔ Re wirkt auf dem Sektor-Dublett als σ_x. Eine Messung entlang n vertauscht mit ihm genau dann
projektorweise, wenn n ∥ x̂; ein nicht selektiver Schritt bleibt tauschverträglich, wenn der Tausch die Projektoren nur permutiert. Nur ein
**selektiver** Kollaps auf einer Achse mit z-Anteil bricht den Tausch, und zwar über Gewichte p_Im ≠ p_Re ≥ 0.

**B1 (nicht blind, führende Ordnung):** mit Gewicht w = p_Im/p_Re gilt H225a, φ*(w) ∈ (π/12, π/6) für alle w > 0. Wird ausgerechnet: welches w
bräuchte x.

**B2 (blind):** endliches q ∈ {−0,01; −0,0852}, exakte Minimierung in δ, globales φ* in [0, π/3) für die HC-Gewichte
w ∈ {1; (γ_L + 1)/(γ_L − 1); (γ_L − 1)/(γ_L + 1); 3; ⅓; 10⁻⁶; 10⁶} (nicht selektiv; Kollaps bei b_C = 1/γ_L in beide Richtungen; bei b = ½;
fast vollständig selektiv). Kriterium: globales Minimum innerhalb 1 % von x.

## Teil C: Bindet der HC die Sektoren?

Nach dem HC bleibt Kohärenz c zwischen den Sektoren (HC entlang X des Sektors: c = |b_x|). Energie E = e_Im(φ_Im) + e_Re(φ_Re) − λ·O, λ = κc,
in führender Ordnung (q → 0⁻, Einheit |q|) und als Bericht bei q = −0,0852.
- **C1 (Überlapp hergeleitet):** O = Überlapp der Brannen-Vektoren √m_k ∝ 1 + √2 cos(δ + 2πk/3), mit δ_Im = π/12 − φ_Im, δ_Re = π/6 − φ_Re
  (Konvention H228). Bei der Planung bemerkt (nicht blind): O = cos²((δ_Im − δ_Re)/2).
- **C2 (gesetzter Bindeterm, H273-Vorschlag):** O = cos 2(φ_Im − φ_Re).
Kriterium „bindet“: Für ein λ ∈ (0; 10|q|] gibt es ein stabiles Gleichgewicht mit |φ_Re − φ_Im| < 0,01. Berichtet werden λ_krit und die Lage
des gemeinsamen Winkels.

## Urteilsregeln

- **φ aus dem HC — trägt:** ein Fixpunkt in W₂ (A1/A2), oder ein A3-Treffer im m_W-Korridor mit Kontroll-p < 1 %, oder ein B2-Minimum
  innerhalb 1 % von x. **Trägt teilweise:** nur Treffer im weiten Fenster (A3) mit Kontroll-p < 5 %. **Widerlegt:** sonst.
- **Bindung (Frage 3) — trägt:** C1 bindet. **Trägt teilweise:** nur C2 bindet (gesetzter Term). **Widerlegt:** keines.
- Teil A1/A2, B0, B1 und die Form von O in C1 sind ausdrücklich nicht blind.

## Werkzeuge

Python (`k496_test_h279.py` → `k496_out.txt`) mit Qiskit für die Runde; Wolfram unabhängig (`k496b_gegenprobe.wl` → `k496b_out.txt`):
b*(α), Fixpunkte A1/A2 exakt, führende Ordnung B1, Überlapp C1 symbolisch, A3 mit FindRoot.

Vergeben: H279, k496 (gegen `main` und offene Zweige geprüft; H278 im Rapiditäts-Thread).
