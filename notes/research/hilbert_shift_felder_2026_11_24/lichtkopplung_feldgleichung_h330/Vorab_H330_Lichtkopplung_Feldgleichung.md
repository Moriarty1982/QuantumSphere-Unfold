# Vorab-Notiz H330 (k557): Liefert eine Kopplung zwischen Feld und gespiegeltem Feld in der Feldgleichung einen Teil-Kern, und sagt sie eine Quarkmasse voraus?

Stand 01.12.2026, vor der Rechnung. **Teilweise nicht blind** (siehe unten). Anlass: Rückfrage am Ende von H329 („Kopplung zweier Ablesungen
oder Kopplungsterm in der Feldgleichung?“); Autor, 01.12.2026, 18:37 MEZ: „ja“. Der Koordinator liest das als Auftrag für den Kopplungsterm
in der Feldgleichung; so wird es hier umgesetzt. Bezug: OP3 (Quarkmassen). Nummern H330 und k557 gegen `main` und offene Zweige geprüft (frei).

## Vorwissen geprüft
- **H329 (k556):** Ablesung am gespiegelten Feld b_k = Re z − cos φ_k; balancierter Koppler trennt Kern und Richtung; kein fester Koppler
  trifft. Nötig wäre ein Kernanteil T = (r_eff/r_Lepton)² von 0,80 (Down) und 0,60 (Up) bei M_Z, 0,84 und 0,65 bei PDG-Skalen.
- **H328 (k555), H326 (k553):** Spiegel ψ = R(e_c); jede Richtung a hat ihren eigenen Block span(1, e_a, e₈, e_{a+8}).
- **H327 (k554):** „Zeit längs G“ ist ein Zusatzterm, D₀g + c·G·g = 0; der Fluss S(θ) = exp(θG) ist dann die Entwicklung. **H325 (k552):**
  Aus dem reellen Feld (Kern 1, Richtungsphase 2πk/3) liegt der Im-Baum bei θ = π/6 (K = ⅔, δ = π/12), der Re-Baum bei θ = π/3.
- **H247:** Ablesung a_k = Re z + cos φ_k, hier als a_k = ⟨1 + n_k, F_k⟩. **H318:** Die lichtartige Polarisation 1 ∓ i·e₈ liegt im Kern.
- **k401:** Massendaten Up und Down bei PDG-Skalen und M_Z. **H183 bis H194, H329:** acht Versuche zu den Quarkmassen, keiner trägt sie.
- Ein Kopplungsterm zwischen Feld und gespiegeltem Feld steht im Bestand **nicht**; er wird hier gesetzt. Suche nach „Kopplungsterm“,
  „G + g“: kein Vorbefund.

## Modell (gesetzt, vor der Rechnung fest)
Die Kopie k lebt in ihrem Block V_k = span(1, e₈, n_k, e_{n_k+8}). Der Spiegel mit der eigenen Richtung, Ψ_k = R(n_k) (Variante V1) oder
L(n_k) (Variante V2), bildet in V_k den Kern auf die Richtung ab und umgekehrt. „Licht als Koppler in der Feldgleichung“ wird als Term
gelesen, der das Feld an sein Spiegelbild koppelt: Der Erzeuger der Entwicklung ist **G_g = G + g·Ψ_k** statt G, mit einer reellen Stärke g.
(Ein Koppler, der nur über den Kern wirkt, wo das Licht liegt, ist auf V_k derselbe Operator: Ψ_k·P_Kern + P_Kern·Ψ_k = Ψ_k.)
Das Feld der Kopie k ist F_k(θ; g) = exp(θ·G_g)·(1 + u(2πk/3, n_k)), abgelesen wie bisher: a_k = ⟨1 + n_k, F_k⟩, m_k ∝ a_k².
Für g = 0 und θ = π/6 ist das der Im-Baum der Leptonen. Lage n = (e₁, e₂, e₄); zur Kontrolle (e₁, e₂, e₃).

