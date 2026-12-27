# Vorab-Notiz H668: Zählregeln-Vergleich unter der H666-Bedingung (DL/M, ABCK, Casimir/glatt)

**Stand:** 27.12.2026, vor der Rechnung festgelegt. **Teilweise blind** (partial): die Zählregeln, ihre γ-Werte (γ_M, γ_T, γ_P aus H629/k904) und die Relationen β_sym = √((γ_L−1)/(γ_L+1)), γ_L = γ_M/γ_T = κ_DL/M/κ_ABCK liegen im Bestand vor (nicht blind); blind sind die Generizitäts-Statistik unter Flächen-Störung (Saat 668), der Vergleich gegen den exakten Katalog und die Frage, ob eine Regel β_sym exakt liefert. Autorzitat: „an op1 weiterarbeiten“, Kandidat 2 (27.12.2026).

## Vorwissen geprüft

- **Frame-Werkzeug-Matrix, Zeile „Zählregeln“** (notes/anleitungen/frame-werkzeug-matrix.md:69): DL, ABCK, Casimir/glatt — jeweils eine Zählung, kein Frame; Zustandszahlen.
- **H667 / v5-r182** (op1_h666_zaehlung_h667): Ring-Zählfamilie unter der H666-Bedingung generisch (kein exaktes Nullwerden, 0/3584 unter Störung), selektiert aber nichts; OP1 offen, S2 gesetzt.
- **H629 / v5-r146** (k904): γ_T, γ_M, γ_P als Wurzeln der Zählgleichungen (Gewicht 1 single, 2, n+1 über Casimir-Flächen A_n = √(n/2·(n/2+1))).
- **Seed_Liste** (notes/research/Seed_Liste.md): Z1 = β_sym = 0,5494056 gesetzt über S2; γ_L = γ_M/γ_T (H519); C1: in S2 „nur die zwei Kern-Moden zählen“.
- **v4100-post-release-layers.tex:615/906/1145**: β_sym = (γ_L−1)/(γ_L+1) als Ω_M, γ_L = κ_DL/M/κ_ABCK = 1.864700, κ_ABCK = ln2/(4π√3), Paar DL/M mit ABCK liefert β = 0.54941 (0.6σ im m_W-Fenster); SU(2)-Paar (weight 2j+1) gives 2.1515 and misses.
- **H666 / v5-r181**: Abschlussbedingung „kein exaktes Nullwerden fast überall“.

## Aufbau

Skript `k943_op1_zaehlregeln.py` (k943), Ausgabe `k943_out.txt` + `k943_daten.json`; unabhängige Gegenprobe `k943b_gegenprobe.py` (math + Bisektion, Wolfram Engine nicht aktiviert — Grund wie in H667), `k943b_out.txt`; `vergleich.json`.

Zählregeln: **DL/M** = Gewicht 2 auf allen Spins (γ_M via gam_count(weight=2)); **ABCK** = j=1/2 (γ_T via 2·exp(−2π g A_1)=1; analytic κ_ABCK = ln2/(4π√3) als Kontrolle); **Casimir/glatt** = Gewicht n+1 (γ_P via gam_count(n+1)). Arbeitspräzision mpmath 40 Stellen, Residuen < 1e-30.

## Frame und Versatz

Rechen-Frame: keiner — rahmenfreie Zählungen und Zahlen (Matrix-Zeile „Zählregeln“). Invariant: β_sym, γ_L; übersetzt wird nichts. Das m_W-Fenster [0.545, 0.570] (v4.9.0-r61) dient nur als Vergleichswert, nicht als Kriterium. Offene Wahl: keine.

## Hypothesen und Kriterien

- **H668a (Wurzeln pro Regel):** Jede der drei Zählgleichungen hat genau eine Wurzel im Suchintervall, Residuum < 1e-30. γ_L = γ_M/γ_T, β_pair = √((γ_L−1)/(γ_L+1)). Bericht: γ_M, γ_T, γ_P, γ_L, β_pair (25 Stellen).
- **H668b (H666-Generizität pro Regel):** Flächenstörung A_n → A_n·(1+δ), δ gleichverteilt in [−1e-3, 1e-3], 64 Versuche (Saat 668) je Regel. Katalog exakter Werte: {p/q : q ≤ 100} ∪ {ln2/(4π√3), π/√3, ln2, √2/π, 1/π, π/4}. Kriterium: Anteil der gestörten Wurzeln innerhalb 1e-12 eines Katalogwerts ist 0/192 — exakte Werte nur auf Maß-null-Familien (konsistent mit H666).
- **H668c (Zählwert vs. Postulat):** |β_pair − β_sym| mit β_sym = 0,5494056. Kriterium: < 1e-9 hieße exakte Lieferung (Herleitung); erwartet ≈ 4e-6 (nur Fenster-Treffer, 0.6σ). Gleicher Vergleich für Casimir/glatt allein (γ_P-basiertes β) und ABCK allein.
- **H668d (Folge, vorab festgelegt):** Liefert keine Regel β_sym exakt, bleibt OP1 offen und S2 gesetzt; alle drei Regeln sind unter H666 verträglich (generisch). Urteil „trägt teilweise“, wenn a+b erfüllt und c nicht-exakt. Seed-Liste und Register unverändert. Kein OP wird geschlossen.

## Folge, vorab festgelegt

Bei c nicht-exakt: die H666-Bedingung schließt keine der Zählregeln aus, aber keine liefert β_sym als exakten Zählwert — OP1 bleibt an der Herleitung aus der Kaskadendynamik offen. Keine Aussage über OP2–OP5.
