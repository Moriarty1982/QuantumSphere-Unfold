# OP1: Kann Topologie weiterhelfen? Bestandsaufnahme und Monodromie-Ansatz (Erkundung, keine Rechnung, 09.12.2026)

**Ergebnis in einem Satz:** Topologie ist im Bestand mehrfach angelegt und ihr stärkster Hebel ist bereits gefunden — die Umlauf-Quantisierung von
H354/k581 erzeugt β_sym über eine **diskrete Auswahlregel** statt eines Extrems (β = 0,5494175, Abstand 1,2·10⁻⁵, aber nachträglich formuliert) —,
sie scheitert bislang an drei gesetzten Eingaben; neu als Vorschlag: die Wand u² = 0 als **Verzweigungskreis einer zweifachen Überlagerung** zu lesen,
deren Monodromie die Z2 und den „Zustand zwischen den Sektoren“ strukturell statt gesetzt liefert — **nicht aber η**.

Auftrag des Autors: „prüfe bitte ob wir evtl. mit topologie weiter kommen könnten“ (09.12.2026, nach dem Abschluss der Oszillator-Klasse k771–k775).
Keine H-Nummer, keine Rechnung, keine Vorhersage berührt.

## Vorwissen geprüft (Was an Topologie im Bestand liegt)

| Fund | Inhalt | Status |
|---|---|---|
| Companion `18_op1_op2_mathematics.tex` | Hopf-Faserung: β_sym = sin(θ_H/2); Schicht über θ_H ist ein Clifford-Torus, stereografisch r/R = sin χ exakt | hergeleitet |
| H352 (k579) | Lichtlinie als (1,1)-Kurve auf dem Ring-Torus, Kopien Hopf-stabil (15/15) — topologische Schicht | trägt |
| H353 (k580) | Die Schicht χ legt β nicht fest: D(χ) hat kein inneres Minimum | trägt (schichtblind) |
| **H354 / k581** | **Umlauf-Quantisierung:** Spiegelrichtung dreht K = 2 längs des Rings; Bedingung K·L ≡ τ₀ mod 2π (τ₀ = −2 arctan(3/√2), glatte Torus-Klebung); Gesamtdrehung 8π; kleinste Lösung im Grundbereich χ ≤ 45° ist **k = 4 ⇒ β = 0,5494175** | Struktur topologisch; Auswahlregel nachträglich formuliert (zählt nicht); drei Setzungen offen: Wandeinheit (i-b), K = 2-Ansatz (ii), Drehsinn (iii-a) |
| `tau_phase_holonomie` | Spin-½-Holonomie ΔΦ = γ_M κ/2 (κ = 0,9996 rückgerechnet); η- und 2η-Identifikationen scheitern; „schließt keinen nichttrivialen Holonomietransport aus“ | offen |
| Kugelbild 26.11. | Zwei Wege R → M (Schub ε vs. Dualitätsdrehung α + HC), HC unterscheidet sie nicht; **Offene Stelle:** Sektorregel lebt auf b_S, Frame-Lage auf b_C — 45°-Dualität verbindet, Konvention F entscheidet nur sprachlich | offen |
| H493, H443, k310/H137 | Einseitige Fläche (Rate), Chiralitätssprung, Bandschaltung/Überlagerung — topologische Elemente in Feldkontexten | je eigener Stand |
| H277 | „Kein Grund für u² = 0“ — die Wand ist gesetzt | offen, hier anknüpfend |

## Warum Topologie das Monotonie-Argument überlebt

Die Oszillator-Klasse ist geschlossen (k771–k775), weil jede Größe dort in η **monoton wächst** — ein Gleichgewicht ist strukturell unmöglich.
Topologische Bedingungen haben einen anderen Charakter: Eine Umlaufbedingung K·L ≡ τ₀ mod 2π **quantisiert** — sie liefert diskrete Kandidaten
(k = 2, 3, 4, …), und ein Grundbereich (χ ≤ 45°, die Schichten-Äquivalenz z₁ ↔ z₂) wählt eindeutig. Kein Extremum, keine Energie, kein Monotonie-Argument.
Genau dieser Mechanismus hat in k581 die gemessene Zahl auf 1,2·10⁻⁵ getroffen — der einzige dokumentierte Treffer dieser Art im Bestand. Er zählt nicht
als Befund (Auswahlregel nach Sicht der Zahl formuliert), aber er zeigt: **der Weg existiert und ist gangbar.**

## Der Monodromie-Ansatz (neu, ungerechnet)

**Aufbau:** M und T sind die zwei Blätter einer zweifachen verzweigten Überlagerung; Verzweigungskreis ist die Wand u² = 0 (der Ring A–B aus
H348/H353). Kanonischer Fakt: Die doppelte verzweigte Überlagerung von S³ längs eines Unknotens ist wieder S³; die Blattvertauschung (Monodromie) ist
die kanonische Z2 — sie muss nicht gesetzt werden, sie ist die Definition der Überlagerung.

**Was das gegen das Profil des Vermittlers leistet:**
- **A2 (eigener Zustand, kein Frame-Wechsel): erfüllt.** Die Monodromie ist kein unitärer Transport zwischen Frames — der Rovelli–Speziale-Einwand
  (Area-Quant frame-invariant) trifft sie nicht; sie ist auch nicht J_B (H121 bleibt unberührt: J_B ist Automorphismus, die Monodromie ist ein
  Deck-Transport *um* den Verzweigungskreis). Der „Zustand zwischen den Sektoren“ ist hier der Verzweigungspunkt selbst.
- **Die Z2 der Kern-Spiegelung (H478, Teilproblem 1): Kandidat für hergeleitet statt gesetzt.** Die Spiegelung der Blätter IST die Monodromie.
- **H277 (kein Grund für u² = 0): Kandidat für einen Grund.** Die Wand wäre der Ort, an dem die Blätter zusammenhängen — u² = 0 als
  Verzweigungsbedingung, nicht als gesetzter Strahl.
- **A1 (η als Ergebnis): NICHT erfüllt — ehrlich vermerkt.** Topologie liefert diskrete Struktur, keine kontinuierliche Zahl. Die Zahl bliebe an die
  Zählung gebunden (γ_string = ln 2/(π√3) steht im Bestand). Der Ansatz kann **drei der vier Teilprobleme von H478 strukturieren** (Z2, Kern statt
  Richtungen, Wand-Enden) — die Zahl käme danach aus der Zählung, nicht aus der Topologie.

**Prüfbare Schritte (Reihenfolge nach Aussagekraft):**
1. **H354-Restsetzungen topologisch angreifen:** Liefert die Überlagerungsstruktur die Wandeinheit (i-b) und den Drehsinn (iii-a)? Wenn der
   Verzweigungskreis die Wandeinheit trägt, fiele die größte offene Setzung von H354 weg — und die Auswahlregel ließe sich *vor* dem Blick auf die
   Zahl formulieren. Das wäre der erste blinde topologische Test auf β_sym.
2. **45°-Dualität der Offenen Stelle:** Ist die Monodromie auf der Kugel (b_S ↔ b_C-Achsen) genau die Dualitätsdrehung um 45°? Dann hätte die
   Sektorregel-vs-Frame-Lage-Mehrdeutigkeit eine strukturelle Ursache und einen Topologie-Grund.
3. **Hopf-Fall prüfen (Literatur):** ✅ **k780 nachgerechnet** — Kern + Lichtlinie sind exakt ein Hopf-Link (P1); verzweigt die Überlagerung an
   beiden, ist Σ = L(2,1) = RP³ = SO(3), der Frame-Raum (P2–P4 mit Unknoten-, Kleeblatt- und Unlink-Kontrolle). Offen bleibt die Projekt-Entscheidung:
   trägt die Lichtlinie Monodromie? (k779-Messvorschrift ist die Probe.)
4. **Kramers-Verträglichkeit:** Keine j-Auswahl behaupten — die Doppelüberlagerung liefert halbzahlige j (Kramers, 15.11.), nicht ½ allein; die
   T-Regel bleibt außerhalb des Ansatzes (18.11., Kandidat 1 entfällt auch topologisch).

## Wo Topologie nachweislich nicht weiterhilft

- **j = ½ allein:** Die topologische Auswahl (Doppelüberlagerung, Drehung um π/2) wählt halbzahlige j als Klasse — genau die Kramers-Falle, die am
  15./18.11. dokumentiert ist. Die T-Regel braucht die Fläche, nicht die Topologie.
- **η kontinuierlich:** Quantisierung erzeugt diskrete Werte; der Anschluss an 0,6175 braucht stets eine Skala. Die kontinuierliche Zahl liegt
  außerhalb jeder topologischen Methode — auch außerhalb von H354 (drei Setzungen, siehe oben).

## Nachtrag (09.12.2026): Rechnung k776 — die Überlagerungsstruktur ist exakt in der Wandalgebra

Skript `k776_monodromie_dualitaet.py`, Ausgabe `run/k776_out.txt` (sympy, exakt; **nicht blind** — Strukturprüfung, keine Zahl). Fünf vorab festgelegte
Prüfungen (P1–P5 im Skriptkopf), **alle erfüllt**:

| Prüfung | Ergebnis |
|---|---|
| P1 Rang-Signatur | u = A·n₊ + B·n₋ = [[0, B], [−A, 0]], u² = −AB·1 exakt; **Rang 2 für AB ≠ 0, Rang 1 für AB = 0.** u² = 0 ist die Entartung einer zweifachen Abbildung — die Verzweigungs-Signatur. |
| P2 Blattvertauschung | k·e₊·k⁻¹ = e₋, k·e₋·k⁻¹ = e₊ exakt — die Blattvertauschung ist die innere Konjugation mit k = σ_x. |
| P3 45°-Dualität | Ad_d(θ) mit d = exp(−θi/2): j ↦ cos θ·j + sin θ·k, k ↦ −sin θ·j + cos θ·k (exakt an Stützstellen); bei θ = π/2 **vertauschen sich j und k exakt**. |
| P4 Achsen-Identifikation | j ≙ σ_z (b_S-Achse: Sektorregel), k ≙ σ_x (b_C-Achse: Kompensator-Port, J_B, r04.1). Sektorachse und Portachse sind Dualbilder. |
| P5 Zustandswirkung | ψ ↦ kψ: b_S ↦ −b_S, b_C bleibt — die Monodromie lässt alle vier Frames (auf der b_C-Achse) fest: **Decktransformation, kein Frame-Transport.** |

**Was daraus folgt:**

1. **Die „Offene Stelle“ des Kugelbilds ist strukturell aufgelöst.** Sektorregel (b_S, aus j) und Frame-Lage/Kompensator (b_C, aus k) sind dieselbe
   (j, k)-Ebene, um 45° gegeneinander gedreht — die Dualität vertauscht sie exakt. Konvention F entscheidet nicht mehr „sprachlich“, sondern wählt
   zwischen zwei exakt dualen Lesarten.
2. **J_B (H121) wird präzisiert, nicht angetastet:** J_B ist nicht nur Automorphismus, sondern die **Decktransformation der Wand-Überlagerung** —
   deshalb lässt sie die Frames fest (sie wirkt auf den Blättern, nicht auf der Achse) und ist genau deshalb kein Frame-Transport (A2 des Profils erfüllt).
3. **Antwort auf H277 (Kandidat, kein Umsturz):** H277 widerlegte die Hoffnung, u² = 0 aus den zwei Prinzipien (Frame-Gleichberechtigung,
   Intensitätserhaltung) zu begründen — mit Recht, denn für **invertierbaren** Transport (Rang 2) gilt |A| = |B|. Die Überlagerungsstruktur liefert jetzt
   einen *anderen* Grund: u² = 0 ist der **Verzweigungsort**, an dem die zweifache Abbildung entartet; die Blatt-Symmetrie wird dort von der Monodromie
   getragen, nicht von gleichen Amplituden. Damit ist H277s Ergebnis unberührt (aus dem Bestand folgt u² = 0 nicht), aber die Setzung hat eine
   strukturelle Rolle statt einer bloßen Wahl.
4. **Anschluss an H276/H277s drei Tiefen-Lesarten:** B/A = ±1 sind die beiden glatten Blatt-Transporte (Rang 2), B/A = 0 die Verzweigung (Rang 1). Die
   Verzweigungs-Lesart ist genau die, die ½ ln 3 = 0,549306 (−0,68σ neben β_sym) liefert. Das ist ein strukturelles Argument *für die Lesart*, keine Zahl
   — H316 (Nähe folgt nicht aus der Zählregel) gilt unverändert.

**Grenzen (unverändert):** keine η (A1), keine T-Regel j = ½ (Kramers-Grenze); die Identifikation j ≙ σ_z, k ≙ σ_x ist exakt in der 2×2-Darstellung und
deckt sich mit r04.1/Kugelbild, ist aber eine Zuordnung, keine Herleitung. Gegenprobe in Wolfram steht aus (`../op_stelle_aufbau_2026_12_09/NACHHOL_WOLFRAM.md`,
k776 ergänzt). Nächste freie Nummern ab H539, k777, Punkt 95.

## Nachtrag (09.12.2026): Rechnung k777 — Drehsinn aus der Monodromie, Achsen-Frage aufgelöst, Universalität

Skript `k777_drehsinn_monodromie.py`, Ausgabe `run/k777_out.txt` (sympy/numpy; **nicht blind** — Vorab-Kriterien im Skriptkopf).

**P6 (exakt): Nach einem Umlauf um den Verzweigungskreis ist die Spiegelrichtung −j, und −j = k·j·k ist ihr Deck-Bild.** Die π-gedrehte Spiegel ist
dieselbe physikalische Spiegel auf dem anderen Blatt. Damit löst sich der scheinbare Widerspruch zwischen der 2π-Rückkehr des orientierten Erzeugers
(H280, Basissicht) und der π-Rückkehr auf dem Blatt: beide sind dieselbe Aussage in zwei Sichtweisen. Die Blattvertauschung der Monodromie ist genau
der Unterschied zwischen j und −j.

