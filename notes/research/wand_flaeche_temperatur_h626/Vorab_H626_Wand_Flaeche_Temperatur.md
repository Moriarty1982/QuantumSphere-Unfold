# Vorab-Notiz H626: Trägt die Wand u² = 0 mit Fläche und Unruh-Temperatur die Nettozählung β²?

**Stand:** 22.12.2026, vor der Rechnung festgelegt. Wahl des Autors vom 22.12.2026 (Karte „Wand mit Fläche und Temperatur“, Folgetest
aus H625). Nummern: H626, k901 (gegen main 87ad0e3 geprüft, keine offenen PRs), Runde voraussichtlich v5-r143.
Modell: Claude Fable 5.2 (Cloud-Thread) für Hypothese, Kriterien und Urteil; Bestandssuche durch einen Subagenten (Sonnet, nur lesend);
Rechnung, Gegenprobe und Notizen durch Subagenten (Sonnet) und Wolfram.

**Blindheit (offen gesagt):** teilweise blind. Nicht blind: Teil a (Lehrbuch und r10: Zählgleichung = Unruh-Statistik; Entropie je
Fläche σ_X = 2πγ_X), die Form „Differenz durch Summe je Fläche“ = c7 = β² (Definition von β_sym, schon in H625 und als Zählform in r67),
und beim Entwurf im Kopf überschlagen: s_T = ln 2, s_W = (3/2) ln 3, (s_W − s_T)/(s_W + s_T) ≈ 0,408, tanh d = ½, tanh(d/2) ≈ 0,268,
tanh(πd/2) ≈ 0,698, 1 − 1/√γ_L ≈ 0,268. Blind sind s_M, s_P, die mittleren Flächen ⟨a⟩_M, ⟨a⟩_P, alle damit gebildeten Formen in b1 und
b2, die übrigen Werte von b3 und alle gemischten Produkte in b4.

## Frage

H625 fand: β² kommt in eine Horizontbilanz nur über den Entropiefaktor c7 = (σ_hi − σ_lo)/(σ_hi + σ_lo), und das ist die Definition von
β_sym. Die Wand u² = 0 hatte im Bestand weder Fläche noch Temperatur. Hier bekommt sie beides, mit Bestandsmitteln, und geprüft wird, ob
die Wand dann von selbst (i) die zweite Seite mit umgekehrtem Vorzeichen zählt und (ii) die Summe beider Seiten als Bezugsgröße hat,
oder ob eine andere, nicht eingesetzte Größe der Wand β² gibt.

## Vorwissen geprüft

Suche (Subagent, 22.12.2026) über `notes/research/`, `predictions/`, die Schichtdateien, `wiki/`, `analysis/`, Stichwörter Unruh,
Rindler, KMS, Hawking, Tolman, Temperatur, thermisch, Boltzmann, Zwei-Niveau, Carnot, Ghosh–Perez, Frodden, dazu die folgenden Tests.

- **r10.1–r10.3** (v4.10.0-r10): die Zählgleichung ist die Unruh-Statistik mit T_U = 1/(2πℓ) und der lokalen Energie
  E_j = γ a(j)/ℓ (Frodden–Ghosh–Perez); E_j/T_U = 2πγ a(j), ℓ fällt heraus. M und T sehen dieselbe KMS-Temperatur, der Unterschied sitzt
  in γ_M/γ_T = γ_L. **r06.2:** S = cA/4 gibt G_eff = G/c; ein gemessenes G verlangt je Frame das eigene γ, dann c = 1.
  **r63/r64:** beide γ gehören zum selben Horizont mit derselben Fläche. **r67 (zitiert in I3):** Zählform
  Ω_M = (γ_M − γ_T)/(γ_M + γ_T), Ω_Λ = 2γ_T/(γ_M + γ_T). Also steht „Differenz durch Summe“ schon als Formel im Bestand, ohne Grund.
- **H480** (trägt teilweise): „eine Zählung liest außen, die andere innen“ ist als Herleitung widerlegt. Casimir und glatt benutzen
  beide Seiten (geometrisches bzw. arithmetisches Mittel von a_in = k + w, a_out = k + 2 − w). Der Seitentausch κ ist die Konjugation,
  κGκ⁻¹ = −G auf dem Kern, +G auf den Richtungen. Eine Addition der Fläche über beide Seiten steht nicht im Bestand.
- **H522** (nur Umbenennung): Register-Temperatur Δ/Θ = −2 ln t, M +1,1978, P 0, T −1,1978; J_B kehrt sie um. Zwei-Niveau-Register
  gesetzt, „als Temperatur passt nur das Vorzeichen“. **H596/H436 T4:** J_B kehrt die Wirkung um (L_T = −L_M), die Energie nicht.
