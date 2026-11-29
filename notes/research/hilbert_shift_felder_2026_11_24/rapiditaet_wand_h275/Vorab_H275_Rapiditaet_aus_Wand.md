# Vorab-Notiz H275 (k492): Macht die Kopplung zwischen innerem und äußerem Feld die Rapidität zur Messgröße?

**Stand:** 2026-11-29, vor der Rechnung festgelegt. **Überwiegend nicht blind** (Erkundung mit festem Urteilskriterium): Die Identitäten in Teil A
und die Werte der Kandidatenliste in Teil C sind vor der Rechnung im Kopf überschlagen; blind sind nur Teil B (Zahlenwerte der numerischen
Wandrechnung), Teil D (Zufallsphasen) und Teil E (Abgleich des Turms mit Bestandszahlen). Anlass: Marc, 29.11.2026, 11:21 MEZ: „aus der
Interaktion der beiden lässt sich evtl. erklären, wieso die Rapidität gelten sollte“ (zu H271: β_sym ≈ artanh ½ = ½ ln 3).

Nummer: H274/k491 ist seit 11:15 MEZ im Parallel-Thread vergeben (Eindeutigkeit von J, Zweig `claude/project-thread-nz8nlv`). Diese Notiz
bekommt deshalb **H275, k492** (gegen `origin/main` 8ca3909 und alle Zweige geprüft).

## Frage
H271 ließ offen, warum die Rapidität von v = c/2 der übergeordneten Stufe bei uns als Geschwindigkeit gelesen werden sollte. Im Bestand
steht artanh nur in der Maske H45 (β_sym ↦ ε). Gibt es in der Kopplung innen/außen (Wand k449, Wand je Stufe k452, Casimir-Spalt) einen
Mechanismus, der (1) die Rapidität zur additiven Größe über die Stufen macht, (2) sie innen linear messbar macht und (3) die Eingabe ½
liefert? Und landet er bei ½ ln 3, beim Zählpostulat oder woanders?

## Vorwissen geprüft
- **H271/k488** (`../beta_lorentz_h271/`): Korridor β ∈ [0,549074; 0,549784] (2σ). ½ ln 3 = 0,5493061 (−0,68σ), Zählpostulat 0,5494056 (−0,13σ),
  Abstand 9,95·10⁻⁵; beide zugleich überbestimmt. Lesart „Rapidität als Geschwindigkeit“ gesetzt. Zufallsbasis p = 3,5–23 %.
- **k449** (`../innen_aussen_k449/`): Wand V = λ(φ²−1)², Kink tanh(√(2λ)x); zwei Bereiche ⇒ HS(−1); Casimir DN/DD = −7/8 = S(π)/S(0).
- **k452** (`../innen_aussen_turm_k452/`): jede Stufe eine weitere Wand um alles Bisherige (Lesart); Turm hält bei HS(3).
- **H270/k487** (`../op2_dirac_nativ_h270/`): nativer Spektralversatz ½ (Spinor-Holonomie); Ladung auf dem Kopien-Kreis ½ auf H₋, 3/2 auf dem Kern.
- **k395/k396** (`../beta_erwartungswert_k396/`): glatter Fall (Fläche j+½, Fixpunkt der Schleife L3): b = 1/γ = ½, x = β² = 1/3, β = 1/√3.
  Stärke-Regel x = (1−b)/(1+b).
- **H45** (Wiki Vorhersagen-und-Tests): ε = artanh β_sym als Rapidität des Materie-Frames (nicht blind, „trifft“).
- **H224/k438** (`../wigner_drehung_h224/`): keine Wigner-Drehung der Frame-Boosts trifft φ. **H235** Verdrehungs-Casimir widerlegt.
  **H273** gemeinsamer Versatz ist Setzung.
- Suche nach „Rapidit“ in `notes/research/`: frühere Stellen (H12/H13 Wigner-Holonomie, r35, r63–r67, op1_hc_blur) behandeln die Rapidität des
  eigenen Frames; eine Abbildung „Rapidität der äußeren Stufe = innere Messgröße“ kommt nicht vor.
- Zurückgestellte Ideen I1–I7: kein Auslöser trifft (I1 Auslöser 3 „OP1-Zählregel“ ist berührt, aber die Frage hier betrifft nicht die Statistik je Frame).
- Gesamtbild: betrifft T6 (β_sym, OP1). Frames: verglichen wird nur innerhalb der Wand-Lesart; z ↦ iz und z ↦ z̄ werden nicht benutzt.

## Suchrichtung (rückwärts)
Ziel: β_sym = η_außen mit tanh η_außen = ½. Notwendig sind genau drei Dinge: (N1) eine Größe, die über Wände additiv ist und deren
Einzelwand-Messwert tanh davon ist; (N2) eine innere Messgröße, die linear gleich dieser additiven Größe ist; (N3) ein Verhältnis-artiges ½ im
Bestand (Geschwindigkeit, Amplitudenverhältnis, Feldwert), nicht ein additives (Phase, Spektralversatz). Die Rechnung prüft N1–N3 einzeln.