**(iii-a) Drehsinn: aus der Struktur abgeleitet — unter einer vorab erklärten Annahme.** Im lokalen Modell w² = u läuft die Blatt-Phase w = √r·e^{iφ/2}
**im selben Sinn** wie der Umlauf (φ ↦ φ/2, positive Chiralität) — die Chiralität der Monodromie ist kanonisch, nicht wählbar. Liest man die Kräuselung
(Spiegeldrehung K = 2 längs des Rings, Vorab-Annahme: „Spiegelrichtung = Faserphase“) als Fasertransport, ist sie gleichsinnig zur Lichtlinie; der
Gegensinn (der β = 0,4587 geliefert hätte) ist kein Zustand der Überlagerung, sondern deren falsche Orientierung. Von den drei Restsetzungen von H354
ist damit (iii-a) strukturell getragen und (ii) durch die Verzweigungslesart (k776 + H280); **übrig bleibt nur (i-b) Wandeinheit** — metrisch, von der
Topologie prinzipiell nicht lieferbar (verträglich mit H283: die Wand hat keine eigene Länge, nur 1/m).

**P7 (Universalität): Die Schließbedingung trifft im m_W-Fenster genau einmal.** β = 2w/(k + τ₀/2π) mit τ₀ = −2 arctan(3/√2): Über w ∈ {1,…,5} und
k ∈ {2,…,30} gibt es **genau eine** ganzzahlige Schließung im Fenster [0,54907; 0,54978] — **w = 1, k = 4, β = 0,5494175**, exakt der k581-Wert. Die
(1,1)-Kurve ist die einzige Hopf-kopierfähige Kurve, für die die Überlagerungs-Schließung überhaupt einen Wert im Fenster liefert. Das ist keine
Blindvorhersage (die Zahl war bekannt, die Regel in k581 nachträglich formuliert) — aber die Regel steht jetzt auf drei Beinen statt auf Setzungen:
Verzweigungslesart (k776), Monodromie-Chiralität (k777) und die Schichten-Äquivalenz (Companion).

**Verbleibende offene Stelle für den blinden Test (Bilanz-Forderung: „zweite, nicht benutzte Größe“):** Die Monodromie sagt zusätzlich einen
**transversalen Phasensprung π** voraus (ein einzelner Durchgang durch die Verzweigung dreht die Faser um eine halbe Drehung). Kandidaten für den
Abgleich mit einer vom β-Weg unabhängigen Größe: die Port-Phasen (Kugelbild, Kontrolle 5: p₊ = cos²α = 0,7681) und die Phasenproben der
τ-Diffusion/Oktant-Auslese. Erst wenn eine dieser Größen den π-Sprung trägt, ohne am β-Weg mitgefittet zu sein, zählt die Schließregel als Test.

## Nachtrag (09.12.2026): Rechnung k778 — der transversale π-Sprung ist exakt, aber nur interferometrisch testbar

Skript `k778_pi_sprung_b_basis.py`, Ausgabe `run/k778_out.txt` (sympy, exakt; **nicht blind** — Vorab-Kriterien und Annahmen I1/I2 im Skriptkopf).
Vier vorab festgelegte Prüfungen (P8–P11), **alle erfüllt**:

| Prüfung | Inhalt | Ergebnis |
|---|---|---|
| P8 Monodromie auf B± | Im Paarraum (Basis \|CC⟩, \|AA⟩) wirkt die Monodromie als Blattvertauschung CC ↔ AA; B± = (CC ± AA)/√2 sind ihre Eigenvektoren mit Eigenwerten +1/−1 — genau diag(+1, −1) in der B±-Basis | erfüllt, exakt |
| P9 Achsenlage (Strangraum) | Φ± = (C ± A)/√2 liegen mit ⟨σ_z⟩ = ±1, ⟨σ_x⟩ = 0 exakt auf der b_S-Achse | erfüllt, exakt |
| P10 Port-Weight invariant | b_C(σ_x ψ) = ψ†σ_x³ψ = ψ†σ_xψ allgemein; p₊ = (1 + b_C)/2 unverändert | erfüllt, exakt |
| P11 Vorzeichenlokalisation | ψ = α·B+ + β·B− ↦ α·B+ − β·B−; Kohärenz ⟨B+\|ρ\|B−⟩ = αβ ↦ −αβ; Besetzungen in der B±-Basis unverändert, in der (CC,AA)-Basis als Paar vertauscht | erfüllt, exakt |

**Raumtrennung (Korrektur des ersten Entwurfs, dokumentiert):** B± der Dephasierungs-Notiz sind **Paarzustände** (CC ± AA)/√2, nicht
Strang-Superpositionen. Der erste k778-Entwurf baute B± aus den Strangpolen C, A — dort sind C und A aber Eigenvektoren von σ_x (keine
Vertauschung), und P8 wäre falsch gewesen. Die korrekte Struktur: Strangraum (Pole C, A auf ±b_C; Superpositionen Φ± auf b_S) und Paarraum
(Basis CC, AA; B± als Monodromie-Eigenvektoren). Die Dephasierungs-Notiz bestätigt die Zuordnung unabhängig: ihr Kraus-Operator √p\|B+⟩⟨B−\|
wechselt genau unter der Austausch-Operation das Vorzeichen, unter der hier die Monodromie definiert ist.

**Vorab-Annahmen (vor der Auswertung, im Skriptkopf):** I1 — Blatt e₊ = CC-Konfiguration, Blatt e₋ = AA-Konfiguration (k776 P2 liefert nur die
Vertauschung, die Zuordnung ist Identifikation). I2 — die Monodromie ist Blattvertauschung, nicht Phasendrehung eines Einzelblatts; die Alternative
M′ = diag(+1, −1) auf (CC, AA) würde B+ ↔ B− tauschen statt π zu geben und ist durch k776 P2 (Decktransformation, kein Phasentransport) ausgeschlossen.

**Konsequenz 1 — der π-Sprung ist die erste echte Prüfvorhersage der Topologie-Spur.** Er lebt ausschließlich in der B−-Amplitude; keine Einzelmessung
von Wahrscheinlichkeiten sieht ihn.

**Konsequenz 2 — der in k777 vorgeschlagene Abgleich gegen Port-Phasen (p₊ = 0,7681) entfällt als Testgröße.** P10 zeigt: p₊ ist unter der Monodromie
invariant, der nichtselektive HC-Port ist π-blind — verträglich mit der dokumentierten Nichtselektivität und H121, aber als Testkanal unbrauchbar.
Auch die Paaroperator-Notiz misst nur Wahrscheinlichkeiten/Dämpfungsfaktoren (π-blind).

**Konsequenz 3 — blinder Test für v5-r48:** interferometrischer Paarkanal. Überlagerung aus Wand-Arm und wandfreiem Arm, Rekombination, Projektion
auf B±; Vorhersage: destruktive Interferenz im B−-Kanal, konstruktive im B+-Kanal. Als Schaltung umsetzbar (Qiskit 2.6.2 installiert): zwei Blätter +
Wand-Durchgangs-Gate (Z auf dem B−-Anteil), Vorhersage vor dem Lauf festhalten. Erst dieser Lauf trägt als „zweite, nicht benutzte Größe".

## Nachtrag (09.12.2026): Rechnung k779 — der blinde Test als Interferometer-Schaltung (qiskit, exakt)

Skript `k779_pi_sprung_interferometrie.py`, Ausgabe `run/k779_out.txt` (qiskit 2.6.2, exakte Zustandsvektor-Wahrscheinlichkeiten, kein Sampling;
**blind im Sinne der Vorab-Prognosen**: alle sechs Prognosen V1–V6 stehen im Skriptkopf, der Lauf passt nichts an; Nullmodell läuft als Kontrolle mit).

**Schaltung:** q0 = Paar-Register (|0⟩ = CC, |1⟩ = AA), q1 = Weg-Qubit (wandfrei/Wand); Wand-Gate = CX(q1 → q0) — die kontrollierte Monodromie,
im Paarraum exakt die Austausch-Operation X (k778 P8); H-Rekombination; Port-Auslese in der B±-Basis (H auf q0).

| Prognose | Inhalt | Ergebnis |
|---|---|---|
| V1 | ψ0 = B+ → alles am wandfreien Port, Port trägt B+ | exakt bestätigt |
| V2 | ψ0 = B− → alles am Wand-Port, Port trägt B− (destruktive Interferenz am wandfreien Ausgang) | exakt bestätigt |
| V3 | ψ0 = CC → Wege je ½, perfekte Korrelation wandfrei↔B+, Wand↔B−, Kreuzterme 0: das Interferometer trennt die Paar-Superpositionen auf die Wege — nur wegen des π auf B− | exakt bestätigt |
| V4 | Nullmodell (Wand = Identität): alle Eingänge → wandfreier Port | exakt bestätigt — das Modell ist unterscheidbar, der Test kann fallen |
| V5 | Ohne Rekombination: P(wandfrei) = P(Wand) = ½ für alle Eingänge — Weg-Wahrscheinlichkeiten allein sehen die Wand nicht (k778 P11 in der Simulation) | exakt bestätigt |
| V6 | Roh-Basis CC/AA: jeder besetzte Port bedingt gleichmischig — Port-Inhalt dort von einer dephasierten Mischung ununterscheidbar; die dokumentierte nichtselektive HC-Messung sieht nichts, die Information lebt allein in der B±-Kohärenz | exakt bestätigt |

**Ehrliche Einordnung:** k779 ist eine **unabhängige Zweitimplementierung** der k778-Algebra (qiskit-Zustandsvektor statt sympy-Matrizenalgebra) plus
die **konkrete Messvorschrift** (welche Ports, welche Auslese-Basis, welches Nullmodell) — **kein physikalisches Experiment**. Die Schaltung setzt
dieselbe Hilbert-Raum-Struktur um; sie prüft die innere Konsistenz und die Unterscheidbarkeit vom Nullmodell, nicht die Physik der Wand. Die Vorhersage
bleibt physikalisch offen: sie wird erst durch einen realen interferometrischen Paarkanal getragen (Wand-Durchgang in einem Arm). Als Messvorschrift ist
sie damit vollständig spezifiziert: Eingang B+/B−/CC, Rekombination, B±-Portauslese, Nullmodell Identität — Signal nur bei kohärenter Rekombination (V5),
nur in der B±-Basis (V6).

## Nachtrag (09.12.2026): Rechnung k780 — der Hopf-Band-Fall ist nachgerechnet: Hopf-Link-Verzweigung ⇒ L(2,1) = RP³ = SO(3)

Skript `k780_hopf_band_r_p3.py`, Ausgabe `run/k780_out.txt` (sympy, exakt über ℤ; **nicht blind** — Literatur-Fakten werden aus eigenen Daten
nachgerechnet, Vorab-Kriterien im Skriptkopf). Vier Prüfungen, **alle erfüllt**:

| Prüfung | Inhalt | Ergebnis |
|---|---|---|
| P1 Verschlingungszahl | Die (1,1)-Kurve auf dem Kern-Randtorus (H352/k579) verschlingt den Kern exakt einmal (Schnittform auf H₁(∂T) = ℤℓ ⊕ ℤm: ⟨m, Seifert-Scheibe⟩ = 1, angewandt auf (1,1)) — Kern + Lichtlinie bilden einen Hopf-Link | erfüllt, exakt |
| P2 Maschinenkontrolle | det(V + Vᵀ) = Ordnung von H₁(Σ): Unknoten → 0 (Σ = S³, deckt k776), Kleeblatt → 3 (Σ = L(3,1), Literaturwert) | erfüllt, exakt |
| P3 Hopf-Link | Hülsenannulus V = [±1] (die Abstoßung verschlingt genau einmal — genau P1) → V + Vᵀ = [±2] → H₁(Σ) = ℤ/2 → **L(2,1) = RP³ = SO(3)** | erfüllt, exakt |
| P4 Kontrolle Unlink | V = [0] → freier Erzeuger, H₁ = ℤ (Σ = S² × S¹) — endlich vs. unendlich sauber getrennt; die Verschlingung 1 aus P1 ist es, die die Torsion ℤ/2 erzeugt | erfüllt, exakt |

**Ergebnis in einem Satz:** Verzweigt die Überlagerung nicht nur am Ring, sondern auch an der Lichtlinie (Hopf-Link), ist die doppelte verzweigte
Überlagerung **RP³ = SO(3) — der Frame-Raum über der Kugel**. Prüfschritt 3 ist damit von „Kandidat" zu „nachgerechnet" geworden.

**Grenze (vorab festgehalten):** Die Rechnung entscheidet nicht, OB die Lichtlinie verzweigt. Im jetzigen Ansatz (k776) verzweigt nur der Ring,
Σ = S³ — der kanonische Fakt. Der RP³-Fall ist die Variante „auch die Lichtlinie trägt Monodromie"; ihre Entscheidung braucht einen Projekt-Input
(trägt die Lichtlinie Monodromie? k779 hat die Messvorschrift für den π-Sprung geliefert — ein an der Lichtlinie gemessener Phasensprung wäre genau
das gesuchte Zeichen), keinen Literatur-Satz. Die Kramers-Grenze (keine j-Auswahl) gilt unverändert.

**Anschluss an k779:** Der π-Sprung-Test und die RP³-Variante sind zwei Seiten derselben Frage — misst der interferometrische Paarkanal an der
Lichtlinie einen Phasensprung, trägt sie Monodromie, und der Überlagerungsraum schließt sich zu SO(3). Die Messvorschrift von k779 ist damit auch
die Entscheidungsprobe zwischen S³- und RP³-Variante.

## Nachtrag (09.12.2026): Rechnung k781 — der Lift der Lichtlinie: Monodromie als Halbverschiebung, Vorab-Annahme präzisiert

Skript `k781_lift_halbverschiebung.py`, Ausgabe `run/k781_out.txt` (sympy, exakt; **nicht blind** — Vorab-Kriterien im Skriptkopf). Vier Prüfungen,
**alle erfüllt**:

