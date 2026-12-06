# Vorab-Notiz H508 · Gibt es einen Grund, dass die Feldgleichung der Kopie c in der Stromrichtung n_a × n_b auf die Generationsfelder a und b wirkt?

**Stand:** 06.12.2026, vor der Rechnung festgelegt. Teilweise nicht blind (Einzelheiten je Kriterium). Anlass: Der Autor wählte am 06.12.2026, 12:05 MEZ, nach H507
die Karte „Grund für die Stromrichtung (H508)“. Hypothese, Kriterien, Vorwissen und Urteil: Opus. Rechnung, Gegenprobe, Fundstellen: kleines Modell.
Skript `k739_stromrichtung_h508.py` (Python, numpy), Gegenprobe `k739b_gegenprobe.wl` (Wolfram). Nummern gegen main und offene PRs geprüft (keine offenen PRs;
H508/k739 nur als „nächste frei“ in `llm/Uebergabe.md`).

## Frage
H507: Die Kopplung der Generationen a und b ist L(U_a)L(U_b) = L(U_aU_b). U_aU_b liegt in der dritten Kopie c beim Winkel θ_ab = 2πc/3 + 2δ (gegen das Feld U_c bei
2πc/3 − δ um 3δ versetzt, 45° bei δ = π/12) in der Richtung n_a × n_b (Strom-Gerade, H295). Das ist das Symbol L(u_θ(k)) der Feldgleichung D_θ mit Impuls k ∥ n_a × n_b
beim Winkel θ_ab. Folgt diese Wahl von (θ, k) aus etwas im Bestand?

## Kandidaten
- **(R1) Noether-Strom der Feldgleichung.** Bilinearer Strom J^μ_ab(θ) = ⟨U_a, Γ_μ(θ) U_b⟩, Γ_μ(θ) = L(u_θ(e_μ)) (μ = 1…7) und Γ₈ = L(e₈) (H270, k487). Lesart
  „Kopplung an einen Noether-Strom“ (H258, Abschnitt „Was ein neues Prinzip braucht“ Nr. 1). Zeigt J_ab(θ) in die Richtung n_a × n_b, und bei welchem θ ist er am
  größten bzw. sitzt er ganz in der Strom-Geraden? Liegt dieses θ bei θ_ab (mod π)?
- **(R2) Eindeutigkeit aus der Kopplung selbst.** Für welche (θ, k), k ∈ S⁶ ⊂ Im 𝕆 (plus Anteil k₈ e₈), ist die Kompression von L(u_θ(k)) auf die Generationsfelder
  ungleich null, nur S + Zirkulanten (T, C < 10⁻¹²) und als Familie über c äquivariant? Ist die Menge genau {k ∥ n_a × n_b, θ = θ_ab mod π}?
- **(R3) Fundstellen.** Nennt der Bestand eine Regel „Impuls/Symbol in Richtung des Stroms“ (minimale Kopplung, Selbstkonsistenz, ebene Welle in Stromrichtung),
  eine Regel für den Winkel 2δ der Produktkopie, oder einen Grund für den Versatz 3δ? Wörtlich mit Datei:Zeile (H258, H270, H293, H295, H345, H505–H507, r74 ebene Wellen).

## Vorwissen geprüft
- H505 (k736): U_aU_b = u(2πc/3 + 2δ, ±n_a × n_b) in der dritten Kopie; Strom gegen Feld der Generation c um 3δ versetzt (nachträglich, 45° bei π/12).
- H506 (k737): Symbol L(V) mit V im Raum der Generationsfelder komprimiert in (N) zu null (Fano-Grund).
- H507 (k738): L(U_a)L(U_b) = L(U_aU_b) koppelt äquivariant, S 5/9 + Ũ 4/9 (Dublett-Summe), T, C null; nur Struktur im Bestand.
- H295 (`lage_vertraeglich_h295`): Ströme auf der Kern-Geraden, Generationen auf 3 der 4 Komplement-Richtungen; K_aK_b = ℓ·exp(6δ·2G)K_c.
- H293: Kantenströme als Kommutatoren (H264), Rest² = cos² 6δ, Felder bei π/12 ↔ Ströme bei π/6.
- H258 (`kopien_freiheitsgrad_h258`, :32–34): Lesart „Kopplung an einen Noether-Strom des Kopienkreises“, als Prinzip offen, nie gerechnet.
- H270 (k487): Kopien-Feldgleichung mit Γᵢ(θ). r74 `Erkundung_ebene_Wellen.md`: Noether-Operatoren nur als Rechenhilfe.
- Gesamtbild: OP4, Mastermodell. Zurückgestellte Ideen: kein Auslöser.

