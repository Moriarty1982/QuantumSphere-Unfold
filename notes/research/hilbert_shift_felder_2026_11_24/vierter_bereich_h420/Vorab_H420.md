# H420 · Was lebt im vierten Bereich, und legt eine Bedingung dort mehrere Seed-Einträge zusammen fest? Vorab

04.12.2026, vor jeder Rechnung festgeschrieben. Auftrag: Marc, 04.12.2026: „mir geht es erstmal darum ob man das nicht doch hinbekommen
könnte, oder wir müssen diesen 4. bereich mal genauer untersuchen“ (nach H418, H419). Gewählt ist Weg 1 (zusammengesetzte Felder im vierten
Bereich), mit Weg 2 (Maß) und Weg 3 (Ladung, Dynamik) als Teilen; Begründung im Thread. Hypothese, Kriterium und Urteil schreibt das starke
Modell; Rechnung und Gegenprobe das kleine. Nummern H420, k650.

## Ausgangslage
- Felder U_k = u(2πk/3 − δ, n_k) = cos θ_k·n_k + sin θ_k·n_k e₈ (H293), Lage (N): n₀, n₁, n₂ ohne Gerade; Ströme auf der Geraden
  {n₀n₁, n₀n₂, n₁n₂}; Komplement {n₀, n₁, n₂, n₃}, n₃ = (n₀n₁)n₂ (H418). **Vierter Bereich** R₄ := span{n₃, n₃e₈} (eine komplexe Linie in
  ℂ ⊕ ℂ⁷, H290). In Lage (G) gibt es R₄ nicht (n₃ = ±1).
- Kein viertes Elementarfeld: so(4)-Rest 17/18 für jede Phase (H295, H418). Vier gleiche Phasen gingen bei π/12 + nπ/6 (H295, nachträglich).
- Kern span{1, e₈}: Kernwinkel 45° ⇔ K = ⅔ (Z2; H379, H380, H392). (G) zeigt im Kern ab Grad 3 den Winkel 3δ = 45°, (N) erst ab Grad 6
  den Winkel 6δ = 90° (H295 T5). Messbar im Kern sind nur geschlossene Phasensummen (H290, H291).
- S3 (Bäume π/12, π/6 mit gemeinsamem Versatz), S4 (Lage ⇔ SÂ), Z2 (K = ⅔) sind getrennte Einträge der Seed-Liste (Stand H419).

## Vorab-Analyse (auf Papier, teilweise nicht blind)
- Bilinear liegen die Produkte U_aU_b auf Kern und Strom-Geraden, nicht in R₄. Erst Grad 3 kann R₄ erreichen: (U₀U₁)U₂, U₀(U₁U₂) und
  ihre Differenz, der Assoziator A(δ). Erwartete Phase in R₄: eine Summe ±θ₀ ± θ₁ ± θ₂, etwa −3δ (mod 2π/3-Anteile), am Baum also ±45°.
  Die Vorzeichen hängen am Wandprodukt (Konjugation in der zweiten Hälfte); das ist vor der Rechnung offen.
- Wenn die Phase von A am Baum 45° ist, dann ist „der vierte Bereich trägt die Phase des Kerns“ eine mögliche gemeinsame Aussage über S3
  (δ = π/12) und Z2 (45°). Das wäre nur dann eine Senkung, wenn die verbindende Bedingung im Bestand schon steht und nicht neu gesetzt wird.

## Hypothese
Der vierte Bereich trägt ein zusammengesetztes Feld der drei Generationen (Grad 3), und eine Bedingung an dieses Feld, die schon im Bestand
steht, legt mindestens zwei bisher getrennte Seed-Einträge (aus S3-Baumwert/Vorzeichen, S4, Z2-Kernwinkel) zusammen fest.

