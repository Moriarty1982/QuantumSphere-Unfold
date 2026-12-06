# Vorab-Notiz H503 · Ersetzt ein Versatz der Sektoren gegeneinander die Zeitumkehr, und legt eine geführte Setzung dann „nur Ströme“ fest?

**Stand:** 06.12.2026, vor der Rechnung festgelegt. Teilweise nicht blind: K0 Kontrolle; K1 und der erste Teil von K3 sind auf dem Papier von Fable
gewonnene Erwartungen (bei H501 war eine solche Erwartung falsch). Blind sind K2, der zweite Teil von K3 und K4. Anlass: Idee des Autors vom 06.12.2026,
09:02 MEZ (Projekt-Chat): „… das die zeit in die gleiche richtung läuft aber nur rückwärts beim jeweils anderen aussieht? ich meine, wir haben das beim
hc eigentlich ausgeschlossen, oder wir finden eine möglichkeit die koordinatensysteme so zu drehen oder die spinoren so gegeneinenader zu verschieben, so
das die zeit weiter generell in eine richtung läuft aber nur auf den jeweilen frame gegensätzlich zeitversetzt wirken?“ Hypothese, Kriterien, Vorwissen
und Urteil: Fable. Rechnung, Gegenprobe, Fundstellen und Notizen: kleines Modell. Skript `k734_sektor_versatz_h503.py` (Python, sympy exakt, numpy;
Bausteine aus k732, k733, k731, k525), Gegenprobe `k734b_gegenprobe.wl` (Wolfram).

## Frage und Lesart der Idee
H501: Der Abschluss lässt drei Kopplungen zu, S (Ströme), T (Tensor-Dublett), C. H502: Die Zeitumkehr J_B wählt nicht. Die Idee des Autors wird so
gelesen: Es wird keine antilineare Operation (Zeitumkehr) benutzt, nur eine lineare, unitäre Verschiebung der zwei Sektoren (geladene gegen neutrale
Leptonen) gegeneinander um eine feste Phase. Frage: (1) Gehen die Kopplungen durch eine solche Verschiebung ineinander über? (2) Legt eine schon
geführte Setzung über die Lage der Sektoren zueinander die Verschiebung fest, sodass die Wahl kleiner wird?

## Vorwissen geprüft
- H501 (`gsym_ausschluss_h501`): In der Eigenbasis des Umlaufs U = n̂·L (m = 0, +, −; zugleich Eigenbasis des Zirkulanten C₀) ist ein Operator der
  Klasse 1 A = a|+⟩⟨0| + b|0⟩⟨−| + c|−⟩⟨+|. S: a = b; T: a = −b; C: nur c. Zahlen: S und T f = −2, Drehrate q = 1; C f = +4, q = 2.
  K4: T und C allein verfehlen sin²θ₁₃ (mit der Neutrino-Seite des Registers).
- H502 (`paritaet_feldregel_h502`): J_B wählt nicht; Vorzeichenwechsel des Versatzes ist für S exakt eine Ortsspiegelung.
- H497 K1: Phase exp(β·L8) wirkt auf Kern mit +β, auf Richtungen mit −β (Unterschied 2β). H472, H484: Viertelphase. H379/H380: Kern bei 45°.
- H499: Spin-1-Form, D = diag(1, −1, 1); reelle Drehungen geben sin²θ₂₃ = ½, |δ_CP| = 90°.
- Neutrino-Seite: TM1-Baum bei δ_ν = π/6 (H173), N̂ reell (Setzung H173, H245), gemeinsamer Versatz (H273), S11.
- HC und Zeit: H312 (HC läuft in beide Richtungen), H473 (Zeit sperrt nur den Abstieg), H477 (zwei Stufen mit gemeinsamer Zeit). Der Test benutzt
  nur lineare Operationen und berührt diese Befunde nicht.
- Auf dem Papier (Fable, nicht blind): Mit D_χ = exp(iχ(1 − U²)) (Phase χ nur auf dem Zustand m = 0; D_χ vertauscht mit jedem Zirkulanten) gilt
  a → a·e^{−iχ}, b → b·e^{+iχ}. Bei χ = π/2 wird aus a = b bis auf eine Drehung des Dubletts um 90° a = −b: T wäre S nach einer Viertelphase auf dem
  umlauf-neutralen Zustand. S und T hätten dieselbe Darstellung (Spin 1), C eine andere (Spin ½ plus ein unbeteiligter Zustand).
- Das kleine Modell wiederholt die Stichwortsuche („Viertelphase“ zusammen mit „Sektor“, „N̂ reell“, „relative Phase“ der Sektoren, „Spin 1“ zusammen
  mit „Generationen“) und trägt Fundstellen in `k734_fundstellen.md` ein; beantwortet ein Fund die Frage schon, wird das vor der Rechnung gemeldet.
- Gesamtbild: Mischung der Leptonen (OP4). Zurückgestellte Ideen: kein Auslöser.

