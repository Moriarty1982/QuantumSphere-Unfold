# Vorab-Notiz H627: Gibt ein Wärmestrom über die Wand u² = 0 (zwei Temperaturen) β² oder β?

**Stand:** 22.12.2026, vor der Rechnung festgelegt. Wahl des Autors vom 22.12.2026 (Karte „Wand mit Wärmestrom“, Folgetest aus H626).
Nummern: H627, k902 (gegen main 6627f7a geprüft, keine offenen PRs), Runde voraussichtlich v5-r144.
Modell: Claude Fable 5.2 (Cloud-Thread) für Hypothese, Kriterien und Urteil; Bestandssuche durch einen Subagenten (Sonnet, nur lesend);
Rechnung, Gegenprobe und Notizen durch Subagenten (Sonnet) und Wolfram.

**Blindheit (offen gesagt):** teilweise blind. Nicht blind: Teil a ganz; in b1 die Identitäten q₁(γ_L) = β², q₁(e^(2η)) = q₂(e^η) = β
und beim Entwurf im Kopf überschlagen: q₂(γ_L) ≈ 0,553 (etwa 0,004 neben β), Carnot 1 − 1/γ_L ≈ 0,464, 1 − 1/√γ_L ≈ 0,268,
q₁(e^η) = tanh(η/2) ≈ 0,2993 (aus H626), q₁(3) = ½, q₁(√3) ≈ 0,268, Carnot(3) = ⅔. Blind sind alle übrigen Werte von b1, alle Werte von
b2 (Wandtemperatur), alle Werte von b3 (Zählungen bei zwei Temperaturen: Z_X(θ), ⟨a⟩_X(θ)) und alle gemischten Produkte in b4.

## Frage

H626 fand: im Gleichgewicht trägt die Wand β² nur als Differenz durch Summe der Entropien je Fläche, und das ist die Definition von
β_sym. Der Bestand (r10.2) gibt M und T dieselbe KMS-Temperatur. Hier wird die Wand als Nichtgleichgewicht gebaut: zwei Seiten mit
verschiedenen Temperaturen und ein stationärer Wärmestrom. Geprüft wird, ob eine Größe des Stroms (normierter Strom, Wirkungsgrad,
Entropieproduktion, Temperatur der Wand, Besetzung der Zählung bei der fremden Temperatur) β² oder β gibt, ohne dass die Definition
schon eingesetzt ist, und ob der Bestand zwei Temperaturen und eine Stromrichtung überhaupt trägt.

## Vorwissen geprüft

Suche (Subagent, 22.12.2026) über `notes/research/`, `predictions/`, die Schichtdateien, `analysis/`, `wiki/`; Stichwörter Temperatur,
KMS, Unruh, Tolman, Hawking, Register-Temperatur, negative Temperatur, Besetzungsumkehr, Wärmestrom, heat, Entropieproduktion, Carnot,
Wirkungsgrad, Landauer, Leck, Abfluss, Einbahn.

- **Zwei Temperaturen stehen im Bestand, aber nur in einer älteren, heruntergestuften Aussage:** `thm:hawking-triolic` und
  `prop:hawking-gBI-tachyon` (v470/10, etwa Zeilen 787–865): T_H^(tachyon) = γ_L⁻¹ T_H^(matter), T_H^(photon) = γ_L T_H^(matter).
  Dagegen: r01 (die reziproken Faktoren passen nicht zur Achsenordnung), P6 (gilt nach der Klassentrennung nur auf −0,55 %), r64/r65
  (von der Zählform nicht getragen). H626 hat diese Stelle nicht genannt (Lücke der dortigen Vorwissen-Prüfung, hier nachgetragen).
- **r10.1/r10.2** (v4.10.0-r10): M und T sehen dieselbe KMS-Temperatur, ℓ fällt heraus; der Unterschied sitzt in γ (r10.3: im
  Flächenquant, Annahme). Das widerspricht T_M ≠ T_T auf diesem Weg.
- **H522** (nur Umbenennung von k182): Register-Temperatur Δ/Θ = −2 ln t, M +1,1978, P 0, T −1,1978; das Zwei-Niveau-Register ist
  gesetzt. **H519:** eingefroren ist R, nicht T. **H520:** die thermische Lesart (2πγ als inverse Temperatur) gibt für statische
  Beobachter das Verhältnis 1. **H523:** T_b/T_c = γ_L in Schwarzschild–de Sitter nur bei rückwärts bestimmtem μ ≈ ¾ (widerlegt).
  **H528:** „Temperatur“ x auf der S2-Leiter, keine M/T-Temperaturen.
- **Wärmestrom, Carnot, Wirkungsgrad, Entropieproduktion zwischen M und T:** nichts gefunden. Am nächsten: r28.2(c)/r23.4 (offenes
  System mit nachgefülltem Tachyon-Reservoir, Attraktor |b| = sin²θ/(1 − cos²θ cos 2α); das Reservoir ist angenommen, ein Horizont
  liefert es nicht), H436 (M↔T-Leck erhält u exakt, keine Skala, widerlegt), H622 (Abfluss ohne Schwelle, Kanal instabil, widerlegt),
  H416 (keine Dämpfung im Bestand), r06 (Energiefluss durch den Rindler-Horizont = relative Entropie, für T offen),
  `op5_bifocal_response_2026_11_18/Thermisches_Leck.md` (eine einfallende Sorte, ein τ).
