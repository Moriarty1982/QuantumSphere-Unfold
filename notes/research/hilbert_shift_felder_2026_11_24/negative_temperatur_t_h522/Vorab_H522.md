# Vorab-Notiz H522: Negative Register-Temperatur des Dual-Frames T und Phantom-Anfang (w < −1)

**07.12.2026, vor der Rechnung festgeschrieben.** Auftrag: Marc wählte auf der Karte nach H519 „Negative Temperatur von T prüfen“
(07.12.2026, 01:34 UTC). Die Idee stammt aus H519 (K2 a) und ist vom ausführenden Modell, nicht vom Autor. Nummern: H521/k752 vergibt
nach Hinweis des Koordinators der parallele Thread (Zweig `claude/project-thread-f4ooha`); gegen `origin/main` und alle Zweige geprüft:
H522 und k753 frei. Hauptrechnung `k753_negative_temperatur.py` (Python), Ausgabe `k753_out.txt`; Gegenprobe `k753b_gegenprobe.wl`
(Wolfram), Ausgabe `k753b_out.txt`. Werkzeugwahl: exakte Beziehungen und ein Gitter über zwei Winkel; Python für das Gitter, Wolfram für
die exakten Ausdrücke und eine unabhängige Gitterrechnung. Qiskit nicht geeignet (keine Schaltung).

## Hintergrund
H519: In der gemeinsamen Achse b_S (H297) haben die Frames die Gewichte p₊ : p₋ = 1 : t² (t = Höhe auf der Höhenlinie, R 0, M β_sym, P 1,
T 1/β_sym). Liest man sie als Besetzungen eines Zwei-Niveau-Registers, ist Δ/Θ = ln(p₊/p₋) = −2 ln t. R liegt bei Θ = 0, P bei Θ = ∞,
und T hat die Temperatur von M mit umgekehrtem Vorzeichen (Besetzungsumkehr). In der Thermodynamik gilt für ein Medium ohne chemisches
Potential Θ·s = ρ + p; bei positiver Entropie und positiver Energiedichte ist Θ < 0 gleichbedeutend mit w < −1 (Phantom). H516 und
Punkt 48 der Erkundung fanden im OP5-Lauf: 93,7 % bzw. 92,5 % der beschleunigten Anfangsdaten starten mit w_eff < −1.

## Vorwissen geprüft
- **k182** (`v4_10_0_w1/llm/k182_rapiditaet.py`, Erkundung): Die Materie–Tachyon-Mischung bei gemeinsamer Rapidität benutzt genau die
  Gewichte p₊ = 1/(1 + t²), p₋ = t²/(1 + t²). Mit den Gewichten von M ist sie druckloser Staub (ρ = m/cosh η, p = 0); mit **vertauschten
  Gewichten** (T-Lesart) reine Spannung (ρ = 0, p < 0), für jedes η. Die „Besetzungsumkehr“ aus H519 ist also im Bestand schon gerechnet,
  ohne den Namen Temperatur. Aus `k182_out.json` abgelesen: p_T = −ρ_M/3 in allen neun Zeilen.
- k183 (`Erkundung_Lesarten_Gravitation.md`): Gravitation sieht a·T_M + b·T_T, w = −b/(3a); mit Frame-Gewichten w = −β²/3.
- I3 (`v4_10_0_w1/Zurueckgestellte_Ideen.md`): „Λ als Folge der Dunkle-Materie-Rechnung“; in drei Formen gescheitert (feste Gewichte,
  H95 Zweig-Gas, H516). r67: Ω_M = (γ_M − γ_T)/(γ_M + γ_T) = β², der Λ-Anteil hängt am Tachyon-γ.
- H516 und Punkt 48 (`erkundung_flache_frames_sonden_2026_12_06/`, Runde v5-r34): Drei-Moden-Lauf i u′ = [M + C/t³]u, M = σ_y ⊕ 0,
  C = diag(1, −1, 0)/4, a³ = J/t mit J = Spur(u†Cu). In der Familie u₁ = (cos χ, e^{iφ} sin χ, 0), u₂ = e₃ ist J = cos 2χ/4, also die
  **Besetzungsdifferenz** der zwei Moden. Bei t₀ = ½ haben 2,60 % der Daten H, ä > 0, davon 92,5 % w < −1.
- H76 (Vakuumzerfall bei negativen Energien), H436/H442 (Leck M↔T): Grenzen eines eigenen T-Zweigs.
- r10: M und T sehen dieselbe KMS-Temperatur des Vakuums (Modularfluss). Die Register-Temperatur ist eine andere Größe (Reinheit des
  Frame-Zustands), keine Unruh-Temperatur.
