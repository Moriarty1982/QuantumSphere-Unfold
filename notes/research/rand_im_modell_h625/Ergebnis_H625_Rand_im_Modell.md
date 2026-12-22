---
test: H625
blind: partial
not_blind:
  - "b1 (Clausius mit Entropiefaktor c gibt G_eff = G/c) ist Lehrbuch und steht in r06.2"
  - "c7 = (γ_L − 1)/(γ_L + 1) = β² ist die Definition von β_sym (thm:symmetric-frame, H96)"
  - "Ausgang von Teil a war nach der Bestandssuche absehbar; x* für c1, c3, c4 vorab überschlagen"
---

# Ergebnis H625 (k900): Gibt es im Modell einen Rand, an dem β von selbst in eine Bilanz kommt?

**Stand:** 22.12.2026. Vorab-Notiz `Vorab_H625_Rand_im_Modell.md` (Commit 0c35a1a, vor der Rechnung). Rechnung `k900_test_h625.py` →
`k900_out.txt` (Python: sympy für b1, mpmath 30 Stellen; 6 PASS, 1 FAIL, der FAIL ist das Kriterium b). Gegenprobe
`k900b_gegenprobe.wl` → `k900b_out.txt` (Wolfram: b1 mit Solve/DSolve, Tabellen unabhängig; alle Werte gleich auf 12 Stellen).
Auftrag des Autors vom 22.12.2026 („dann suche so einen rand“). Modell: Claude Fable 5.2 (Cloud-Thread); Bestandssuche Subagent (Sonnet).

## Urteil

**Nur umbenannt (nach Wortlaut der Vorab-Regel).** a nicht erfüllt, b nicht erfüllt, c nicht erfüllt; β² erscheint in der Bilanz nur
über die Form c7 (Nettozählung gegen Summe), und das ist die Definition von β_sym.

- Der Bestand hat **keinen Rand, der Ort, Einbahn, Bilanz und β zugleich hergeleitet trägt**. Die Wand u² = 0 ist ein Ort und
  lichtartig, hat aber weder Fläche noch Temperatur noch Fluss. Die einzige Stelle mit Fläche, Zählung und Temperatur ist die
  **Zählfläche des Zählpostulats, als Horizont gelesen** (Lesart), mit der Clausius-Bilanz aus r06.
- An dieser Fläche gibt die Bilanz **Ω_M = c**, wobei c der Entropiefaktor ist. Von neun festen Formen für c aus den zwei Zählungen
  trifft nur c7 = (σ_hi − σ_lo)/(σ_hi + σ_lo) den Wert β², exakt, weil β_sym so definiert ist. Keine andere Form, keine Epoche und kein
  gemischter Frame-Vergleich trifft (0 von 8, 0 von 72, 0 von 48).
- Mit c7 wäre Ω_M = β² **zu jeder Zeit**, ohne Beschleunigung (q = ½); mit einer Integrationskonstante Λ wäre Ω_M(t) = β²·x(t) < β²,
  heute etwa 0,09. Beides passt nicht zu „Ω_M = β² heute“ (H323, P6).

## Teil a: Sichtung (Merkmale vorab festgelegt)

h = hergeleitet/belegt, L = Lesart/gesetzt, – = nein.

| Kandidat | M1 Ort | M2 lichtartig/Einbahn | M3 Bilanz | M4 β entsteht | M5 Anschluss a(t) | Fundstellen |
|---|---|---|---|---|---|---|
| K1 Wand u² = 0 | h (Tiefe, Wandalgebra) | h lichtartig; Einbahn L (H489) | – (nur Zählung der zwei Enden, L; H480: kein Horizont einer Raumzeit) | – (½ ln 3 mit zwei Setzungen, H486; H377) | – | H276, H482, H486–H490, H480 |
| K2 Ring der Wandkette | h (Ring mit Naht) | h (u² = 0, Rang 1) | – | L (β₄, k = 4 rückwärts, 1 Bit) | – | H539–H566, H590 |
| K3 Zählfläche (S2) | L (als Horizont gelesen, welcher offen) | L | L (A, Zählung, S = A/4; Δ/Θ = −ln β²) | L (aus dem Postulat) | L (H528, Hubble-Horizont gesetzt) | r63/r64, H519, H528 |
| K4 Rindler-Horizont (r06) | h (Literatur) | h | h (A, Unruh-T, Fluss; Flächengesetz angenommen) | – (γ_L nur als G_eff-Verhältnis bei gemeinsamem γ) | L (Λ frei) | r06.1–r06.3 |
| K5 Lichtpunkt P | – (Parameterpunkt) | h (Nullfeld) | – | – | – | H319, H483, H607, H614 |
| K6 Bandrand, Deckel | – (Parameterrand) | – (Jordan-Punkt) | – | – | – | H605, H559, H599 |
| K7 Julia-Rand | – (Randauslese) | – | – (Dimension) | – | – | H611–H613 |
| K8 Naht | h | L (Lichtlinie) | L (Casimir, Skala fehlt) | – | – | I8, H350, H563 |
| K9 de-Sitter-Augenblick OP5 | L (Zeitpunkt, Datenwahl) | – | – | – | L | Punkt 48, H525 |
| K10 kosmologische Horizonte | h | h | h | – (H624, k899c) | h | H624 |