- **Stromrichtung:** H488 (Einbahn der Wand zu M ist gesetzt), H489 (Einbahn = scharfe Frequenz von G; S6 auf Wand-Erzeuger ist
  gesetzt), H482 (beide Orientierungen bestehen), H312 (der HC läuft in beide Richtungen, Rückweg : Hinweg = (1 − b)/(1 + b);
  widerlegt als Einbahn-Grund). Eine hergeleitete Flussrichtung gibt es nicht.
- **Hinweis des Subagenten (nachträglich verknüpft, hier vorab als nicht blind markiert):** „Rückweg/Hinweg = e^(−Δ/Θ_M) = β²“ ist
  die Registerdefinition aus H522, keine neue Zahl; mit Θ_T = −Θ_M ist ein Carnot-Ausdruck ohne Zusatzregel nicht definiert.

Nicht doppelt: kein Test hat bisher einen stationären Strom zwischen zwei Temperaturen an der Wand gerechnet oder die Zählungen bei
einer fremden Temperatur ausgewertet.

## Aufbau (gesetzt, mit Herkunft)

Die Wand trägt die Punktierungen wie in H626 (T_U = 1/(2πℓ), E_j^X = γ_X a(j)/ℓ, Zählungen T, M, P, W). Neu: die zwei Seiten haben
Temperaturen T_h > T_c mit Verhältnis r = T_h/T_c. Drei Lesarten für r, alle gesetzt:

- **L1 (v470, heruntergestuft):** T_M/T_T = γ_L, T_P/T_M = γ_L.
- **L2 (ein gemeinsames Flächenquant):** gilt für alle Zählungen dasselbe γ, ist die Zählung X bei T_X/T_U ∝ 1/γ_X im Gleichgewicht;
  Verhältnisse γ_M/γ_T = γ_L, γ_P/γ_T, γ_P/γ_M, γ_W/γ_T, γ_W/γ_M, γ_W/γ_P. Für das Paar (M, T) ist die **Richtung umgekehrt zu L1**
  (T ist die warme Seite).
- **L3 (kinematisch):** Tolman-/Unruh-Verhältnis durch einen Frame-Faktor: cosh η, e^η, e^(2η), und an der Tiefe d = ½ ln 3: √3, 3.
- **L4 (Register, H522):** Θ_T = −Θ_M mit Δ/Θ_M = −2 ln β; nur in Teil a.
- **L0 (Bestand r10.2):** r = 1, kein Strom.

Liste der Verhältnisse R (11 Werte): γ_L, γ_P/γ_T, γ_P/γ_M, γ_W/γ_T, γ_W/γ_M, γ_W/γ_P, cosh η, e^η, e^(2η), √3, 3
(γ_W = ln 3/π, η = artanh β_sym).

## Kriterien

**a (Aufbau, nicht blind).** Erfüllt, wenn exakt bzw. auf 25 Stellen in zwei Werkzeugen gilt:
(a1) q₁(γ_L) = (γ_L − 1)/(γ_L + 1) = β² und q₁(e^(2η)) = q₂(e^η) = β (mit q_n(r) = (r^n − 1)/(r^n + 1));
(a2) zwei Zwei-Niveau-Register mit Besetzungen p₊ = 1/(1 + β²), p₋ = β²/(1 + β²) und umgekehrt (L4) tauschen netto mit der Rate
p₊² − p₋² = (1 − β²)/(1 + β²) = 1/γ_L, und Rückweg/Hinweg = β⁴;
(a3) für jede Zählung X ist Z_X(1) = 1 und −d ln Z_X/d(1/θ) bei θ = 1 gleich s_X aus H626 (s_T = ln 2, s_M = 1,96385499609293,
s_P = 2,51459390180837, s_W = (3/2) ln 3), mit Z_X(θ) = Σ_j g_j exp(−2πγ_X a_j/θ);
(a4) L1 und L2 geben für (M, T) entgegengesetzte Stromrichtung (Feststellung).

**b (entscheidend).** Ziele β² = 0,301846558334633 und β = 0,549405640974529, Toleranz 5·10⁻⁴. Erfüllt, wenn mindestens ein Wert
eines der Ziele trifft, der **keine algebraische Umformung von tanh η mit γ_L = cosh 2η** ist (solche Treffer werden gemeldet, zählen
aber als Umbenennung; vorab markiert: q₁(γ_L), q₁(e^(2η)), q₂(e^η), dazu jede weitere, die die Rechnung exakt als solche erkennt), und
wenn die Zufallskontrolle (je 20 000 Ziele gleichverteilt in [0,2; 0,4] bzw. [0,45; 0,65], Saat 627) für die jeweilige Familie und
das jeweilige Ziel einen Trefferanteil unter 1 % gibt.