- „Negative Temperatur“ sonst nur in OP5-Notizen zum Dipoltransport, ohne Bezug zu Frames.

## Hypothese H522
Die negative Register-Temperatur des Dual-Frames T hängt mit dem Phantom-Verhalten zusammen: (i) über Θ·s = ρ + p mit den Lesarten der
Mischung aus k182, und (ii) im OP5-Lauf, wo die Besetzungsumkehr der zwei Moden mehr Phantom-Anfänge gibt als die normale Besetzung.

## Kriterien
- **K1 (exakt, nicht blind):** Auf der Höhenlinie ist Δ/Θ = −2 ln t, und der Frame-Tausch J_B (t ↦ 1/t) ist die Temperatur-Umkehr.
- **K2 (Gibbs-Beziehung gegen k182, nicht blind):** (a) Vorzeichen: sign(ρ + p) der M- und der T-Lesart gleich sign Θ. (b) Betrag: Bei
  gleicher Entropie und entgegengesetzter Temperatur verlangt Θ·s = ρ + p das Verhältnis (ρ + p)_T/(ρ + p)_M = −1. (c) Feste Lücke:
  Δ(η) = (−2 ln tanh η)·(ρ + p)_M/s(η) ist über η ∈ [0,1; 2] konstant auf 5 %.
- **K3 (OP5-Familie, blind):** In der Familie von Punkt 48 bei t₀ = ½ wird die T-Lesart als Besetzungsumkehr gerechnet: Daten mit
  χ ∈ (π/4, π/2) (p₁ < p₂) und Ablesung a³ = −J/t (J_B vertauscht die zwei Moden). Zwei Varianten, beide fest: (T1) nur die Ablesung
  vertauscht, Dynamik unverändert; (T2) Ablesung und C in der Dynamik vertauscht. Gemessen wird wie in Punkt 48: Anteil mit H, ä > 0 und
  darin der Anteil mit Ḣ > 0 (w < −1). Kontrolle: Die M-Lesart muss 2,60 % und 92,5 % wiedergeben.
  K3 ist erfüllt, wenn der Phantom-Anteil in der T-Lesart (T1 oder T2) um mindestens 5 Prozentpunkte über dem der M-Lesart liegt.
- **K4 (Trend, blind):** In der M-Lesart der Phantom-Anteil unter den beschleunigten Daten in fünf gleich breiten Abschnitten von
  χ ∈ (0, π/4) (kalt → heiß). Erfüllt, wenn er zum heißen Ende hin monoton steigt.
- **Urteil:** **trägt**, wenn K2 (a)–(c) und K3 erfüllt sind. **Trägt teilweise**, wenn K2 (a) gilt und dazu K3 oder ein Teil von
  K2 (b), (c). **Widerlegt (nur Umbenennung von k182)**, wenn nur K1 und K2 (a) gelten.

## Was vorab feststeht (nicht blind)
- K1 folgt direkt aus den Gewichten. K2 (a) gilt nach `k182_out.json`: (ρ + p)_M = ρ_M > 0, (ρ + p)_T = p_T < 0.
- K2 (b): Aus derselben Datei folgt das Verhältnis −1/3, nicht −1. K2 (b) ist also vorab verfehlt (Faktor 3 = Raumdimension der
  isotropen Mittelung). K2 (c): Im Kopf überschlagen Δ ≈ 1,85 m bei η_sym und ≈ 0,54 m bei η = 1; erwartet: nicht konstant.
- Für K3 ist bekannt, dass schon die normale Besetzung (M-Lesart) zu 92,5 % Phantom-Anfänge gibt. „Phantom nur bei negativer Temperatur“
  ist damit ausgeschlossen; offen und blind ist, ob die Umkehr den Anteil erhöht. Unter (T2) entspricht die Umkehr der M-Lesart mit
  M ↦ −M (umgekehrter Drehsinn); das Ergebnis ist nicht vorab gerechnet.
- Erwartetes Urteil: widerlegt (nur Umbenennung von k182) oder trägt teilweise, je nach K3. „Trägt“ ist durch K2 (b) schon ausgeschlossen.

## Seed-Liste
Der Test kann keinen Eintrag der Seed-Liste senken: Λ steht als Eingabe außerhalb der Liste (OP5), und eine Zahl für den Λ-Anteil ist
hier nicht Gegenstand. Erwartung: Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen).
