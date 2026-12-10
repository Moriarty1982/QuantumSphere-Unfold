# Vorab k810 — Ruhekarte: η_Ruhe(ε) — wo die Kaskade entlang der Leiter ruht

**Datum:** 10.12.2026 · **Runde:** v5-r73 (Punkt 127) · **Freie Nummer:** k810
**Anlass:** Abschluss der Hydrostatik-Bilanz (k806 L2/L3 → k808 B-Stationarität
→ k809 Ruhen am Ziel geleert). Offen ist die descriptive Frage: WO ruht die
Kaskade als Funktion von ε? k808 lieferte Stichproben (ε=½: Kreuzung zwischen
n = 48 und 61; ε=1: zwischen n = 19 und 33 — η ≈ 1.2–1.4). k810 vermessen die
ganze Karte und prüft sie gegen dokumentierte η-Skalen.

## Frage (descriptiv, kein Fit, keine Schließungsbehauptung)

Für festes ε: erste Kreuzung B(n, ε) = 1 entlang der Leiter
(n = n_first(ε)..119) → n*(ε), η_Ruhe(ε) ∈ [η_e(n*), η_e(n*+1)).
ε-Gitter (Wahl dokumentiert): 0.1, 0.15, 0.2, 0.3, 0.4, 0.5, 0.7, 1, 1.3,
1.6 (alle ≤ ε*_b = 1.6244388). Vergleich der η_Ruhe-Werte mit den
dokumentierten η-Skalen {η_t = 0.617530, π·x_t/2 = 0.842375 (k805
Selbstverlinkungs-Stop), η_min(1) = 0.57311, η_min(½) = 0.44069, η_max = 3}
mit Look-elsewhere-Buchführung (bis zu 10 ε × 5 Skalen — Zufallstreffer
wahrscheinlich, nur strukturell begründete Treffer zählen).

## Maschine (unverändert, k771/k804 + k807/k808-Berichtigungen)

Wie k808/k809: Leiter ω_n = 4/(n + τ), τ = −0.719562; Paar-Maschine 2×2
geschlossen; Gates offen ⟺ x = ε(n+τ)/4 ≤ m; B(n, ε) = Auf/|Ab| über
Spaltensummen an den Eintrittspunkten, Ab analytisch, dps 50, SymPy, keine
Imports aus k806–k809-Skripten.

## Prüfungen vor der Karte (nicht blind, vorab fixiert)

- S1 k808-Profilanker (EXAKT-Methode, halbe ulp der 4-stelligen Notierung):
  B(48, ½) = 0.9988 (5·10⁻⁵), B(61, ½) = 1.001 (5·10⁻⁴), B(19, 1) = 0.994
  (5·10⁻⁴), B(33, 1) = 1.004 (5·10⁻⁴).
- S2 k809-Referenzen (tol 5·10⁻⁸): B(15, ½) = 0.94383010, B(8, 1) = 0.92675020.
- S3 Ab analytisch = Paar-Termin am Eintritt (Stichproben, ≤ 10⁻²⁰).

## Hauptrechnung Q1 (Karte)

Pro ε: Scan n = n_first..119 (Schritt 1, Abbruch nach erster Kreuzung +
Kontrollen am Leiterende), Bisektion auf B = 1 (tol ε 10⁻¹²) → n*(ε);
Bericht: n*(ε), η_Ruhe-Intervall [η_e(n*), η_e(n*+1)), B-Asymptote bei
n = 119. Falls kein Kreuzung bis 119: „kein Ruhen innerhalb der
dokumentierten Leiter" für dieses ε. Danach: Ist η_Ruhe(ε) näherungsweise
ε-unabhängig (eigene Ruheskala der Maschine)? Vergleich mit den
dokumentierten η-Skalen (s. o.).

## Erwartung / Falsifizierbarkeit

Erwartet (aus k808-Stichproben): η_Ruhe ≈ 1.2–1.4, möglicherweise
näherungsweise ε-unabhängig. Ein Treffer auf π·x_t/2 = 0.8424 oder η_t wäre
überraschend (beide liegen unter den k808-Stichproben); wäre er strukturell
begründet, ein Befund — sonst ehrliche Look-elsewhere-Einordnung. Kein
Schließungsanspruch: OP1 bleibt offen (k809 hat beide Stufe-3-Routen
geleert/als offen dokumentiert). Protokoll: `run/k810_out.txt`.
RAM-Check vor dem Lauf.
