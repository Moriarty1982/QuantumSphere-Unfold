# Vorab-Notiz H507 · Liefert ein Term des Bestands mit zwei Generationsfeldern verschiedener Kopien die Kopplung in der Lage der Daten?

**Stand:** 06.12.2026, vor der Rechnung festgelegt. Teilweise nicht blind (Einzelheiten je Kriterium). Anlass: Der Autor wählte am 06.12.2026, 11:51 MEZ, nach H506
die Karte „Zwei-Kopien-Term suchen (H507)“. Hypothese, Kriterien, Vorwissen und Urteil: Opus. Rechnung, Gegenprobe, Fundstellen: kleines Modell.
Skript `k738_zwei_kopien_h507.py` (Python, numpy, sympy), Gegenprobe `k738b_gegenprobe.wl` (Wolfram). Nummern gegen main und offene PRs geprüft (keine offenen PRs).

## Frage
H506: Das Symbol L(V) der Feldgleichung koppelt die drei Generationsfelder in der Lage (N) nicht (Kompression null, Fano-Grund). Erst ein Term zweiter Ordnung
L(U_a)L(U_b) mit zwei verschiedenen Generationsfeldern koppelt, mit Strom und Ũ, ohne T und C. Steht ein solcher Term im Bestand, und gibt er eine Kopplung, die
unter dem Kopien-Umlauf äquivariant ist und auf der Kante gegenüber sitzt?

## Kandidaten aus dem Bestand
- **(A) Leck-Scherung** M = L_x L_y (H287, H289; dort für Nullteiler x·y = 0 definiert). Hier mit x = U_a, y = U_b (keine Nullteiler); geprüft wird auch, ob der
  Bestand die Scherung nur für Nullteiler führt.
- **(B) Assoziator-Operator** A(x, y) = L_x L_y − L_{xy} (H287: „negativer Assoziator, Leck als Scherung“). In (N) gilt erwartet: Kompression von L_{U_aU_b} … unbekannt; blind.
- **(C) Kreuzterm zweier Kopien-Feldgleichungen** {H_θa(k), H_θb(k′)} mit dem Symbol H_θ(k) = Σ k_μ iΓ_μ, Γᵢ = L(u_θ(eᵢ)), Γ₈ = L(e₈) aus H270 (k487), für die
  Winkel der Generationsfelder; dazu der Kommutator [H_θa, H_θb].
- **(D) Wirkung W1/W2** (r81–r86, `w1_holst_frame_maps_2026_11_22`): nur Fundstellen, ob sie einen Term mit zwei Feldern verschiedener Kopien enthält.

## Vorwissen geprüft
- H506 (`c1_feldgleichung_h506`, k737): Kompression von L(V) in (N) null; L(U_a)L(U_b), a ≠ b, gibt S 2/3 + Ũ 1/3 (Bericht, Äquivarianz nicht geprüft).
- H505 (k736): U_aU_b liegt in der dritten Kopie bei n_a × n_b (vierte Richtung in (N)). H295: Ströme auf der Kern-Geraden, Generationen auf drei der vier
  Komplement-Richtungen. H300: U_k = τ^k U₀, τ = ψ∘g (Kopien-Umlauf).
- H287 (`nullteiler_haftung_h287`), H289 (`leck_scherung_h289`, k506): Leck-Scherung für Nullteiler, sl(2)-Tripel, sieht die Kopien nicht.
- H270 (`op2_dirac_nativ_h270`, k487): Kopien-Feldgleichung mit Γᵢ(θ), Clifford je θ.
- v5-r19/v5-r20 (Leck M↔T, Spinor-Ebene): Energie-Leck, keine Kopien-Kopplung bekannt.
- Gesamtbild: OP4, Mastermodell. Zurückgestellte Ideen: kein Auslöser.

## Aufbau
Sedenionen, U_k (Lagen (N), (G+), (G−); δ = π/12 und π/12 − φ) wie k736/k737. Kompression M[Op]_ab = ⟨U_a, Op U_b⟩, Übertragung A ↦ iA (S8), Zerlegung in S, T, C,
Zirkulanten wie k737. Kopien-Umlauf Π: Permutation der Generationsindizes (mit Vorzeichen, falls τ sie liefert; τ aus k517 bzw. direkt U_{k+1} = τ U_k prüfen).

## Hypothesen und Kriterien
- **K0 (Kontrolle):** Werte aus k737 für L(U_a)L(U_b) reproduziert; τ U_k = U_{k+1} (Rest < 10⁻¹²) oder τ benennen, falls nicht vorhanden.
- **K1 (blind):** Für jeden Kandidaten (A)–(C) und jedes Paar a ≠ b: Kompression (3×3), Träger (welche Einträge ≠ 0, Schwelle 10⁻¹²), Symmetrie, Zerlegung in
  S, T, C, Zirkulanten. Insbesondere: Sitzt der Nicht-Zirkulanten-Teil im Block der Kante {a, b}, der Kante gegenüber einer anderen Generation, oder verteilt?
- **K2 (blind): Äquivarianz.** Rest ‖M[Op_{a+1,b+1}] − Π M[Op_ab] Πᵀ‖ (relativ), und ob die Summe über die Paare mit Dublett-Gewichten eine äquivariante Abbildung
  u ↦ Kopplung gibt, die auf der Geraden S liegt (wie k737, mit Kopienrichtungen u_c).
- **K3 (Fundstellen):** Steht der Kandidat als Term einer Feldgleichung oder Wirkung des Bestands (nicht nur als Struktur)? Wörtlich mit Datei:Zeile.
- Kriterium „koppelt in (N)“: für (N) bei δ = π/12 S-Anteil > 0,1, T und C < 10⁻¹², und K2-Rest < 10⁻¹².

## Urteil, vorab festgelegt
- **trägt:** Ein Kandidat erfüllt „koppelt in (N)“ (mit Äquivarianz) und steht nach K3 als Term einer Feldgleichung oder Wirkung im Bestand.
- **trägt teilweise:** Ein Kandidat erfüllt „koppelt in (N)“, steht aber nur als Struktur im Bestand (nicht als Term), oder ist nur ohne Äquivarianz erfüllt.
- **widerlegt:** Kein Kandidat koppelt in (N) mit S-Anteil > 0,1, oder T bzw. C erscheinen (> 10⁻⁶).
Tritt ein Fall auf, den die Regel nicht vorsieht, wird das offen gesagt und nach dem Sinn der Frage entschieden.

Was nicht folgt: Stärke (Z4), Orientierung (L/R-Bit), B4. Das Register bleibt unverändert.

## Seed-Liste
Stand 6 Zahlen, 1 Bit, 8 Setzungen. Lesart C1 und „nur Ströme“ haben keinen eigenen Eintrag. Die Zahl der Einträge ändert der Test nicht.
