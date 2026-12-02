# Vorab-Notiz H339 (k566): Lässt das Modell eine vierte Generation zu, schwer oder extrem leicht?

Stand 02.12.2026, vor der Rechnung. Anlass: Frage des Autors „was würde passieren, wenn wir 4 Generationen zulassen würden?“ („ja“ zum Test)
und Zusatz „sonst prüfe eine extrem leichte Form, es könnte sein, dass unsere drei Generationen schon die 2., 3. und 4. sind“.
Bezug: OP4 (Generationen, SÂ), H138, H139, H141, H227, H293, H295, H328. Nummern H339 und k566 gegen `main` und die offenen Zweige geprüft.

## Frage
1. **In der Algebra:** Gibt es irgendeine Phasenlage für ein viertes Feld (Komplement der Strom-Geraden, H295), die die Prüfgleichung (H269/H293)
   erfüllt und mit den drei Kopien (Phasen im Abstand 2π/3) verträglich ist? Gibt es eine Phasendrehung der Ordnung 4, die Automorphismus ist?
2. **Schwer:** Kann eine schwere vierte Generation mit eigener Struktur neben den dreien stehen, und was hieße das für Koide, TM1 und das Register?
3. **Extrem leicht (Marc):** Können e, μ, τ (und ν₁, ν₂, ν₃) die Generationen 2 bis 4 sein, mit einer noch leichteren darunter?
4. **Messgrenzen:** Z-Breite (N_ν), Higgs-Produktion, CKM-Unitarität, N_eff, Σm_ν, H227.

„Generation“ heißt hier: ein voller Satz mit den Ladungen des Standardmodells (aktives Neutrino, geladenes Lepton, Up- und Down-Quark).
Ein steriles Singulett zählt nicht als Generation; es wird als Nebenbefund geführt.

## Vorwissen geprüft
- **H138:** In 𝕊 gibt es genau drei G₂-stabile Oktonion-Kopien, Abschlussbedingung Im((t₁ + i t₂)³) = 0 (0°, 60°, 120°). Auf HS(5) 9 = 3 × 3,
  auf HS(6) ≥ 207 (nicht gesättigt). Jede Verdopplung bringt wieder eine Dreierwahl.
- **H139:** Was keiner Kopie zugeordnet ist (gleiches Gewicht in den Kopienrichtungen), ist ein Nullteiler.
- **H141:** Der Rest von Φ (Kern 9) ist ein Quark-Satz 3 ⊕ 3̄ mit Ladungen ⅓, ⅔ plus drei Singuletts mit Ladung ½; kein vollständiges viertes
  Mitglied, die Singuletts lecken unter der Ladung.
- **H295 T4:** Viertes Feld auf n₃ = (n₀n₁)n₂: so(4)-Rest² = 17/18 für **jede** Phase α₃. Nachträglich dort: vier Felder mit gleicher Phase α
  stellen so(4) dar genau bei α = π/12 + nπ/6.
- **H328:** Der farbige Block ist dreimal das Spiegelbild des Leptonblocks; R(e₇) ist das vierte, farblose Glied der Familie ψ_c.
- **H227:** m₁, m₂, m₃ = 0,379 / 8,808 / 50,11 meV, Σm = 59,30 meV; Neutrino-Wurzeln (in μ_ν) −0,1958; 0,9440; 2,2518. Koide K = ⅔ in beiden Sektoren.
- **H236:** H227 bleibt von der Doppelzählung unberührt.
- `notes/research/predictions/` und `analysis/OP5_*`: kein Vorbefund zu einer vierten Generation.

## Schon auf Papier (nicht blind)
- **Zu 1.** Jede der vier Tripel-Relationen verlangt 2(α_a + α_b + α_c) ≡ π/2 (mod π). Aus allen vier folgt α_a ≡ α_b (mod π/2) für alle Paare und
  6α₀ ≡ π/2 (mod π). Ein Abstand 2π/3 ist kein Vielfaches von π/2. **Erwartung: keine Lösung mit drei Kopienphasen.** Lösungen gibt es nur für
  vier Phasen im Abstand von Vielfachen von π/2 (ℤ₄-Lage). Eine Phasendrehung w ↦ e^{iθ}w auf ℂ⁷ (Kern fest) ist nach der Produktformel H290
  genau dann Automorphismus, wenn e^{3iθ} = 1 (Term conj(w₁ × w₂)). **Erwartung: nur θ ∈ {0, 2π/3, 4π/3}; keine Drehung der Ordnung 4.**
- **Zu 3.** Die Brannen-Form √m_k = μ(1 + √2 cos(δ + 2πk/3)) ist in k periodisch mit Periode 3. Ein „k = −1“ unter e ist k = 2, also τ.
  **Erwartung: Im Modell gibt es kein leichteres viertes Glied derselben Familie.**
- **Zu 4.** N_ν ≈ 3 schließt jedes vierte leichte aktive Neutrino aus. Ein geladenes Lepton unter m_e gibt es nicht (das Elektron ist das
  leichteste geladene Teilchen).

Blind sind: die vollständige Abzählung der Lösungen in Frage 1 (numerisch über alle Phasen, nicht nur über die gleiche Phase), die
Automorphismus-Prüfung als Rechnung im Wandprodukt, die Werte der nach unten fortgesetzten Koide-Tripel (Frage 3) und die Zahlen zur Higgs-Produktion.

