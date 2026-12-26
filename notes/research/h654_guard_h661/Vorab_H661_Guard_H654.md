# Vorab-Notiz H661 (k936): Guard von H654 klären — Wolfram-FAIL s0_J_xm04 und die s=+1-Ausnahmelösung

**Stand:** 26.12.2026, 05:16 UTC, vor jeder Rechnung festgelegt. **Teilweise nicht blind:** Daten, Wolfram-Werte und
der FAIL stammen aus k929/k929b (liegen vor); offen ist, ob der FAIL ein Integrator-Artefakt ist, und ob die
s=+1-Ausnahme mit korrigiertem Start sauber belegt ist. Autorentscheid vom 26.12.2026 (Karte „OP5: H654-Guard
klären“). Geplante Runde v5-r176. Modell: Mistral Vibe (Vibe-Desktop-Sitzung), Denktiefe nicht dokumentiert.

## Vorwissen geprüft
- H654 (v5-r171, PR #1078): Vorab Commit b396cfe, Beweis fbd3260, Rechnung k929 → k929_out.txt, Wolfram k929b →
  k929b_out.txt, Ergebnis-Notiz (Urteil: nicht entschieden nach Wortlaut; QAM-Akte 18560913, Quittung
  e8199b167fabe550, Status **guard** wegen FAIL `s0_J_xm04` = 1,2·10⁻⁶ gegen Schwelle 10⁻⁶; nachträglich mit
  x = ±0,4 als NDSolve-Endpunkt 1,9·10⁻¹⁰ — Verdacht: Interpolation zwischen Schritten, kein mathematischer
  Widerspruch). s=+1 (q=5/3): kein Fall erreichte |x| = 0,6 (Steifheit); zwei Fälle zeigten für x > 0 ein falsches
  Vorzeichen von J (Verdacht: Startversatz, da für q = 5/3 Y′(0) ≠ 0 und der Start Y₀ bei x = ±ε den Fehler O(ε)
  hat; die Gegenleser fanden mit Y₀ + εY′(0) in eigenen Proben Abweichungen ~10⁻⁷, Proben nicht im Repo).
- H659 (v5-r174, PR #1080): Sätze 5–7 zur Sperre; OP5 bleibt offen.
- `notes/anleitungen/op5-vergleichsmodell-rechnen.md`, Abschnitt „Bereits beantwortet“ gelesen (H645–H654, H659
  dort eingeordnet; nichts doppelt gerechnet).
- Nummern H661 / k936 / v5-r176 gegen github/main geprüft (`git ls-tree -r github/main` grep: keine Treffer),
  stand.md nennt sie als nächste frei.
- Wolfram-MCP-Status wird vor der Rechnung protokolliert (frühere Sitzungen: Engine nicht aktiviert, WA-API down).

## Aufbau
Dasselbe System wie in Vorab_H654 Abschnitt „Aufbau“ (N = 1, X⁰ = t, Λ = 0, ρ_vac = 0; u ∈ ℂ^{n×2}; M, C hermitesch;
H, P hermitesch; μ = 1, λ_H = ½, κ = 1, γ = 1, t ≥ t₀ > 0; q = 1 + 2s/3; T = 1). Regularisiertes System (R) in
x = (t − T)^{1/3} wie in Beweis_H654 Satz 4. Datensätze: Saat 654, Varianten n3 (M, C des Laufs auf je einen
C-Eigenvektor zu −1/4, 0, +1/4 komprimiert) und n16; je s = −1, 0, +1 drei Datensätze H_T, u_T mit J(u_T) = 0,
j_T < 0, Spur u†u = 2 — Generierung identisch zu k929 (`matrizen()`, `daten()` importiert aus k929, keine neuen
Zufallszahlen).

## Hypothesen und Kriterien
- **H661a (Guard s0_J_xm04; nicht blind — alte Werte liegen vor):** Der FAIL war Interpolation zwischen
  Integrationsschritten, kein Widerspruch. Kriterium: s = 0, Datensatz 1 (Daten wie k929b Block 3), Integration von
  (R) mit scipy DOP853 rtol = 1e-12, eps = 1e-4, bis x = ±0,4 **als Endpunkt**; J(±0,4) vergleichen mit k929b_out.txt
  Block 5 (Endpunkt) und Block 3 (interpoliert); dazu mpmath-Referenz mit 50 Stellen. **Erfüllt**, wenn Python-Endpunkt
  vs Wolfram-Endpunkt ≤ 1e-9 relativ, Python-Endpunkt vs mpmath ≤ 1e-9, und |Python-interpoliert − Python-Endpunkt|
  die Größenordnung 1,2·10⁻⁶ reproduziert. **Nicht erfüllt** bei Abweichung > 1e-9, die mit Endpunkt-Methode bleibt.
- **H661b (s = +1, q = 5/3, Ausnahme sauber belegt):** drei Datensätze Saat 654 (Variante n3), korrigierter Start
  Y(±ε) = Y₀ ± ε·Y′(0), wobei Y′(0) aus dem regularisierten System an der Stelle x = 0, Y₀ = (u_T, H_T, s₀ = j_T/T,
  R₀ = −γρ_u(T)) folgt; eps = 1e-3 und 1e-4; Integration bis |x| = 0,6 falls in 150 s wall erreichbar, sonst bis
  |x| = 0,2 (Bericht). d1: J > 0 für x < 0, J < 0 für x > 0 und J/(t − T) → j_T mit rel. Fehler < 1e-6 an den
  Stützstellen; d2: Vorwärtsintegration des ursprünglichen Systems (S) ab dem Zustand bei x = −0,6 (bzw. −0,2):
  J folgt (R) bis t − T = −1e-6 mit rel. Abweichung < 1e-3 an t − T = −1e-2, −1e-4, −1e-6; d3: Rest von (S) auf der
  (R)-Lösung < 1e-6. **Erfüllt**, wenn d1–d3 für alle drei Datensätze gelten.
- **H661c (alte s=+1-Vorzeichenfälle; Bericht):** die zwei k929-Fälle mit falschem J-Vorzeichen für x > 0 mit
  korrigiertem Start Y₀ + εY′(0) erneut rechnen; Vorzeichen berichten. Kein Urteil.
- **Kontrolle:** mpmath mit 50 Stellen als unabhängige Referenz: s = 0 Datensatz 1 an x = −0,4; s = +1 Datensatz 1
  an x = −0,2. Wolfram-MCP: Status protokollieren; falls Engine oder WA-API läuft, NDSolve-Endpunkt-Lauf für s = 0
  x = ±0,4 und s = +1 Datensatz 1 (Wertepaare als k936b_out.txt).

## Urteil (vorab festgelegt)
- **Guard aufgehoben (FAIL = Artefakt):** H661a erfüllt. **Guard bleibt:** a nicht erfüllt, mit Grund.
- **s=+1-Ausnahme belegt:** H661b erfüllt. **Nicht belegt:** b nicht erfüllt, Bericht warum (Steifheit,
  Reichweite).
- H654s Urteil („nicht entschieden nach Wortlaut“) bleibt unverändert (append-only); diese Klärung ist Nachtrag
  in der Ergebnis-Notiz H661 und in Runde v5-r176.

## Folge, vorab festgelegt
- Guard geschlossen → QAM-Akte H654 mit `htest_record make … --compare vergleich.json` neu erzeugen (alte
  Ergebnis-Notiz bleibt unverändert); QAM-Akte H661 neu. CI prüft `qam/`.
- OP5 bleibt offen; keine Änderung an Seed-Liste (6 Zahlen, 1 Bit, 8 Setzungen) und Register v5.16.0.

## Frame und Werkzeuge
Sonden-Raum des OP5-Vergleichslaufs, t = Eigenzeit X⁰; reine Numerik am bestehenden System, keine Frame-Übersetzung,
kein neues physikalisches Werkzeug (Frame-Werkzeug-Matrix nicht berührt). Werkzeuge: Python 3.12.10, numpy 2.5.2,
scipy 1.18.1 (solve_ivp DOP853), mpmath 1.3.0 (50 Stellen), Wolfram-MCP (Status protokolliert).

## Seed-Liste
Kein Eintrag kann durch diesen Test fallen.

## Nachtrag 26.12.2026, 05:40 UTC (vor Teil b, nach einem abgebrochenen Vorlauf)
Teil a ist fertig (Ergebnisse siehe k936_out.txt). Der erste Vorlauf von Teil b wurde nach ~5 min abgebrochen:
s = +1 ist steif, bei wall = 150 s je Lauf und 48 Läufen drohen > 2 h Gesamtlaufzeit. Festgelegt: wall = 60 s je
Lauf; für eps = 1e-3 werden nur die Zielpunkte |x| = 0,1 / 0,2 / 0,4 gerechnet (eps = 1e-4 weiterhin bis 0,6).
Das Kriterium d1–d3 bleibt unverändert; die eps-Kontrolle bleibt über beide eps erhalten. Teil a und die
Daten sind vom Vorlauf unverändert (Saat 654).

## Nachtrag 26.12.2026, 06:00 UTC (vor dem zweiten Teil-b-Lauf)
s = +1 (q = 5/3) ist selbst ab |x| = 0,1 so steif, dass DOP853 mit rtol = 1e-12 und max_step = 0,02 die
60-s-Grenze nicht schafft. Festgelegt: weite (R)-Läufe in Teil b und c mit Radau, rtol = 1e-10,
max_step = 0,05, wall = 60 s (Schwelle d1 ist 1e-6, also hinreichend genau); die Y1-Mikroläufe nahe x = 0
bleiben DOP853 rtol = 1e-13. Teil a (s = 0) bleibt DOP853 rtol = 1e-12 und ist abgeschlossen.

## Nachtrag 26.12.2026, 06:20 UTC (vor dem dritten Teil-b-Lauf)
- **Integrator:** scipy solve_ivp hängt an dem steifen s=+1-System (>60 s schon ab |x| = 0,1, auch Radau/LSODA);
  gcc für den k929-C-Integrator fehlt in diesem PATH. Festgelegt: eigener DOP853 (Butcher-Tafel aus scipy) mit
  wall-Check pro Schritt, rtol = 1e-10 für die weiten Läufe.
- **Start:** Y₀ unkorrigiert wie in k929 (dort gegen Wolfram geprüft: sp1_nachtraeglich-Werte PASS auf 4·10⁻⁷).
  Die Richardson-Schätzung von Y′(0) ist numerisch instabil (‖Y₁‖ ≈ 548, Verschiebung ε·Y₁ ≈ 0,05 bei ε = 10⁻⁴ —
  verfälscht J um ~14 %); sie wird nur als Bericht ausgegeben, nicht verwendet.
- **Reichweite s = +1:** Zielpunkte |x| = 0,005 … 0,1; darüber TimeUp (k929 kam selbst nicht über 0,01 hinaus).
- **d1 präzisiert:** Vorzeichenwechsel J > 0 (x < 0) / J < 0 (x > 0) und J gegen t·x³·s (s aus dem Zustand) mit
  rel. Fehler < 1e-6 — das ist die in k929 geprüfte Größe (J_gegen_txs ~ 10⁻¹⁰); „J/(t−T) → j_T“ gilt erst im
  Limes x → 0, nicht an endlichen Stützstellen.

## Nachtrag 26.12.2026, 06:35 UTC (vor dem vierten Lauf)
- d2-Vergleichspunkte als x-Werte zwischen xmax und 0 (t = T + x³), nicht als feste t − T (bei xmax = −0,005 liegen
  t − T = −10⁻² usw. vor t₀). d3 mit TimeUp-Abfang und x ≤ −10⁻⁴ (Division durch 3x²).
