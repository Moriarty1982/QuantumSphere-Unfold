# Vorab-Notiz H625: Gibt es im Modell einen Rand, an dem β von selbst in eine Bilanz kommt?

**Stand:** 22.12.2026, vor der Rechnung festgelegt. Auftrag des Autors vom 22.12.2026 („dann suche so einen rand“, nach H624 und dem
Nachtrag k899c). Nummern: H625, k900 (gegen main a4de2a7 geprüft, keine offenen PRs), Runde voraussichtlich v5-r142.
Modell: Claude Fable 5.2 (Cloud-Thread) für Hypothese, Kriterien und Urteil; Bestandssuche durch einen Subagenten (Sonnet, nur lesend).

**Blindheit (offen gesagt):** teilweise blind. Nicht blind: Teil b1 (Lehrbuch, Cai–Kim mit Entropiefaktor; r06.2 hat G_eff = G/c schon),
Teil b2 für die Form c7 (β² = (γ_L − 1)/(γ_L + 1) ist die Definition von β_sym, `thm:symmetric-frame`, H96), und der Ausgang von Teil a
ist nach der Bestandssuche weitgehend absehbar (die Merkmale wurden aber vor der Auswertung festgelegt, siehe unten). Einige Zahlen von
Teil b3 habe ich beim Entwurf im Kopf überschlagen (x* = β²/c für c1, c3, c4). Blind sind die 48 gemischten Produkte in b4 und die
vollständige Tabelle b3.

## Frage

H624 hat gezeigt: In den Horizontgleichungen der Standardkosmologie kommt β nicht vor, sie können Ω_M = β² nur zufällig treffen.
Gesucht wird ein Rand im Modell selbst, (i) der ein Ort ist, (ii) der wie ein Horizont wirkt, (iii) der eine Bilanz trägt
(Fläche mit Zählung oder Temperatur, Fluss), (iv) an dem β, β² oder γ_L entsteht, ohne eingesetzt zu werden, und (v) der an die
Ausdehnung (a(t), H, Λ) angeschlossen ist. Am besten Kandidaten wird die Bilanz gerechnet.

## Vorwissen geprüft

Suche (Subagent, 22.12.2026) über `notes/research/`, `predictions/`, Seed-Liste, Wiki, Frame-Werkzeug-Matrix, `analysis/OP5_*`,
`sources/research/parts/` mit: Horizont, horizon, Rand, Randbedingung, auslaufend, Einbahn, Wand, Naht, Clausius, G_eff, Immirzi,
S = A/4, dazu die unten genannten Tests.

- **H624 + Nachtrag k899c:** kosmologische Horizonte der Standardlösung, 0 Treffer, auch mit Frame-Übertragung.
- **Wand u² = 0** (H276, H288, H377, H479, H480, H482, H486–H490): Ort längs der Tiefe bzw. in der Wandalgebra, lichtartig; Einbahn nur
  als Uhr-Lesart (H489); gezählt werden die zwei ruhenden Enden je Spin (H482, „Zählung von M an der lichtartigen Wand“ gesetzt). Keine
  Fläche, keine Temperatur, kein Fluss als Bilanz; H480: „kein Horizont einer gekrümmten Raumzeit“. β entsteht dort nicht (½ ln 3 mit
  zwei Setzungen, H486; β = η mit dem Tiefenfluss unvereinbar, H377). **Wandkette** (H539–H566): β₄ = 2/(4 + τ₀/2π) an einem Ring mit
  Naht, k = 4 rückwärts gewählt, 1 Bit; keine Fläche, keine Temperatur, kein Bezug zu a(t).
- **Zählfläche des Zählpostulats** (S2; r63/r64, H519, H528, Moran-Erkundung): wird als Horizont gelesen (Lesart, „beide γ-Werte stammen
  vom selben Horizont mit derselben Fläche A“, S = A/4); welcher Horizont, ist nicht festgelegt. H519: γ_L = σ(Zählpunkt)/σ(eingefroren),
  der eingefrorene Frame ist R, T zählt wie M; M-Gewichte 0,768 : 0,232 mit Δ/Θ = −ln β². H528: S2 am Hubble-Horizont (gesetzt), β danach
  konstant.
