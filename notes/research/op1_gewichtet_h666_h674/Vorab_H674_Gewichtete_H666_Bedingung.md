# Vorab-Notiz H674: H666-Abschlussbedingung auf die gewichtete Ring-Zählung — selektiert ein k*, das β_sym liefert? (Kandidat 1)

**Stand:** 27.12.2026, vor der Rechnung festgelegt. **Teilweise blind** — Autor „Kandidat 1“. Nicht blind (lagen im Bestand vor): Ring-Zählgleichung und ihre 72 Wurzeln (H667/k942, v5-r182: 56 Wurzeln, min|k*−n| = 6,1555e-3, MC 0/3584), die Zählregeln DL/M (Gewicht 2), ABCK (j=1/2), Casimir/glatt (Gewicht n+1) mit γ_T/M/P (H629/k904, H668/k943), die Wandkette-Leiter β_k = 2/(k + τ₀/2π) (v5-r48–r59, OP1-Abschnitt), β_sym = 0,5494056 (Z1, ±5e-8). Blind ist die gewichtete Rechnung selbst.

## Vorwissen geprüft

- `notes/research/op1_h666_zaehlung_h667/k942_op1_h666.py`: F(k; area, g, rng, γ) = 0, areas A1/A2/A3, g ∈ {1,2}, rng ∈ {Z, N0}, γ ∈ {T,M,P}; 36 Gleichungen je Drehsinn s = ±1; τ₀ = −2·atan(3/√2), c = τ₀/(2π).
- `notes/research/op1_zaehlregeln_h666_h668/` (H668/k943): Gewichte der Zählregeln — DL/M: w(n)=2; ABCK: j=1/2 (nur A₁, Gewicht 2j+1=2); Casimir/glatt: w(n)=n+1. β_pair = √((γ_L−1)/(γ_L+1)), γ_L = γ_M/γ_T = 1,86469976460937.
- OP1-Abschnitt Offene-Probleme: Wandkette-Leiter β_k = 2/(k + τ₀/2π); k=4 vom m_W-Fenster gewählt (H549), nicht hergeleitet.
- Frame-Werkzeug-Matrix Zeile „Zählregeln“ (2.2, belegt): Zustandszahlen invariant; Z1 bleibt Setzung.

## Aufbau

- Gewichtete Ring-Gleichungen: F_w(k; area, rng, γ, rule) = Σ_n w_rule(n)·exp(−2πγ·Ã_n(k)) − 1 über die Areas A1/A2/A3 (A2 abgeschnitten wie k904, Fehler < 1e-30), rng ∈ {Z, N0}, γ ∈ {T,M,P}, rule ∈ {DL/M: w=2; ABCK: nur n=1 mit w=2 (geschlossen); Casimir: w(n)=n+1}. Neue Familien gegen H667: Casimir-gewichtet auf A1/A2/A3 (18 Gleichungen je s); DL/M und ABCK als Kontrolle.
- Wurzeln k* je Gleichung (Grid + mpmath-Feinauflösung, Residuen < 1e-30).
- Readout (vorab festgelegt): Wandkette-Leiter β(k*) = 2/(k* + τ₀/(2π)).
- Skript `k949_op1_gewichtet_h666.py` (mpmath 40 Stellen, numpy grid wie k942), Ausgabe `k949_out.txt` + `k949_daten.json`; Gegenprobe `k949b_gegenprobe.py` (unabhängig, math + Bisektion; Wolfram Engine nicht aktiviert, dokumentiert).

## Frame und Versatz

- Werkzeug: „Zählregeln“ (Matrix 2.2, belegt) — Zählgleichungen frame-invariant (Zustandszahlen); Vergleich der Readouts in M (β_sym ist M-Wert). Kein Transportfaktor. Offene Wahl: keine.

## Hypothesen und Kriterien

- **H674a (Selektion):** ∃ gewichtete Gleichung mit Wurzel k* und |β(k*) − β_sym| ≤ 5e-8 (β(k) = 2/(k + τ₀/2π)). Urteil „trägt“ gdw. mindestens ein Treffer.
- **H674b (H666-Bedingung auf die gewichteten Gleichungen):** min |k* − n| über alle gewichteten Wurzeln > 1e-8 (kein exaktes Nullwerden); Bericht des Minimums.
- **Kontrolle K0:** ungewichtete Familien reproduzieren H667: 56 Wurzeln gesamt, min|k*−n| = 6,1555e-3 (k* = 1,99384452417974871), |F(4)| min = 0,124.
- **K1 Stoerungs-MC:** Saat 674, N = 64 Familien, δ ∈ [−1e-3; 1e-3] auf γ_T/M/P: Anteil der gestörten gewichteten Gleichungen mit |k*−n| < 1e-8 muss 0 sein.
- **K2 Zufallskontrolle:** alle β(k*)-Werte gegen alle numerischen Register-Werte mit 5e-8 zählen; Erwartung berichten.

## Folge, vorab festgelegt

- Trifft H674a: gewichtete Zählung selektiert ein k* mit β(k*) = β_sym → OP1 global einen Schritt näher; Seed-Liste prüfen (Z1/S2 nur mit weiterer Herleitung).
- Trifft nichts: „widerlegt“ für die gewichtete Variante — OP1 bleibt global offen, S2/Z1 gesetzt, Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.16.0 unverändert. Kein OP wird als geschlossen dargestellt.
