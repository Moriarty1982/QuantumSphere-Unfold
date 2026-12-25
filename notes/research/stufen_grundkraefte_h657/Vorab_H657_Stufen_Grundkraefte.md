# Vorab-Notiz H657 (k932): Tragen die vier Stufen ℝ, ℂ, ℍ, 𝕆 die vier Grundkräfte, also ℝ die Gravitation?

**Stand:** 25.12.2026, vor der Rechnung festgelegt. **Großteils nicht blind:** Die Gruppen der vier Teilungsalgebren sind
Lehrbuchwissen (Teile A, B, C stehen von Hand fest, die Rechnung prüft nach). **Teil D ist nicht blind:** beim Entwurf dieser
Notiz habe ich gesehen, dass α_em(M_Z), α₂(M_Z), α_s(M_Z) nahe c·d² mit d = 2, 4, 8 liegen (c ≈ 0,0019 bis 0,0021). Der Treffer ist
also vor der Vorab-Notiz gesehen und zählt nicht als Vorhersage; blind sind an Teil D nur die Skalenprobe und die Zufallsschätzung.
Wahl des Autors vom 25.12.2026, 05:26 UTC (Karte nach H656: „Vier Stufen R, C, H, O prüfen“). Hypothese, Kriterien und Urteil:
Claude Fable 5.2. Vergeben: H657, k932 (geprüft gegen `origin/main` 19b15cf und die offenen Zweige; H654/k929/v5-r171 parallel).

## Vorwissen geprüft

- **T7 (r32–r49):** Eichgruppe und eine Generation aus ℂ ⊗ ℍ ⊗ 𝕆, konstruiert unter benannten Wahlen. Die Gravitation hat dort
  keinen Faktor.
- **H147 (k330, v4.10.0-r62):** Die HS(0)-Linie der Rest-Generation ist ein masseloser, neutraler Skalar, kein Spin-2-Graviton;
  Spin 2 bietet die Algebra nur im su(3)-Teil der Ableitungen (su(3) = Spin 1 ⊕ Spin 2), nicht auf der Linie. Das ist der engste
  Vorbefund: er verneint „HS(0) = Graviton“ für die Linie c auf HS(5). Hier geht es um die Stufe ℝ selbst und um eine gemeinsame
  Regel für alle vier Stufen; H147 wird nicht wiederholt.
- **k405, k407:** keine Stufe unter ℝ; ℤ₂ als Typ von „HS(−1)“. **Marc 25.11.:** auf HS(0)/HS(1) noch keine Masse im strengeren Sinn.
- **r06/r07, H412:** Gravitation für das Maxwell-Feld frame-blind. **H656:** Frames und Scheibenquadranten tragen die vier Kräfte
  nicht; die Lorentz-Gruppe wirkt dort als SO(3, ℂ) auf z = E + iB, also auf einem Objekt aus ℂ und ℍ zusammen (Biquaternion, T2).
- **T10:** frame-verschobene Naturkonstanten (G, α) nicht gestützt. Stränge W und Graviton ruhen laut Autor; die Kartenwahl gilt für
  diesen einen Test und hebt das Ruhen nicht allgemein auf.
- Literatur (aus Vorwissen, ungeprüft): Dixon, Furey: U(1), SU(2), SU(3) aus ℂ, ℍ, 𝕆; SL(2, ℂ) als Einheiten von ℂ ⊗ ℍ. Eine
  Zuordnung ℝ ↔ Gravitation ist mir aus der Literatur nicht bekannt.

## Aufbau (k932, `k932_stufen_grundkraefte.py`; Gegenprobe `k932b_gegenprobe.wl`)

Cayley-Dickson-Algebren A₀ = ℝ, A₁ = ℂ, A₂ = ℍ, A₃ = 𝕆 (Dimension d = 1, 2, 4, 8), Strukturkonstanten exakt.

**Teil A (eine Regel für alle Stufen?).** Feste Liste von fünf Regeln, jede auf alle vier Stufen angewandt; gemessen wird die
Dimension der Lie-Algebra:
- R1 Einheiten: Tangentialraum der Elemente der Norm 1 (und ob sie unter dem Produkt eine Gruppe bilden: Assoziativität).
- R2 Automorphismen: Derivationen Der(A).
- R3 Automorphismen, die eine imaginäre Einheit festhalten: Stabilisator von e₁ in Der(A).
- R4 Normgruppe: so(d).
- R5 von den Linksmultiplikationen L_u (u imaginär) erzeugte Lie-Algebra.
**Handvorhersage:** R1: 0, 1, 3, 7 (bei 𝕆 keine Gruppe); R2: 0, 0, 3, 14; R3: –, 0, 1, 8; R4: 0, 1, 6, 28; R5: 0, 1, 3, 28.
Keine Regel gibt (1, 3, 8) auf (ℂ, ℍ, 𝕆); jede gibt auf ℝ die Dimension 0.

**Teil B (ℝ allein).** Größte Dimension, die irgendeine der fünf Regeln der Stufe ℝ gibt. Gravitation braucht eine stetige Symmetrie
(lokale Lorentz-Algebra so(1, 3), Dimension 6) oder einen Träger mit Spin 2.