- **r06.1/r06.2** (Dorau–Much, Jacobson-Typ): am lokalen Rindler-Horizont gibt Clausius die Einstein-Gleichungen, Λ Integrationskonstante;
  **S = c·A/4 gibt G_eff = G/c**; die zwei Zählungen unterscheiden sich bei gemeinsamem γ um γ_L; ein gemessenes G verlangt, dass jeder
  Frame sein eigenes γ nimmt (dann c = 1).
- **β² als Asymmetrie zweier Zählungen steht schon im Bestand:** `thm:symmetric-frame` β_sym = √((γ_BI − γ_string)/(γ_BI + γ_string)),
  H96, Moran β² = (D − 1)/(D + 1), H615.
- **Lichtpunkt P, Bandrand sin θ* = 1/(4λ), Deckel der Stelle, Höhenlinie H285:** Punkte bzw. Ränder im Parameterraum (H319, H483, H607,
  H614, H605, H559, H599). **Julia-Rand:** Randauslese, Diagnose (H611–H613). **Naht:** I8/H350 (Skala fehlt), H563/H572.
  **de-Sitter-Augenblick t = ½ des OP5-Laufs:** Datenwahl (Punkt 48, H525). **`thm:hawking-triolic`:** β am Schwarzloch-Horizont eingesetzt.
- **H323:** im Zählpostulat ist β eine zeitlose Zahl, Ω_M = β² gilt nur heute (Ausweg a). **H622:** Abfluss über einen kosmologischen
  Horizont nicht gerechnet, auslaufende Randbedingung nicht im Bestand.
- Zurückgestellte Ideen: I3 („jede Rechnung zu Ω_M“) ist berührt und wird in der Ergebnis-Notiz geprüft; I7 (Regel Fluss → Dichte) ebenso.
- Nicht gefunden: ein Rand, an dem β oder γ_L von selbst in eine Fluss- oder Entropiebilanz eingeht; eine Regel, welcher Frame an einem
  kosmologischen Horizont zählt.

## Teil a: Sichtung nach festen Merkmalen

Kandidatenliste (fest): K1 Wand u² = 0 (Wand zu M); K2 Ring der Wandkette; K3 Zählfläche des Zählpostulats, als Horizont gelesen;
K4 lokaler Rindler-Horizont (r06); K5 Lichtpunkt P; K6 Bandrand und Deckel der Stelle; K7 Julia-Rand; K8 Naht; K9 de-Sitter-Augenblick
des OP5-Laufs; K10 kosmologische Horizonte (H624).

Merkmale, je Kandidat mit „hergeleitet/belegt“, „Lesart/gesetzt“ oder „nein“:
M1 Ort (Hyperfläche in Raum, Tiefe oder Zeit, nicht nur Rand im Parameterraum); M2 lichtartig oder Einbahn; M3 trägt eine Bilanz
(Fläche mit Zählung/Entropie oder Temperatur, Fluss); M4 β, β² oder γ_L entsteht dort ohne Einsetzen; M5 Anschluss an a(t), H oder Λ.
„Bester Kandidat“ ist der mit den meisten Merkmalen, die nicht „nein“ sind; bei Gleichstand der mit M3 und M4.

## Teil b: Bilanz am besten Kandidaten

Erwartet wird K3 mit K4 (Zählfläche als Horizont, Clausius-Bilanz). Sollte die Sichtung einen anderen Kandidaten vorn sehen, wird die
Bilanz dort mit denselben Formen gerechnet, sofern er Fläche und Temperatur hat; hat er keine, entfällt Teil b für ihn und das wird gesagt.

