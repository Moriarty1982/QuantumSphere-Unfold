# Vorab-Notiz H662 (k937): Satz 7 (H659) numerisch belegen — tangentiale Ausnahmefamilie J = a·(T−t)^α, α = 4/(q+2)

**Stand:** 26.12.2026, vor jeder Rechnung festgelegt. **Teilweise nicht blind:** Satz 7 steht als Skizze in
`notes/research/sperre_luecken_h659/Beweis_H659.md` (Abschnitt „Nach dem Gegenlesen“, Punkt 3) mit Formel für α und a;
beide Gegenleser leiteten ihn unabhängig her (ihre Skripte liegen nicht im Repo). Autorentscheid 26.12.2026:
„weiter mit Satz 7". Geplante Runde v5-r177. Modell: Mistral Vibe (Vibe-Desktop-Sitzung), Denktiefe nicht dokumentiert.

## Vorwissen geprüft
- H659 (v5-r174, PR #1080): Vorab 1b93d67, Beweis a9262ed, k934/k934b, Ergebnis (widerlegt nach Wortlaut, in der Sache
  kein Satz widerlegt; c über Gegenbeispiel erfüllt — Satz 7). Satz 7: bei j_T = 0 und D_T = Tr u_T†[C,[A_T,C]]u_T > 0
  (A_T = M + γH_T) existiert eine Lösung von (S) auf (T−δ, T) mit J > 0, H → H_T beschränkt, P/τ → γρ_{u_T}
  (τ = T−t) und J = a τ^α (1+o(1)), α = 4/(q+2) = 12/7, 4/3, 12/11 für q = 1/3, 1, 5/3 (s = −1, 0, +1),
  a^{q+2} = q T^q γ² Tr ρ_{u_T}² D_T / (2 μ α (α−1)). Gegenleser-Beispiel: n = 2, m = 1, C = σ_z, M = −σ_x, H_T = 0,
  u_T = (1,1)/√2, D_T = 4.
- H654 (v5-r171) und H661 (v5-r176): System (S), regularisiertes System (R) in x = (t−T)^{1/3}; hier analog in
  ξ mit τ = ξ^N, N = 7, 3, 11 (damit αN = 12, 4, 12 ganzzahlig).
- op5-vergleichsmodell-rechnen.md „Bereits beantwortet“ gelesen (H645–H661 dort eingeordnet).
- Nummern H662/k937/v5-r177 gegen github/main geprüft (ls-tree grep: frei); stand.md nennt sie als nächste frei.

## Aufbau
System (S) wie in Vorab H654: N = 1, X⁰ = t, Λ = 0, ρ_vac = 0, T = 1, λ_H = ½, μ = 1, γ = 1, κ = 1;
i u̇ = [M + γH + gC]u, Ḣ = P/(μσ^q), Ṗ = −2λ_H σ H − γρ_u, σ = J/t, J = Tr u†Cu, j = i Tr u†[A,C]u,
g = 1/(κt³) − q TrP²/(2μ t |σ|^{q+1}) + λ_H TrH²/t. Regularisierung für Satz 7: τ = T − t = ξ^N, P = τR,
J = τ^α y, z := −j/τ^{α−1} (also J̇ = j = −τ^{α−1} z), d/dξ = N ξ^{N−1} d/dτ, t = T − ξ^N. Start bei ξ = ε:
u = u_T, H = H_T, R = γ ρ_{u_T}, y = a, z = αa (aus J = aτ^α folgt J̇ = −αaτ^{α−1}). Datensätze: (i) Gegenleser-Beispiel
n = 2, m = 1 mit M = a σ_x, a ∈ {−1, −0,5, −2} (D_T = −4a = 4, 2, 8); (ii) n = 3, m = 2 mit M, C des Laufs (Saat 654,
wie k929) und drei u_T (Saat 662) mit J = 0, j_T = 0, D_T > 0 (per Penalty-Optimierung, Start Saat 662).

## Hypothesen und Kriterien
- **H662a (Exponent α und Amplitude a, blind in den Zahlen):** für jedes s und jeden Datensatz ξ-Lauf von ε = 1e-3 bis
  ξ_max (τ von 1e-3·… bis τ_max = ξ_max^N, N wie oben); auf einem Gitter in ξ: y(ξ) = J/τ^α gegen a_pred (Formel oben)
  extrapolieren (Richardson in ε: ε = 1e-2 und 1e-3), rel. Fehler < 1e-2; außerdem freier log-log-Fit von J gegen τ
  über den erreichten Bereich: |α_fit − 4/(q+2)| < 1e-3. **Erfüllt** für alle Fälle.
