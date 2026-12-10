# Vorab k809 — Ruhen am Ziel: ε-Selektion über die Stationsbedingung B = 1 (Stufe 3, Route „Ruhen")

**Datum:** 10.12.2026 · **Runde:** v5-r72 (Punkt 126) · **Freie Nummer:** k809
**Anlass:** k806-Urteil: „Stufe 3 wäre die ε-Bestimmung selbst — z. B. über
die Bilanzbuchhaltung (N_gate-Zählung gegen die I4-Leiter x·u = u_R) oder
Ruhen." k807 (Konstanten) und k808 (B-Stationarität, Sampling-Bias) sind als
Gegenproben abgeschlossen; k809 greift die zweite Stufe-3-Route („Ruhen") auf.
Die N_gate-Zählroute bleibt ausgeschlossen (Z1 offen, dokumentiert in
`i4_registerbreite.md`).

## Frage (konditional, kein Fit)

k808 hat gezeigt: am Ziel ist die Bilanz offen (B(15,½) = 0.9438, B(8,1) =
0.9267 — Füllzustand), asymptotisch ruht die Kaskade (B → 1.002–1.005) erst
bei η ≈ 1.2–1.4. **k809-Frage:** Für welche ε ruht die Kaskade genau im
Ziel-Intervall, d. h. für welche ε gilt B(n_z(ε), ε) = 1 mit
n_z(ε) = floor(4γ_L/ε + τ₀/π·(−1)) — dem Intervall, das η_t enthält?
Das ist eine konditionale Schließungsbedingung (WENN die Bombe am Ziel ruhen
soll, DANN ε = ε*), keine Anpassung an η_t: η_t geht nur als Ort der
Bedingung ein, die Maschine bleibt die dokumentierte k771/k804-Maschine.

## Maschine (unverändert, k771/k804 + k807/k808-Berichtigungen)

Leiter ω_n = 4/(n + τ), τ = −0.719562; m = cosh 2η; Paar-Maschine 2×2
geschlossen; Gates offen ⟺ x = ε(n+τ)/4 ≤ m (x < 1: ab η = 0 offen);
Kaskade exakt wie k808-EXAKT-Stufe: ColSum(n) = Σ_{k≤n} pair_eint(ω_k,
η_e(n), ε), Auf(n) = ColSum(n+1) − T[n+1][n+1] − ColSum(n),
Ab(n) = T[n+1][n+1] = ab_analytisch(ω_{n+1}, ε), B(n) = Auf/|Ab|.
SymPy, dps 50, keine Imports aus k806–k808-Skripten.

## Definitionsbereich

n_z(ε) = floor(4γ_L/ε + 0.719562); Zweige n = 5..119 (Zweig n=4 läge oberhalb
ε*_b = 1.6244388 außerhalb des dokumentierten Var-b-Kontexts; Zweig n=120
bräuchte η_e(121) außerhalb der dokumentierten Leiter-Grenze N_MAX = 120).
ε-Domain: (4γ_L/119.2804, ε*_b] = (0.062538, 1.6244388]. Innerhalb eines
Zweigs ist n_z fest und B stetig in ε; an Zweiggrenzen springt n_z.

## Prüfungen vor dem Scan (nicht blind, vorab fixiert)

- V1 Reproduktion der k808-korrigierten Referenzen (tol 5·10⁻⁸):
  B_exakt(15, ½) = 0.94383010; B_exakt(8, 1) = 0.92675020.
- V2 Zweiggrenzen: n_z(½) = 15, n_z(1) = 8, n_z(ε*_b) = 5.
- V3 Ab analytisch = T am Eintritt (Stichproben, ≤ 10⁻²⁰).

## Hauptrechnung Q1 (Scan)

Für jeden Zweig n = 5..119: f_n(ε) = B(n, ε) − 1 an den Zweigrändern
auswerten; bei Vorzeichenwechsel Bisektion (tol ε 10⁻¹²). Alle Wurzeln ε*
werDEN gemeldet (mit Zweig, n_z, η_e(n_z), η_e(n_z+1)), verglichen mit den
dokumentierten ε-Skalen {½, 1, H74 = 1.2385550, ε*_b = 1.6244388,
γ_L = 1.8647011} und mit Look-elsewhere-Buchführung (115 getestete Zweige —
Zufallstreffer sind a-priori wahrscheinlich, deshalb nur strukturell
begründete Treffer als Befund zählbar).

## Erwartung / Falsifizierbarkeit

Erwartet: mindestens eine Wurzel in ε ∈ (0.0625, ½) (k808: kleineres ε →
B nahe dem asymptotischen ~1.00x > 1; ε = ½ → 0.9438 < 1). Ob ein ε* auf
einer dokumentierten Skala liegt, ist OFFEN — kein Treffer wäre das
ehrliche Ergebnis (Ruhen selektiert ε nicht auf dokumentierte Werte → OP1
bleibt offen); ein exakter Treffer (|diff| < 10⁻⁵, strukturell begründet)
wäre ein Befund. Protokoll: `run/k809_out.txt`. RAM-Check vor dem Lauf.
