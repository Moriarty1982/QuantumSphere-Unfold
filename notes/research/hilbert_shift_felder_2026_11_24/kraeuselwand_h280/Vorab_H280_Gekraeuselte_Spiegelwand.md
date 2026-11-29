# Vorab-Notiz H280 (k497): Was passiert, wenn die Spiegelwand gekräuselt ist?

**Stand:** 2026-11-29, vor der Rechnung festgelegt. **Teilweise nicht blind** (Erkundung mit festem Urteilskriterium): Modell M1 (gleichmäßig
gedrehter Spiegel) und die Richtung in M3 (Mittelung quer zur Wand) sind auf Papier überschlagen, siehe „Schon überschlagen“. Blind sind M2
(sinusförmige Kräuselung, Lage der Bandkanten), M4 (zufällige Rauigkeit) und alle Zahlen. Anlass: Marc, 29.11.2026, 13:28 MEZ: „was passiert
wenn die spiegeloberfläche gekräuselt wäre?“ Nummern H280, k497 gegen `origin/main` (9944dce) und alle Zweige geprüft (H279 ist anderweitig vergeben).

## Frage
H276: An einer glatten Spiegelwand (Einheit j, j² = +1) gibt die Feldregel ψ′ = u w ψ das Verhältnis tanh der Tiefe; mit einer gleich starken
Verdrehung (u = j + i, u² = 0) ist das Verhältnis gleich der Tiefe (Lesart β_sym = ½ ln 3). H277/H278: Für u² = 0 gibt es im Bestand keinen
Grund. Was ändert eine gekräuselte Spiegelwand? Erzeugt die Kräuselung von selbst eine Verdrehung, kann sie u² = 0 herstellen, und legt etwas
im Bestand die Kräuselung fest?

## Vorwissen geprüft
- **H276/k493** (`../null_fluss_h276/`): Familie ρ(p) = tanh(qp)/q; Fenster q² ∈ [−0,0086; +0,0042]; zwei Spiegel geben eine Verdrehung, (e₁e₂)² = −1.
- **H277/k494, H278/k495** (`../einbahn_h277/`, `../einbahn_g_h278/`): u² = 0 ⇔ kein Rückweg; G erhält u²; Raten von G: ½ (Richtungen), 1
  (Rechtsgewicht), 3/2 (Kern).
- **H275/k492** (`../rapiditaet_wand_h275/`): Wand als φ⁴-Kink, Tiefe = Rapidität; Kontrolle ln(1 + √2) als Warnung zur Trefferdichte.
- **k449, k452:** nur die Spiegelwand hält die Trennung stabil; Wandprodukt.
- Suche nach „gekräuselt“, „Kräusel“, „Rauigkeit“, „wellig“, „Floquet“, „Mathieu“, „Bandkante“ in `notes/research/` und `wiki/`: kein Vorbefund
  zur Wand (Treffer nur bei OP5-Saiten und H91 bis H93, anderes Thema).
- Zurückgestellte Ideen I1 bis I6: kein Auslöser trifft.

## Modell (gesetzt)
Zwei-Wand-Algebra wie H276/H277 (j² = +1, i² = −1, k = ji, k² = +1). Die Spiegeleinheiten bilden einen Kreis: j(θ) = j cos θ + k sin θ (die
Verdrehung i dreht j in k). Eine gekräuselte Spiegelwand ist eine Wand, deren Spiegelrichtung von der Lage abhängt:
ψ′(s) = j(θ(s)) ψ(s). Lesart des Verhältnisses wie H276, im mitgeführten Rahmen der Wand.
- **M1, gleichmäßig gedreht (Wendel):** θ = K s.
- **M2, sinusförmig:** θ = ε sin(K s). Effektiver Erzeuger aus der Monodromie M über eine Periode T = 2π/K:
  u_eff² = (arcosh(Sp M/2)/T)² für |Sp M| > 2, −(arccos(Sp M/2)/T)² sonst. Bandkante: |Sp M| = 2.
- **M3, Kräuselung quer zur Wand:** Die Tiefe schwankt über die Fläche, p = p₀ + σ z mit z normalverteilt; gemittelte Lesart ⟨tanh⟩, ⟨p⟩, ⟨tan⟩.
- **M4, zufällige Rauigkeit längs der Tiefe:** θ als Zufallsweg mit Diffusion D; Ljapunow-Exponent und Gesetz des Verhältnisses.

## Schon überschlagen (nicht blind)
- M1: Im mitgedrehten Rahmen ψ = e^{−θ i/2}-gedreht wird der Erzeuger konstant, u_eff = j + (K/2) i (bis auf das Vorzeichen der Drehrichtung),
  also u_eff² = 1 − K²/4. Die Kräuselung erzeugt eine Verdrehung der Stärke K/2. **u_eff² = 0 genau bei K = 2.** Für K < 2 tanh, für K > 2 tan.
  Das ist H276 („Spiegel und Verdrehung gleich stark“) in anderer Gestalt: Die Frage nach u² = 0 wird zur Frage, warum die Drehrate der
  Spiegelrichtung das Doppelte der Spiegelstärke ist.