| Prüfung | Inhalt | Ergebnis |
|---|---|---|
| P1 Lift-Kriterium (ℤ₂) | Eine Kurve mit ungeradem lk zum Verzweigungskring liftet als **ein** Kreis doppelter Länge (Monodromie = Halbverschiebung), mit geradem lk als zwei Kreise (Austausch). Die Lichtlinie hat lk = 1 (k780 P1) → Halbverschiebung, nicht Kopienaustausch | erfüllt, exakt |
| P2 Phasenbilanz | Nach 1 Basisrunde π (e^{iπ} = −1 — exakt die k778-B−-Eigenphase), nach 2 Runden 2π ≡ 0 (Monodromie² = 1, k776) | erfüllt, exakt |
| P3 Schließung | Auf dem Blatt: 2·K·L ≡ 2·τ₀ (mod 2π) ⇔ K·L ≡ τ₀ (mod π); der Monodromie-π addiert sich in keiner Form — die k581-Schließung zählt die absolute Kräuselung, nicht den Blattwechsel | erfüllt, exakt |
| P4 Trennbarkeit | π ≢ τ₀ (mod 2π) (τ₀ = −2·arctan(3/√2) = −2,2605713): Halbverschiebung und Kräuselung sind zahlmäßig verschieden — die Trennung ist eine echte Behauptung, keine Tautologie | erfüllt, exakt |

**Ergebnis in einem Satz:** Die Vorab-Annahme „Spiegelrichtung = Faserphase" (k777) ist präzisiert — **sie betrifft nur den absoluten Kräuselanteil
(Restsetzung ii, K-Ansatz); der Monodromie-π lebt relativ als Blattwechsel-Halbverschiebung auf der einfach gelifteten Lichtlinie und berührt die
k581-Schließung (β = 0,5494175) nicht.** Der π-Sprung (k778/k779) und die Kräuselung (K = 2) sind damit zwei unabhängige Prüfaufträge: der eine
relativ (interferometrisch, Paarkanal), der andere absolut (Schließbedingung).

**Anschluss:** Die Halbverschiebung erklärt auch, warum der π-Sprung für den nichtselektiven Port unsichtbar ist (k778 P10/P11) — ein Einzelblatt
sieht den Blattwechsel nicht, nur die Kohärenz beider Blätter. Und sie schärft die Restsetzungs-Bilanz von H354: (iii-a) Drehsinn (k777, unter der
nun präzisierten Annahme), (ii) K = 2-Ansatz (jetzt explizit vom Monodromie-π getrennt), (i-b) Wandeinheit (metrisch, unverändert offen).

## Nachtrag (09.12.2026): Rechnung k782 — die Blatt-Schließung: Eindeutigkeit von k777 P7 überlebt

Skript `k782_blatt_schliessung_eindeutigkeit.py`, Ausgabe `run/k782_out.txt` (sympy/mpmath, 30 Stellen; **nicht blind** — Vorab-Kriterien im Skriptkopf).
k781 P3 machte die Blatt-Bedingung zur physikalischen (der geliftete Kreis läuft zweimal): `8πw/β ≡ 2τ₀ (mod 2π) ⇔ 4πw/β ≡ τ₀ (mod π)` — ein doppelt so
dichtes Gitter (Halbzahl-Gitter in k), das die Basis-Eindeutigkeit von k777 P7 hätte brechen können. Resultat:

| Prüfung | Inhalt | Ergebnis |
|---|---|---|
| P1 Äquivalenz | Blatt-Gitter β = 4w/(n + τ₀/π) exakt; Basis-(w, k) = Blatt-(w, n = 2k); β(w=1, n=8) = 0,5494175090809… symbolisch verifiziert (8π/β − 2τ₀ − 16π = 0 exakt) | erfüllt, exakt |
| P2 Re-Scan | w ∈ 1…10, n ∈ 2…120: **genau ein Treffer** im Fenster [0,54907; 0,54978] — (w = 1, n = 8), der k581/k777-Wert | erfüllt (Eindeutigkeit überlebt) |
| P3 Near-Miss | (w = 8, n = 59): β = 0,549069313976…, **6,86·10⁻⁷ unter der Fenster-Unterkante** — außerhalb, mit vollem Abstand dokumentiert | dokumentiert, kein Treffer |
| P4 Urteil | Kein neuer Treffer durch ungerade n; die Blatt-Bedingung fügt im Fenster nichts hinzu | Eindeutigkeit robust |

**Zwei Folgen:**
1. **Robustheit:** Die k581/k777-Schließung (β = 0,5494175) hängt nicht an der Basis-vs-Blatt-Wahl — sie gilt unter beiden Bedingungen. Die
   Universalitäts-Behauptung von k777 P7 wird durch die k781-Korrektur nicht geschwächt, sondern getragen.
2. **Diskriminator:** Der Near-Miss (w = 8, n = 59) existiert **nur** unter der Blatt-Bedingung (ungerades n = Blattwechsel-Schließung) und liegt
   6,86·10⁻⁷ neben der Fensterkante. Er ist zahlmäßig der Trenner zwischen Basis- und Blatt-Bedingung: fällt die Fenster-Unterkante unter
   0,5490693 (etwa durch eine verschobene m_W-Kante), erscheint ein zweiter Kandidat — dann wäre die Blatt-Schließung von der Basis-Schließung
   unterscheidbar. Solange die Kante steht, ist der Treffer eindeutig.

## Nachtrag (09.12.2026): Rechnung k783 — das Kopien-System im Lift: keine Kopienpaarung, doppelte Verschlingung

Skript `k783_kopien_lift.py`, Ausgabe `run/k783_out.txt` (sympy, exakt; **nicht blind** — Vorab-Kriterien im Skriptkopf). Vier Prüfungen, **alle erfüllt**:

| Prüfung | Inhalt | Ergebnis |
|---|---|---|
| P1 Kopien-Lift | Alle sechs (1,1)-Kopien (k579) haben lk = 1 zum Ring-Kern — ungerade, also liftet **jede Kopie als EIN Kreis** doppelter Länge (Grad 2, Halbverschiebung). Die Monodromie paart **keine** Kopien (zusammenhängendes Urbild); die Paarbildung von k778 (B±) lebt auf Zustandsebene, nicht auf Kopienebene | erfüllt, exakt |
| P2 Scheiben-Lift | Eine Seifert-Scheibe, die K einmal schneidet, liftet als **eine verzweigte Scheibe** (Grad 2, Verzweigung im Schnittpunkt) — exakt über die Randklassen in π₁ des Komplements (Index-2-Untergruppe 2ℤ) | erfüllt, exakt |
| P3 Multiplikativität | lk(Γᵢ, Γⱼ) = 2·lk(γᵢ, γⱼ) = 2 für **alle 15 Paare**; ebenso lk(Γᵢ, K) = 2. Begründung: der eine Basis-Schnittpunkt hat zwei Urbilder; Γᵢ durchläuft beide (Grad 2), Σⱼ enthält beide (surjektiv), keine weiteren | erfüllt, exakt |
| P4 Kriterium-Ebene | Das k579-Hopf-Kriterium (\|lk\| − 1 ≤ 0,180) ist auf dem Basisbild erfüllt (15/15), auf dem Blatt nicht anwendbar (lk = 2) — die Stabilisierung wohnt auf dem Basisbild, liftet nicht als 15/15 | erfüllt, exakt |

**Rollenverteilung (sauber getrennt):** **Basisbild** = Kopien- und Stabilisierungsstruktur (6 Kopien, 15 Paare, Hopf-stabil); **Blatt** = Zustands- und
Phasenstruktur (π-Sprung, B±); **Monodromie** = Halbverschiebung auf beidem, aber ohne Kopienpaarung. Damit ist auch geklärt, warum die k778-Paarbildung
(B± = CC ± AA) nichts mit den k579-Kopien zu tun hat: jene leben auf dem Zustandsraum (Paarraum), diese auf dem Basiskreis-System.

## Nachtrag (09.12.2026): Rechnung k784 — (i-b) Wandeinheit: Gitter aus der Ganghöhe, Tiefe als Schranke

Skript `k784_wandeinheit_gitter.py`, Ausgabe `run/k784_out.txt` (sympy, exakt; **nicht blind** —
Vorab-Kriterien G1–G5 im Skriptkopf; β und Fenster sind Bestand, neu ist nur der Gitter-Ansatz).
Angriff auf die letzte offene H354-Setzung von der Wandseite selbst (Kondensat-Seite, topologie-frei):
die Kräuselung hat Ganghöhe p = 2π/K = π (H283 Teil A, aus K = 2); der Schlauchquerschnitt ist ein
geschlossener Loop **ohne Klebung** (die τ₀-Klebung sitzt an der Ringnaht A–B), das Wandmuster muss
dort in sich übergehen — das legt ein Gitter für r fest; die Tiefe d = ½ ln 3 (H288) ist nicht
verhandelbar und schränkt das Gitter ein.

| Prüfung | Ergebnis |
|---|---|
| P1 Gitter (exakt) | A volle Perioden (Blattwechsel nur auf der Zustandsebene, k783-Rollenverteilung): r = z/2; B halbe Perioden (Spiegelrichtung als Linie): r = z/4; C Monodromie-π additiv am Meridian: r = z/2 − ¼ (ungerade Viertel) |
| P2 Ausschluss (exakt) | ½ < ½ ln 3 ⟺ ln 3 > 1 ⟺ 3 > e: die Tiefe d = 0,5493061443 liegt in der Lücke (½, 1) — **r = ½ ist durch die Tiefe ausgeschlossen** |
| P3 Variante A | kleinster Gitterwert ≥ d: **r = 1**; Schließung k = 4, β = 0,549417509080936 — im Fenster; k782-Anker 8π/β − 2τ₀ − 16π = 0 exakt |
| P4 Varianten B/C | kleinster Wert ¾ → β = 0,5681347 — 0,0184 über der Fensterkante, kein Treffer; Variante C hat bis r = 5 **gar keinen** Fenster-Treffer |
| P5 Scan | Gitter A und B: einziger Treffer (r = 1, k = 4); Gitter C: leer |
| P6 Sensitivität (exakt) | wäre d ≤ ½, fiele der kleinste verträgliche Wert auf r = ½ zurück → β = 0,60967, kein Fenster: **der Treffer hängt exakt an ln 3 > 1**; r = 1 ist der einzige Gitterwert in [d, 1] |
| P7 Blatt-Konsistenz | 4π/β = τ₀ + nπ → n = 8, exakt die k782-Blatt-Zeile — die Wandeinheit ist basis- und blattseitig dieselbe |

**Urteil zu (i-b): trägt teilweise.** Unter Lesart A (das Wandmuster schließt am klebungsfreien
Querschnitt in vollen Ganghöhen; der Blattwechsel ist Zustandsstruktur, kein Musterdefekt — genau die
k783-Rollenverteilung) folgt **w = 1 aus zwei Bestandsdaten**: die Ganghöhe π (K = 2, H283) legt das
Halbzahlen-Gitter fest, die Tiefe ½ ln 3 (H288) stößt r = ½ in die Lücke, und die Minimalitäts-Auswahl
(im Stil von (iii-b): kleinste Lösung im Grundbereich) wählt r = 1. Die Schließbedingung liefert damit
β = 0,5494175 **ohne freies w**. Nicht blind (β und Fenster waren bekannt); die Lesart A selbst bleibt
Annahme (Querschnitt ohne Klebung, Muster ohne Blattwechsel), und die Tiefe-Schranke r ≥ d nutzt die
Lesart „Schlauch = Wandregion" (H352/H348). Die Setzung ist damit von „gesetzt" zu „getragen unter
Lesart A" aufgewertet — ein Wanddaten-Grund-Kandidat für die größte offene Setzung von H354, aber
kein Beweis.

**Anschluss:** Mit (i-b) getragen (teilweise), (ii) durch die Verzweigungslesart (k776/H280) und (iii-a)
durch die Monodromie-Chiralität (k777) hängt die k581-Schließung nicht mehr an drei freien Setzungen,
sondern an drei getragenen Lesarten plus der Auswahl-Minimalität. Verbleibende harte Kerne: die Lesart
A selbst, die Entscheidung Lichtlinie-Monodromie (k779-Probe, H539) und die Wolfram-Gegenproben.

## Nachtrag (09.12.2026, spät): Rechnung k785 — Lesart A abgeleitet (Punkt 103, Runde v5-r49)