Kein Kandidat hat M1, M2, M3 hergeleitet und M4 nicht „nein“: **H625a nicht erfüllt.** Die meisten Merkmale ungleich „nein“ hat K3
(fünf, alle Lesart); die Bilanz selbst liefert K4. Teil b wurde deshalb, wie in der Vorab-Notiz erwartet, an K3 mit K4 gerechnet. Für
K1 (die auf der Karte genannte Wand) entfällt Teil b, weil sie weder Fläche noch Temperatur hat.

## Teil b: Bilanz an der Zählfläche

- **b1 (exakt, zwei Werkzeuge, nicht blind):** Clausius −dE = T dS mit S = c·A/4G am scheinbaren Horizont ⇔ Ḣ = −4πG(ρ + p)/c,
  H² = 8πGρ/(3c) + C. Mit lokal gemessenem G ist Ω_M = c·x, x = 1 − C/H². Für C = 0: Ω_M ≡ c, q = ½.
- **b2 (C = 0):** c1 = 1/γ_L = 0,5363; c2 = 1,8647; c3 = 2/(1 + γ_L) = 0,6982; c4 = 1,3018; c5 = 0,7323; c6 = 1,3655;
  **c7 = 0,301847 = β² (Identität)**; c8 = 0,4637; c9 = 0,8647. Treffer nur c7.
- **b3 (C > 0, Epoche x* = β²/c gegen die neun Katalog-Epochen aus H624):** 0 Treffer von 72 (c7 gibt x* = 1, keine Epoche). Nächster
  Fall c1 mit x* = 0,562853 gegen B7 = 0,556084, Abstand 0,0068 (Toleranz 0,0005).
- **b4 (blind, gemischter Frame-Vergleich c·k, k ∈ {cosh η, γ_L, e^η} und Kehrwerte):** 0 Treffer von 48. Nächstes Produkt
  c1·e^(−η) = 0,289202, Abstand 0,0126. Zufallskontrolle: ein zufälliges Ziel in [0,2; 0,4] trifft eines der 48 Produkte in 4,4 % der Züge.
- **H625b nicht erfüllt** (b2 ohne c7: 0; b3: 0; b4: 0).

## Teil c: Bestand

Nicht erfüllt. r06.2 sagt das Gegenteil der nötigen Festlegung: ein gemessenes G verlangt, dass jeder Frame mit seinem eigenen γ zählt,
dann ist c = 1 und die Bilanz ist die von H624. Die zweiseitige Nettozählung c7 steht im Bestand nur als Formel für β_sym
(`thm:symmetric-frame`, H96, Moran β² = (D − 1)/(D + 1)), nicht als Entropie einer Fläche. Welcher Horizont die Zählfläche ist, legt der
Bestand nicht fest (H519, H528 gesetzt).

## Zusatz d (nicht im Urteil): was c7 bedeuten würde

Liest man die Fläche zweiseitig und zählt netto (eine Seite positiv, die andere negativ), dann ist „Materieanteil = β²“ die Aussage
„Gravitation koppelt nur an den Überschuss der hohen über die niedrige Zählung“. Das gibt β² ohne Messwert, aber zeitlos: C = 0 heißt
a ∝ t^(2/3), q = ½, H·t = ⅔, der Rest 1 − β² verhält sich wie Materie und nicht wie Λ. Mit C > 0 sinkt Ω_M(t) = β²·x(t) von β² (früh)
auf 0,201 bei q = 0 und 0,091 bei x = β². H323 hält fest, dass β im Zählpostulat zeitlos ist und Ω_M = β² nur heute gilt; c7 macht
daraus keine Epoche. Der Widerspruch zwischen „zeitlose Zahl“ und „Anteil heute“ bleibt genau der aus H323.

