# H582 (k855) · Trägt der komplexe Kern die vier Frames (Wörterbuch Kern↔Feld-Dublett)? Vorab-Notiz

12.12.2026, vor der Rechnung. Folgetest aus H579 (dessen Abschnitt „Folgen", Frage aus Ergebnis_H579.md Z. 96);
Wörterbuch-Test nach H579/k852c. Strang Z2 (OP3). Hypothese, Kriterium, Vorwissen und Urteil: Claude Fable 5.2.
H581/k854 ist durch Runde v5-r90 auf main (8b7613b7) belegt, daher H582, k855.

## Frage

H579 (k852) hat den Kern-Zustand der Massen als J_B-Eigenvektor aus der Messungs-Lesart hergeleitet (trägt);
k852c hat gezeigt, dass der Bestand Z2 nur in der schwachen Form „b_S = 0" braucht, die jeder Ausgang des
J_B-Schritts erfüllt. Die offene Folgefrage (H579, „Folgen"): **Trägt der komplexe Kern
ψ(χ) = (e₀ + e^{iχ} e₈)/√2 die Frames R, M, P, T so, dass die Frame-Abbildungen des Bestands — Schub,
Dualitätsdrehung, J_B, Zeitumkehr — auf ihm die bekannten Wirkungen haben?** Identifikation e₀ ↔ Ê, e₈ ↔ B̂
(vertauscht e₀ ↔ B̂, e₈ ↔ Ê gibt dieselbe Familien-Lesart).

Konkret ist das **Höhen-Wörterbuch** zu prüfen (Annahme): die Zusammensetzung ψ = a·e₀ + b·e₈ des Kerns
liegt auf der Feld-Kugel der Lesart r70.1 mit

  (b_C, b_S, b₃) = (2·Re(āb), |a|² − |b|², 2·|Im(āb)|).

Für die Familie ψ(χ) = (1, e^{iχ})/√2 heißt das (b_C, b_S, b₃) = (cos χ, 0, |sin χ|) = Feld-Meridian mit
α = |χ| (r70.1). Falls die Höhen stimmen *und* alle Frame-Abbildungen ihre bekannten Wirkungen haben,
wäre die Z2-Messgröße K = ⅔ an die Frame-Kugel gebunden statt an ein eigenes Bit — ein Seed-Kandidat.
**Hypothese:** Das Höhen-Wörterbuch ist verträglich (Höhen stimmen, J_B/Drehung/Zeitumkehr tragen), und
der Schub des Bestands trägt in derselben Lesart radial (b ↦ b/cosh 2ε), entweder algebraisch oder mit
der gesetzten Zutat r66.2(b).

## Vorwissen geprüft

- r04.1 (v4.9.0): J_B = L8·C, C = diag(1¹⁰, −1⁶)·… auf den Sedenionen C e₀ = e₀, C e₈ = −e₈, J_B e₀ = e₈,
  J_B e₈ = e₀. Auf der Kern-Ebene V = span_ℂ{e₀, e₈} ist also J_B|_V = σ_x (H388: „die Stellen des
  Frame-Kompensators rechnen mit J_B, auf dem Kern σ_x") und C|_V = σ_z.
- r04.2(b): Der Dualitätsdrehgenerator der Scheiben-Lesart ist G = −L8/2 − R8; auf V ist G|_V =
  [[0,1],[−1,0]], also dreht e^{αG} auf V um den Winkel 2α — dieselbe Faktor-2-Beziehung wie die
  Scheiben-Lesart (r04.2(b) Gegenprobe: Kern e^{αG} dreht die Scheibe um 2α).
- r04.2(c)/r70.1(b): In der Feld-Lesart ist der radiale Schub b ↦ b/cosh 2η (Rapidität η). Auf dem
  Meridian des Wörterbuchs müsste der Schub also die Winkel-Koordinate χ entsprechend normieren.
- r70.1(a–d): Frames der Feld-Kugel — R b_C = 1 (E ∥ B), M b_C = 1/γ_L, P b₃ = 1 (E ⊥ B, |E| = |B|),
  T b_C = −1/γ_L; alle b_S = 0; J_B: b_S ↦ −b_S fixt alle vier; ϑ/D tauschen M ↔ T. Zahlen (nicht blind):
  β_sym = 0,5493, ε = artanh β_sym = 0,6174, γ_L = cosh 2ε = 1,86444, sech 2ε = 0,536279 = cos 57,57°.
- r66.2(b)/r66.4: Der gesetzte Schub des Bestands hat Rapidität ε = artanh β_sym; „equals the mask of
  H45 as a number; identification set" — er ist also ein *gesetztes* Werkzeug, das den Meridian-Punkt R
  zum Punkt M befördert (Höhe 1 ↦ 1/γ_L). Genau diese gesetzte Zutat steht hier zur Disposition: reicht
  die Kern-Algebra allein, oder braucht es die Maske?
- H388: 15 Stellen des Bestands rechnen mit J_B, 7 mit L8⁻¹R8; 𝓗_C endet bei einem abstrakten J² = 1 —
  es gibt keine weitere Kern-Abbildung als J_B (σ_x), C (σ_z), L8/R8-Anteile (Drehgenerator) im Bestand.
- H577/k850: Die älteste Lücke schließt die J_B-Eigenvektor-Auswahl über die Massen-Erwartung
  ⟨M⟩ = p₊·√(m₂) + p₋·√(m₃) — der Kern-Zustand ψ(θ) hat eine reale Parametrisierung; die komplexe
  Familie e^{iχ} ist in k850 *nicht* vorkommend, hier wird sie zum ersten Mal geprüft.
- H579/k852c: Der Bestand braucht Z2 nur als b_S = 0; die Familie ψ(χ) erfüllt b_S = 0 identisch
  (k852c-Folge). K = 1/(3 cos² θ) mit Koide-Winkel θ (H579b, H379: θ = 45° − α/2 umgekehrt: Kern-Winkel
  θ von e₀ ↔ Meridian-Winkel α = 90° − 2θ; K = ⅔ ⇔ θ = arccos(1/√2·⅔⁻¹/²) = 45°, vgl. H379).
- H297: Der Kompensator ½(1 + J_B) bildet den gemeinsamen Teil von M und T; H389: einziger gemeinsamer
  Fixstrahl ist der 45°-Strahl — auf dem Meridian des Wörterbuchs heißt 45°: χ = 0, also der R-Pol.
- Kein Vorbefund: `grep -rn "H582\|k855"` auf main findet nur die „voraussichtlich frei"-Notizen der
  Übergabe. `frame_werkzeug_matrix.json` hat keine Zeile für die Dublett-Abbildungen — die Frage ist neu.

**Nicht blind** (steht vor der Rechnung fest, Handrechnung unten): Höhen-Kriterium a, J_B-Kriterium b,
Drehungs-Kriterium c, Zeitumkehr-Kriterium e — alle aus r70.1 und der r04.2-Algebra. **Blind** ist nur
Kriterium d (Schub): ob die Kern-Algebra den radialen Schub allein trägt (d1) oder ob es die gesetzte
Maske r66.2(b) braucht (d2). Das ist der einzige Punkt, in dem das Urteil offen war.

## Handrechnung (Erwartung)

V = span{e₀, e₈}, ψ = a·e₀ + b·e₈, |a|² + |b|² = 1. Wörterbuch: (b_C, b_S, b₃) =
(2·Re(āb), |a|² − |b|², 2·|Im(āb)|) — genau das Muster des Pauli-Vektors eines reinen Qubit-Zustands,
also eine Bijektion von CP¹ auf die Sphäre (b_C² + b_S² + b₃² = (|a|² + |b|²)² = 1).

- **a (Höhen):** Für ψ(χ) = (1, e^{iχ})/√2: āb = e^{iχ}/2, also b_C = cos χ, b_S = 0, b₃ = |sin χ|.
  Frames der r70.1: R = χ 0; M = χ_M = arccos(sech 2ε) = 57,57°; P = χ_P = π/2; T = χ_T = π − χ_M.
  Erwartung: erfüllt (Familie ist der Feld-Meridian, α = |χ|).
- **b (J_B):** Auf V ist J_B = σ_x, also ψ ↦ (b, a), āb ↦ \overline{āb}, d. h. b_C unverändert, b_S ↦ −b_S,
  b₃ unverändert — die bekannte J_B-Wirkung aus r70.1(d); die vier Frames (b_S = 0) bleiben fix.
  Erwartung: erfüllt.
- **c (Dualitätsdrehung):** G|_V = [[0,1],[−1,0]] = −iσ_y, also e^{αG} ψ dreht auf der Sphäre des
  Wörterbuchs um 2α um die b_C-Achse — dieselbe Faktor-2-Beziehung wie die Scheiben-Lesart r04.2(b).
  Erwartung: erfüllt.
- **d (Schub):** Die bekannte Wirkung ist radial b ↦ b/cosh 2η (r04.2(c), r70.1(b)). Kandidaten aus der
  Kern-Algebra: J_B (σ_x, Spiegelung b_C-Achse, ändert b nicht radial), C (σ_z, dito), e^{αG} (Drehung,
  verändert b_C und b₃ gleichzeitig). Keine dieser Abbildungen normiert b radial — **d1 erwartet: nicht
  erfüllt.** d2: Der gesetzte Boost r66.2(b) (Rapidität ε = 0,6174, Maske wie H45, „identification set")
  hat als Zahl genau den Meridian-Effekt 1 ↦ 1/γ_L — wenn man ihn als Zutat ansetzt, trägt die Lesart.
- **e (Zeitumkehr):** C = σ_z: ψ ↦ (a, −b), āb ↦ −āb, also b_C ↦ −b_C, b₃ unverändert — genau die
  Zeitumkehr-Wirkung der Lesart (r70.1: T hat b_C = −1/γ_L; b_C-Übergang R ↦ −R, M ↔ T).
  Erwartung: erfüllt.

## Teile und Kriterien

- **H582a (Höhen, exakt, nicht blind):** Für die Familie ψ(χ), χ ∈ [0, 2π): (b_C, b_S, b₃) = (cos χ, 0, |sin χ|)
  mit dem Wörterbuch; Norm = 1 für alle χ; die vier Frames liegen bei χ ∈ {0, χ_M, π/2, π − χ_M} mit
  χ_M = arccos(sech 2ε). Erfüllt, wenn Reste < 10⁻¹⁰ (Python) bzw. exakt 0 (Wolfram).
- **H582b (J_B, exakt, nicht blind):** J_B|_V = σ_x; Wörterbuch-Bild: (b_C, b_S, b₃) ↦ (b_C, −b_S, b₃);
  die vier Frames bleiben fix. Reste < 10⁻¹⁰ bzw. exakt 0.
- **H582c (Dualitätsdrehung, exakt, nicht blind):** e^{αG}|_V dreht die Sphäre des Wörterbuchs um 2α um
  die b_C-Achse (auf dem Meridian: χ ↦ χ + 2α mit Vorzeichen-Faltung von b₃); Gegenprobe Scheiben-Lesart:
  Drehung um 2α. Reste < 10⁻¹⁰ bzw. exakt 0.
- **H582d (Schub, blind):** d1: Alle Abbildungen der Kern-Algebra (J_B, C, e^{αG}, und ihre von r04.2
  erzeugten Kombinationen) auf V getestet — trägt keine den radialen Schub b ↦ b/cosh 2η auf dem
  Meridian (alle Frames auf die richtige Höhe), so ist d1 widerlegt. d2: Der gesetzte Boost r66.2(b)
  (Rapidität ε, Maske von H45) reproduziert den Meridian-Schub, wenn man ihn ansetzt. Erfüllt (im Sinne
  „trägt mit gesetzter Zutat"), wenn d1 nicht erfüllt und d2 erfüllt; „trägt algebraisch", wenn d1
  erfüllt (dann erst wäre Z2 echt aus der Algebra bindbar).
- **H582e (Zeitumkehr, exakt, nicht blind):** C|_V = σ_z; Wörterbuch-Bild: b_C ↦ −b_C, b₃ unverändert;
  M ↔ T getauscht, R ↔ −R. Reste < 10⁻¹⁰ bzw. exakt 0.

## Urteil nach Vorab-Regel

- **trägt (algebraisch):** a ∧ b ∧ c ∧ e ∧ d1 — dann ist die Z2-Messgröße K = ⅔ an die Frame-Kugel
  gebunden, ohne gesetzte Zutat: Seed-Kandidat (die Kugel-Höhen wären ein Ablese-Wörterbuch statt eines
  Bits). Seed-Liste ändert das erst mit Autoren-Freigabe.
- **trägt teilweise (mit gesetzter Zutat):** a ∧ b ∧ c ∧ e ∧ d2 — das Wörterbuch ist verträglich, aber
  der Schub kommt weiterhin aus der gesetzten Maske r66.2(b). Z2 bleibt Bit neben der Kugel-Lesart.
- **widerlegt:** Kriterium a fällt (Höhen stimmen nicht) — dann ist der komplexe Kern kein
  Feld-Meridian-Bild und die Folgefrage von H579 ist negativ beantwortet.

## Seed-Liste (Stand: 6 Zahlen, 1 Bit, 8 Setzungen — unverändert, Änderung erst bei vollem „trägt")

k855 prüft; falls „trägt (algebraisch)": Vorschlag an den Autor, das Bit Z2 als „K = ⅔ lies die
Meridian-Höhe b_C des Kern-Zustands" umzuschreiben — aber erst nach Freigabe, nicht in dieser Runde.

## Werkzeuge und Frames

- Rechnung k855 in der Algebra (Sedenionen-Gerüst wie k852/k840, Vektorraum-Ebene V); Höhen und Frames
  kommen aus der Feld-Kugel-Lesart r70.1 (Frame-Kugel, K-Lesart Materie-Frame). Kein frame_werkzeug:
  `frame_werkzeug_matrix.json` hat keine Zeile für die Dublett-Abbildungen.
- Wolfram-Gegenprobe k855b exakt (Sedenionen über Quaternionen-Paare; Fallstrick: `N` vor `Sort`).
- Python-Konsole cp1252: Ausgaben in Datei mit encoding='utf-8', nicht printen.