## Tests (vor der Rechnung festgelegt)
Rahmen: Wandprodukt und Felder aus k648/k512 (Definitionen kopieren), alle 1344 (N)-Fälle, Kontrolle an (G) mit einer Komplement-Richtung m.
- **T1 Inhalt:** Alle Wörter vom Grad 2 und 3 in U₀, U₁, U₂ (jede Klammerung, mit Wiederholung) und zusätzlich mit den Kern-Einheiten
  1, e₈; Projektion auf R₄. Liste: welche Wörter landen in R₄, Betrag und Phase arg(⟨w, n₃⟩ + i⟨w, n₃e₈⟩) als Funktion von δ (symbolisch
  in Wolfram für den Assoziator). Ist R₄ ohne Wörter vom Grad ≤ 3 leer, ist die Hypothese widerlegt.
- **T2 Ladung und Uhr:** Wirkung von G und D_θ-Fluss auf R₄ (gleiche Frequenz wie die Generationen?), Ladung Q(e₈) des R₄-Anteils
  (Sektoren q = ⅓, ⅔ aus H407); ist A(δ) Eigenmode von G?
- **T3 Bedingungen, die Einträge zusammen festlegen:** Kandidaten (je: welche δ, welche Lage, welcher Kernwinkel erfüllen sie):
  (c1) Phase von A in R₄ gleich dem Kernwinkel eines Kernzustands cos ψ·1 + sin ψ·e₈ (ψ frei), also A ∝ n₃·(Kernzustand);
  (c2) |A| extremal in δ; (c3) A ⟂ Summenfeld ΣU_k und ⟂ Summenstrom (wie H298); (c4) A reell bezüglich S8 (Phase 0 oder π);
  (c5) Phase von A = 45°.
  Für jede Bedingung wird vor dem Urteil festgestellt, ob sie im Bestand steht (Fundstelle) oder neu wäre.
- **T4 Maß (Bericht):** Gewicht |A|² für die im Oktonion-Bild darstellbaren Welten aus H417 (Lage N/G × Vorzeichen δ × Versatz ±φ, bei
  δ = π/12 ∓ φ); ist unsere Welt ausgezeichnet (größtes oder kleinstes Gewicht, eindeutig)?

## Urteil (vor der Rechnung festgelegt)
- **trägt:** Eine Bedingung aus T3, die mit Fundstelle im Bestand steht und keinen der Ziel-Einträge schon voraussetzt, legt zwei bisher
  getrennte Einträge gemeinsam fest (z. B. S3-Baum und Z2-Kernwinkel, oder S3 und S4). Die Seed-Liste sinkt um mindestens 1.
- **trägt teilweise:** R₄ trägt ein bestimmtes zusammengesetztes Feld (T1 nicht leer), aber die verbindende Bedingung ist neu (Netto 0) oder
  eine Umbenennung, oder T4 zeichnet unsere Welt aus, ohne dass das Maß im Bestand steht.
- **widerlegt:** R₄ bleibt bis Grad 3 leer, oder keine Bedingung legt mehr als einen Eintrag fest.

## Welcher Eintrag könnte sinken
S3 (Baumwert/Vorzeichen), S4, Z2 (Kernwinkel 45°), je nach T3.

## Vorwissen geprüft
H290, H291 (Sprache ℂ ⊕ ℂ⁷, Messbarkeit im Kern), H293, H295 (Ströme, vierte Richtung, Kernphase 3δ/6δ), H298 (Paritäten, Summenfeld ·
Summenstrom), H289/H287 (Assoziator als Leck/Scherung, Energie konstant auf dem Kreis), H379/H380/H392 (Kernwinkel 45° ⇔ K = ⅔), H407
(Ladungssektoren), H417–H419 (Landschaft, vierte Richtung, Lage ≠ δ-Vorzeichen).

## Werkzeuge
Python `k650_vierter_bereich_h420.py` → `k650_out.txt`; Wolfram `k650b_gegenprobe.wl` → `k650b_out.txt` (Assoziator und seine Projektion auf
R₄ symbolisch in δ für einen (N)-Fall). Qiskit ungeeignet.