## Aufbau (k557 Python, k557b Wolfram exakt)
- **Teil A (Struktur).** G_g auf V_k: Spektrum, Eigenräume, geschlossene Form von a_k(θ; g). Ist G_g schiefsymmetrisch (Norm erhalten)?
- **Teil B (Teil-Kern).** K(θ, g) bei den festen Stellen θ = π/6 und θ = π/3: Wertebereich in g; wird K_Down und K_Up erreicht, bei welchem g?
- **Teil C (Vorhersage).** Je Modellfassung (Variante V1 oder V2, θ = π/6 oder π/3, Vorzeichen von g): g so wählen, dass das **große**
  Verhältnis m₃/m₂ des Sektors getroffen wird (eine Zahl je Sektor). Dann ist das **kleine** Verhältnis m₂/m₁ eine Vorhersage. Vergleich mit
  Up und Down, bei PDG-Skalen und bei M_Z. Gibt es mehrere g, werden alle Lösungen im Bereich |g| ≤ 5 berichtet.
- **Teil D (Kontrolle).** Dieselbe Zählung, wenn das Ziel für m₂/m₁ um ±1 und ±2 Dekaden verschoben ist.
- **Teil E (Bericht).** Die angepassten g gegen die vorab feste Liste {⅓, ½, ⅔, 1/√2, β, 1, 4/3, 3/2, 2, √3/2} mit β = 0,5494056.

## Entscheidungskriterien (fest)
- **K1 (Teil-Kern):** Bei θ = π/6 oder θ = π/3 gibt es g ≠ 0, für das K den Wert von Down **und** (mit anderem g) den von Up annimmt.
- **K2 (Vorhersage):** In **einer** Modellfassung (gleiche Variante, gleiches θ, gleiches Vorzeichen von g für beide Sektoren) wird, nachdem g
  je Sektor an m₃/m₂ angepasst ist, m₂/m₁ für Up **und** Down je auf einen Faktor 2 getroffen, bei derselben Skalenwahl (beide PDG oder beide
  M_Z). Und die Kontrolle (Teil D) hat im Mittel weniger als halb so viele solche Doppeltreffer je verschobenem Ziel.
- **Urteil:** *trägt*, wenn K1 und K2 erfüllt sind. *Trägt teilweise*, wenn K1 erfüllt ist und K2 nicht: Die Kopplung gibt einen Teil-Kern,
  sagt aber keine Masse richtig voraus. *Widerlegt*, wenn K1 scheitert.
- Ein Treffer nur für einen Sektor wird berichtet, zählt aber nicht als K2. Teil E zählt nicht.

## Was nicht blind ist
Auf Papier vor dieser Notiz (V_k als Quaternionen, e₈ = i, n_k = j): G_g = −½L(i) − √(1 + g²)·R(û) mit û = (i − g·j)/√(1 + g²), also
Frequenzen √(1 + g²) ± ½, und die kernartige Mode ist gegen den Kern um den halben Winkel α mit tan α = g geneigt. Daraus hatte ich einen
„Kernanteil“ ½(1 + 1/√(1 + g²)) überschlagen; 0,8 und 0,6 gäben g = 4/3 und g = √24. Ob dieser Anteil das ist, was die Ablesung sieht, weiß
ich nicht; aus H329 Teil D (Winkel 3° und 7°) käme eher g ≈ 0,1 und 0,26. Die Kandidaten ⅔ und 4/3 in Teil E habe ich in solchen
Überschlägen gesehen; sie sind **nachträglich**. Die Zielwerte sind bekannt. **Blind** sind: a_k(θ; g) und K(θ, g) als Rechnung, ob K1
überhaupt erreichbar ist, alle angepassten g, die vorhergesagten Verhältnisse und die Kontrolle. **Erwartung: K1 erfüllt, K2 offen** (ich
habe keine begründete Erwartung für die Vorhersage; die Zufallsquote für einen Doppeltreffer ist klein).

## Folge, vorab festgelegt
Register v5.8.0 bleibt unverändert. Bei „trägt“ entsteht **keine** Registerzeile: Das Modell ist gesetzt, g je Sektor angepasst, und der
Treffer wäre ein Kandidat, der an einer unabhängigen Größe (zum Beispiel CKM-Winkel) mit eigener Vorab-Notiz geprüft werden müsste. Bei
„trägt teilweise“ ist g nur ein weiterer Name für K. Keine Companion-Runde ohne Entscheidung des Autors.