**Aufbau.** Scheinbarer Horizont einer flachen Friedmann-Lösung, Clausius −dE = T dS mit T = 1/(2πR), aber Entropie S = c·A/4G, wobei c
aus den zwei Zählungen des Bestands gebildet ist (σ_hi/σ_lo = γ_M/γ_T = γ_L = 1,86469976461; γ_T = 0,127384023140948,
γ_M = 0,237532957965921). Feste Liste der Formen:

| Nr. | c | Lesart |
|---|---|---|
| c1 | 1/γ_L | der niedrig zählende Frame liest die Fläche des hoch zählenden (r06.2) |
| c2 | γ_L | umgekehrt |
| c3 | 2/(1 + γ_L) | niedrige Zählung gegen das arithmetische Mittel beider Seiten (H480) |
| c4 | 2γ_L/(1 + γ_L) | hohe Zählung gegen das arithmetische Mittel |
| c5 | γ_L^(−1/2) | niedrige Zählung gegen das geometrische Mittel (H480) |
| c6 | γ_L^(1/2) | hohe Zählung gegen das geometrische Mittel |
| c7 | (γ_L − 1)/(γ_L + 1) | Nettozählung gegen Summe (zweiseitige Fläche, Seiten mit entgegengesetztem Vorzeichen) |
| c8 | 1 − 1/γ_L | Nettozählung gegen die hohe Zählung |
| c9 | γ_L − 1 | Nettozählung gegen die niedrige Zählung |

- **b1 (nicht blind, exakt, zwei Werkzeuge):** Clausius mit S = c·A/4G ist gleichwertig mit Ḣ = −4πG(ρ + p)/c, integriert
  H² = 8πGρ/(3c) + C. Der mit dem lokal gemessenen G gebildete Materieanteil ist Ω_M = c·x mit x = 1 − C/H². Für C = 0 ist Ω_M ≡ c zu
  jeder Zeit, der Rest 1 − c verhält sich wie Materie (q = ½, keine Beschleunigung). Für C > 0 ist Λ = 3C wieder Integrationskonstante
  und Ω_M(t) = c·x(t) ≤ c.
- **b2:** Welche Formen geben bei C = 0 Ω_M = β² (|c − β²| ≤ 5·10⁻⁴)? Nicht blind für c7 (Identität).
- **b3:** Für C > 0 und jede Form mit c > β²: Die Epoche „heute“ läge bei x* = β²/c. Vergleich mit den neun ausgezeichneten Epochen des
  Katalogs aus H624 (B1–B5, B7–B10), Toleranz 5·10⁻⁴.
- **b4 (blind):** gemischter Vergleich wie im Nachtrag k899c: Energie und Temperatur der Bilanz aus verschiedenen Frames, c → c·k mit
  k ∈ {cosh η, γ_L, e^η} und Kehrwerten; 8 Formen (ohne c7) × 6 Faktoren = 48 Produkte gegen β², Toleranz 5·10⁻⁴. Zufallskontrolle:
  dieselbe Zählung für 5000 zufällige Ziele in [0,2; 0,4] (Saat 625).

Skript `k900_test_h625.py` (sympy für b1, mpmath für die Tabellen; die Katalog-Epochen werden aus `k899_out.txt` übernommen), Ausgabe
`k900_out.txt`; Gegenprobe `k900b_gegenprobe.wl` (Wolfram: b1 symbolisch mit DSolve, Tabellen unabhängig), Ausgabe `k900b_out.txt`.
Qiskit: nicht geeignet (keine Schaltung). Vor dem Lauf freien Arbeitsspeicher prüfen.

## Frame und Versatz

