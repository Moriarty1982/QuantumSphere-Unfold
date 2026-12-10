# Vorab k813 — Asymptotik des Ziel-Füllstands: g_n = B(n, 4γ_L/(n+τ)) für n → ∞

**Datum:** 10.12.2026 · **Runde:** v5-r76 (Punkt 130) · **Freie Nummer:** k813
**Anlass:** „weiter" nach k812 (2cd17e29): die Zweig-Suprema g_n wachsen
streng monoton — 0.904131 (n = 5) → 0.988402570 (n = 119), Supremum inkl.
Einzelpunkt ε_lo: 0.988487155135, alles < 1 (Abstand ≥ 0.0115). k812s
Grenzen notieren explizit: „Trend g_n ↑ lässt asymptotisch g_n → 1 vermuten
(n → ∞, jenseits von N_MAX — nicht untersucht)". k813 öffnet genau diese
Grenze: Ist die Schranke 0.9885 ein Endlichkeits-Effekt der dokumentierten
Leiter (N_MAX = 120), oder bleibt die Zielfüllung auch für große n
strukturell unter 1?

## Frage (deskriptiv/asymptotisch, kein Fit an Daten außerhalb der Maschine)

Für n ≥ 120 (jenseits der dokumentierten Leiter, rein maschinenintern):
1. Gilt g_n = B(n, 4γ_L/(n+τ)) → 1 für n → ∞?
2. Mit welcher Rate? Unter der Hypothese 1 − g_n ≈ c·n^(−α): messe α und c
   (log-log-Regression über die Stichprobe).
3. Falls α ≈ 1: c mit dokumentierten Skalen vergleichen
   {γ_L − 1, x_t = sech 2η_t, H74 = sinh²(2η_t)/2, ε*_b − 1, π·x_t/2, η_t,
   1} — deskriptiv, nur strukturell begründete Treffer zählen.
4. Konsequenz für k809/k812: g_n → 1 hieße — „Ruhen am Ziel" ist nur im
   Grenzwert unendlicher Leiter erreichbar, für jede ENDLICHE dokumentierte
   Leiter bleibt die Route leer (k812 wird asymptotisch begründet);
   L < 1 (gesättigt unter 1) wäre die stärkere Aussage.

## Konfiguration an den Stützstellen (aus der k812-Struktur)

An der Stelle ε_n = 4γ_L/(n+τ) gilt exakt: x_n = ε_n(n+τ)/4 = γ_L, d. h.
η_e(n, ε_n) = η_t und m_n = cosh 2η_t = γ_L; ferner x_{n+1} =
γ_L(1 + 1/(n+τ)). Die Familie g_n ist die Zielfüllung genau dann, wenn das
Ziel am Eintritt von Intervall n sitzt (k812-Zweigrand). Kein freier
Parameter.

## Maschine (unverändert, k771/k804 + k807/k808-Berichtigungen)

EXAKT-Methode wie k808–k812: Spaltensummen an den Eintrittspunkten, Ab
analytisch (√(ω²+m²) − (ω+m))/2 am Eintritt, B(n) = (S₁ − S₂)/|Ab| mit
S₁ = Σ_{k≤n} pair(ω_k, m_{n+1}), S₂ = Σ_{k≤n} pair(ω_k, m_n), Leiter
ω_n = 4/(n+τ), τ = −0.719562. SymPy, dps 50, **keine Imports aus
k806–k812-Skripten**.

## Prüfungen vor dem Scan (nicht blind, vorab fixiert)

- V1 k812-Anker (tol 5·10⁻⁹): g_119 = B(119, 4γ_L/(119+τ)) = 0.988402570270;
  g_5 (trunkiert) = B(5, ε*_b) = 0.904131071.
- V2 k811-Link (tol 5·10⁻⁸): B_exakt(119, 0.2) = 0.99910751.
- V3 Ab analytisch = pair_eint am Eintritt (Stichproben, ≤ 10⁻²⁰).
- V4 Eintrittsfähigkeit: x_n = γ_L ≥ 1 an allen Stützstellen (assert).

## Hauptrechnung

- Q1 Brücke n = 119..150 (alle n; schließt sauber an die k812-Tabelle an)
  + geometrische Stichprobe n ∈ {160, 200, 250, 315, 400, 500, 630, 800,
  1000, 1250}. Monotonie der Stichprobe wird geprüft (Verstöße gemeldet).
- Q2 Rate-Fit: (n, 1 − g_n) log-log, lineare Regression → α, c; Residuen
  gemeldet. Alternativ exponentielle Rate würde sich als Krümmung zeigen.
- Q3 Skalenvergleich von c (falls α ≈ 1) mit den dokumentierten Skalen
  (Liste oben); Look-elsewhere-Hinweis: 1 Konstante × 7 Skalen.
- Q4 Urteil je nach Grenzwert-Verhalten (Alternativen vorab fixiert):
  (i) g_n → 1 mit gemessener Rate — k812s Leere wird asymptotisch begründet
  (endliche Leiter nie voll am Ziel);
  (ii) g_n → L < 1 — stärker, die Zielfüllung sättigt unter 1;
  (iii) kein sauberes Potenzgesetz — Bericht der Kurve, keine Zwangsdeutung.

## Grenzen

N_EXT = 1250; Rate-Fit empirisch (Stichprobe, kein Beweis); n > 120 liegt
jenseits der dokumentierten Leiter — die Aussage ist maschinenintern
(k771/k804-Maschine fortgesetzt), keine physikalische Behauptung über
Rungs jenseits von N_MAX; keine Vorhersage wird angetastet.

## Buchführung

Keine neue H-Nummer, keine Vorhersage berührt, Register v5.12.0
unverändert; H-Nummer nur falls c oder α strukturell identifiziert wird.
Protokoll: `run/k813_zielfuellung_asymptotik_out.txt`. Nächste freie
Nummern danach: H545, k814, Punkt 131.
