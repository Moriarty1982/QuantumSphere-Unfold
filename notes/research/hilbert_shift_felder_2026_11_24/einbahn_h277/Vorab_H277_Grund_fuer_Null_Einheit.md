# Vorab-Notiz H277 (k494): Gibt es im Bestand einen Grund für u² = 0 an der Wand zum Materie-Frame?

**Stand:** 2026-11-29, vor der Rechnung festgelegt. **Überwiegend nicht blind** (Erkundung mit festem Urteilskriterium): Die Algebra von Teil A
und die Wirkung der Kandidaten G1–G4 sind auf Papier überschlagen (siehe „Schon überschlagen“). Blind sind Teil C (Sedenion-Lecks), Teil D
(drei Wände, nicht assoziativ) und die Zahlen in Teil E. Anlass: Marc, 29.11.2026, 13:08 MEZ: „erst noch den Grund suchen“ (zu H276).
Nummern H277, k494 gegen `origin/main` (7314066) und alle Zweige geprüft.

## Frage
H276: Die Lorentz-Lesart β_sym = ½ ln 3 ist der Fall u² = 0 der Feldregel (Spiegel und Verdrehung gleich stark). Gibt es im Bestand ein Prinzip,
das u² = 0 erzwingt: Stabilität, Energieminimum, Selbstdualität, Anschluss an k449, Spiegel plus Verdrehung aus k452?

## Vorwissen geprüft
- **H276/k493** (`../null_fluss_h276/`): Null-Einheit ⇒ Verhältnis = Tiefe; Fenster q² ∈ [−0,0086; +0,0042]; Zählpostulat bei q² = −0,0018.
- **r70** (Wiki Forschungsstand): HC = ½(1 + σ_x); von R führen zwei Wege auf die Höhe von M, der Schub (ε = artanh β_sym) und die Dualitätsdrehung
  (tan α = β_sym); der HC unterscheidet sie nicht. Amplitudenverhältnis der Ports b/a = β_sym (r70.5).
- **Postulat der Frame-Gleichberechtigung** (H156/k339, r63, 26.11.): Tausch J (Materie- ↔ Dual-Frame) als Symmetrie; im Bestand auf Potentiale
  und Terme der Feldgleichung angewandt (nur gerade Ordnung; tauschsymmetrisches HC-Potential in H159).
- **k452**, Punkt 3: Erhaltung der Intensität beim Durchgang durch die Wände (Norm multiplikativ bis HS(3)); „Nullteiler sind Lecks“ (k253, r27.2).
- **k449:** nur der abstoßende Fall (Spiegel, j² = +1) hält die Trennung stabil.
- **r67, r24 mit I1:** Zählpostulat zählt Horizontzustände; Lesart „T zählt Querungen des Horizonts“.
- **H275:** Dualität sinh 2ε · sinh η_b = 1 zwischen den zwei Rapiditäten des Bestands.
- Suche nach „nilpotent“, „Einbahn“, „einseitig“, „Rückweg“ in `notes/research/hilbert_shift_felder_2026_11_24/` und im Wiki: kein Vorbefund.
- Zurückgestellte Ideen: I1 (Horizont, Informationsbrücke) ist berührt (Kandidat G5); kein Auslöser verlangt, die Idee jetzt zu verfolgen.

## Suchrichtung (rückwärts)
Ziel u² = 0 für einen Erzeuger, der von R aus die Ports mischt. Die Port-mischenden (J-ungeraden) Einheiten sind die Dualitätsdrehung i (i² = −1)
und der Schub k = ij (k² = +1). Zerlegung in Einbahn-Anteile n₊ = ½(i + k) (von Port + nach Port −) und n₋ = ½(i − k) (zurück):
u = A n₊ + B n₋, u² = −AB. Notwendig und hinreichend für u² = 0 ist also **B = 0: kein Rückweg**. Gesucht ist ein Prinzip des Bestands, das den
Rückweg verbietet.

## Schon überschlagen (nicht blind)
- u² = −AB; B = A ist die reine Dualitätsdrehung (tan), B = −A der reine Schub (tanh); beide Wege des Bestands (r70) haben |A| = |B|.
- Ein Tausch der Ports (Konjugation mit k) vertauscht n₊ und n₋ bis aufs Vorzeichen. Ein tauschsymmetrischer Erzeuger hätte |A| = |B|.
- Intensitätserhaltung (euklidische Norm) verlangt L_u antisymmetrisch, also B = A.
- Beschränktheit des Flusses verlangt u² < 0, also AB > 0; u² = 0 ist der Rand.
- Selbstdualer Punkt 2ε = η_b: β = √2 − 1 = 0,4142, außerhalb.

