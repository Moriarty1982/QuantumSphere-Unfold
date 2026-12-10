# v5-r57: Der K-Scan — die Ringrate K = 2 als minimale tragfähige Rate (Punkt 111, k793)

Runde mit einer Rechnung (k793, exakt in sympy + mpmath dps 80; **nicht blind** — Vorab-Kriterien
P0–P5 im Skriptkopf, vor der Auswertung fixiert). Ergebnis in einem Satz: die Ringrate K, in k790
noch fest (H280), ist ganzzahlig freigegeben — der Scan über k = 1…2000 zeigt: k = 1, 2, 3 ohne
ganzzahliges K (Intervalle um 0.352/0.901/1.451), **k = 4 erzwingt K = 2 eindeutig** (Intervall
[1.998735, 2.001320], Margins 1.27·10⁻³ / 1.32·10⁻³ — exakt dank des neuen Irrationalitäts-Lemmas
c = τ₀/2π ∉ ℚ), kein weiterer Treffer für k ≤ 20, erster Re-Treffer erst (K, k) = (41, 75), 1418
Treffer bis k = 2000 — **K = 2 ist die minimale tragfähige ganzzahlige Ringrate; K = 1 ist
strukturell tot; die H280/H283-Setzungen werden zur Folgerung** modulo (i) der
Ganzzahligkeits-Lesart und (ii) des Minimalitätsprinzips, das die Kette bereits trägt. Anschluss
an k790 (Punkt 108: K_perp freigegeben, K = 2 festgehalten). Punkt 111 der OP1-Erkundung („OP1:
Verhältnis-Herkunft und Stelle aufbauen"), am 10.12.2026 (Commit k793, 00:16). Register v5.9.0,
v5.10.0, v5.11.0 und v5.12.0 (v5-r43) unverändert (eingefroren). Seed-Liste: **6 Zahlen, 1 Bit,
8 strukturelle Setzungen** (gleich). Rundentext: Label `sec:v5-r57-k-scan-ringrate`, Teil
v5-r57.1.

Ordner: `notes/research/op1_topologie_pruefung_2026_12_09/` (k793 mit `run/`-Ausgabe;
Wolfram-Nachhol-Liste: `notes/research/op_stelle_aufbau_2026_12_09/NACHHOL_WOLFRAM.md`).

| Teil | Punkt | Inhalt | Urteil |
|---|---|---|---|
| r57.1 | 111 (k793) | **Der K-Scan:** P0 — Kontrollen + **Irrationalitäts-Lemma (neu, exakt): c = τ₀/2π ∉ ℚ** — cos(τ₀) = cos(2·arctan(3/√2)) = −7/11 (sympy-exakt); wäre τ₀/π ∈ ℚ, dann wäre 2cos(τ₀) = −14/11 als 2cos(2πq) = ζ + ζ⁻¹ algebraisch ganz, als rationale Zahl also eine ganze Zahl — Widerspruch; β⁺ = 2/(4+c) 30 Stellen …4768; die k790-Ausgänge (1,4,1)/(2,4,2) ausgangsinvariant. P1 (exakt) — die Kette verallgemeinert sich zu **β = K/(k+c)** (die k784-Beziehung β = 2r/(k+c) ist der Spezialfall K = 2, r = 1); die Gittertiefe r = 1 ist K_perp-seitig verankert und K-unabhängig; die Blatt-Zeile n = 2k gilt K-verallgemeinert exakt. P2 — **DER K-SCAN (exakt):** für k = 1…2000 das Intervall [w₁(k+c), w₂(k+c)] ∩ ℤ — k = 1, 2, 3 **LEER** (Intervalle [0.3515, 0.3520], [0.9006, 0.9018], [1.4497, 1.4515]); **k = 4: genau {2}** (Intervall [1.998735, 2.001320], Margins 1.27·10⁻³ / 1.32·10⁻³ — exakt, da die Endpunkte irrational sind (P0) und die Margins ≫ dps-80-Fehler); kein weiterer Treffer für k ≤ 20; erster Re-Treffer (K, k) = (41, 75), β = 0.549302 — **1418 Treffer bis k = 2000**, dicht erst ab Fensterbreite ~1 (k ≳ 1408); Parallel ohne K-Ganzzahligkeit: kontinuierliches Intervall [1.9987, 2.0013] ∋ 2 (Fit-Status wie k790). P3 — K_perp beim hergeleiteten k = 4: z-Minimalität bei r = 1: 1 − 1/K_perp < d ⟺ K_perp ≤ 2.219 → **{1, 2}** (k790 reproduziert, jetzt ohne freies k); die Richtungsfrage (eine Rate vs. zwei — H280 spricht von einer) bleibt offene Lesart | Erkundung (exakt, P0–P3; **K = 2 minimal tragfähig, H280/H283 zur Folgerung**) |

Kern:
- **Hergeleitet (neu, exakt):** das Irrationalitäts-Lemma c = τ₀/2π ∉ ℚ (über cos(τ₀) = −7/11 und
  Niven-artige Ganzheits-Argumentation) — es macht die k = 4-Margins zu exakten Aussagen; die
  K-verallgemeinerte Kette β = K/(k+c) (die k784-Beziehung als Spezialfall K = 2, r = 1).
- **Scan (exakt):** k = 1, 2, 3 leer; k = 4 erzwingt K = 2 eindeutig; kein weiterer Treffer bis
  k = 20; erster Re-Treffer (41, 75); 1418 Treffer bis k = 2000, dicht erst ab k ≳ 1408.
- **Urteil:** K = 2 ist die MINIMALE TRAGFÄHIGE ganzzahlige Ringrate; K = 1 strukturell tot; mit
  K = 2 folgt H283 (Ganghöhe π = 2π/K) mit — die beiden Setzungen waren dieselbe Zahl doppelt
  gezählt; die H280/H283-Setzungen werden zur **Folgerung** modulo (i) der Ganzzahligkeits-Lesart,
  (ii) des Minimalitätsprinzips (z-Minimalität, k-Minimalität, minimale Varianz) — das
  Minimalitätsprinzip ist damit die tragende Auswahlachse der Wandkette.
- **Rest-Struktur (verkürzt gegen k792):** Monodromie-Struktur (erzwungen) + minimale Varianz
  (erzwungen) + Rate K = 2 hergeleitet (neu) + Meridianrate K_perp ∈ {1, 2} (Richtungsfrage offen)
  + Abkopplung (erzwungen, k791 + k792) + Träger-Lesart (getragen) + Bit H540 (offen).
- **Grenzen:** K ∈ ℤ ist Lesart, nicht hergeleitet (ohne sie dünne kontinuierliche K-Intervalle je
  k); die Minimalitäts-Fortsetzung auf K ist ein Prinzip-Schritt; exotische Lösungen (ab (41, 75))
  sind formal lebendig und nur durch Minimalität ausgeschlossen; Wolfram-Gegenprobe stand bei
  Rundenende aus.

Guards unverändert; OP1–OP5, C5, C6/T2 offen. Register v5.12.0 unverändert, Seed-Liste gleich
(6 Zahlen, 1 Bit, 8 Setzungen). Keine Veröffentlichung, kein Zenodo-Schritt.
Nächste Runde: v5-r58; nächste freie Nummern ab H542, k794, Punkt 112 (gegen main und offene
Zweige prüfen).
