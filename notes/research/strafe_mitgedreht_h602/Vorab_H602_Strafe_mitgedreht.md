# H602 · Ist die mit θ mitgedrehte Strafe J_B(θ) im Bestand begründet? Vorab-Notiz

15.12.2026, vor der Rechnung festgeschrieben. Folgetest aus H597/H600 (OP1, Karte nach H601 „Strafe mitdrehen mit θ“, Marc). Nummern: H602,
k875, Runde voraussichtlich v5-r110 (gegen main und offene PRs geprüft: nur als „nächste freie“ erwähnt, kein offener PR).
Modell: Hypothese, Vorab, Urteil Claude Opus 5.5; Rechnung Python (k875) und Wolfram (k875b).

## Frage
H600: Die Strafe λ‖F − J_B F̄‖² in der Feldzeit Z2 trägt den Deckel bei θ = 0 (und π) als Identität; bei θ = π/4, π/2 ist die Stelle meist
instabil, die mitgedrehte Fassung J_B(θ) = S(θ) J_B S(θ)ᵀ, S(θ) = e^{θG} (H597), war bei π/6 und π/4 stabil. H597 fragte: Ist der
Frame-Tausch des Bestands der feste J_B oder der mitgedrehte J_B(θ)? **Frage:** Bleiben die Bestandsaussagen, die J_B benutzen, gleich, wenn
man J_B durch J_B(θ) beim Bestandswinkel θ ersetzt, und führt eine Fundstelle den Frame-Tausch mitgedreht?

## Vorwissen geprüft
- H597 (`t_eigenes_feld_h597/`): J_B antikommutiert mit den Einheiten von D_θ nur bei θ = 0, π; J_B(θ) ist für jedes θ die einzige
  antikommutierende Matrix, liegt für θ ≠ 0 nicht im Spann {1, J_B, X, J_L, C16}; Belegliste Teil d (13 Fundstellen) ohne mitgedrehten J_B.
- H600 (`paarkopplung_bestand_h600/`): θ-Gitter fester Strafe, mitgedrehte Fassung stabil (numerisch, max Re ≈ 3·10⁻⁸).
- H601: Mittelfeld der Quartik, Radialmode macht instabil (unabhängig von θ).
- H247: D_θ = S(θ) D₀ S(θ)ᵀ, Brannen δ = θ/2, Kern dreht mit 3δ; H250: θ_ν − θ_e = π/6, δ_e = π/12 − φ, δ_ν = π/6 − φ (Registerlage).
- H386/H579/Z2: Kern bei 45° ⇔ K = ⅔ über die Fixstrahlen von J_B auf span{1, e₈}; H389/H570: Klein-Gruppe {1, J_B, X = R8·C, J_L = L8⁻¹R8}.

## Handerwartung (vor der Rechnung)
- Da S(θ) reell-orthogonal ist und D_θ = S D₀ Sᵀ, ist das System mit Strafe J_B(θ) bei θ zu dem bei θ = 0 mit J_B äquivalent: Deckel für
  jedes θ exakt, **nicht blind** (Teil a ist reine Konjugation).
- G wirkt auf dem Kern span{1, e₈} als Drehung mit Rate 3/2 (H247). J_B vertauscht 1 ↔ e₈ (Fixstrahlen 45°, 135°). J_B(θ) hat auf dem Kern
  die Fixstrahlen 45° ± 3θ/2 (Vorzeichen nach Konvention). Beim Bestandswinkel θ = 2δ: Im-Sektor (Baum δ_e = π/12) Drehung π/4 ⇒ Fixstrahlen
  0°/90° (K ≠ ⅔); Re-Sektor (Baum δ_ν = π/6) Drehung π/2 ⇒ Fixstrahlen-Menge {45°, 135°} bleibt; mit φ ≠ 0 in beiden Sektoren verschoben
  um 3φ. Erwartung also: b2 nicht erfüllt. Auch das ist im Kern **nicht blind** (Handrechnung); blind sind b1, b3 und c.

## Kriterien
- **a (formal, nicht blind):** für 12 Werte θ (darunter π/6 − 2φ, π/3 − 2φ, 1, √2) und λ ∈ {0,5; 1}: S(θ) J_B S(θ)ᵀ reell, symmetrisch,
  Involution; Strafe mit J_B(θ) = Verstimmung 2λ + Vanti(J_B(θ), −2λ); in 20 Richtungen stabil (max Re ≤ 1e-6) und Jordan-Struktur
  (Wolfram exakt: dim ker(A − i)² = 2·dim ker(A − i) bei einem θ ≠ 0 mit exakten Einträgen).
- **b (Bestandsaussagen beim Bestandswinkel, je Sektor Baumwert und gemessenes φ = 0,0395773):**
  b1 {1, J_B(θ), X, J_L} schließt als Klein-Gruppe mit den festen X, J_L (Kommutatoren und Produkte bis 1e-10);
  b2 Fixstrahlen von J_B(θ) auf dem Kern bei 45°/135° (K = ⅔) bis 1e-9;
  b3 H579/D2: die reinen Kern-Fixpunkte der nicht selektiven Messung Φ_g(ρ) = ½(ρ + gρg) mit g = J_B(θ) auf dem Kern sind die Strahlen
  45°/135°.
  b gilt als erfüllt, wenn b1–b3 in **beiden** Sektoren beim gemessenen φ gelten.
- **c (Bestand, blind):** c1 eine Fundstelle vor H597 führt den Frame-Tausch J_B mit θ (bzw. S(θ)) mitgedreht; c2 eine Fundstelle legt den
  Winkel θ der Stelle (Ort des Deckels) auf θ ≡ 0 mod π fest (dann reicht der feste J_B).
  Suche: `git grep` über `notes/research`, `sources/research/parts`, `wiki` nach „J_B(θ)“, „mitgedreh“, „S(θ) J_B“, „e^{θG} J_B“,
  „Frame-Tausch“ + „θ“; Fundstellen ab H597 zählen nicht.
- **Zusatz d (Bericht, kein Kriterium):** Menge der θ, bei denen J_B(θ) = J_B; Wirkung von J_B(θ) auf die Richtungen (H293-Generationsfelder).
- **Urteilsregel:** trägt = a und b und c1; trägt teilweise = a und (b oder c1 oder c2); nur umbenannt = a allein, b in einem Sektor beim
  Baumwert, sonst nicht, c nicht (mitgedrehte Strafe ist nur der feste J_B im gedrehten Rahmen); widerlegt = a allein und b in keinem Sektor
  und c nicht.
- **Seed-Liste:** könnte u² = 0 (Deckel, Z-Eintrag über H559/H600) und die Setzung „Kompensator als Strafe auf das Feld“ zusammen mit der
  Wahl des Frame-Tauschs zurückführen; Erwartung: Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen).

## Frame-Werkzeug-Matrix
Rechen-Frame: Feldzeit Z2 (D_θ mit äußerem ℂ), Kern-Aussagen im Kern-Dublett span{1, e₈} (Konvention F). Invariant: Spektrum unter
reell-orthogonaler Konjugation; übersetzt: Fixstrahlen von J_B (Kern-Winkel) unter S(θ). Keine Übertragung zwischen Frames M, T, P.