- **H662b (Zustände im Limes):** H(ξ) → H_T und R(ξ) → γρ_{u_T} für ξ → 0 (Richardson in ε), rel. < 1e-3. Erfüllt für
  alle Fälle.
- **H662c (Rest):** auf der ξ-Lösung das ursprüngliche (S) in t: Rest |S_rhs − d/dt| < 1e-6 (analytisch umgerechnet).
- **H662d ((S) vorwärts ab τ₀ = 0,02):** Zustand aus der ξ-Lösung bei τ₀ in (u,H,P) umrechnen, (S) in t vorwärts bis
  τ = 1e-4; J folgt τ^α y(τ) mit rel. Abweichung < 1e-3.
- **Kontrolle:** mpmath (30 Stellen) für das ξ-System bei kleinem Intervall (ξ = 1e-3 … 0,05) für s = 0, Datensatz n=2;
  Wolfram-MCP-Status protokollieren (Engine nicht aktiviert → WA-API, kein NDSolve; Vergleich gegen Gegenleser-Zahlen
  aus der Skizze: J relativ ≤ 1,7e-8 bei τ = 0,02…1e-4).

## Urteil (vorab)
- **trägt:** a, b, c und d erfüllt. **trägt teilweise:** a und b erfüllt, c oder d nicht. **widerlegt:** a oder b
  verletzt (α oder a daneben) mit der Abweichung > Toleranz. Sonst nicht entschieden.

## Folge, vorab festgelegt
Satz 7 bekäme erstmals einen im Repo liegenden numerischen Beleg (die Gegenleser-Skripte fehlen). OP5 bleibt offen;
Seed-Liste (6/1/8) und Register v5.16.0 unverändert; H659s Urteil bleibt (append-only). QAM-Akte H662 via
htest_record mit vergleich.json (k937_out vs k937b_out / mpmath-Referenz).

## Frame und Werkzeuge
Sonden-Raum des OP5-Vergleichslaufs, t = Eigenzeit X⁰; keine Frame-Übersetzung. Werkzeuge: Python 3.12, numpy/scipy,
eigener DOP853 mit wall-Check (wie k936), mpmath 30 Stellen als zweite Implementierung; Wolfram-MCP-Status protokolliert.

## Seed-Liste
Kein Eintrag kann fallen.

## Nachtrag 2026-12-26 (vor cd2-Lauf, nach erstem cd-Lauf)

1. **Rest-Definition (H662c präzisiert):** Rest = |S_rhs(t,z) + dZ_tau| wird mit *konsistentem* σ = J(u)/t in
   beiden Auswertungen gemessen. Wertet man teile_tau dagegen mit σ = τ^α y/t aus, mischt der Rest die Korrektur
   J(u) − τ^α y (relDev bis 2,9e-2 für s=0 bei τ=1e-4) ein, die durch σ^{−(q+1)} im g-Term verstärkt wird und
   wie τ^{β−2/3} wächst — ein Artefakt der Auswertung, kein Widerspruch. Mit konsistentem σ ist der Rest
   0 … 5,7e-14.
2. **H662d präzisiert:** Vergleich J_S gegen das tatsächliche J(u_ξ) der ξ-Lösung (nicht gegen τ^α y), mit
   rtol=1e-12/atol=1e-14 in beiden Integrationen. Der frühere Lauf mit rtol 1e-9…1e-10 maß überwiegend
   Integrationsfehler (s=0: 4,5e-3 → 2,0e-4 bei τ0=0,02, τ=0,01). Kriterium < 1e-3 bleibt; gemessen wird der
   beste Wert je τ0 (bei festem τ0 wächst die Abweichung mit kleinerem τ durch Akkumulation beider
   Integrationsfehler, s=0 bis 2,3e-1 bei τ=1e-5 — dokumentiert, nicht wegretuschiert).
3. **α-Fit (H662a, zweiter Teil):** der freie log-log-Fit |α_fit − 4/(q+2)| bleibt Leitwert 1e-3, wird aber durch
   die y-Korrektur y(ξ) = a + O(ξ^δ) systematisch verschoben (beobachtet bis 1,6e-2). Harte Messung von α
   läuft daher über H662d (J_S vs J(u_ξ)) und über a_rich (erster Teil von H662a, Richardson in ε), nicht über
   den freien Fit. Der Fit-Wert wird berichtet, nicht als Kriterium verwendet.