- **H519:** γ_L = σ(Zählpunkt)/σ(eingefroren); der eingefrorene Frame ist R, T zählt wie M; die Zählung unterscheidet Horizonte nicht.
- **Tiefe:** H288 (p₀ = artanh ½ = ½ ln 3 als Rapidität von G), H486 (Tiefe = Rapidität des Schubs R → M; zwei Zustände mit Intensität
  e^(−2kη), „Summe = 1“ gibt e^(−2η) = 1/3; gesetzt: Summe, Intensität, β = η), H487 („Summe = 1“ ⇔ Gewicht 2), H589 (β_sym ist nicht
  tanh der Tiefe), H482/H490 (an der lichtartigen Wand ruhen je Spin genau die zwei Enden, das Gewicht-2-Paar).
- **Temperatur der Wand u² = 0:** im Bestand nicht gefunden. Carnot- oder Entropieproduktions-Formen: nicht gefunden. Eine Aussage,
  welches γ (eines, Summe, Mittel) die physikalische Flächen-Normierung ist: nur r06.2/r64 (jeder Frame sein eigenes).
- **H323, P6:** β ist im Zählpostulat zeitlos, Ω_M = β² „heute“ ist gesetzt. **H625 Zusatz d:** c7 hieße Ω_M ≡ β² zu jeder Zeit.

Nicht doppelt: r10 gibt die Temperatur der Zählfläche, nicht der Wand; H625 hat c7 nur als Zahl eingesetzt. Neu sind die Wand als
vierte Zählung (W), die Größen je Punktierung und die Frage nach Vorzeichen und Bezugsgröße.

## Aufbau (gesetzt, mit Herkunft)

- **Fläche:** die Wand trägt die Punktierungen der Zählfläche (Lesart, wie S2/H482: „M zählt an der lichtartigen Wand“).
- **Temperatur:** lokale Unruh-Temperatur T_U = 1/(2πℓ) des Beobachters im Abstand ℓ, Energie je Punktierung E_j^X = γ_X a(j)/ℓ (r10).
- **Zählungen X:** T (nur j = ½, Gewicht 2, γ_T = ln 2/(π√3)), M (alle j, Gewicht 2, Casimir-Fläche a = √(j(j+1))), P (Gewicht 2j + 1),
  und neu **W**: die Tiefenzählung aus H486, Gewicht 2, Boltzmann-Faktor 3^(−k), k = 1, 2, …, also E_k/T_U = 2dk mit d = ½ ln 3
  (lineare Fläche k/2, γ_W = ln 3/π).
- Je Zählung: Wahrscheinlichkeit p_j = g_j e^(−2πγ a_j) (Summe 1), mittlere Fläche ⟨a⟩_X, Entropie je Punktierung
  s_X = −Σ p ln(p/g) = 2πγ_X ⟨a⟩_X, Entropie je Fläche σ_X = 2πγ_X.

## Kriterien

**a (Aufbau, nicht blind).** Erfüllt, wenn exakt bzw. auf 25 Stellen in zwei Werkzeugen gilt: Σ p = 1 für T, M, P, W; s_X = 2πγ_X⟨a⟩_X
(freie Energie null); s_T = ln 2; ⟨k⟩_W = 3/2, s_W = (3/2) ln 3; einseitiger Entropiefaktor c_X = γ_X/γ_ref; und
(σ_M − σ_T)/(σ_M + σ_T) = β² (Identität).

**b (entscheidend).** Ziel β² = 0,301846558…, Toleranz 5·10⁻⁴ (wie H624/H625). Erfüllt, wenn mindestens ein Wert trifft, der **keine
algebraische Umformung von tanh² η mit γ_L = cosh 2η** ist (solche Treffer werden gemeldet, zählen aber als Umbenennung), und wenn die
Zufallskontrolle (20 000 Ziele gleichverteilt in [0,2; 0,4], Saat 626) für die jeweilige Familie einen Trefferanteil unter 1 % gibt.

- **b1 Bezug und Vorzeichen je Fläche (20 Werte):** Zähler ∈ {σ_M + σ_T, σ_M − σ_T, σ_M, σ_T}, Bezug ∈ {σ_M, σ_T, σ_M + σ_T,
  √(σ_M σ_T), (σ_M + σ_T)/2}. Erwartung: nur Differenz/Summe trifft (Identität).
- **b2 je Punktierung (blind):** Listen S = {s_M, s_T, s_P, s_W} und A = {⟨a⟩_M, ⟨a⟩_T = √3/2, ⟨a⟩_P, ⟨a⟩_W = ¾}; für jedes der sechs
  Paare (hi, lo) je Liste die Formen (hi − lo)/(hi + lo), 1 − lo/hi, lo/hi, lo/(hi + lo): 48 Werte.