## Aufbau (Skript `k492_test_h275.py`, Gegenprobe `k492b_gegenprobe.wl`)
- **Teil A, Additivität (nicht blind, exakt):**
  - A1 Wandprofil: BPS-Gleichung des Kinks aus k449, φ′ = (1−φ²)/w mit w = 1/√(2λ), gegen die Boost-Gleichung dβ/dη = 1−β²;
    Verschiebung um s als Möbius-Abbildung φ ↦ (φ + tanh s)/(1 + φ tanh s).
  - A2 Durchgang: Transfermatrix einer verlustfreien Wand liegt in SU(1,1); für Stufen ohne Zwischenphase gilt r₁₂ = (r₁+r₂)/(1+r₁r₂),
    r = tanh η mit η = ½ ln(k_innen/k_außen).
  - A3 Bestand: Aus γ_L = (1+x)/(1−x) folgt 1/γ_L = tanh(−ln β); die Größe −ln β ist also im Bestand schon eine Rapidität (zu b = 1/γ_L),
    und die zwei Rapiditäten ε = artanh β und η_b = −ln β hängen über η_b = −ln tanh ε zusammen (Form der Kramers–Wannier-Dualität).
  - A4 Casimir-Spalt mit Teilreflexion (Lifshitz, konstante r₁, r₂): E/E_ideal = Li₄(r₁r₂)/ζ(4); Probe r₁r₂ = −1 ⇒ −7/8 (k449).
    Frage: hängt die Energie von r₁ ⊕ r₂ (Rapiditätssumme) ab oder vom Produkt?
- **Teil B, eine Wand zwischen zwei Wellenzahlen 3 : 1 (blind in den Zahlen):** Helmholtz-Gleichung u″ + k(x)² u = 0 mit
  k² = k₂² + (k₁²−k₂²)/(1+e^{−x/a}), k₁ : k₂ = 3 : 1 (Ladungen 3/2 : ½ aus H270), numerisch für a·k₂ ∈ {0,001; 0,01; 0,1; 0,3; 1; 3},
  gegen die geschlossene Eckart-Form |r| = sinh(πa(k₁−k₂))/sinh(πa(k₁+k₂)). Grenzfälle: scharf |r| → ½; glatt (WKB) Amplitudenverhältnis → 3^(−1/2).
- **Teil C, Kandidatenliste (vor der Rechnung fest; Werte überschlagen, nicht blind):** Was eine Wand mit Verhältnis 3 : 1 an Zahlen anbietet,
  jeweils als β gelesen und gegen den Korridor geprüft:
  C1 r = ½; C2 glatte Amplitude e^(−η) = 1/√3; C3 η = ½ ln 3 (Tiefe in Einheiten w, Anschluss dφ/ds = 1 in der Wandmitte);
  C4 Tiefe in Compton-Einheiten 1/m (m² = V″(1) = 8λ): ln 3; C5 Gegenrichtung tanh ½; C6 Fixpunkt der Wechselschleife β = e^(−β) (Ω = 0,5671);
  C7 Sinus-Gordon-Wand, halber Feldweg: ln(1+√2); C8 φ⁶-Wand, Feldwert ½; C9 Zählpostulat (Vergleich). Weitere Kandidaten werden nach der
  Rechnung **nicht** nachgeschoben.
- **Teil D, Grenze der Additivität (blind):** N = 2, 4, 8 gleiche Stufen mit Einzel-η = (½ ln 3)/N und zufälligen Zwischenphasen
  (2000 Ziehungen, fester Startwert): Verteilung von artanh|r_gesamt| gegen die Summe ½ ln 3.
- **Teil E, Turm (teilweise nicht blind):** Lesart „Rapidität der Stufe n = Wert der Stufe n+1“, v_(n+1) = artanh v_n ab v = ½ nach innen und
  tanh nach außen (je 6 Schritte). Überschlagen: 0,5; 0,549; 0,617; 0,721; 0,91; dann > 1. Blind ist der Abgleich jedes Turmwerts mit der festen
  Bestandsliste {γ_L, 1/γ_L, β_sym, x, p₁ = 2^(1−γ_L), p₊ = (1+1/γ_L)/2, sin²θ_W = 1/(1+γ_L²), sin θ_W, cos θ_W, φ = 0,0395773, 1/√3, 2/9, 2/3}
  mit relativer Schranke 10⁻³ (Treffer) und 10⁻⁴ (strenger Treffer). ε = artanh β_sym zählt nicht (gleiche Abbildung, tautologisch).
- **Kontrolle der Trefferdichte (nachträglich bemerkt, vor der Rechnung):** ln(1+√2) = 0,88137 liegt 1,1·10⁻⁴ neben cos θ_W = m_W/m_Z, ohne jede
  Begründung. Das wird als Maß dafür mitgeführt, wie billig Treffer dieser Güte sind.