## Aufbau
Kopplungen S, T, C, Zuordnung Z01, Versatz Δo, C₀, Neutrino-Seite U_ν und Mischungswinkel wie k732/k525. D_χ wie oben. Mischung V = U_e† U_ν.

## Hypothesen und Kriterien
- **K0 (Kontrolle, nicht blind):** S, T, C aus H501 und die Registerwerte der Mischung für S werden reproduziert (Reste < 10⁻¹²).
- **K1 (Erwartung notiert): Verschiebung S ↔ T.** Exakt: Gibt es χ und eine feste Abbildung J des Dubletts mit D_χ L_S(u) D_χ† = L_T(J u) für alle u?
  Welches χ, welches J? Für welche χ liegt D_χ L_S D_χ† überhaupt im äquivarianten Raum span{S, T, C} (Zuordnung Z01)? Gibt es eine unitäre, von u
  unabhängige Abbildung W mit W L_S(u) W† = L_C(J u) (Erwartung: nein; Darstellungen Spin 1 gegen Spin ½ ⊕ 0, belegt über das Spektrum des Casimir)?
- **K2 (blind): Was heißt die Verschiebung für die Neutrino-Seite?** Die Mischung des T-Modells mit U_ν ist gleich der des S-Modells mit D_χ† U_ν
  (Kontrolle der Identität, Rest < 10⁻¹²). Geprüft wird, ob die verschobene Neutrino-Seite die geführten Setzungen noch erfüllt: N̂ reell, Form des
  TM1-Baums, δ_ν = π/6, gemeinsamer Versatz. Kriterium je Setzung: exakter Rest der Bedingung für χ = π/2 und als Funktion von χ; Menge der χ, für die
  alle Setzungen erfüllt sind. Legen die Setzungen χ = 0 (mod der Symmetrien, die die Mischung nicht ändern) fest, so ist „S statt T“ Folge
  dieser Setzungen zusammen mit der Aussage „die Kopplung ist ein Strom in irgendeinem Sektor-Rahmen“.
- **K3 (erster Teil Erwartung, zweiter blind): Die dritte Gerade.** (a) Exakt: Unter C bleibt der umlauf-neutrale Zustand unbeteiligt (Blockform 2 + 1),
  die Darstellung ist Spin ½ ⊕ 0; unter S und T ist sie irreduzibel (Spin 1). (b) Blind: Gibt der Bestand eine Bedingung, die das unterscheidet, ohne
  neue Wahl? Geprüft werden zwei Kandidaten: (b1) die Zahl λ = 2 der Prüfgleichung (H293) gegen die normierungsunabhängige Größe λ′/‖P_k‖ der drei
  Geraden (aus H501 K2), mit der Normierung der Ströme aus H293; (b2) die Wirkung der Ströme Y_ab auf die drei Generationsfelder U_c auf der
  Algebra-Seite (Casimir auf dem Spann, soweit der Spann invariant ist; H498 meldet, dass er es nicht ist). Trifft ein Kandidat nur mit einer Wahl der
  Normierung oder des Wörterbuchs, wird die Wahl benannt.
- **K4 (blind, Bericht): Herkunft der Viertelphase.** Vergleich von D_χ mit dem Bild der Phase exp(β·L8) (Kern +β, Richtungen −β) unter der
  naheliegenden Zuordnung „Kern ↔ umlauf-neutraler Zustand, Richtungen ↔ m = ±1“: χ = 2β; β = π/4 (Kern bei 45°) gäbe χ = π/2. Der Bestand hat
  kein Wörterbuch für M auf der Algebra-Seite (H497); der Teil ist eine Lesart und geht nicht ins Urteil ein. Berichtet wird außerdem die Mischung
  als Funktion von χ zwischen 0 und π/2 (rückwärts bestimmt).

## Urteil, vorab festgelegt
- **trägt:** S und T gehen exakt durch eine Sektor-Verschiebung ineinander über, geführte Setzungen legen die Verschiebung auf S fest, und C fällt
  durch eine Bedingung des Bestands ohne neue Wahl.
- **trägt teilweise:** Die Wahl aus drei wird kleiner (S gegen T auf geführte Setzungen zurückgeführt, oder C ausgeschlossen), aber nicht beides; oder
  es bleibt eine benannte Wahl.
- **widerlegt:** Es gibt keine solche Verschiebung, oder sie existiert, aber keine geführte Setzung legt etwas fest (reine Umbenennung).
Tritt ein Fall auf, den die Regel nicht vorsieht, wird das offen gesagt und nach dem Sinn der Frage entschieden.

Was nicht folgt: Linearität, Stärke (Z4), Zuordnung (B4) und der Abschluss (H264-Lesart) bleiben gesetzt. Das Register bleibt unverändert.

## Seed-Liste
Stand 6 Zahlen, 1 Bit, 8 Setzungen. Die Wahl „nur Ströme“ (Wahl aus drei, H501) hat keinen eigenen Eintrag. Der Test kann zeigen, dass sie aus
geführten Setzungen (N̂ reell, S11, Prüfgleichung) folgt. Die Zahl der Einträge ändert der Test nicht.