- **b3 thermische Formen der Tiefe (teils blind):** x ∈ {d, 2d, πd, 2πd, η, 2η, πη, 2πη, ln γ_L} mit d = ½ ln 3, η = artanh β_sym;
  Formen tanh(x/2), tanh²(x/2), 1/(1 + e^x), h(x)/ln 2, 1 − h(x)/ln 2 (h = Entropie des Zwei-Niveau-Systems mit Boltzmann-Verhältnis
  e^(−x)): 45 Werte. Dazu Temperaturverhältnisse k ∈ {cosh η, e^η, e^(2η), √3, 3, cosh d, cosh 2d} mit 1 − 1/k, 1 − 1/√k,
  (k − 1)/(k + 1): 21 Werte. Vorab als Identität markiert: tanh²(x/2) bei x = 2η; tanh(x/2) bei x = ln γ_L.
- **b4 gemischter Frame-Vergleich (blind):** alle Werte aus b1–b3, die keine Identität sind, mal k ∈ {cosh η, γ_L, e^η} und Kehrwerte.

**c (Bestand).** Erfüllt, wenn beide Stücke der Nettozählung für die Wand im Bestand hergeleitet stehen oder aus Bestandssätzen exakt
folgen: (c1) die zweite Seite zählt mit umgekehrtem Vorzeichen **und** mit dem anderen γ; (c2) die Bezugsgröße ist die Summe beider
Seiten (Fläche oder Entropie addiert). Lesarten und Umbenennungen (H522) zählen nicht.

**Zusatz d (nicht im Urteil):** Was die Bilanz an einer lokalen Wand über die Zeit sagt (lokaler Clausius nach r06.1 gibt nur G_eff,
Λ als Integrationskonstante), und ob eine Größe der Wand mit a(t) läuft.

## Urteilsregel

- **trägt:** b erfüllt mit einem Wert, der keine Identität ist, und c erfüllt.
- **trägt teilweise:** c1 und c2 beide erfüllt (dann wäre c7 aus der Wand hergeleitet), auch wenn in b nur die Identität trifft; oder b
  erfüllt ohne c.
- **nur umbenannt:** a erfüllt, in b trifft nur die Identität, c nicht erfüllt.
- **widerlegt:** a scheitert, oder der Bestand widerspricht der Nettozählung ausdrücklich (zum Beispiel: beide Seiten der Wand zählen
  mit demselben γ, dann ist die Differenz null).

## Frame und Versatz

Rechen-Frame: der lokale Beobachter an der Wand (Rindler), Größen je Punktierung sind reine Zahlen. Nach der Frame-Werkzeug-Matrix:
Temperatur und Energie tragen zwischen R und M denselben Zeitfaktor (cosh η; γ_L nur unter Z1), der gemeinsame Faktor fällt aus E/T und
aus Clausius heraus (invariant: s_X, σ_X, alle Verhältnisse in b1–b3). Übersetzt werden müsste nur ein Vergleich, der Energie in einem
und Temperatur im anderen Frame nimmt; das ist b4 und wird gerechnet, nicht behauptet. Lücke beim Dual-Frame T: zwischen M und T gibt es
keinen kinematischen Faktor; J_B lässt die Energiedichte fest und kehrt die Wirkung um (H596). Ob daraus ein Vorzeichen der Entropie
der T-Seite folgt, ist genau Kriterium c1 und wird dort am Bestand entschieden; gerechnet wird in b1 beides (Summe und Differenz).
Tachyon-Abbildung (z ↦ iz) und Zeitumkehr (z ↦ z̄) werden nicht benutzt.

## Seed-Liste

Der Test könnte P6 (Ω_M = β², „Epoche heute“) und die Lesart von Z1 berühren. Ein Eintrag fiele nur bei „trägt“. Erwartung: Zahl
bleibt gleich (6 Zahlen, 1 Bit, 8 Setzungen).

## Erwartung (vor der Rechnung)

„Nur umbenannt“: a gilt, in b trifft nur Differenz/Summe je Fläche, c1 steht nur als Umbenennung (H522), c2 gar nicht. Offen und blind
ist, ob eine Größe je Punktierung oder eine thermische Form der Tiefe trifft.

## Werkzeuge

Python (mpmath 30 Stellen, Skript `k901_test_h626.py` → `k901_out.txt`), Gegenprobe Wolfram Language (`k901b_gegenprobe.wl` →
`k901b_out.txt`, exakte Summen für T und W, NSum/FindRoot für M und P). Qiskit nicht geeignet (keine Schaltung). QAM-Akte nach 4a.
