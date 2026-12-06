# Vorab-Notiz H506 · Gibt die Feldgleichung die Kopplung der Kopien als Produkt zweier Generationsfelder her (Lesart C1)?

**Stand:** 06.12.2026, vor der Rechnung festgelegt. Teilweise nicht blind (Einzelheiten je Kriterium). Anlass: Der Autor wählte am 06.12.2026, 11:39 MEZ, nach H505
die Karte „Lesart C1 aus der Feldgleichung (H506)“. Hypothese, Kriterien, Vorwissen und Urteil: Opus. Rechnung, Gegenprobe, Fundstellen: kleines Modell.
Skript `k737_c1_feldgleichung_h506.py` (Python, numpy, sympy), Gegenprobe `k737b_gegenprobe.wl` (Wolfram). Nummern gegen main und offene PRs geprüft.

## Frage
H505: Aus Produkten orthonormaler Generationsfelder gebaute Kopplungen sind Ströme (S); T und C stehen in jeder Fassung senkrecht darauf. Offen blieb die Eingabe
„die Kopplung ist aus Produkten der Generationsfelder gebaut“; der Bestand führt sie als Lesart C1 (Kantenströme = Kommutatoren) ohne Herleitung aus der
Feldgleichung (H264). Frage: Erzeugt die Feldgleichung selbst eine solche Kopplung?

## Lesart (Opus, vor der Rechnung)
Die Feldgleichung ist D_θ = Σᵢ L(uᵢ(θ)) ∂ᵢ (+ Fluss von c·G, H327), mit uᵢ(θ) = cos θ eᵢ + sin θ e_{i+8}, also Linksmultiplikation mit Elementen der Kopie bei θ.
Ihr Symbol bei Impuls k ist L(V) mit V = Σ kᵢ uᵢ(θ) in einer Kopie. Gelesen wird: Die Kopplung zweier Generationszustände U_a, U_b durch die Feldgleichung ist
die Kompression ⟨U_a, Op U_b⟩ eines Operators Op der Gleichung auf span{U_0, U_1, U_2}. Ist Op = L(V) mit V selbst ein Generationsfeld oder eine Kombination
Σ w_c U_c, so ist ⟨U_a, L(V) U_b⟩ = ⟨U_a, V U_b⟩ eine Komponente des Produkts zweier Generationsfelder: Das wäre C1 als Kompression der Gleichung.
Auf dem Papier (nicht blind): Für imaginäres V ist L(V) reell antisymmetrisch (L(V)ᵀ = L(V̄)), die Kompression also antisymmetrisch. Nicht auf dem Papier:
ob sie gerade die Gerade S trifft (äquivariant, nicht null), was R(V), G, L(e₈) und Terme zweiter Ordnung beitragen.

## Vorwissen geprüft
- H327 (`zeitrichtung_dtheta_h327`, k554) und H318 (k542): D_θ = S(θ) D₀ S(−θ), [G, L(eᵢ)] = L(e_{i+8}); D_θ ohne Massenterm und ohne Kopplung.
- H264, H293, H298, H505 (`woerterbuch_herleiten_h505`, k736): Produktformel; U_k = u(2πk/3 − δ, n_k), n_k orthonormal; U_aU_b in der dritten Kopie bei
  2πc/3 + 2δ, also gegen U_c um 3δ versetzt.
- H497: kein Wörterbuch für M auf der Algebra-Seite. H498/H499: P = i[X, C₀], X zu 28 % Strom. H501: S, T, C; K-Parität S ungerade, T, C gerade.
- H270: Dirac-Hamiltonian der Kopien-Feldgleichung, D₋ auf dem J-antisymmetrischen Sektor. H288: G = −L(e₈)(½ + J). S6: i = sign(c) R(e₈). S8: ℂ-linear.
- Gesamtbild: Mischung der Leptonen (OP4), Feldgleichung (Mastermodell). Zurückgestellte Ideen: kein Auslöser.
- Das kleine Modell sucht nach „Kompression“, „⟨U_a“, „Matrixelement“, „Feldgleichung“ zusammen mit „Kopplung der Kopien“ bzw. „Störung“, und trägt die
  Fundstellen in `k737_fundstellen.md` ein; beantwortet ein Fund die Frage, wird das vor der Rechnung gemeldet.