## Aufbau (Skript `k494_test_h277.py`, Gegenprobe `k494b_gegenprobe.wl`)
- **Teil A, Satz (nicht blind):** Im Zwei-Wand-Produkt aus k452 (Muster (+1, −1): j = e₁, i = e₂, k = e₃) für u = A n₊ + B n₋: u² = −AB;
  Fluss von R (ψ₀ = e₊): Port-Amplitudenverhältnis β(s) = A·tan(√(AB) s)/√(AB) (bzw. tanh für AB < 0), bei B = 0 exakt β = A s.
  Gleichwertigkeit u² = 0 ⇔ B = 0 oder A = 0 ⇔ u = e₋ u e₊ oder u = e₊ u e₋.
- **Teil B, Kandidaten für den Grund (Liste fest):**
  - G1 Stabilität (Beschränktheit des Flusses; Anschluss an k449): Wachstumsraten für AB > 0, = 0, < 0.
  - G2 Frame-Gleichberechtigung auf den Erzeuger angewandt, in zwei Lesarten: (a) Konjugation mit j (Ports fest), (b) Tausch der Ports
    (Konjugation mit k bzw. i). Welche (A, B) sind invariant bis aufs Vorzeichen?
  - G3 Intensitätserhaltung (k452, Punkt 3): welche (A, B) erhalten die euklidische Norm?
  - G4 Selbstdualität (H275): β am selbstdualen Punkt gegen den Korridor.
  - G5 Einbahn-Lesarten des Bestands: Leck (Nullteiler), Horizont (Zählpostulat), HC als Messung. Geprüft wird nur, ob sie rechnerisch B = 0
    geben: (i) Erzeuger X·C mit dem Kompensator C = e₊ und J-ungeradem X: nilpotent? (ii) HC als Dephasierung (Kohärenz verwerfen nach jedem
    kleinen Drehschritt): linear in der Tiefe oder nicht?
- **Teil C, Lecks des Divisionsturms (blind):** Sedenionen (vier Wände, alle −1), Nullteiler-Element u = e₁ + e₁₀: Spektrum und Jordan-Struktur
  von L_u; gibt es dort einen linearen Fluss?
- **Teil D, drei Wände (blind):** für alle Muster mit äußerer Spiegelwand: ist L_X L_{e₊} für jede J-ungerade Einheit X nilpotent (Rest ≤ 10⁻¹²)?
- **Teil E, Zahlen:** Fenster für den Rückweg B/A bei Tiefe ½ ln 3 aus dem Korridor; B/A des Zählpostulats; die drei Bestandsparameter von M.

## Kriterien
- **K1:** Der Satz aus Teil A gilt exakt (Rest ≤ 10⁻¹², symbolisch 0).
- **K2 (Grund):** Mindestens einer der Kandidaten G1–G4 erzwingt rechnerisch B = 0, oder G5 gibt B = 0 und steht wörtlich in einem angenommenen
  Postulat. Typfestlegung vorab: Die Gleichsetzung „Horizont des Zählpostulats = Wand des Frame-Flusses“ ist **nicht** im Bestand und zählt als
  neue Brücke (Setzung).
- **K3 (Gegenprobe):** Erzwingt ein angenommenes Prinzip des Bestands (G2 oder G3) dagegen |A| = |B|, so steht u² = 0 **gegen** dieses Prinzip,
  sobald man es auf den Erzeuger anwendet.
- **Urteil:** *trägt*: K1 und K2. *trägt teilweise*: K1; kein Kandidat erzwingt B = 0, keiner schließt es aus; Grund nur über eine benannte
  Brücke. *widerlegt*: K1 gilt, kein Kandidat erzwingt B = 0, **und** K3 trifft zu (ein angenommenes Prinzip verlangt |A| = |B|).
  „Widerlegt“ heißt dann: Im Bestand gibt es keinen Grund für u² = 0, und die Frame-Gleichberechtigung bzw. die Intensitätserhaltung sprechen
  dagegen; die Lesart ½ ln 3 braucht eine Wand ohne Rückweg als eigene, symmetriebrechende Annahme.
- **Welcher Wert als Erfolg zählt:** wie H275/H276 (½ ln 3 nur bei *trägt*; Zählpostulat nur bei γ_L auf |Δβ| < 10⁻⁶ ohne Zählsumme).
- **Kontrollen:** Wolfram exakt für A und B; Python und Wolfram gleich in C und D.

## Folge, vorab festgelegt
- *trägt*: u² = 0 ist begründet; offen bliebe nur die Tiefe ½ ln 3. Entscheidung über das Register beim Autor.
- *trägt teilweise* / *widerlegt*: Register bleibt beim Zählpostulat. Für die Artikel wird der Kurztext um einen Satz ergänzt, der sagt, was
  u² = 0 bedeutet (kein Rückweg) und was dafür bzw. dagegen steht. OP1 bleibt offen. Keine Companion-Runde aus diesem Thread.

## Werkzeugwahl
Python (numpy, scipy, mpmath), Wolfram Language (exakte Algebra, MatrixExp, JordanDecomposition). Qiskit für Teil B G5 (ii) erwogen
(Dephasierung als Kanal); die Rechnung ist ein klassischer Zwei-Zustands-Schritt mit geschlossener Form, deshalb ohne Schaltung. HDL nicht einschlägig.