**Teil C (woher die Lorentz-Algebra kommt).** Lie-Algebra der Elemente der Norm 1 in den Produkten ℝ ⊗ ℝ, ℝ ⊗ ℂ, ℝ ⊗ ℍ, ℂ ⊗ ℂ,
ℂ ⊗ ℍ (Kommutator-Algebra der imaginären Elemente bezüglich der Konjugation des ℍ-Faktors): Dimension und Signatur der
Killing-Form. so(1, 3) heißt: Dimension 6, Signatur (3, 3). **Handvorhersage:** nur ℂ ⊗ ℍ gibt so(1, 3); ℝ ⊗ ℍ gibt so(3)
(Signatur (0, 3)); alle Produkte ohne ℍ geben 0.

**Teil D (Kopplungen).** Lehrbuchwerte bei M_Z (aus Vorwissen): α_em = 1/127,95, α₂ = 0,0338, α_s = 0,118; α_G = G m_p²/ħc =
5,9·10⁻³⁹. Gesetz α = c·d^k mit ganzem k ∈ {1, 2, 3}, c aus (ℂ, ℍ, 𝕆) im Mittel der Logarithmen.
- D1: Rest auf (ℂ, ℍ, 𝕆) je k (größte Abweichung in ln). Nicht blind (siehe oben).
- D2 (das Kriterium): Vorhersage desselben Gesetzes für d = 1 gegen α_G.
- D3 (blind): Skalenprobe mit Ein-Schleifen-Lauf des Standardmodells (b_Y = 41/6, b₂ = −19/6, b₃ = −7; α_em⁻¹ = α_Y⁻¹ + α₂⁻¹) bei
  μ = 10 GeV (nur α_s und α_em laufen sinnvoll; berichtet mit Vermerk), M_Z, 1 TeV, 10⁸ GeV, 10¹⁶ GeV: Rest von k = 2 je Skala.
- D4 (blind): Zufallsschätzung. Drei Zahlen, logarithmisch gleichverteilt in [10⁻³, 1], 10⁶ Ziehungen, Saat 932: Anteil, bei dem
  irgendein k ∈ {1, 2, 3} mit freiem c so gut oder besser passt wie beobachtet. Dazu `tools/krypto/krypto_scan.py chance`.

## Frame und Versatz

- Werkzeug `kopplungen` (Matrixzeile, Status Lesart (Z1), OP1 offen): Lehrbuch-Kopplungen sind Messwerte im M-Frame bei den
  genannten Skalen und werden als reine Zahlen verglichen, keine Übersetzung. Teile A bis C sind reine Algebra ohne Frame.
- Offene Wahl: Skala der Kopplungen (darum D3) und die Masse in α_G (Proton; mit Elektron 1,8·10⁻⁴⁵, mit Planck-Masse 1).

## Hypothesen und Kriterien

- **H657a (eine Regel):** Mindestens eine der fünf Regeln gibt (1, 3, 8) auf (ℂ, ℍ, 𝕆).
- **H657b (ℝ stetig):** Mindestens eine der fünf Regeln gibt der Stufe ℝ eine Lie-Algebra positiver Dimension.
- **H657c (Lorentz aus ℝ):** so(1, 3) erscheint in einem Produkt, das nur ℝ-Faktoren enthält, oder in ℝ ⊗ X dort, wo X allein sie
  nicht gibt.
- **H657d (Stärke):** Das Gesetz mit dem kleinsten Rest auf (ℂ, ℍ, 𝕆) trifft α_G bei d = 1 auf ln 2 (Faktor 2), mit Proton-Masse.
- **Kontrollen:** Der(𝕆) hat Dimension 14, Der(ℍ) 3; ℍ assoziativ (Assoziator 0), 𝕆 alternativ und nicht assoziativ; Normen
  multiplikativ auf 10⁻¹²; Killing-Form von ℝ ⊗ ℍ negativ definit.

**Urteil, vorab festgelegt** (die Frage ist, ob ℝ die Gravitation trägt; a ist Nebenbefund zu T7):
- **trägt:** (b oder c) und d.
- **trägt teilweise:** genau eines von (b oder c) und d.
- **widerlegt:** weder b noch c noch d.
Der Zahlentreffer D1 geht in das Urteil nicht ein, gleich wie er ausfällt. Die Ordnung der Stärken (ℝ am schwächsten, dann ℂ, ℍ,
𝕆) ist vorab bekannt und zählt nicht.

## Seed-Liste

Kein Eintrag kann fallen. Erwartung: Zahl gleich.

## Folge, vorab festgelegt

Widerlegt: Die Lesart „vier Stufen = vier Kräfte“ trägt für die Gravitation nicht; die Raumzeit-Symmetrie sitzt dann nicht in
einer eigenen Stufe, sondern im Produkt ℂ ⊗ ℍ. T7 bleibt, wie es ist. Trägt (teilweise): Vorschlag an den Autor, mit eigener
Vorab-Notiz; der Strang Graviton bleibt ohne seine Entscheidung ruhend. Ist D1 gut und D3/D4 unauffällig, bekommt der Autor den
Zahlentreffer als Weggabel vorgelegt (nachträglich gesehen, keine Vorhersage); in das Register kommt nichts. Kein offenes Problem
wird geschlossen.
