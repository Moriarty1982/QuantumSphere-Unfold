# H583 (k856) · Kann die Meridian-Lesart den Schub als Drehung deuten? Vorab-Notiz

12.12.2026, vor der Rechnung. Folgefrage aus H582 (Ergebnis_H582, Abschnitt „Folgen"): ob die
Meridian-Lesart den Schub als Drehung deuten kann — Randscheibe und Meridian sind zwei
verschiedene Großkreise; r70.2(d) sagt, der Kompensator unterscheidet die zwei Routen nicht;
ob der Kern das auch kann, war nicht geprüft. Strang Z2 (OP3). Nummern gegen main (8a02e7ac) und
offene Zweige geprüft: H582/k855 sind die letzten belegten, H583/k856 frei.

## Frage

H582 (k855) hat gezeigt: die Familie ψ(χ) = (1, e^{iχ})/√2 liegt unter dem Höhen-Wörterbuch auf dem
Feld-Meridian (b_C, b_S, b_3) = (cos χ, 0, |sin χ|); die Frames sitzen bei χ = 0 (R), 2α (M),
π/2 (P), π−2α (T). Der gesetzte Boost r66.2(b) trägt R entlang des Meridians nach M
(χ: 0 → 2α), während die Dualitätsdrehung e^{αG} R entlang der **Randscheibe** (b_3 = 0) um 2α
nach (cos 2α, sin 2α, 0) trägt — genau Route 2 aus r70.2(d). **Hypothese:** Im komplexen Kern
(Meridian-Lesart) lässt sich der Schub R → M als Drehung lesen, d. h. es gibt eine Drehung der
Wörterbuch-Kugel (Element des Bestands auf V, ggf. mit der formalen Komplexifizierung), die die
Randscheibe auf den Meridian dreht bzw. den Schub als χ-Verschiebung realisiert. Falls ja, wäre
der Schub keine gesetzte Zutat mehr, sondern eine Drehung im Wörterbuch — Z2 könnte weiter
gebunden werden. **Gegenhypothese (aus H582 d1):** Alle Abbildungen der Kern-Algebra auf V
erhalten b_3 (die Gruppe ⟨e^{θG}, J_B, C⟩ dreht nur um die b_3-Achse); der Schub ändert b_3
(R: 0 → tanh 2ε), also kann kein Kandidat den Schub reproduzieren — Randscheibe und Meridian
bleiben verschiedene Großkreise.

## Kriterien

- (a) Existiert ein Element x der auf V eingeschränkten Bestands-Algebra (erzeugt von
  L8, R8, C, J_B = L8C, X = R8C, J_L = L8⁻¹R8; auf V: σ_x, σ_z, J = [[0,1],[−1,0]]), dessen
  Ein-Parameter-Gruppe e^{θx} eine **Drehung um die b_C- oder b_S-Achse** ist (orthogonal,
  det = +1, und b_3 bzw. b_S ändernd)?
- (b) Falls nein: implementiert die formale Komplexifizierung (äußeres i, H582-Klärung) die
  χ-Verschiebung χ → χ + δ als Bestands-Abbildung? (H582: i = L_{e1} macht G nicht ℂ-linear,
  G e1 = 0 ≠ −e1 e8; das äußere i ist kein Algebra-Element.)
- (c) Kann irgendeine Drehung der Kugel (auch nicht aus dem Bestand) den Schub R → M als
  reine Winkel-Verschiebung auf dem Meridian lesen, sodass Randscheibe und Meridian
  identifiziert würden? (Kontrolle, nicht blind: Geometrie der Kugel.)

## Vorwissen geprüft

- H582 (k855): d1 nicht erfüllt — alle Kandidaten der Kern-Algebra auf V (Drehungen um b_3 mit
  Rate 2 und 3, J_B, C, Produkte, nichtselektiver Schritt als Projektion auf b_C, r70.2(c))
  erhalten b_3, der radiale Schub r04.2(c)/r70.1(b) ändert es (R: 0 → tanh 2ε = 0,844041);
  kleinster Maximal-Abstand 0,9630, P einziger Fixpunkt. d2 erfüllt mit gesetzter Zutat
  (Boost r66.2(b) + Entphasung r66.4(b)).
- r70.2(d): Route 1 (Meridian) vs. Route 2 (Randscheibe) — der Kompensator unterscheidet die
  zwei Routen nicht.
- H582-Klärung: Komplexifizierung formal (äußeres i); keine Sedenionen-Einbettung mit i = e1.
- Algebra auf V = span{e0, e8}: J_B|_V = σ_x, C|_V = σ_z, G_dial = −R8|_V = [[0,1],[−1,0]]
  ( Quadrat −1); L8|_V = R8|_V = J. Drehungen in SO(2) auf V kommen nur von Elementen mit
  Quadrat −1 — in der reellen Algebra nur G_dial (um b_3).

## Kontext (Erkundung 12.12.2026, PR #957, gemergt 8a02e7ac)

- Intervall-Seed: β_sym ∈ [½ ln 3, 0,5494056410] = [0,5493061443, 0,5494056410] ist mit allen
  aktuellen Daten konsistent; Trennung der beiden Registerarten heute ~1,6 σ, entschieden über
  die Massen-Brücke (H15/m_W vs. H102/m_τ).
- Mess-Watch: FCC-ee m_W (±1 MeV) löst die ~7-MeV-Intervall-Spreizung; DESI Σm_ν-Bound nähert
  sich 0,059 eV (Refutationsschwelle für H227); BESIII m_τ (±0,04 MeV) schärft Koide.
- Koide: K_PDG = 0,6666605115, Abweichung von 2/3 = 0,91 σ (m_τ-Messfehler), rückwärts
  θ = 44,999735° ≈ 45°-Strahl.

## Erwartung nach Vorab-Regel

(a) und (b) nicht erfüllt (nur b_3-Drehungen im Bestand; äußeres i ist kein Algebra-Element),
(c) geometrisch ausgeschlossen (verschiedene Großkreise). Damit bleibt der Schub die gesetzte
Maske r66.2(b), Z2 bleibt eigenes Bit — es sei denn, die Rechnung findet eine Drehung um b_C
oder b_S im Bestand. Urteil nach Vorab-Regel; Rechnung k856, Gegenprobe k856b.