Werkzeuge: Zählregeln (Matrix 2.2: „jeweils eine Zählung, kein Frame“; Verhältnis zweier Zählungen = Lorentz-Faktor nur für ein Paar,
H520; Z1 bleibt Setzung), Clausius/Cai–Kim und Gibbons–Hawking-Temperatur (Matrix 2.2/2.4: Temperatur unter Schub konventionsabhängig;
Zuordnung mitbewegtes System ↔ R oder M offen), Jacobson-Typ r06.
- **Rechen-Frame:** mitbewegtes System der Friedmann-Lösung; die Zählungen σ_hi, σ_lo sind Zahlen je Fläche ohne Frame-Transport.
- **Welche Frames die zwei Zählungen sind, ist doppelt belegt und nicht entschieden:** H519 liest sie als M (Zählpunkt) gegen R
  (eingefroren), T zählt wie M; `thm:symmetric-frame`/r63 als M gegen T. Die Zahl c ist in beiden Lesarten dieselbe; das Urteil hängt
  nicht an der Wahl, sie wird in der Ergebnis-Notiz für beide benannt.
- **Lücke beim Dual-Frame T:** zwischen M und T gibt es auf der Höhenlinie keinen kinematischen Faktor (nur J_B oder Dualitätsdrehung;
  Feldenergie über J_B offen). In der Lesart „M gegen T“ ist c deshalb nur als Verhältnis der Zählungen definiert (Z1), nicht als
  transportierte Energie oder Temperatur; b4 gilt dann nur für die Lesart „M gegen R“ (Schub, cosh η, e^η) und für γ_L unter Z1.
- **Invariant:** ein gemeinsamer Faktor auf δE und T fällt aus Clausius heraus (wie N-a in k899c). **Übersetzt:** nur im gemischten
  Fall b4. **Nimmt jeder Frame sein eigenes γ (r06.2), ist c = 1** und die Bilanz ist die von H624.
- Ω_M wird mit β² als Zahl des Registers verglichen (P6); die Übertragung des Ziels selbst ist im Nachtrag k899c gerechnet (F1).

## Hypothesen und Kriterien

- **H625a:** Mindestens ein Kandidat erfüllt M1, M2 und M3 mit „hergeleitet/belegt“ und M4 nicht mit „nein“.
- **H625b:** β² kommt aus der Bilanz, ohne eingesetzt zu sein: eine Form außer c7 erfüllt b2, oder eine Form (c7 eingeschlossen)
  erfüllt b3, oder ein Produkt erfüllt b4. c7 allein in b2 zählt nicht (Definition von β_sym).
- **H625c:** Eine Bestandsstelle legt fest, dass an einer Fläche mit gemeinsamem γ gezählt wird und welche Form gilt (insbesondere die
  zweiseitige Nettozählung c7), und schließt die Fläche an a(t) an.
- **Zusatz d (geht nicht in das Urteil ein):** Für c7 die Folgen ausschreiben: C = 0 (Ω_M ≡ β² konstant, q = ½) und C > 0
  (Ω_M(t) = β²·x(t), β² nur als Grenzwert früher Zeiten); Vergleich mit H323 (β zeitlos, Ω_M = β² nur heute).

**Urteil nach Wortlaut:** trägt, wenn a, b und c erfüllt sind. Trägt teilweise, wenn b erfüllt ist, a oder c nicht. Nur umbenannt, wenn
β² nur über c7 in b2 erscheint (dann ist „Bilanz am Rand“ die Definition von β_sym in anderer Schreibweise). Widerlegt, wenn auch c7
ausfällt oder kein Kandidat eine Bilanz trägt.

**Erwartung:** a nicht erfüllt (K3/K4 nur als Lesart; K1 ohne Fläche und Temperatur), b nicht erfüllt, c nicht erfüllt (r06.2 spricht
für c = 1), Urteil „nur umbenannt“.

## Seed-Liste

Der Test könnte die Prämisse P6 („Ω_M = β², Epoche heute“) und die Setzung Z1 berühren, falls eine Bilanz β² am Rand herleitet. Kein
gezählter Eintrag (6 Zahlen, 1 Bit, 8 Setzungen) kann durch eine Umbenennung sinken.