- **b1 Strom und Wirkungsgrad (11 Verhältnisse × 7 Formen = 77 Werte):** q₁ (lineare Leitung, Strom durch Summe), q₂ (ballistisch in
  einer Dimension, Strom ∝ T_h² − T_c²), q₃, q₄ (Stefan–Boltzmann), Carnot 1 − 1/r, Curzon–Ahlborn 1 − 1/√r, Entropieproduktion je
  Leitwert und kalter Temperatur (r − 1)²/r.
- **b2 Temperatur der Wand (11 × 6 = 66 Werte):** die Wand in der Mitte nimmt im stationären Zustand T_w mit
  T_w^n = (T_h^n + T_c^n)/2 an, n ∈ {2, 4} (n = 1 gibt immer ½ und entfällt). Formen: w_n = (T_w − T_c)/(T_h − T_c), T_w/T_h,
  1 − T_c/T_w.
- **b3 Zählung bei fremder Temperatur (blind; 3 Zählungen × 5 Verhältnisse × 5 Formen = 75 Werte):** X ∈ {M, P, W},
  r ∈ {γ_L, γ_P/γ_T, γ_P/γ_M, cosh η, e^η}, mit ⟨a⟩_X(θ) = Σ g a e^(−2πγ_X a/θ)/Z_X(θ). Formen:
  Q = (⟨a⟩(r) − ⟨a⟩(1))/(⟨a⟩(r) + ⟨a⟩(1)); Q_s = dasselbe mit (√r, 1/√r) statt (r, 1); 1 − ⟨a⟩(1)/⟨a⟩(r); ln Z_X(r); 1 − 1/Z_X(r).
- **b4 gemischter Frame-Vergleich (blind):** alle Werte aus b1–b3, die keine Identität sind, mal k ∈ {cosh η, γ_L, e^η} und Kehrwerte.

**c (Bestand).** Erfüllt, wenn beides im Bestand hergeleitet steht oder aus Bestandssätzen exakt folgt: (c1) die zwei Seiten der Wand
haben verschiedene Temperaturen mit einem bestimmten Verhältnis (die heruntergestufte v470-Aussage und die Umbenennung H522 zählen
nicht); (c2) der Strom hat eine Richtung (eine hergeleitete Einbahn oder ein Reservoir mit Quelle).

**Zusatz d (nicht im Urteil):** welche Seite je Lesart die warme ist, und was L0 (r = 1) für alle Formen gibt (null bzw. ½).

## Urteilsregel

- **trägt:** b erfüllt mit einem Wert, der keine Identität ist, und c erfüllt.
- **trägt teilweise:** b erfüllt ohne c; oder c1 und c2 erfüllt, auch wenn in b nur Identitäten treffen.
- **nur umbenannt:** a erfüllt, in b treffen nur Identitäten (dann ist „Wärmestrom“ die Zählform r67 bzw. die Definition von β_sym
  mit einem gesetzten Temperaturverhältnis), c nicht erfüllt.
- **widerlegt:** a scheitert; oder in b trifft gar nichts, auch keine Identität.

## Frame und Versatz

Rechen-Frame: der lokale Beobachter an der Wand (Rindler); alle Größen sind Verhältnisse und damit reine Zahlen. Nach der
Frame-Werkzeug-Matrix tragen Temperatur und Energie zwischen R und M denselben Zeitfaktor (cosh η; γ_L nur unter Z1; e^η für den
Schub). Hier ist die Übertragung selbst Gegenstand: (i) die Frame-Faktoren stehen als Temperaturverhältnisse in der Liste R (L3) und
werden durch alle Formen gerechnet; (ii) ein Vergleich, der eine Größe in einem und das Ziel im anderen Frame nimmt, ist b4 und wird
gerechnet, nicht behauptet. Lücke beim Dual-Frame T: zwischen M und T gibt es keinen kinematischen Faktor (J_B, offen); deshalb stehen
für (M, T) nur die gesetzten Lesarten L1, L2, L4, und ihre Richtungen widersprechen sich (a4). Tachyon-Abbildung (z ↦ iz) und
Zeitumkehr (z ↦ z̄) werden nicht benutzt.

## Seed-Liste

Der Test könnte P6 (Ω_M = β², „Epoche heute“) und die Lesart von Z1 berühren. Ein Eintrag fiele nur bei „trägt“. Erwartung: Zahl
bleibt gleich (6 Zahlen, 1 Bit, 8 Setzungen).

## Erwartung (vor der Rechnung)

„Nur umbenannt“: a gilt, in b1 treffen nur die drei markierten Identitäten, c ist nicht erfüllt (r10.2 gibt dieselbe Temperatur, eine
Richtung ist nicht hergeleitet). Offen und blind ist, ob eine Wandtemperatur (b2) oder eine Zählung bei fremder Temperatur (b3)
trifft.

## Werkzeuge

Python (mpmath 30 Stellen, Skript `k902_test_h627.py` → `k902_out.txt`), Gegenprobe Wolfram Language (`k902b_gegenprobe.wl` →
`k902b_out.txt`, exakte Formen für a1/a2, NSum für Z_X und ⟨a⟩_X). Qiskit nicht geeignet (keine Schaltung). QAM-Akte nach 4a.