## Tests
- **T1 (vier Phasen, Algebra):** Vier Felder u(α_k, n_k) auf dem Komplement der Strom-Geraden (Lage N aus H295, n₃ = (n₀n₁)n₂). (a) Gitter über
  (α₁, α₂, α₃) bei α₀ = π/12 mit Schritt 7,5° und Verfeinerung durch Minimierung; alle Lösungen mit Rest < 10⁻⁹ klassifizieren.
  (b) Prüfen, ob eine Lösung drei Phasen im Abstand 2π/3 enthält. (c) ℤ₄-Lage α_k = α₀ + kπ/2: Rest als Funktion von α₀. Auch für die
  Lage (G) (Komplement einer Geraden durch die Generationen) als Kontrolle.
- **T2 (Automorphismus):** Abbildung P_θ: Kern fest, Richtungen u(φ, n) ↦ u(φ + θ, n) im Wandprodukt der Sedenionen; Defekt
  max |P_θ(xy) − P_θ(x)P_θ(y)| über Zufallspaare für θ auf einem 1°-Gitter. Erwartung: null genau bei 0°, 120°, 240°.
- **T3 (extrem leicht):** Koide nach unten: Tripel (m₀, m_e, m_μ) mit K = ⅔ lösen (beide Vorzeichen von √m₀); ebenso (m₀, m₁, m₂) mit den
  vorzeichenbehafteten Wurzeln aus H227. Dazu die Verschiebung „unsere drei = Generationen 2–4“ in der Brannen-Form: k ↦ k + 1 ändert nur δ um
  2π/3 und ist dieselbe Familie. Bericht: Werte von m₀ und Vergleich mit den Grenzen.
- **T4 (schwer, Messgrenzen):** Faktor der Higgs-Produktion über Gluonfusion bei einer sequentiellen vierten Generation (zwei schwere Quarks,
  Schleifenfunktion A_{1/2}(τ), führende Ordnung) gegen μ_ggF ≈ 1; Z-Breite für ein viertes leichtes aktives Neutrino; CKM-Erste-Zeile für
  |V_ub'|²; Grenze m_ν₄ > m_Z/2. Für die Literaturwerte siehe unten.
- **T5 (Register):** Welche überlebende Variante würde H227 oder das Register v5.8.0 ändern?

## Entscheidungskriterien
- **K1 (Algebra):** Keine Lösung von T1 enthält drei Kopienphasen; T2 gibt Automorphismen nur bei θ ∈ {0°, 120°, 240°}.
- **K2 (schwer):** Eine sequentielle schwere vierte Generation ist durch die Higgs-Produktion ausgeschlossen (Faktor > 3, also weit außerhalb
  μ_ggF ≈ 1 ± 0,1); im Modell liegt sie außerhalb der Kopienbahn und hat keine Brannen-Phase.
- **K3 (leicht):** Kein Koide-Tripel nach unten liefert ein geladenes Lepton, das mit den Daten verträglich ist; für Neutrinos ist ein viertes
  leichtes aktives Neutrino durch N_ν ausgeschlossen, und die Brannen-Form hat kein leichteres Glied.
- **K4 (Register):** Keine verträgliche Variante ändert H227 oder das Register.

**Urteil:** H339 „Das Modell lässt eine vierte Generation zu“ ist **widerlegt**, wenn K1 bis K3 erfüllt sind. **Trägt**, wenn T1 eine Lösung mit
drei Kopienphasen findet oder T2 einen Automorphismus der Ordnung 4 oder T3/T4 eine im Modell strukturtreue und mit den Daten verträgliche Variante.
**Trägt teilweise** bei gemischtem Ausgang. Ein steriles Singulett ohne Ladungen ändert das Urteil nicht (keine Generation), wird aber berichtet.

## Literaturwerte (aus dem Gedächtnis, Stand 2024/25; nicht frisch nachgeschlagen)
m_e = 0,51099895 MeV, m_μ = 105,6583755 MeV, m_τ = 1776,93 ± 0,09 MeV; N_ν = 2,9963 ± 0,0074 (LEP, Neuauswertung 2020; PDG 2,984 ± 0,008);
N_eff = 2,99 ± 0,17 (Planck 2018); Σm_ν < 64,2 meV (DESI DR2 + CMB, 95 %, wie H227); μ_ggF ≈ 1,0 ± 0,1 (ATLAS/CMS);
|V_ud|² + |V_us|² + |V_ub|² ≈ 0,9984 ± 0,0007 (PDG 2024); schweres geladenes Lepton > ≈ 100 GeV (LEP); m_t = 172,5 GeV, m_h = 125,1 GeV.

## Werkzeuge
Python (`k566_test_h339.py` → `k566_out.txt`; Wandprodukt wie k512). Wolfram Language unabhängig (`k566b_gegenprobe.wl` → `k566b_out.txt`):
exakte Phasenbedingung für vier Felder (Reduce), Automorphismus-Defekt symbolisch in θ, Koide-Tripel nach unten exakt, Higgs-Faktor.
Qiskit und HDL-Vergleich nicht einschlägig (keine Schaltung, kein Such- oder Guard-Ablauf der Maschine).