## Kriterien
- **K1 (N1, Additivität):** In mindestens zwei der drei Bestandsbilder A1, A2, A4 ist die über Stufen additive Größe die Rapidität
  (artanh der Einzelwand-Messgröße), Rest ≤ 10⁻¹² numerisch bzw. symbolisch 0.
- **K2 (N2, Richtung):** Es gibt eine innere Größe, die linear gleich η der äußeren Wand ist **und** die Rolle von β_sym im Modell hat
  (Port-Amplitudenverhältnis, x = β², γ_L = (1+x)/(1−x)), allein aus Bestands-Setzungen (k449, k452, k253, H45). Braucht es eine neue
  Identifikation, gilt K2 als „nur mit neuer Setzung“.
- **K3 (N3, Eingabe):** Mindestens ein ½ im Bestand ist Verhältnis-artig und an der Wand lokalisiert. Die Typen werden so festgelegt:
  Spektralversatz/Holonomie ½ (H270) = additiv; b = 1/γ = ½ (k395) = Verhältnis (Erwartungswert); Ladungen 3/2 : ½ ⇒ r = ½ = Verhältnis,
  aber **nachträglich** gefunden (heute, in Kenntnis des Ziels).
- **K4 (Zahl):** Der typgerechte Mechanismus gibt eine Zahl im 2σ-Korridor [0,549074; 0,549784].
- **Welcher Wert als Erfolg zählt (vorab):** Als Erklärung für **½ ln 3** zählt nur, wenn K1–K4 alle ohne neue Setzung erfüllt sind. Als Erklärung
  für das **Zählpostulat** zählt nur, wenn der Mechanismus γ_L = 1,8646998 auf |Δβ| < 10⁻⁶ liefert, ohne die Zählsumme hineinzustecken. Jede andere
  Zahl ist „woanders“ und wird mit ihrer σ-Lage berichtet. Die Nähe von ½ ln 3 zum Korridor ist seit H271 bekannt und ist **kein** neuer Beleg.
- **Urteil:** *trägt*: K1–K4 ohne neue Setzung. *trägt teilweise*: K1 erfüllt und K4 für genau einen Kandidaten, aber K2 oder K3 nur mit neuer
  Setzung. *widerlegt*: K1 scheitert, oder der typgerechte Mechanismus gibt nur Zahlen außerhalb des Korridors und kein Kandidat aus Teil C
  liegt darin.
- **Kontrollen:** Wolfram exakt für A1–A4 (symbolische Nullreste); Eckart-Form gegen ODE ≤ 10⁻⁸; Flusserhaltung |r|² + (k₂/k₁)|t|² = 1 ≤ 10⁻⁹.

## Folge, vorab festgelegt
- *trägt*: ½ ln 3 wird als hergeleitete Alternative neben das Zählpostulat gestellt; welche ins Register kommt, entscheidet der Autor (die zwei
  Werte trennt eine m_W-Messung mit 1–2 MeV).
- *trägt teilweise*: Das Register v5.7.0 bleibt beim Zählpostulat; festgehalten wird, welche eine Setzung den Mechanismus schließen würde.
- *widerlegt*: Die Lorentz-Lesart aus H271 bleibt eine Zahlennähe ohne Mechanismus.
- In keinem Fall wird OP1 geschlossen. φ wird nicht angepasst. Keine Companion-Runde (r81 ist für den v5.7.0-Thread reserviert).

## Werkzeugwahl
Python (mpmath, numpy, scipy) für die Hauptrechnung, Wolfram Language für exakte Identitäten und unabhängige Zahlen. Qiskit nicht: keine
Schaltung, keine Messsimulation. HDL-Vergleich nicht einschlägig (kein RUN_TAPE, kein endlicher Such- oder Guard-Ablauf).

## Nachtrag 29.11.2026, vor dem ersten Lauf (Präzisierung, kein Kriterium geändert)
- C7 und C8 werden je in zwei Einheiten angegeben: (i) in der eigenen Flusseinheit der Wand (s mit ψ′ = W′(ψ), ψ auf [−1, 1] normiert) und
  (ii) mit Anschluss-Normierung (dψ/ds = 1 in der Wandmitte). Für Sinus-Gordon sind beide Werte schon überschlagen (0,8814 und 0,5611); für φ⁶
  ist nur (i) überschlagen (½ ln 3, gemessen von der Stelle φ² = ½).
- Teil B wird in beiden Einfallsrichtungen gerechnet. Die Flusskontrolle lautet für Einfall von innen (k₁) |r|² + (k₂/k₁)|t|² = 1, für Einfall
  von außen |r|² + (k₁/k₂)|t|² = 1. „Amplitudenverhältnis 3^(−1/2)“ meint |t| bei Einfall von außen im glatten Grenzfall.