## Frame und Versatz

Rechen-Frame: mitbewegtes System der Friedmann-Lösung; σ_hi, σ_lo sind Zahlen je Fläche. Die zwei Zählungen heißen in H519 M gegen R
(T zählt wie M), in `thm:symmetric-frame`/r63 M gegen T; c ist in beiden Lesarten dieselbe Zahl, das Urteil hängt nicht daran. Lücke
beim Dual-Frame T: zwischen M und T gibt es keinen kinematischen Faktor, b4 gilt nur für „M gegen R“ (cosh η, e^η) und für γ_L unter Z1;
für „M gegen T“ über J_B oder Dualitätsdrehung ist die Übertragung von Energie und Temperatur in der Matrix offen und nicht gerechnet.
Ein gemeinsamer Faktor auf δE und T fällt aus Clausius heraus. Kontrolle: mit und ohne gemischte Faktoren gerechnet, Urteil gleich.

## Hergeleitet, gesetzt, nachträglich

- **Hergeleitet (exakt, nicht blind):** b1; c7 = β². **Hergeleitet (numerisch):** die Tabellen b2–b4.
- **Gesetzt:** die Kandidatenliste und die Merkmale M1–M5, die neun Formen für c, „Zählfläche = scheinbarer Horizont“ (wie H528),
  gemeinsames γ für beide Zählungen, die Toleranz.
- **Nur umbenannt:** „β² aus einer Bilanz am Rand“ = Definition von β_sym als Asymmetrie zweier Zählungen.
- **Nachträglich (kein Befund):** c3 = 1/cosh² η und c4 = 1 + β² exakt; c8 = 2β²/(1 + β²); c1·γ_L = 1. Identitäten der
  Übersetzungsgrößen.
- **Rückwärts bestimmt:** nichts.

## Zurückgestellte Ideen

I3 (Λ als Folge der Dunkle-Materie-Rechnung) ist berührt: Zusatz d gibt bei C = 0 einen Rest 1 − β², der sich wie Materie verhält, also
kein Λ; I3 ist in beiden geprüften Formen schon gescheitert (H95) und wird hierdurch nicht wieder geöffnet. I7 (Attraktor Ω_M → β²):
Auslöser „Regel Fluss → Dichte aus der Struktur“ liegt nicht vor, die Bilanz ist gesetzt.

## Seed-Liste

Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen). P6 und Z1 bleiben gesetzt; kein Eintrag betroffen.

## Grenzen

Zehn Kandidaten aus einer Stichwortsuche; nicht jeder Fund wurde vollständig gelesen (H278/H279, H368–H376, große Teile von
`analysis/OP5_*` nur per Stichwort). Neun Formen für c, nur Entropiefaktoren aus den zwei Zählungen γ_T, γ_M (γ_P nicht einbezogen).
Bilanz nur als Clausius am scheinbaren Horizont einer flachen Staub-Lösung. Ein Rand mit eigener Dynamik (auslaufende Randbedingung,
nicht-hermitescher Fluss) ist nicht gebaut, weil der Bestand ihn nicht führt; das bleibt der blinde Fleck „Ort C“.

## Mögliche Folgetests (nicht begonnen)

- Der Wand u² = 0 Fläche und Temperatur geben: Gibt die Tiefe ½ ln 3 als Rapidität eine Unruh-artige Temperatur, und zählt die Wand
  dann mit c7 (zwei Seiten, Seitentausch = Konjugation, H480)? Das wäre der Versuch, c7 herzuleiten statt zu setzen.
- Zeitabhängiges c: Taut die S2-Leiter (H528) nicht in einer Planck-Zeit, sondern mit a(t) auf, läuft c von 1 nach β²; das berührt den
  angehaltenen Strang „β_sym läuft“ und braucht die Wiederaufnahme durch den Autor.
- T-c der Bestandsaufnahme: gleiches relatives Defizit bei δ_e und δ_ν.