- M3: tanh ist konkav, tan konvex. Eine Mittelung über die Tiefe senkt die Spiegel-Lesart ½ und hebt die Verdrehungs-Lesart 0,612; die
  lineare Lesart bleibt. Erwartet: M3 führt keine der beiden äußeren Lesarten in den Korridor.

## Aufbau (Skript `k497_test_h280.py`, Gegenprobe `k497b_gegenprobe.wl`)
- **Teil A (M1):** exakte Lösung, u_eff² = 1 − K²/4, Verhältnis im mitgeführten Rahmen gleich tanh(qs)/q mit q² = 1 − K²/4; Fenster für K aus
  dem Korridor; K des Zählpostulats; Drehwinkel der Spiegelrichtung über die Tiefe ½ ln 3 bei K = 2.
- **Teil B (M2):** Karte von u_eff² über ε ∈ (0, 3π] und K ∈ [0,2; 6]; gibt es Bandkanten (u_eff² = 0) und elliptische Bereiche? Grenzfall
  schneller Kräuselung (K → ∞): u_eff² → J₀(ε)²? Lage der ersten Bandkante.
- **Teil C (M3):** ⟨tanh(p₀ + σz)⟩, ⟨tan(p₀ + σz)⟩ für σ ∈ {0,05; 0,1; 0,2; 0,3} bei p₀ = ½ ln 3; Vorzeichen der Verschiebung; Reihe bis σ².
- **Teil D (M4):** Ljapunow-Exponent λ(D) für D ∈ {0,1; 1; 4; 10; 100}; ist der Fluss im Mittel linear, beschränkt oder exponentiell?
- **Teil E (Kandidaten für K aus dem Bestand, Liste fest):** K ∈ {½, 1, 3/2, 2, 3} (Raten von G: ½, 1, 3/2; Spinor-Verdopplung 2; Verhältnis 3
  aus −3 : 1). Für jeden: q², Lesart der Tiefe ½ ln 3, im Korridor ja/nein. Dazu vorab: Die Spiegelstärke ist die Einheit der Tiefe; eine Rate
  von G in dieser Einheit auszudrücken, braucht das Verhältnis „G-Rate zu Spiegelstärke“, das nicht im Bestand steht.

## Kriterien
- **K1 (erzeugt Verdrehung):** M1 gilt exakt (Rest ≤ 10⁻¹⁰, symbolisch 0): Kräuselung der Rate K wirkt wie eine Verdrehung der Stärke K/2.
- **K2 (kann u² = 0 herstellen):** In M1 oder M2 gibt es Parameter mit u_eff² = 0.
- **K3 (legt fest):** Ein Kandidat aus Teil E, der ohne neue Setzung im Bestand steht, gibt K im Fenster des Korridors; oder M3/M4 führen die
  Spiegel-Lesart ½ ohne freien Parameter in den Korridor. Typfestlegung vorab: K = 2 als „Spinor-Verdopplung“ zählt nur, wenn die Drehrate der
  Spiegelrichtung im Bestand an die Spiegelstärke gebunden ist; sonst ist es die Setzung aus H276 in anderer Form. Ein freier Parameter (ε, K,
  σ, D), der auf den Korridor eingestellt wird, zählt nicht.
- **Urteil:** *trägt*: K1, K2, K3. *trägt teilweise*: K1 und K2, nicht K3 (Kräuselung kann u² = 0 herstellen, aber nichts legt sie fest).
  *widerlegt*: K2 scheitert (Kräuselung führt nie auf u² = 0) oder jede Kräuselung führt von der Lesart weg.
- **Look-elsewhere:** Die Kandidatenliste in Teil E hat fünf Einträge und ist fest. M2 hat zwei freie Parameter; Bandkanten sind Kurven, kein
  Punkt. Ein Treffer in M2, M3 oder M4 mit eingestelltem Parameter wird als „einstellbar“ benannt, nicht als Vorhersage.
- **Welcher Wert als Erfolg zählt:** wie H275 bis H278 (½ ln 3 nur bei *trägt*; Zählpostulat nur bei |Δβ| < 10⁻⁶ ohne Zählsumme).

## Folge, vorab festgelegt
- *trägt*: Entscheidung über das Register beim Autor.
- *trägt teilweise* / *widerlegt*: Register bleibt beim Zählpostulat; Kurztext höchstens ein Satz; OP1 offen; keine Companion-Runde aus
  diesem Thread. Ein Bezug zu OP5 oder zu Massen wird nur als Frage notiert, nicht gerechnet.

## Werkzeugwahl
Python (numpy, scipy, mpmath) für Monodromie, Karten und Mittelungen; Wolfram Language für die exakte Lösung von M1, die Reihe in M3 und
Stichproben der Monodromie (NDSolve). Qiskit nicht einschlägig (keine Schaltung). HDL nicht einschlägig.