## Aufbau
Sedenionen wie k481/k736, U_k wie k736 (Lagen (N), (G+), (G−), δ = π/12 und π/12 − φ). Kompression M[Op]_ab = ⟨U_a, Op U_b⟩ (reelles Skalarprodukt auf 𝕊),
Übertragung auf die Matrixseite in der Kopienbasis (= Generationsbasis, H265): reell antisymmetrisches A ↦ iA (S8), reell symmetrisch bleibt. Zerlegung in S, T, C
(Kopplung als Funktion des Dubletts, wie k732) und Zirkulanten 1, T + T², Ũ; dazu der Rest außerhalb.
Dublett-Abhängigkeit: V(w) = Σ_c w_c U_c mit w_c = ⟨u, u_c⟩ (Kopien-Richtungen u_c wie k732), u ∈ ℝ².

## Hypothesen und Kriterien
- **K0 (Kontrolle):** U_k aus k736; L(x)ᵀ = L(x̄) und R(x)ᵀ = R(x̄) auf 𝕊 (Rest < 10⁻¹²); Kovarianz aus H327.
- **K1 (erste Ordnung; Antisymmetrie nicht blind, Rest blind):** Op = L(V(u)) und Op = R(V(u)). Gemessen: Symmetrie der Kompression; Zerlegung des
  u-linearen Teils in L_S(Ju), L_T(J′u), L_C(J″u) (beste orthogonale J) plus Zirkulanten; relativer Rest außerhalb. Kriterium „erste Ordnung gibt C1“: S-Anteil
  > 0,1 (relativ), T- und C-Anteile < 10⁻¹² und Rest außerhalb von S + Zirkulanten < 10⁻¹², für (N) bei δ = π/12. Gleiches einzeln für V = U_c (je c).
- **K2 (blind):** Op ∈ {G, L(e₈), R(e₈), S(θ) für θ ∈ {π/6, π/3}}: Kompression; erwartet wird nur ein gemeinsamer Anteil (Zirkulante) oder null. Gemessen: Anteile
  S, T, C, Zirkulanten.
- **K3 (blind, Bericht):** zweite Ordnung: L(V)L(V′), {L(V), G}, L(V)² (Symbol von D_θ² und Kreuzterm mit c·G). Anteile S, T, C, Zirkulanten.
- **K4 (Bericht):** Welche Eingaben benutzt sind (Kompression auf die Generationsfelder, V(w) als Richtung der Störung, S8 für A ↦ iA), und ob der Bestand
  die Kompression oder V(w) nennt (Fundstellen).

## Urteil, vorab festgelegt
- **trägt:** K1 erfüllt für L(V) (oder R(V)), und die Eingaben aus K4 stehen im Bestand.
- **trägt teilweise:** K1 erfüllt, aber die Kompression auf die Generationsfelder oder die Zuordnung V(w) ist eine neu benannte Eingabe; oder K1 nur für eine
  der Lagen bzw. nur mit Versatz-Drehung J erfüllt.
- **widerlegt:** K1 nicht erfüllt (T- oder C-Anteil > 10⁻⁶, oder S-Anteil null), für L(V) und R(V).
Tritt ein Fall auf, den die Regel nicht vorsieht, wird das offen gesagt und nach dem Sinn der Frage entschieden. K3 geht nicht ins Urteil ein, wird aber berichtet
(zeigt, ob eine zweite Ordnung T oder C einschleppt).

Was nicht folgt: Stärke (Z4), Orientierung (L/R-Bit), B4, Linearität. Das Register bleibt unverändert.

## Seed-Liste
Stand 6 Zahlen, 1 Bit, 8 Setzungen. Lesart C1 und „nur Ströme“ haben keinen eigenen Eintrag. Der Test kann zeigen, dass C1 aus der Feldgleichung folgt; die Zahl
der Einträge ändert er nicht.
