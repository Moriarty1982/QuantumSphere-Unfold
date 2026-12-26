# Vorab H665: Reicht die lokale Schließung (H664) für den globalen Schluss — Ausnahmedaten haben Maß null, die Sperre gilt fast überall?

**26.12.2026, vor jeder Rechnung und vor dem Gegenlesen.** Autor-Frage: „Kann die lokale Schließung bereits die globale
Schließung sein?“ Stand: H654 (Sätze 1–4: bedingte Sperre, Satz 3: endliche Endzeit ⇒ lim inf J = 0, lim inf p = 0,
∫dt/p = ∞; Satz 4: transversale Ausnahmen), H659 (Satz 6: transversale Nullstellen mit beschränktem H sind genau die
Satz-4-Familie; Satz 7: tangentiale Familie bei j_T = 0, D_T > 0), H662 (Satz 7 numerisch belegt, v5-r177), H663
(D_T ≤ 0: keine positive tangentiale Familie, v5-r178), H664 (Ausnahmen lokal isoliert: min J > 0 für jede Störung
δ > 0, v5-r179).

## Hypothese (zu prüfen, blind in den Zahlen)
Sei A die Menge der Startdaten (t₀, u, H, P) auf J > 0, deren Lösung J = 0 bei endlichem T* erreicht. Dann gilt:
A ⊂ {Starts: J(u_{T*}) = 0 und P_{T*} = 0} (Satz 3/4/7: bei J(T*) = 0 ist auch P(T*) = 0), und im Endraum ist
{J(u_T) = 0} eine reelle Hyperebene (codim 1) in u. In jedem belegten Endtyp existiert eine Richtung mit nicht
verschwindender J-Ableitung (t-Richtung via j_T ≠ 0 bei Satz 4; u-Richtung via D_T ≠ 0 bei Satz 7), also ist die
Niveaumenge {J(u(t; Start)) = 0} im erweiterten Raum (t, Start) lokal eine glatte Mannigfaltigkeit der Kodimension 1.
Damit hat A lokal Maß null (Fubini auf der Mannigfaltigkeit), und global ist A eine abzählbare Vereinigung solcher
lokalen Nullmengen (kompakte t-Intervalle) — also Maß null. **Schluss: Die Sperre gilt für fast alle Starts (Ausnahme:
die bekannten Familien).** Die lokale Schließung allein reicht formal nicht (Rangfrage, überabzählbare T*-Vereinigung),
aber zusammen mit Satz 6/7 und der Codim-1-Struktur schon — vorausgesetzt, es gibt keine weiteren Endtypen.

## Kriterien
- **H665a (analytisch, nicht blind in Zahlen):** Das Codim-1-Argument ist lückenlos für alle Enden mit beschränktem H,
  die Satz 6/7 abdecken (j_T ≠ 0 oder (j_T = 0, D_T > 0)); benannt werden müssen die offenen Endtypen: j_T = 0 mit
  D_T ≤ 0 (H663 numerisch: J ≤ 0, analytisch offen), Enden ohne Potenzverhalten, h unbeschränkt ohne
  ∫σ^{−q/2}dt < ∞ (Satz 6′, nicht gegengelesen). Kriterium: die Argumentation wird von zwei unabhängigen
  Gegenlesern (Modell-Instanzen) ohne Fehler bestätigt, und die Liste der offenen Endtypen ist vollständig gegen
  H659 Punkt 4.
- **H665b (numerisch, blind):** Monte-Carlo über zufällige Startdaten nahe T: Anteil der Läufe mit min J ≤ 1e-10
  (oder J ≤ 0) im Bereich τ ∈ [1e-3, 0.02] ist 0 von N. Kriterium: 0 von N Ausnahmen.
- **Kontrolle:** mpmath für 2 zufällige Starts; Wolfram-MCP-Status protokollieren; QAM-Akte via vergleich.json.

## Setup numerisch
System (S): T = 1, λ = ½, μ = 1, γ = 1, κ = 1; n = 2, C = σ_z, M = −σ_x. t₀ = 0.98 (τ₀ = 0.02). N = 48 Starts:
u = norm(zufälliges komplexes (2,1)) (fest gesaat), H = 0.1·(zufällige hermitesche 2×2), P = 0.1·(zufällige
hermitesche 2×2); je 16 Starts pro s ∈ {−1, 0, +1}. (S) vorwärts bis τ = 1e-3; J an τ ∈ {0.02, 0.01, 3e-3, 1e-3};
min J; Ausnahme = min J ≤ 1e-10 oder J ≤ 0 irgendwo.

## Urteil (vorab)
- **trägt:** a ohne Fehler und b mit 0 von N Ausnahmen — globale Schließung: Sperre gilt fast überall, Ausnahmen
  sind die bekannten Familien (Maß null).
- **widerlegt:** b findet ≥ 1 Ausnahme, die keiner bekannten Familie angehört, oder a findet eine Lücke im
  Codim-Argument innerhalb der Satz-6/7-Endtypen.
- Sonst nicht entschieden (offene Endtypen benannt).

## Folge, vorab festgelegt
Bei „trägt“: OP5 wäre erstmals global geschlossen (fast überall), mit benannten Restlücken (D_T ≤ 0 analytisch,
Satz 6′, Enden ohne Potenzverhalten) — OP5 würde auf „fast überall Sperre, Ausnahmen = Satz-4/7-Familien“ gestellt.
Seed-Liste (6/1/8) und Register v5.16.0 unverändert; append-only für H654–H664. QAM-Akte H665.

## Frame und Werkzeuge
Sonden-Raum des OP5-Vergleichslaufs, t = Eigenzeit X⁰. Python 3.12, numpy, eigener DOP853 mit wall-Check
(SysS7 aus k937 per Import), mpmath 30 Stellen für 2 Starts; Wolfram-MCP-Status protokolliert. Gegenlesen: zwei
unabhängige Modell-Instanzen (Bericht im Ergebnis).

## Seed-Liste
Kein Eintrag kann fallen.

## Nachtrag 2026-12-26 (vor dem korrigierten Lauf, nach dem ersten Testlauf)

Zufällige u liegen zu ~50 % bei J(u) < 0 — außerhalb des Sperrgebiets J > 0. Startbedingung ergänzt: u wird so lange
resampelt, bis J(u) > 0.05 (gilt für die Monte-Carlo-Stützprobe; das analytische Codim-Argument in H665a ist davon
unberührt). Ausnahme-Definition bleibt: min J ≤ 1e-10 oder J ≤ 0 im Lauf.