## Aufbau
Wie k737/k738: Sedenionen, U_k in den Lagen (N), (G+), (G−), δ = π/12 und π/12 − φ. Kompression ⟨U_a, Op U_b⟩, Übertragung A ↦ iA (S8), Zerlegung in S, T, C und
Zirkulanten, Kopien-Umlauf Π zyklisch (K0 in k738). θ-Gitter mit 3600 Punkten auf [0, 2π) plus Feinsuche.

## Hypothesen und Kriterien
- **K0 (Kontrolle, nicht blind):** k738 reproduziert: Kompression von L(u_{θ_ab}(n_a × n_b)) gleich der von L(U_aU_b) (Rest < 10⁻¹²).
- **K1 (R1, blind):** Für jedes Paar a ≠ b und jede Lage: J_ab(θ) als Vektor in ℝ⁸. (i) Anteil außerhalb der Richtung n_a × n_b (und e₈), (ii) θ-Verlauf von |J_ab|,
  (iii) θ*, bei dem J_ab ganz in n_a × n_b liegt oder |J| maximal ist. Erfüllt, wenn in (N) J_ab(θ) für alle θ in span{n_a × n_b, e₈} liegt (Rest < 10⁻¹²) und
  θ* = θ_ab mod π (Abweichung < 10⁻⁹).
- **K2 (R2, blind):** Abtastung (θ, k) (k zufällig auf S⁶ und Feinsuche, ≥ 10⁴ Punkte je Lage) plus lineare Algebra: Unterraum der k (bei festem θ), für die die
  Kompression nicht null ist; Menge der (θ, k) mit S-Anteil > 0,1, T, C < 10⁻¹² und Äquivarianz der Familie über c (Rest < 10⁻¹²). Erfüllt, wenn die Menge genau
  {k ∥ n_a × n_b, θ = θ_ab mod π} ist (bis auf Vorzeichen und k₈-Anteil, der getrennt berichtet wird).
- **K3 (R3):** Wortlaut-Fundstellen, ob eine der Regeln als Regel (nicht nur als Lesart) im Bestand steht.

## Urteil, vorab festgelegt
- **trägt:** K1 erfüllt (der Noether-Strom der Feldgleichung zeigt genau in die Stromrichtung beim Winkel θ_ab) **und** K3 findet die Kopplung „Symbol = Strom“
  als Regel im Bestand.
- **trägt teilweise:** K1 oder K2 erfüllt, aber die Regel steht nur als Lesart (H258) oder nicht im Bestand. K2 allein heißt: Die Richtung folgt aus der Forderung
  „koppelt äquivariant“, also eine Umformulierung, kein neuer Grund; das wird so benannt.
- **widerlegt:** Weder K1 noch K2 erfüllt (Strom zeigt nicht in n_a × n_b oder nicht bei θ_ab, und die Kopplung lässt andere (θ, k) zu).
Tritt ein Fall auf, den die Regel nicht vorsieht, wird das offen gesagt und nach dem Sinn der Frage entschieden.

Was nicht folgt: Stärke (Z4), Orientierung (L/R-Bit), B4, Lage (N) selbst (S4). Das Register bleibt unverändert.

## Seed-Liste
Stand 6 Zahlen, 1 Bit, 8 Setzungen. Lesart C1 und „nur Ströme“ haben keinen eigenen Eintrag; S4 (Lage) wird vorausgesetzt. Die Zahl der Einträge ändert der Test nicht.