Skript `k785_lesart_a_abgeleitet.py`, Ausgabe `run/k785_out.txt` (sympy exakt, mpmath für die
30-Stellen-Anzeige; **nicht blind** — Vorab-Kriterien Q1–Q6 im Skriptkopf, vor der Auswertung
fixiert). Angriff auf den letzten harten Kern von k784: die Lesart A selbst („Querschnitt ohne
Klebung, Muster ohne Blattwechsel") war Annahme geblieben, und B/C waren nur am β-Fenster
verworfen. Neu ist die Ableitung:

| Prüfung | Ergebnis |
|---|---|
| Q1 Meridian-Klasse | Der Querschnittsloop ist Meridian des Verdickungs-Torus um den Ringkern: Scheibe schneidet den Kern genau einmal → Klasse 1, **Blattwechsel je Querschnittsloop** (k781-Kriterium: ungerade → Halbverschiebung) |
| Q2 Monodromie auf der Spiegel | d(±π)·j·d(±π)⁻¹ = −j und k·j·k⁻¹ = −j exakt (k777 P6 Replikation); **chiralitätsunabhängig** (+π und −π geben dasselbe) — die Ableitung hängt nicht an der Vorzeichenwahl der Faserdrehung |
| Q3 Gitter ABGELEITET | Nach einem Loop: Θ = K·2πr + π, Blatt geflippt; dieselbe physikalische Spiegel auf dem geflippten Blatt ist die um π gedrehte (Q2) → Bedingung Θ ≡ π (mod 2π) ⟺ K·2πr ≡ 0 (mod 2π) ⟺ **r ∈ ½ℤ — exakt das A-Gitter, aus dem Bestand gefolgt**. Konsistenz: die reine Crimp-Bilanz ohne Monodromie-Term gibt dasselbe Gitter — A schließt unter beiden Buchhaltungen identisch (das ist die Blattblindheit des Musters selbst) |
| Q4 B ohne Träger | B (r ∈ ¼ℤ, „unorientierte Linie") braucht j ~ −j **bei erhaltenem Blatt**; die Deckgruppe {1, k} enthält kein solches Element (k wirkt per Konjugation UND ist die Blattvertauschung). Auf dem Blatt ist die Orientierung physikalisch (k777: die beiden Sinne sind verschiedene Konfigurationen) — **B strukturell ausgeschlossen, fensterfrei** |
| Q5 C ohne Träger | C verlangt Rückkehr auf dieselbe Blattkonfiguration (Monodromie-π als zu absorbierender geometrischer Winkel) — die Bedingung eines **blatttragenden** Musters. Aber die Mustergrößen sind blattblind (k778 exakt: b_C und p₊ invariant; k783 Rollenverteilung) → **C strukturell ausgeschlossen, fensterfrei** |
| Q6 Anker | r = 1: β = 0,549417509080936 (13 Stellen; 30 Stellen mpmath korrekt gerundet …4768, gegen k784b gesichert), Blatt-Zeile n = 8 exakt — k784 P3/P7 unter dem abgeleiteten Gitter bestätigt |

**Urteil zu Lesart A: abgeleitet.** Das Gitter r ∈ ½ℤ folgt exakt aus Meridian-Klasse 1 (Q1), der
Deck-Identität −j = k·j·k (Q2) und der Blattblindheit des Wandmusters (Q3/Q5); B und C sind nicht
mehr nur fenstermäßig, sondern strukturell ausgeschlossen. Damit ist (i-b) von „getragen unter
Lesart A" zu **„getragen"** aufgewertet: w = 1 folgt aus zwei Bestandsdaten (Ganghöhe π, H283;
Tiefe ½ ln 3, H288) plus der Minimalitäts-Auswahl. Rest-Annahmen nur noch die dokumentierten
Bestandspositionen: „Spiegelrichtung = Faserphase" (k777, in der Wandalgebra seit k776 P4),
„Schlauch = Wandregion" (H352/H348), I1/I2 (k778) — **keine neue Annahme** gegenüber dem Stand
nach k784; die freie Lesart ist aus dem Ableitungsweg heraus. Kein Beweis der Setzung selbst
(die H354-Setzung ruht nun auf getragenen Lesarten plus Minimalität), aber der harte Kern
„Lesart A" ist abgearbeitet.

Verbleibende harte Kerne nach k785: die Entscheidung Lichtlinie-Monodromie (k779-Probe,
interferometrisch, H539) und die Wolfram-Gegenproben (Engine-Aktivierung steht aus).

## Nachtrag (09.12.2026, spät): Rechnung k786 — Naht-Klasse abgeleitet, A2 entfällt (Punkt 104, Runde v5-r50)

Skript `k786_naht_klasse_abgeleitet.py`, Ausgabe `run/k786_out.txt` (sympy exakt + Niven;
**nicht blind** — Vorab-Kriterien P1–P6 im Skriptkopf). Nach k785 war A2 („der Querschnittsloop
ist klebungsfrei; die τ₀-Klebung sitzt an der Ringnaht A–B") die letzte unersetzte Annahme der
Wandkette. Neu ist die Ableitung aus dem Bestand selbst:

| Prüfung | Ergebnis |
|---|---|
| P1 Exakter Wert | 2·cos(2a) = −14/11 exakt, a = arctan(3/√2) (sympy) |
| P2 Irrationalität | Niven (Literatureingabe): rationale 2·cos-Werte bei rationalem θ/π nur aus {−2,−1,0,1,2}; −14/11 nicht darin → **a/π irrational**, also τ₀/π = −2a/π irrational, τ₀/(2π) irrational |
| P3 Sprung-Homomorphismus | J((x,y)) = αx + βy (netto τ₀-Sprünge je Umlauf); Bestand: J((1,1)) = 1 (EIN τ₀, k777 P7) und J(μ) = 0 (τ₀-freies meridionales Glied, k784/k785) → **α = 1, β = 0 exakt**: der Sprung ist die longitudinale Windung, die Naht orthogonal zum Meridian — Klasse (0,±1) |
| P4 Alternativen exakt ausgeschlossen | (i) β ≠ 0: verschobenes Gitter r = z/2 − β·τ₀/(4π); r = 1 darauf ⟺ τ₀/π rational — **Widerspruch zu P2**: für alle β ≠ 0 fällt r = 1 aus dem Gitter, der Anker 8π/β − 2τ₀ − 16π = 0 scheitert. (ii) J ≡ 0 („keine wirksame Klebung"): τ₀ müsste in 2πℤ absorbierbar sein — τ₀/(2π) irrational (P2) — **Widerspruch zum Bestand** |
| P5 Konsistenz | Naht = Meridian: ⟨(1,1), Naht⟩ = 1 (EIN τ₀ ✓) und ⟨μ, Naht⟩ = 0 (τ₀-frei ✓) — beide Bestands-Schließungen zugleich getragen. Buchführung: für (w,1) mit w > 1 wären es w Sprünge; die w > 1-Zeilen von k777 P7 sind Diagnostik (Hopf-Kriterium \|lk\| = 1 beschränkt auf w = 1) |
| P6 Anker | β(r=1,k=4) = 0,549417509080936, Anker-Identität exakt 0, Blatt-Zeile n = 8 exakt, 30 Stellen …4768 (mpmath, gegen k784b gesichert) |

**Urteil zu A2: abgeleitet.** Die Ringnaht A–B ist ein **Meridian der Wand** — die einzige
Naht-Klasse, mit der beide Bestands-Schließungen (einmal τ₀ longitudinal; τ₀-frei meridional)
zugleich bestehen. Jede Alternative scheitert nicht am Fenster, sondern **exakt
zahlentheoretisch** (Niven über den exakten Wert −14/11). A2 („Querschnitt ohne Klebung") ist
damit von der Annahmenliste der Wandkette **gestrichen**: die k785-Ableitung des A-Gitters steht
jetzt ohne eigenen A2-Eingang. Rest-Annahmen der Wandkette nur noch die dokumentierten
Bestandspositionen: „Spiegelrichtung = Faserphase" (k777), „Schlauch = Wandregion"
(H352/H348), I1/I2 (k778; I2 durch k776 P2 getragen, I1 als Benennung).

Die Wandkette (i-b) ruht damit komplett auf abgeleiteten Stücken plus Bestandspositionen:
Ganghöhe π (H283) → Gitter r ∈ ½ℤ (k785, aus Deck-Algebra) → Naht-Klasse Meridian (k786, aus
Schnittform + Niven) → Tiefe ½ ln 3 (H288) stößt r = ½ aus → r = 1 → β = 0,549417509080936,
Blatt-Zeile n = 8. Verbleibende harte Kerne unverändert: Lichtlinie-Monodromie-Entscheidung
(k779-Probe, interferometrisch) und die Wolfram-Gegenproben.

## Nachtrag (09.12.2026, spät): Rechnung k787 — das letzte Bit (Punkt 105, Runde v5-r51)

Skript `k787_letztes_bit.py`, Ausgabe `run/k787_out.txt` (sympy exakt + mpmath; **nicht blind** —
Vorab-Kriterien P1–P5 im Skriptkopf). Nach k785/k786 standen als Rest-Annahmen der Wandkette
„Spiegelrichtung = Faserphase" (k777), „Schlauch = Wandregion" (H352/H348) und I1/I2 (k778) aus.
k787 zerlegt die erste und vermisst den echten Rest:

| Prüfung | Ergebnis |
|---|---|
| P1 Operator-Identität | Ad_d(θ) ist DER Dreh-Operator der (j,k)-Ebene: Ad_d(θ)·j = cos θ·j + sin θ·k, Ad_d(θ)·k = −sin θ·j + cos θ·k (symbolisch für allgemeines θ; die Phase dreht j Richtung k). Kräuselung (Ad_d(K·ℓ), H276/H280) und Monodromie (Ad_d(π), k777 P6) sind **dieselbe Operator-Familie** — der Identifikations-Kern von „Spiegelrichtung = Faserphase" ist Wandalgebra-Eigenschaft, keine selbstständige Annahme |
| P2 Konjugierte Buchhaltung | Die Spiegel-Konstruktion (entgegengesetzte Sektorfolge, τ₀⁻ = −τ₀) erfüllt **alle diskreten Identitäten exakt**: Schließung, Blatt-Zeile n = 2k = 8, Anker 8π/β⁻ − 2τ₀⁻ − 16π = 0 — das Bit (Sektorfolge = Klebungs-Orientierung) ist **unsichtbar für die diskrete Maschine** |
| P3 Fenster-Entscheidung | β⁺(k=4) = 0,549417509080936… (im m_W-Fenster, 30 Stellen …4768); β⁻(k=4) = 0,458738627850603… — **der dokumentierte k777-Gegensinn-Wert „0,4587" ist exakt die Klebungs-Konjugation** (4 Stellen). Die konjugierte Familie trifft das Fenster für **kein** k: nötig wäre k + a/π ∈ [3,6378; 3,6425] (Breite 0,0047), a/π = 0,3597811… — kein ganzzahliges k. Das Fenster (Bestand) entscheidet das Bit; keine diskrete Identität tut es (P2) |
| P4 Konjugations-Invarianz | Gitter r ∈ ½ℤ, Naht-Klasse (0,±1) (nur das Vorzeichen von J kippt), B/C-Ausschlüsse (Deckgruppe, b_C-Invarianz) — alles invariant: das Bit ist die **letzte freie Wahl** der Wandkette |
| P5 Buchführung | „Spiegelrichtung = Faserphase" **entfällt als selbstständige Annahme**: zerlegt in (a) den getragenen Operator-Kern (P1) und (b) den Sinn — der IST das eine Bit, identisch mit der I1-Face (Blatt/Sektor-Zuordnung) |

**Urteil: die Wandkette ist bis auf ein Bit geschlossen.** Nach k787 hat sie keine freie
kontinuierliche Größe und genau **ein** freies Bit — die Klebungs-Orientierung (Sektorfolge).
Beide Seiten sind exakt gerechnet (β⁺ = 0,549417509080936… im Fenster; β⁻ = 0,458738627850603…,
für kein k im Fenster); alle diskreten Identitäten halten auf beiden Seiten. Das Fenster (Bestand)
entscheidet vorläufig; operativ entscheidbar ist das Bit durch die k779-Probe (H539) — die
kohärenten Paarkanäle lesen genau das Vorzeichen der relativen Phase zwischen den Blättern
(k778 P11). Rest-Bestandspositionen: „Schlauch = Wandregion" (H352/H348), I2 (durch k776 P2
getragen). Verbleibende harte Kerne unverändert: die H539-Entscheidung (interferometrisch) und
die Wolfram-Gegenproben.

## Nachtrag (09.12.2026, spät): Runde v5-r52 — Registrierung des Bits (Punkt 106, H540)

Auf Nutzer-Entscheidung ist das letzte Bit (k787 P5) als Vorhersage **H540** registriert — die erste
Registeränderung der Erkundungsspur (die Spur trug bis r51 bewusst keine H-Nummer). Die
Registrierungsrechnung **k788** (`k788_bit_registrierung.py`, Ausgabe `run/k788_out.txt`; Runden-README
`../../v5_r52_bit_registrierung/README.md`) trennt die beiden Vorhersagen exakt:

- **P1 (exakt):** das End-Gate des vollen Durchgangs ist in **beiden** Familien derselbe Operator
  **X** (nicht nur bis auf globale Phase) — **jedes** Einzeldurchgangs-Protokoll ist bit-blind, auch
  mit π/2-Referenz-Shunt (V1–V6-Verteilungen aller Eingänge exakt identisch; qiskit V7). H539 bleibt
  unberührt — seine Protokolle entscheiden das |π|, nicht den Sinn.
- **P2 (exakt):** der Träger des Bits ist die **B−-Phasengeschichte** φ₋(f) = s·π·f (minimales
  Pfadmodell U_s(f) = |B+⟩⟨B+| + e^{i·s·π·f}|B−⟩⟨B−|, das U(1) = X und den linearen Drehsinn exakt
  erfüllt); für f < 1 unterscheiden sich die Familien **als Operatoren** (B−-Phase ±i, nicht
  global-äquivalent) — das Bit ist nur positionsaufgelöst zugänglich.
- **P3:** Messvorschrift **V8** (Teildurchgang f = ½, Eingang B−, π/2-Phasenreferenz auf dem
  wandfreien Arm): P(wandfrei) = **(1+s)/2** — 0/1-Entscheidung (exakt hergeleitet, qiskit
  bestätigt); **ohne Referenz betragsblind** (½ beidseits — die Phasenreferenz ist notwendiger Teil
  der Vorschrift); Nullmodell V9 unterscheidbar.

**H540 (offen):** gleichsinniger Drehsinn (s = +1, β = 0,549417509080936…); die konjugierte Familie
(τ₀⁻ = −τ₀, β⁻ = 0,458738627850603…, Gegensinn) ist nicht verwirklicht. Vorläufig durch das
m_W-Fenster entschieden (k787 P3); operativ durch V8; vorab e6f506b8 + k788-Commit. Register v5.12.0
unverändert (H540 ist eine Erkundungs-H-Nummer wie H539), Seed-Liste gleich (6/1/8).

## Nachtrag (09.12.2026, spät): Runde v5-r53 — Rückholung der k581-Drehbilanz (Punkt 107)

Skript `k789_k581_rueckholung.py`, Ausgabe `run/k789_out.txt`. Die k581-Drehbilanz
(`../gedankenexperiment_proben_2026_11_26/hopf_schicht_h353/`, 2.12.2026, „nachträglich, nicht als
Befund" — die Formel wurde nach Sicht der Zahl aufgestellt) verlangte drei fehlende Stücke für einen
Test: (i) Einheit „Schlauchradius = Wandeinheit", (ii) dass die Kräuselung längs des Rings läuft,
(iii) die Zahl 4 der vollen Umläufe samt Vorzeichen von 2·arctan(3/√2). **Alle drei sind inzwischen
aus der Wandkette abgeleitet:**

| k581-Stück | Geliefert durch | Status |
|---|---|---|
| (i) Einheit: Schlauchradius = Wandeinheit | k784 (r = 1 aus Ganghöhe π + Tiefe ½ ln 3 + Minimalität; Gitter k785) | geliefert — bedingt durch „Schlauch = Wandregion" (H352/H348, H-Bestand) |
| (ii) Kräuselung längs des Rings | k787 P1 (Kräuselung Ad_d(K·ℓ) und Monodromie Ad_d(π) dieselbe Operator-Familie) | geliefert (Operator-Kern getragen) |
| (iii) Zahl 4 + Vorzeichen | Blatt-Zeile n = 2k = 8 (k782/k784/k785); Vorzeichen = das Bit (k787, H540 registriert in k788) | geliefert (das Bit als EIN Bit) |

**P1 (exakt):** die k581-Gesamtdrehung 4π/β = 8π − 2a und die Wandkette-Anker-Identität
8π/β − 2τ₀ − 16π = 0 (τ₀ = −2a) sind **eine** Gleichung (symbolisch: β = −2π/(a − 4π) in beiden
Formen). **P2:** beide k581-Tabellenwerte sind die beiden Familienwerte — 0.549417509 (9 Stellen,
im m_W-Fenster; relativ zu β_sym +2.17e−05) und 0.4587386 (7 Stellen, die k581-Variante „n = 4,
+2ψ" — die später als Klebungs-Konjugation identifizierte β⁻, k787).

**Status-Korrektheit (P4):** kein blinder Upgrade — das m_W-Fenster ist das 2σ-DATENfenster
(k358-Mapping), die Formel wurde nach Sicht der Zahl formuliert, das Fenster wählt das Bit. H354
bleibt widerlegt für die Linienbahn (0.676; der Treffer „hängt an der Seele" — jetzt abgeleitet: die
Wandkette schließt längs der Wand, nicht entlang der Lichtlinie). Guards H271/H316 gelten weiter;
die k581-Zufallskontrolle (0,95 % Treffer bei zufälligem Einlaufwinkel) bleibt Rauschgrenze — die
Kette ist kein Scan: k = 4 kommt aus der Auswahlregel, r = 1 aus Tiefe + Minimalität.

**Urteil (P5): die k581-Drehbilanz ist die exakte Schließgleichung der Wandkette.** Der geforderte
„Grund" ist als abgeleitete Kette da: β hängt nicht mehr an drei freien Stücken, sondern an
Ganghöhe π (H283), Tiefe ½ ln 3 (H288), Minimalität, Blatt-Zeile, Operator-Kern und EINEM Bit
(H540).

## Nachtrag (10.12.2026, spät): Rechnung k790 — „Schlauch = Wandregion" zerlegt: Träger getragen, Einheit abgeleitet, Meridianrate ausgewaschen (Punkt 108, Runde v5-r54)

Skript `k790_schlauch_wandregion.py`, Ausgabe `run/k790_out.txt` (sympy exakt + mpmath
dps 60 + Fraction; **nicht blind** — Vorab-Kriterien P1–P5 im Skriptkopf; Diagnostik der
Abhängigkeitsstruktur, keine Zahljagd). Nach k787 war „Schlauch = Wandregion" (H352/H348)
die letzte Struktur-Annahme der Wandkette: k784s Tiefe-Schranke r ≥ d setzt, dass die Tiefe
d (H288) auf DEMSELBEN Schlauch sitzt und in denselben Einheiten misst; k785s Θ-Formel
setzt K_perp = K (die Kräusel variiert um den Schlauch mit derselben Rate wie längs der
Wand). k790 zerlegt die Annahme in drei unabhängige Teile und arbeitet sie einzeln ab:

| Prüfung | Ergebnis |
|---|---|
| P1 Zerlegung (exakt) | Meridian-Schließung Θ = K_perp·2πr + π ≡ π (mod 2π) ⇔ **K_perp·r ∈ ℤ** (symbolisch gelöst); Zuordnung: k784-Tiefe-Schranke ← (SA)+(SB), k785-Θ-Formel ← (SC); die Schließbedingung selbst ist **kein** Teil der Annahme — erzwungene Monodromie-Struktur (Blattwechsel je Meridian-Loop, k785 Q1; gedrehte Spiegel auf dem Flip-Blatt, k785 Q2) |
| P2 (SA) Träger — getragen | Familien-Identität formalisiert (k787 P1): Kräuselung exp(K·ℓ·J) und Monodromie exp(π·J) sind Elemente EINER Einparameter-Gruppe (J = [[0,−1],[1,0]], R(θ)R(φ) = R(θ+φ), R(π)·j = −j exakt); Rang-Signatur (k776 P1: Rang 1 ⇔ AB = 0 — die Wand-Lesart B/A = 0 sitzt auf der Verzweigung); Monodromie-Domäne (Meridian ↦ 1, nicht im Index-2-Kern → trägt Monodromie, Halbverschiebung); Trennung π ≢ τ₀ (dist 0,881) — der einzige Ort mit Monodromie-Anteil der Familie ist die Tubenumgebung des Verzweigungskreises. Die k776-Kandidaten-Lesart „Wand = Verzweigungsumgebung" erhält Operator-Unterstützung; kein Beweis der Identifikation selbst |
| P3 (SB) Einheit — abgeleitet unter (SA) | Dimensionsbuchhaltung aller Kettengrößen (exakt): nur die Dimensionen 1, ℓ, 1/ℓ mit EINER Längeneinheit (1/m); beide Schließgleichungen dimensionslos. Eine Einheits-Abweichung bräuchte eine ZWEITE Länge im Wandsektor — H283 („die Wand hat keine eigene Länge, nur 1/m") + H348 (G/ℓ_P erzeugt keine Wandlänge) schließen sie aus. Mit (SA) ist der Meridian ein Wandpfad → 2πr in 1/m → r in Wandeinheiten |
| P4 (SC) Rate — ausgewaschen (exakt) | (a) K_perp = 0: Bedingung leer → r frei ≥ d → β fit-bar — **die Quantisierung hängt an K_perp ≠ 0**. (b) k ≥ 5 unerreichbar (exakte Schranke k < 4,8543). (c) k = 1, 2 tot (r-Intervall ganz unter d). (d) k = 3, 4: exakte K_perp-Intervalle I(k,z) = [2z/(w₂(k+c)), 2z/(w₁(k+c))] mit Minimalitäts-Filter — **genau sechs schmale Intervalle** (Gesamtbreite 0,0217): k=4 um 1 und 2, k=3 um 1,378 / 2,756 / 4,134 / 5,511; ganzzahlige Punkte genau {1 (I(4,1)), 2 (I(4,2))}; Rationalen-Scan q ≤ 12: genau {1/1, 2/1}; q ≤ 40: 14 weitere (z. B. 51/37 → r = 37/51 = 0,7255, k = 3, β = 0,549568 im Fenster) — bestandsfremd (der Bestand kennt nur die Rate K = 2, H280), Fit-Status |
| P5 Anker + Bilanz | BEIDE ganzzahligen Raten liefern exakt denselben Ausgang: r = 1, k = 4, β = 0,549417509080936… (30 Stellen …4768, gegen k784b gesichert), Blatt-Zeile n = 8, Anker 8π/β − 2τ₀ − 16π = 0 exakt; konjugierte Familie kein Fenstermitglied für K_perp ∈ {1,2}, k = 1…30 (k787 P3 konsistent); rel. zu β_sym +2,168·10⁻⁵ |

**Urteil: „Schlauch = Wandregion" ist als geschlossene Annahme abgelöst.** Die Wandkette
hängt nicht mehr an einer geometrischen Identitäts-Annahme, sondern an: erzwungener
Monodromie-Struktur (Meridian-Schließung), einer **minimalen Varianz-Bedingung** (K_perp ≠ 0 —
ohne sie keine Quantisierung, P4a), der ausgewaschenen Rate (ganzzahlig → {1, 2},
**ausgangsinvariant**; nicht-ganzzahlig bestandsfremd), der Träger-Lesart (getragen, P2)
und dem Bit (H540). Die k785-Isotropie K_perp = K = 2 war gesetzt — k790 misst sie: ihr
Wert berührt den Ausgang unter ganzzahligen Raten nicht. Präziseste Form des Rests: „das
Wandmuster variiert um den Meridian überhaupt" (K_perp ≠ 0) mit bestandsartiger Rate
∈ {1, 2}.

Grenzen: (SA) bleibt Lesart (getragen, nicht bewiesen); die nicht-ganzzahligen Raten der
sechs Intervalle sind nicht ausgeschlossen, sondern nur als bestandsfremd markiert — eine
unabhängige Bestimmung der Meridianrate (oder von r direkt, z. B. interferometrisch über
die k779-Probe-Familie) würde die Kette endgültig schließen; Wolfram-Gegenprobe steht aus
(NACHHOL_WOLFRAM, k790 ergänzt).

## Nachtrag (10.12.2026, spät): Runde v5-r55 — Rechnung k791 — Die Faserphasen-Alternative für die Meridianrate: die Hintergrund-Hopfphase kann K_perp nicht tragen (Punkt 109)

Skript `k791_faserphase_meridianrate.py`, Ausgabe `run/k791_out.txt` (sympy exakt +
mpmath dps 80 + Fraction; **nicht blind** — Vorab-Kriterien P0–P5 im Skriptkopf).
Anschluss an k790 P2/k787 P1: k790 hat die Meridianrate als wand-intern behandelt (SC)
und den Träger als Schlauch getragen (SA) — offen blieb die Alternative, ob die Phase in
der Meridian-Schließung aus der **Hintergrund-Faserphase** stammen könnte (Hopf-Verbindung
der Faserung S³ → S²), sodass K_perp Bündelgeometrie wäre statt Wandgröße und die
k790-Rest-Annahme „K_perp ≠ 0 (minimal)“ einen zweiten, nicht-wand-internen Kandidaten
bekäme. Modellanker aus dem Bestand: Ringkern = Faser über ∞ (k780 P1: Kern + Lichtlinie
= Hopf-Link), Schicht |z₂| = sin χ mit **sin χ = β** (h354 (i-a) hergeleitet; h353-Bilanz
„Weg der offenen Wahl: β_sym → Hopf-Schicht χ (sin χ = β)“), Monodromie π wand-eigen
(k777 P6, k785 Q1) — eine Hintergrundphase käme additiv zur Schließung hinzu.

| Prüfung | Ergebnis |
|---|---|
| P1 Holonomie hergeleitet (exakt) | Basisbild des Meridians = Breitenkreis mit Öffnungswinkel 2χ (\|h\| = cot χ, tan(θ₀/2) = tan χ); Meridian-Scheibe → Kugelkappe um ∞ vom Grad 1, Ω = 2π(1−cos 2χ) = 4π sin²χ; Holonomie-Phase = Kappenfluss (Stokes, dA = h*F global): **Θ_H = 2π·sin²χ** (Euler-1-Normierung ∫_{S²}F = 2π; Normierung ×2: 4π·sin²χ) — **die Formel ist neu** (nicht Bestand); beide Normierungen werden getragen |
| P2 Dokumentierter Ausgang | sin χ = β⁺ → Θ_H = 2π·β² = **1,896640 rad** — weder kongruent 0 noch π (mod 2π; Abstände 1,897 / 1,245; Norm. 2: 2,490 / 0,652), auch nicht τ₀ (Abstand 2,126); die gekoppelte Schließung K_perp·r + β² ∈ ℤ verletzt der Ausgang für **beide** Bestandsraten um 0,3019 |
| P3 Reine Hintergrund-Schließung (exakt, Fraction) | Θ_H ≡ 0 ⇔ β ∈ {0, 1}; Θ_H ≡ π ⇔ sin²χ = ½ ⇔ β = 1/√2 (**die Auswahlgrenze**, h354 (iii-b) — der einzige Degenerationspunkt mit dem Blattwechsel, 0,157 über dem Fenster); Norm. 2 zusätzlich β ∈ {½, √3/2}; exakt [w₁², w₂²] = [0,30148; 0,30226] enthält keinen Kandidaten → **das Fenster ist unter Hintergrund-Schließung leer** |
| P4 Selbstkonsistente gekoppelte Kette | K_perp·r + β² = z mit β = 2r/(k+c) → β² + (K_perp(k+c)/2)·β − z = 0, β = (−A+√(A²+4z))/2 (symbolisch gelöst); Scan k = 2…60, z = 1…80, K_perp ∈ {1,2}, k790-Filter (Fenster, Tiefe r ≥ d, z-Minimalität r − 1/K_perp < d, k-Minimalität, Grundbereich): **(a) unkoppelte Kontrolle reproduziert exakt (K_perp, k, z, r) = (1,4,1) und (2,4,2), β = 0,549417509080936… (30 Stellen …4768)**; (b) gekoppelt **LEER** — genau ein Roh-Fenstermitglied (K_perp = 2, k = 18, z = 10, β = 0,549753447, Fenster-Margin 2,7·10⁻⁵) scheitert an z-Minimalität UND k-Minimalität (nicht-minimaler Gitterpunkt); (c) Auswahl-Logik (z-minimal je (K_perp, k)): alle tot, engster Fehlschlag K_perp = 1, k = 3, z = 1: β = 0,538141, **0,0109 unterhalb des Fensters** |

**Urteil: Die Faserphasen-Alternative ist widerlegt** (unter Bestand + Fenster). Die
Hintergrund-Hopfphase kann die Meridianrate nicht tragen: am dokumentierten Ausgang
verletzt sie die Schließung eindeutig, und die selbstkonsistente Kopplung lässt keinen
Fenster-Ausgang übrig. Damit wird die bisher implizite Bedingung der Wandkette **explizit
und erzwungen**: „die Hintergrund-Faserphase koppelt nicht an den Meridian“ (sie war
stillschweigend in k785 Q1). Die Meridianrate ist wand-intern — k790 P2 wird verschärft:
nicht nur wird die Struktur auf dem Schlauch getragen, der Hintergrund KANN sie nicht
tragen. Rest-Struktur der Wandkette nach k791: erzwungene Monodromie-Struktur + minimale
Varianz (K_perp ≠ 0) + ausgangsinvariante Rate {1, 2} + **Abkopplung der Hintergrundphase
(jetzt explizit + erzwungen)** + Träger-Lesart + Bit H540.

Grenzen: Die Holonomie-Formel ist mit der Euler-1-Normierung des Hopf-Bündels hergeleitet;
das Urteil ist normalisierungsunabhängig (beide Normierungen geprüft, P2/P3). Die
Abkopplung ist strukturfreundlich paradoxfrei: die Hintergrundphase könnte global
weiterhin existieren — nur ihre Kopplung AN DEN MERIDIAN schließt das Fenster aus (am
Auswahlgrenzen-Punkt β = 1/√2 degeneriert sie mit dem Blattwechsel). Wolfram-Gegenprobe
steht aus (NACHHOL_WOLFRAM, k791 ergänzt).

## Nachtrag (10.12.2026, spät): Runde v5-r56 — Rechnung k792 — Das Hintergrundphasen-Audit der Wand, Teil 2: Längsrichtung (Ring) und Halbquantisierung (Spinor) — die Wand ist in beiden Überlagerungsstrukturen hintergrundfrei (Punkt 110)

Skript `k792_faserphase_laengsrichtung.py`, Ausgabe `run/k792_out.txt` (sympy exakt +
mpmath dps 80; **nicht blind** — Vorab-Kriterien P0–P5 im Skriptkopf). Anschluss an k791:
dort war die Meridian-Richtung des Hintergrundphasen-Angriffs tot (Θ_H = 2π·sin²χ kann
K_perp nicht tragen) — offen blieben die **Längsrichtung** (der Ring selbst, die andere
Grundrichtung der Wand) und die **halbzhahlige Kopplung** (die Wand trägt Spin-½: H280
e^{−θi/2}je^{θi/2}; k781 P1 Halbverschiebung). Strukturanker: der Ringkern ist die Faser
über ∞ (k780 P1: Kern + Lichtlinie = Hopf-Link, z₂ = 0); die **globale** Hopf-Verbindung
α = Im(z̄₁dz₁ + z̄₂dz₂) ist auf ganz S³ glatt (F = ½ sin θ dθ∧dφ, ∫_{S²}F = 2π, Euler +1)
— kein Kappen-/String-Argument nötig. Die L(2,1)-Variante (k780 P3: doppelt verzweigte
Überlagerung des Hopf-Links = L(2,1) = RP³ = SO(3); Grenze: dokumentiert ist S³ nach
k776, L(2,1) ist die offene Variante) ist als freier Quotient S³/{±1} das Chern-2-Bündel.

| Prüfung | Ergebnis |
|---|---|
| P1 Ring trivial + Meridian zweite Route (exakt) | Faser-Holonomie ∮α = 2π ≡ 0 (mod 2π), und n·α ebenso (2πn ≡ 0 für alle n ∈ ℤ): **der Ring ist für ALLE Chern-Normierungen automatisch trivial** — kein Fenster-Input nötig; zweite unabhängige Ableitung der k791-Meridianphase: direkt ∮_C α = 2π cos²χ ≡ ∓2π sin²χ (mod 2π, Identität cos²χ + sin²χ = 1 exakt) — deckungsgleich mit der k791-Kappenfluss-Route; Annulus-Stokes ∮_C α − ∮_Faser α = −2π sin²χ exakt |
| P2 L(2,1)-Phasen (exakt) | Quotientenfaser hat **halbe Länge** (ψ ~ ψ+π) → Ring-Phase = π (nichttrivial); der Meridian liftet doppelt (k781 P1, Bestand: Halbverschiebung) → Meridian-Phase 2·(∓2π sin²χ) = ∓4π sin²χ ≈ 3,7933 rad (weder ≡ 0 noch ≡ π); sin²χ = β² = 0,301860 (Schichtanker h354 (i-a)) |
| P3 Ring-Kopplung (exakt) | additive Schließung K·L + φ_ring ≡ τ₀ (mod 2π) → β = 2/(k + c − φ/2π) → k-Intervall [4,49760; 4,50230] für φ = π (L(2,1)-Skalar **und** S³-Spinor) und [4,24760; 4,25230] für φ = π/2 (L(2,1)-Spinor) — **kein ganzzahliges k** (Margins 0,4976 / 0,2476) → beide Ring-Kopplungen LEER |
| P4 Meridian-Kopplungs-Scans (exakt) | gekoppelte Schließung K_perp·r ± f·sin²χ = z, f ∈ {½, 1, 2}, beide Quadratzweige (symbolisch via sympy verifiziert), K_perp ∈ {1,2}, k = 2…60, z = 1…80, Filter unverändert k790 (Fenster, Tiefe, z-/k-Minimalität, Grundbereich): **alle 6 Varianten LEER**; f=1/σ=+1 reproduziert exakt das k791-P4b-Bild (genau 1 Roh-Fenstermitglied (K=2, k=18, z=10), tot an z-Minimalität) — **Regression bestanden**; f=½: Roh-Treffer (1,18,5) und (2,11,6), tot an z-Minimalität; f=2: (1,20,6) und (2,12,7), tot an z-Minimalität; σ=−1: überall roh leer |

**Urteil: Das 8er-Audit (Struktur × Kopplung × Loop) ist komplett tot.** Die Wandkette ist
in beiden Überlagerungsstrukturen (S³ dokumentiert nach k776; L(2,1) = RP³ als k780-P3-
Variante) und beiden Kopplungsstufen (Skalar, Spinor-½) **hintergrundfrei**: die Ring-
Phase ist strukturtrivial (Faser!) oder stirbt am Fenster, die Meridian-Phase stirbt am
Fenster (k791) bzw. in allen halbzhahligen/verdoppelten Varianten. Die Schließungen
(Θ ≡ π am Meridian, K·L ≡ τ₀ längs des Rings) sind **rein wand-intern** — die k791-
Abkopplung gilt jetzt in allen 8 Kombinationen. Korollar: die (1,1)-Kurve (Lichtlinie,
h352) kombiniert beide Grundphasen — ihre Hintergrundanteile sind durch dieselben
Ausschlüsse gedeckt. Rest-Struktur unverändert (k791-Stand): erzwungene Monodromie-
Struktur + minimale Varianz (K_perp ≠ 0) + ausgangsinvariante Rate {1, 2} + Abkopplung
der Hintergrundphase (jetzt vollständig: beide Loops, beide Kopplungen, beide Strukturen)
+ Träger-Lesart + Bit H540.

Grenzen: L(2,1) ist die offene k780-Variante, nicht die dokumentierte Struktur; die
Spinor-Halbphasen sind unter der natürlichen ½-Kopplung gerechnet (die einzige weitere
natürliche Stufe neben der ganzzahligen); Wolfram-Gegenprobe steht aus (NACHHOL_WOLFRAM,
k792 ergänzt).

## Nachtrag (10.12.2026, spät): Runde v5-r57 — Rechnung k793 — Der K-Scan: die Ringrate K = 2 als minimale tragfähige Rate — H280/H283 von der Setzung zur Folgerung (Punkt 111)

Skript `k793_rate_k_scan.py`, Ausgabe `run/k793_out.txt` (sympy exakt + mpmath dps 80;
**nicht blind** — Vorab-Kriterien P0–P5 im Skriptkopf). Anschluss an k790: dort wurde die
Meridianrate K_perp freigegeben (die k785-Isotropie war gesetzt, Ergebnis {1, 2}
ausgangsinvariant), aber die **Ringrate K = 2 blieb fest** — sie steckt in den k790-Intervallen
als Faktor 2 im Zähler (I(k,z) = [2z/(w₂(k+c)), 2z/(w₁(k+c))]). Frage: Was passiert, wenn
die Ringrate K selbst ganzzahlig frei wird — ist K = 2 eine Setzung oder die **minimale
tragfähige** Rate?

| Prüfung | Ergebnis |
|---|---|
| P0 Kontrollen + Irrationalitäts-Lemma | β⁺ = 2/(4+c) 30 Stellen …4768; die k790-Ausgänge (1,4,1)/(2,4,2) ausgangsinvariant; **NEU exakt: c = τ₀/2π ∉ ℚ** — cos(τ₀) = cos(2·arctan(3/√2)) = −7/11 (sympy-exakt); wäre τ₀/π ∈ ℚ, dann wäre 2cos(τ₀) = −14/11 als 2cos(2πq) = ζ + ζ⁻¹ algebraisch ganz, als rationale Zahl also eine ganze Zahl — Widerspruch |
| P1 K-verallgemeinerte Kette (exakt) | die Gittertiefe r = 1 ist K_perp-seitig verankert (für jede ganze Rate K_perp ist die minimale tragfähige Tiefe r = 1 — K-unabhängig); Schicht-Anker h354 (i-a): r = βR, r = 1 → L = 2π/β; Ring-Schließung k581: K·L = 2πk + τ₀ → **β = K/(k+c)** — die k784-Beziehung β = 2r/(k+c) ist der Spezialfall K = 2, r = 1; die Blatt-Zeile gilt K-verallgemeinert exakt n = 2k (Identität) |
| P2 DER K-Scan (exakt) | für k = 1…2000 das Intervall [w₁(k+c), w₂(k+c)] ∩ ℤ: **k = 1, 2, 3 leer** (Intervalle [0.3515, 0.3520], [0.9006, 0.9018], [1.4497, 1.4515]); **k = 4: genau {2}** (Intervall [1.998735, 2.001320], Margins 1.27·10⁻³ / 1.32·10⁻³ — exakt, da die Endpunkte irrational sind (P0) und die Margins ≫ dps-80-Fehler); kein weiterer Treffer für k ≤ 20; erster Re-Treffer (K, k) = (41, 75), β = 0.549302 — 1418 Treffer bis k = 2000, dicht erst ab Fensterbreite ~1 (k ≳ 1408); **das minimale Fenster-k mit ganzzahliger Rate ist k = 4, und K = 2 ist dabei eindeutig** — das dokumentierte Ausgang; Parallel ohne K-Ganzzahligkeit: kontinuierliches Intervall [1.9987, 2.0013] ∋ 2 (Fit-Status wie k790) |
| P3 K_perp beim hergeleiteten k = 4 | z-Minimalität bei r = 1: 1 − 1/K_perp < d ⟺ K_perp ≤ 2.219 → **{1, 2}** (k790 reproduziert, jetzt ohne freies k); die Richtungsfrage (eine Rate vs. zwei — H280 spricht von einer) bleibt offene Lesart |

**Urteil: K = 2 ist die minimale tragfähige ganzzahlige Ringrate.** K = 1 ist strukturell tot
(kein ganzzahliges k im Fenster); k = 4 ist das minimale Fenster-k mit ganzzahliger Rate,
und K = 2 ist dabei eindeutig. Mit K = 2 folgt **H283 (Ganghöhe π = 2π/K) mit** — die beiden
Setzungen waren dieselbe Zahl doppelt gezählt. Die H280/H283-Setzungen werden zur
**Folgerung** — modulo (i) der Ganzzahligkeits-Lesart der Rate, (ii) des Minimalitäts-
prinzips, das die Kette bereits trägt (z-Minimalität, k-Minimalität, minimale Varianz).
Das Minimalitätsprinzip ist damit die tragende Auswahlachse der ganzen Wandkette. Rest-
Struktur (verkürzt gegen k792): Monodromie-Struktur (erzwungen) + minimale Varianz
(erzwungen) + **Rate K = 2 als minimale tragfähige Rate (hergeleitet, k793 — neu)** +
Meridianrate K_perp ∈ {1, 2} (die Richtungsfrage offen) + Abkopplung (erzwungen, k791 +
k792 in allen 8 Kombinationen) + Träger-Lesart (getragen) + Bit H540 (offen).

Grenzen: K ∈ ℤ ist Lesart, nicht hergeleitet (ohne sie dünne kontinuierliche K-Intervalle
je k); die Minimalitäts-Fortsetzung auf K ist ein Prinzip-Schritt; exotische Lösungen
(ab (K, k) = (41, 75)) sind formal lebendig und nur durch Minimalität ausgeschlossen; die
K_perp-Richtungsfrage bleibt offen; Wolfram-Gegenprobe steht aus (NACHHOL_WOLFRAM, k793
ergänzt).

## Nachtrag (10.12.2026, spät): Runde v5-r58 — Rechnung k794 — Die Meridian-Windung als verstecktes ℤ-Bit: Voll-Loop-Blindheit, B±-Pfadmodell des Halb-Meridians, Messvorschrift V10, H542-Vorschlag (Punkt 112)

Skript `k794_meridian_windung.py`, Ausgabe `run/k794_out.txt` (sympy exakt + qiskit 2.6.2,
exakte Zustandsvektoren; **nicht blind** — Vorab-Kriterien P0–P5 im Skriptkopf). Anschluss
an k790/k793: Die Richtungsfrage K_perp ∈ {1, 2} ist offen — k794 fragt, ob K_perp
überhaupt eine **beobachtbare** Größe ist. Alle dokumentierten Wandrelationen leben in
Voll-Loops; dort ist die Crimp-Windung z = K_perp zahlenmäßig leer.

| Prüfung | Ergebnis |
|---|---|
| P1 Voll-Loop-Blindheit (exakt) | alle 6 dokumentierten Relationen (k785 Θ = K_perp·2πr + π; k581/K·L; k784/k793 β; k782 Blatt-Gitter; k781 Lichtlinien-Bilanz; k778/k788 B±-Monodromie) enthalten K_perp nur als K_perp·2πr ≡ 0 (mod 2π); Kernidentität e^{2πiz} = 1 (z ∈ ℤ, sympy-exakt); Konsistenz: U_z(1) = diag(1, −1) für ALLE z (die Monodromie, k778 P8); Nebencheck: U_z(1) in der CC/AA-Basis = X (Blattwechsel) — die Windung ist der Kern der Mod-2π-Reduktion |
| P2 Halb-Meridian-Pfadmodell (exakt, k788-P2-Muster) | minimaler Ansatz U_z(f) = \|B+⟩⟨B+\| + e^{i(π + 2πz)f}\|B−⟩⟨B−\|; f = 1 → diag(1, −1) für alle z (P1 ✓); **f = ½ → U_1(½) = diag(1, −i) vs. U_2(½) = diag(1, +i) — ALS OPERATOREN verschieden** (Globalphasen-Test: λ = 1 aus der ersten Komponente, aber −i ≠ +i); die Windung lebt in den Teildurchgängen |
| P3 Messvorschrift V10 (exakt + qiskit) | die Meridian-V8: Teildurchgang f = ½, Eingang B−, π/2-Phasenreferenz auf dem wandfreien Arm: **P(konstruktiver Port) = (1 + (−1)^z)/2 — K_perp = 1: P = 0; K_perp = 2: P = 1 (0/1-Entscheidung)**; ohne Referenz betragsblind (½ beidseits, exakt); Kreuzcheck V8 (Ring, k788): P = (1+s)/2 reproduziert; qiskit-Simulation (2 Qubits: Pfad ⊗ B±, kontrollierter Wand-Operator, exakte Zustandsvektoren) bestätigt beide Ergebnisse — Simulations-Fallstricke dokumentiert: qiskit verwirft die globale Phase beim control() eines skalaren Gates (Referenz deshalb als Pfad-p-Gate), Bitstrings little-endian (q1q0) |
| P4 Bit-Struktur | H540 (s, Ring-Drehsinn) und z (Meridian-Windung) sind **Geschwister**: beide zahlenmäßig leer in Voll-Loops (sπ ≡ π; 2πz ≡ 0), beide Träger = B−-Phasengeschichten der Teildurchgänge (f = ½: ±i beidseits), beide brauchen positionsaufgelöste Interferometrie mit Phasenreferenz (V8/V10 — dieselbe Messklasse); **H542-Registrierungsvorschlag vorbereitet — Registrierung NUR auf Nutzer-Entscheidung (Präzedenz v5-r52)** |
| P5 Grenzen | Realisierbarkeit des Halb-Meridian-Teildurchgangs = Experimentprogramm (die Simulation prüft die Messvorschrift, nicht die Wand-Physik); Pfadmodell = minimaler Ansatz (wie k788 P2, beide Dokumentationsforderungen erfüllt: Monodromie-Konsistenz + kontinuierliche Crimp-Akkumulation); Wolfram-Gegenprobe steht aus |

**Urteil: K_perp ist eine beobachtbare Größe — aber nur im Halb-Meridian-Teildurchgang.**
In allen Voll-Loop-Observablen ist die Meridian-Windung unsichtbar (exakt); im Teildurchgang
f = ½ unterscheiden sich die Operatoren diag(1, −i) und diag(1, +i) nicht durch eine globale
Phase, und V10 liest sie als 0/1-Entscheidung. Die Richtungsfrage K_perp ∈ {1, 2} ist damit
**entscheidbar formuliert** (Messvorschrift V10), nicht entschieden. Die Wandkette hat mit
H540 und H542(Vorschlag) ein Geschwister-Paar versteckter ℤ-Bits: Der Schlauch trägt zwei
zahlenmäßig leere Windungsgrößen (Ring-Drehsinn s, Meridian-Windung z), die beide nur der
positionsaufgelösten Interferometrie zugänglich sind. Rest-Struktur (gegen k793): Monodromie-
Struktur (erzwungen) + minimale Varianz (erzwungen) + Rate K = 2 (hergeleitet, k793) +
Meridianrate K_perp ∈ {1, 2} (**Beobachtbarkeit geklärt, Richtung offen — V10**) + Abkopplung
(erzwungen, k791 + k792) + Träger-Lesart (getragen) + Bit H540 (offen) + **H542-Vorschlag
(offen, Nutzer-Entscheidung)**.

Grenzen: der Teildurchgang f = ½ eines Meridians ist eine fordernde experimentelle
Prozedur (halber Umlauf um die Meridian-Achse bei offenem Pfad); das Pfadmodell ist
minimal — eine realistische Wanddynamik könnte Zusatzkopplungen haben, die die 0/1-
Schärfe mindern; die Registrierung von H542 ist nicht erfolgt (Nutzer-Entscheidung);
Wolfram-Gegenprobe steht aus (NACHHOL_WOLFRAM, k794 ergänzt).

Registrierung (10.12.2026, am Rundenende): H542 wurde **auf Nutzer-Entscheidung
registriert** (`../../v5_r58_h542_registrierung/README.md`) — die Grenzen oben beschreiben
den Stand vor der Registrierung.

## Nachtrag (10.12.2026, spät): Runde v5-r59 — Rechnung k795 — Das Exoten-Audit: Ring- × Blatt-Schließung gekoppelt — der k793-Erst-Re-Treffer ist blatt-tot, ohne jedes Minimalitätsprinzip (Punkt 113)

Skript `k795_exoten_audit.py`, Ausgabe `run/k795_out.txt` (sympy/Fraction exakt; **nicht
blind** — Vorab-Kriterien P0–P5 im Skriptkopf). Anschluss an k793: Dort war der Befund
„erster Re-Treffer erst (41, 75)“ der Grund, K = 2 als minimal tragfähig zu nehmen — aber
der Scan hatte die dokumentierte **Blatt-Schließung** (k781/k782: ganzzahliges (w, n),
Blatt-Gitter β = 4w/(2k + τ₀/π)) nicht auferlegt. Die Exoten könnten also nur deshalb
leben, weil der Scan die Physik des Blatts ignoriert hat. k795 koppelt beide Schließungen:
**Ring β = K·r/(k+c) UND Blatt β = 4w/(2k + τ₀/π) müssen dieselbe Lösung beschreiben.**

| Prüfung | Ergebnis |
|---|---|
| P0 Kontrollen | β⁺ …4768 (Regression), τ₀/π = 2c, k793-Reproduktion exakt (k ≤ 20 nur (2, 4); erster Re-Treffer (41, 75); 1418 weitere bis k = 2000), k782-Reproduktion ((1, 8) einziger Treffer für w ≤ 10, n ≤ 120), Near-Miss (8, 59) unter der Kante mit 6,86·10⁻⁷ wiederhergestellt |
| P1 Identität w = K·r/2 (exakt, sympy) | Ring β = K·r/(k+c) und Blatt β = 4w/(2k + τ₀/π) mit τ₀/π = 2c aufgelöst nach w: **w = K·r/2**. Korollar: Blatt-Ganzzahligkeit w ∈ ℤ ⟺ **K·r ∈ 2ℤ** — die k782-Physik ist eine harte Nebenbedingung an JEDE gekoppelte Lösung; die Invariante K·r = 2w ist H280s „Rate 2“ = 2·w_min mit w_min = 1 |
| P2 ceil-Familie (exakt) | Tiefe r ≥ d und tragfähig r − 1/K_perp < d ⟺ d·K_perp ≤ z < d·K_perp + 1 ⟺ **z = ⌈d·K_perp⌉** — das Intervall hat die Länge 1: GENAU EIN Kandidat (z, r = z/K_perp) je K_perp; r(1) = r(2) = 1, r(3) = r(6) = 2/3, r(4) = 3/4, monotone Annäherung an d von oben. **NEU: der r < 1-Zweig ist erstmalig scanbar** (k790: K fest; k793: r = 1 fest — beide sahen ihn nicht) |
| P3 Joint-Scan (k ≤ 2000, K_perp ≤ 100) | 708 Blatt-Fenstermitglieder (w, k), 11203 Repräsentanten; **k = 1, 2, 3 LEER**; **k = 4 GENAU 4 Repräsentanten** {(2,1,1,1), (2,2,2,1), (3,3,2,2/3), (3,6,4,2/3)} — alle w = 1, alle β = 2/(4+c) **exakt identisch** (K·r = 2 = 2w); **k = 5…9 LEER**; **erster k ≥ 5-Treffer: (w, k) = (26, 95)** (Hand-Prognose vor dem Lauf bestätigt), 16 Repräsentanten mit w = 26, darunter (52, 1, 1, 1) und (52, 2, 2, 1) — die r = 1-Seite; die Blatt-Dichte wächst mit der Fensterbreite (696 weitere Mitglieder bis k = 2000) |
| P3.g (41, 75) blatt-tot — ohne Minimalität | k = 75 ist KEIN Blatt-Gitter-Mitglied (leere Mitgliederliste). Exakte Begründung: K = 41 prim; K·r = 2w mit r = z/K_perp aus der ceil-Familie erzwingt 41 \| K_perp (ggT(41, 2w) = 1 für 2w ≤ 40), aber die tragfähig-Schranke gibt K_perp < 1/(2w/41 − d) ≤ 27,7 < 41 — Widerspruch. **(41, 75) ist tot in JEDER Repräsentation — k793 brauchte dafür gar kein Minimalitätsprinzip** |
| P4 Achsen-Karte am k = 4 | K-minimal, z-minimal und K_perp-minimal wählen je (2, 1, 1, 1); r-maximal das k790-Paar {(2,1,1,1), (2,2,2,1)}; kein Rivale überlebt irgendeine Achse; die Rivalen (3,3,2,2/3), (3,6,4,2/3) teilen (β, k, n, w) **exakt** mit dem Ausgang — das dokumentierte Ausgang ist der DURCHSCHNITT aller natürlichen Achsen; die Repräsentations-Ebene (K, K_perp, z, r) ist achsenabhängig, die Invariante K·r = 2w nicht |
| P5 Die 1418 k793-Exoten am Blatt-Filter | von 1419 Treffern (r = 1, ohne Blatt-Filter): **711 (50,1 %) blatt-tot** (ungerades K → w = K/2 ∉ ℤ), **708 (49,9 %) filter-lebendig** (gerades K) — diese bleiben **k-minimalitäts-tot** (k > 4 = k_min); erster Blatt-überlebender „Exot“ ist (2, 4) — kein Exot, sondern die eigene k = 4-Lösung; der erste GENUIN NEUE ist **(K, k) = (52, 95)** (die Hand-Tendenz, w = 26) |

**Urteil: H280/H283 folgen modulo (i) der Ganzzahligkeits-Lesart und (ii) k-Minimalität
AUF DEM BLATT-GITTER — K-Minimalität ist kein selbstständiges Prinzip mehr.** Der k793-
Schrecken ((41, 75) als erster Re-Treffer) zerfällt in zwei Hälften: Die eine Hälfte der
Exoten (ungerades K) ist durch die Blatt-Physik allein tot — nicht durch Auswahlogik,
sondern weil w = K/2 keine ganze Zahl sein kann. Die andere Hälfte (gerades K) überlebt
den Blatt-Filter, bleibt aber k-minimalitäts-tot: Das erste Blatt-Mitglied nach k = 4 ist
(26, 95), und alle Blatt-Mitglieder mit k > 4 verlieren gegen die k-Minimalität. Die
Wandkette nach k795: Monodromie-Struktur (erzwungen) + minimale Varianz K_perp ≠ 0
(erzwungen) + **Rate K·r = 2w (hergeleitet — Ring- × Blatt-Kopplung, die Blatt-Ganzzahligkeit
als Nebendingung an jede Lösung)** + **k-Minimalität auf dem Blatt-Gitter (Auswahlachse —
liefert k = 4, w = 1, β = 2/(4+c) eindeutig)** + Meridianrate K_perp ∈ {1, 2} (Richtung
offen, V10) + Abkopplung (erzwungen, k791 + k792) + Träger-Lesart (getragen) + H540 offen.

Grenzen: der Joint-Scan cappt K_perp ≤ 100 (die ceil-Familie ist für alle K_perp bewiesen,
der Scan nur bis 100; das erste Blatt-Mitglied (26, 95) hat K_perp ≤ 6 — der Cap schneidet
nichts vor k = 95 ab); die K ∈ ℤ-Lesart des Rings ist Lesart geblieben (k793); das
Minimalitätsprinzip ist als k-Minimalität auf dem Blatt-Gitter präzisiert, aber nicht
aus dem Bestand gefolgt; Wolfram-Gegenprobe steht aus (NACHHOL_WOLFRAM, k795 ergänzt).

## Abschluss der Topologie-Teilfrage (10.12.2026, Autor-Entscheidung): Ja — Topologie hilft; die Spur schließt, OP1 bleibt offen

Der Auftrag dieser Spur (09.12.2026, nach dem Abschluss der Oszillator-Klasse k771–k775)
lautete: „prüfe bitte ob wir evtl. mit topologie weiter kommen könnten“ — eine Ja/Nein-Frage
an ein Werkzeug. Mit dem Stand nach k776–k795 (20 Rechnungen) ist sie abschließend
beantwortbar. **Auf Entscheidung des Autors (10.12.2026) wird die Teilfrage geschlossen —
ausdrücklich NICHT OP1** (Präzedenz H542: solche Akte bleiben Nutzer-Entscheidung).

**Urteil: Ja, Topologie hilft — getragen, mit präziser Grenze.** Die drei gesetzten Eingaben
der k581-Schließung (Bestandsaufnahme: „sie scheitert bislang an drei gesetzten Eingaben“)
sind alle bearbeitet:

- **(i-b) Wandeinheit** — von „gesetzt“ zu **„getragen unter Lesart A“** (k784): die
  Ganghöhe p = 2π/K = π legt das Gitter, die Tiefe d = ½ ln 3 stößt r = ½ aus (exakt:
  ½ < ½ ln 3 ⟺ 3 > e); kleinster verträglicher Wert r = 1 → Schließung k = 4,
  β = 2/(4+c) exakt. Lesart A (volle Perioden ohne Blattwechsel) bleibt Annahme.
- **(ii) K = 2-Ansatz** — von der Setzung zur **Folgerung modulo Ganzzahligkeits-Lesart +
  k-Minimalität auf dem Blatt-Gitter** (k793 + k795): Identität w = K·r/2, Invariante
  K·r = 2w, die Exoten blatt-tot bzw. k-minimalitäts-tot, erstes Blatt-Mitglied (26, 95),
  (41, 75) tot ohne jedes Minimalitätsprinzip.
- **(iii-a) Drehsinn** — vom gesetzten Vorzeichen zum **registrierten, messbaren Bit H540**
  (V8: P = (1+s)/2; Richtung offen, aber die Messvorschrift existiert — „offen“ ist hier
  ein experimenteller, kein struktureller Zustand).

Dazu neu seit der Bestandsaufnahme: die Abkopplung der Wand vom Hintergrund ist
**erzwungen** (k791 + k792: Faserphasen-Alternative um 0,3019 verletzt, Fenster unter
Hintergrund-Schließung exakt leer, Wand in allen 8 Kombinationen hintergrundfrei); die
Meridian-Windung ist als zweites verstecktes ℤ-Bit identifiziert und **H542 ist auf
Nutzer-Entscheidung registriert** (k794, V10); die Wandkette trägt eine Rest-Struktur, in
der keine Größe mehr frei steht, die nicht entweder hergeleitet (K·r = 2w), erzwungen
(Monodromie, Abkopplung, K_perp ≠ 0) oder als messbares Bit geführt (H540, H542) ist.

**Die Grenze steht unverändert und gehört ins Urteil: Topologie liefert die Wandraten,
nicht aber η.** Der Schluss des ersten Satzes der Bestandsaufnahme — „nicht aber η“ — ist
nach 20 Rechnungen genau so wahr: η = 0,6175 wird von keiner topologischen Bedingung
berührt. Die Stelle (die konstruktive Herkunft des Verhältnisses) ist genau der Teil von
OP1, den Topologie nicht abdeckt.

**Warum OP1 offen bleibt (Guards):** (1) **die Stelle ist nicht gebaut** — k771–k775 haben
die Oszillator-Klasse fünffach widerlegt und zwei scharfe Alternativen benannt ((α) die
ω(η)-Kinematik selbst als Setzung, (β) die Wand u² = 0 als Bedingung statt Moden-Tripel);
der konstruktive Nachfolger fehlt; (2) **die Wolfram-Gegenproben k771–k795 stehen aus** —
bis dahin ist kein Urteil dieser Spur endgültig (Wunsch des Autors,
`../op_stelle_aufbau_2026_12_09/NACHHOL_WOLFRAM.md`); (3) in der Wandkette: K_perp-Richtung
{1, 2} ist entscheidbar (V10), aber nicht entschieden; H540 ist offen; die K ∈ ℤ-Lesart
steht; das Minimalitätsprinzip ist präzisiert, aber nicht aus dem Bestand gefolgt.

**Nächste Runde v5-r60:** Aufbau der Stelle (η = 0,6175); State in
`../op_stelle_aufbau_2026_12_09/`.

## Ehrliche Buchführung

- **Topologie-Teilfrage geschlossen** (10.12.2026, Autor-Entscheidung, Urteil im Abschnitt
  oben): „Kann Topologie weiterhelfen?“ = **ja, getragen, mit der Grenze „kein η“** — die
  Spur k776–k795 schließt; **OP1 bleibt offen** (Stelle nicht gebaut, Wolfram k771–k795
  ausstehend, K_perp-Richtung und H540 offen).
- Erkundung mit exaktischen Strukturprüfungen (k776–k778, k780–k788, sympy; k788 zusätzlich qiskit mit vor dem Lauf fixierten Prognosen V7–V9), dem blinden Simulationstest k779 (qiskit, Vorab-Prognosen V1–V6 alle
  exakt bestätigt, Nullmodell unterscheidbar) und dem nachgerechneten Hopf-Band-Fall (k780: Hopf-Link-Verzweigung ⇒ L(2,1) = RP³ = SO(3));
  keine H-Nummer; keine Vorhersage berührt; OP1 bis OP5, C5, C6/T2 offen; Register v5.12.0 unverändert.
- Der H354/k581-Treffer (β = 0,5494175) ist hier als **Strukturbeleg** zitiert, nicht als Befund — die Auswahlregel wurde nach Sicht der Zahl
  formuliert; H271/H316 (Nähe von ½ ln 3 folgt nicht aus der Zählregel) gelten weiter.
- Punkt 3 des Nachtrags ist ein **Kandidat** für einen Grund der u² = 0-Setzung: Die Verzweigungs-Rolle erklärt die Setzung strukturell, aber der
  Schritt „diese Wand ist die Verzweigung einer Überlagerung“ ist selbst noch eine Lesart des Wandaufbaus, nicht aus dem Bestand gefolgt.
- Wolfram-Gegenproben: **abgeschlossen am 10.12.2026** (PR #899) — k771–k797 und k775b stehen
  in der Nachhol-Liste mit Skripten und Rohdaten; k775b/k776/k778/k780 als sympy- und **k784/k787/k790 zusätzlich als mpmath-Zweitimplementierung**
  (k784b, 12 Kontrollen; k787b, 11 Kontrollen C0–C10: Operator-Identität numerisch über 206 Winkel mit Abweichung < 10⁻⁴⁵ auf handgeschriebener
  2×2-Matrixarithmetik, Anker/Blatt-Zeile exakt auf beiden Seiten, positive Familie genau k = 4, konjugierte Familie kein k in −1000…1000 mit
  exaktem Fraction-Strukturargument, β⁻ deckt sich zu 4 Stellen mit dem k777-Gegensinn-Wert 0,4587 — kein sympy-Aufruf; k790b, 13 Kontrollen C0–C12:
  alle sechs K_perp-Intervalle 9-stellig k790-konsistent, ganzzahlige Membership {1, 2} mit bewiesener rationaler Einschließung von c — Breite exakt
  2e−150, Endpunkte monoton in c, Margins > 1e−6 —, Scans q ≤ 12 genau {1/1, 2/1} und q ≤ 40 genau 16 Überlebende (erste sechs Extra stringgleich k790),
  k ≤ 4 direkt ohne Schrankenformel, Anker bis 1e−90, β⁺ 30 Stellen …4768 stringgleich — kein sympy) geliefert — nicht als die
  AGENTS.md-vorgesehene Wolfram-Gegenprobe; die Engine-Aktivierung steht aus
  (Container + Lizenz-Volume bereit, IPv6-Problem behoben). Nebenbefund k784b C11: sympy `N(,30)` rundete die 30. Stelle von β um 1 zu hoch (…769 statt
  …768; korrekt nach mpmath dps=100 und sympy N(,60)) — Anzeigeartefakt, dokumentierte 13 Stellen unberührt. Forensik k784c (`k784c_bankers_forensik.py` + `run/k784c_out.txt`, Anlass: Nutzerfrage „rettet bankers rounding?"): **kein Tie-Fall** — der gespeicherte 103-Bit-Float trägt exakt …4768**50203**… (wahr …4768**4908**…): die Binärquantisierung (+1,1·10⁻³²) schob den wahren Rest (0,9·10⁻³² unter dem Tie) knapp über die Grenze; deshalb drucken alle Nearest-Regeln …4769 (half-up, half-even/bankers, sogar half-down), nur Abschneiden täte es — **die Rundungsregel ist nicht der Hebel, Schutzstellen sind es** (N(,31…33) liefern die korrekt gerundeten Ziffern; n = 31 endet …47685, korrekt, weil die wahre Ziffer 32 = 9 aufrundet). Sweep 4 Konstanten × n = 18…35: genau 2 Abweichungen, bankers rettet **0 von 2** (β n = 30; a/π n = 21 — zweiter Fund derselben Klasse: …258934 statt …258933; nur die jeweils letzte Stelle, kein Bestandswert berührt). numpy aussortiert: `np.round` ist bereits half-even, float64 trägt 16 Stellen, longdouble zeigt ab Stelle 17 Rauschen (…5090809361**172717**). k787b fand außerdem im k787-Dateikopf ein
  veraltetes Reststück des korrigierten Signfehlers („cos·j − sin·k" in den Vorab-Kriterien; der Code assertioniert die richtige +sin-Version) — als
  KORREKTUR im k787-Kopf vermerkt, keine Rechenabweichung.
- Nächste freie Nummern ab H543, k796, Punkt 114; **H542 registriert** (auf Nutzer-Entscheidung, Runde v5-r58, Punkt 112, `../../v5_r58_h542_registrierung/README.md`); **H540 registriert** (Runde v5-r52, Punkt 106, `../../v5_r52_bit_registrierung/README.md`); k789 = Punkt 107 (Rückholung der k581-Drehbilanz, Runde v5-r53); k790 = Punkt 108 (Zerlegung von „Schlauch = Wandregion": Träger getragen, Einheit abgeleitet, Meridianrate auf {1, 2} + sechs dünne Intervalle ausgewaschen, Ausgang invariant — Runde v5-r54); k791 = Punkt 109 (Faserphasen-Alternative für die Meridianrate widerlegt: Θ_H = 2π·sin²χ hergeleitet, Ausgang verletzt die Kopplung um 0,3019, Fenster unter Hintergrund-Schließung exakt leer, gekoppelte Kette leer, Abkopplung erzwungen — Runde v5-r55); k792 = Punkt 110 (Hintergrundphasen-Audit Teil 2: Ring automatisch trivial (Faser!), L(2,1)- und Spinor-Varianten am Fenster tot, Wand hintergrundfrei in allen 8 Kombinationen — Runde v5-r56); k793 = Punkt 111 (Der K-Scan: Ringrate K ganzzahlig frei — β = K/(k+c) neu, k = 1, 2, 3 ohne ganzzahliges K, k = 4 erzwingt K = 2 eindeutig (Margins ~1,3·10⁻³, exakt dank c ∉ ℚ — Irrationalitäts-Lemma neu), K = 1 strukturell tot, erster Re-Treffer erst (41, 75); K = 2 = die minimale tragfähige Rate, H280/H283 von der Setzung zur Folgerung modulo Ganzzahligkeits-Lesart + Minimalitätsprinzip — Runde v5-r57); k794 = Punkt 112 (Die Meridian-Windung als verstecktes ℤ-Bit: Voll-Loop-Blindheit exakt — alle 6 dokumentierten Relationen z-blind (K_perp nur als 2πz ≡ 0 (mod 2π), e^{2πiz} = 1), Monodromie-Konsistenz U_z(1) = diag(1, −1) für beide z, CC/AA-Form = X; Halb-Meridian-Pfadmodell U_z(f) = diag(1, e^{i(π+2πz)f}) auf B± — f = ½: diag(1, −i) vs. diag(1, +i), nicht globalphasen-äquivalent (λ = 1, −i ≠ +i); Messvorschrift V10 (die Meridian-V8): Teildurchgang f = ½, Eingang B−, π/2-Referenz auf dem wandfreien Arm — P = (1 + (−1)^z)/2, z = 1: 0, z = 2: 1 (0/1-Entscheidung), ohne Referenz ½ beidseits, V8-Kreuzcheck P = (1+s)/2; qiskit 2.6.2, exakte Zustandsvektoren, bestätigt (Fallstricke dokumentiert: globale Phase beim control() skalare Gates verworfen → Pfad-p-Gate; Bitstrings little-endian q1q0); P4: H540 (s) und z als Geschwister-Bits — beide zahlenmäßig leer in Voll-Loops, beide B−-Teildurchgangs-Phasengeschichten, beide V8/V10-Messklasse — H542-Registrierungsvorschlag vorbereitet, Registrierung auf Nutzer-Entscheidung offen — Runde v5-r58); k795 = Punkt 113 (Das Exoten-Audit: Ring- × Blatt-Schließung gekoppelt — Identität w = K·r/2 exakt (Blatt-Ganzzahligkeit ⟺ K·r ∈ 2ℤ; die Invariante K·r = 2w ist H280s „Rate 2" = 2·w_min), ceil-Familie z = ⌈d·K_perp⌉ — genau ein Kandidat je K_perp, der r < 1-Zweig erstmals scanbar, Joint-Scan k ≤ 2000: k = 1, 2, 3 und 5…9 leer, k = 4 GENAU 4 Repräsentanten alle w = 1 mit β = 2/(4+c) exakt identisch, erstes Blatt-Mitglied nach k = 4: (w, k) = (26, 95) (Hand-Prognose bestätigt), (41, 75) blatt-tot OHNE jedes Minimalitätsprinzip (41 prim → 41 \| K_perp nötig, tragfähig-Schranke K_perp < 27,7 — Widerspruch), die 1418 k793-Exoten: 50,1 % blatt-tot (ungerades K → w = K/2 ∉ ℤ), 49,9 % filter-lebendig aber k-minimalitäts-tot, erster genuin neuer Blatt-überlebender (52, 95); Urteil: H280/H283 modulo Ganzzahligkeits-Lesart + k-Minimalität AUF DEM BLATT-GITTER, K-Minimalität kein selbstständiges Prinzip — Runde v5-r59). Wolfram-Nachhol-Liste (`../op_stelle_aufbau_2026_12_09/NACHHOL_WOLFRAM.md`) offen, um k788, k789, k790, k791, k792, k793, k794 und k795 ergänzt.
