# v5-r59: Das Exoten-Audit — Ring- × Blatt-Schließung gekoppelt (Punkt 113)

Runde mit einer Rechnung (k795, exakt in sympy/Fraction, **nicht blind** —
Vorab-Kriterien P0–P5 im Skriptkopf), am 10.12.2026 (Commit fe4b56f8). Anschluss
an k793: dort war der Befund „erster Re-Treffer erst (41, 75)“ der Grund, K = 2
als minimal tragfähig zu nehmen — aber der Scan hatte die dokumentierte
Blatt-Schließung (k781/k782, ganzzahliges (w, n), Blatt-Gitter
β = 4w/(2k + τ₀/π)) nicht auferlegt. k795 koppelt beide Schließungen: **Ring
β = K·r/(k+c) UND Blatt β = 4w/(2k + τ₀/π) müssen dieselbe Lösung beschreiben.**
Register v5.9.0, v5.10.0, v5.11.0 und v5.12.0 (v5-r43) unverändert (eingefroren).
Seed-Liste: **6 Zahlen, 1 Bit, 8 strukturelle Setzungen** (gleich).

Ordner: `notes/research/op1_topologie_pruefung_2026_12_09/` (k795 mit
`run/`-Ausgabe; Wolfram-Gegenprobe: NACHHOL-Liste im
`../op_stelle_aufbau_2026_12_09/`).

| Teil | Inhalt | Urteil |
|---|---|---|
| P1 (exakt) | Identität **w = K·r/2** — Ring- und Blatt-Bedingung mit τ₀/π = 2c nach w aufgelöst; Korollar: Blatt-Ganzzahligkeit w ∈ ℤ ⟺ **K·r ∈ 2ℤ** — die k782-Physik ist eine harte Nebenbedingung an JEDE gekoppelte Lösung; die Invariante K·r = 2w ist H280s „Rate 2“ = 2·w_min (w_min = 1) | erfüllt, exakt |
| P2 (exakt) | **ceil-Familie z = ⌈d·K_perp⌉** — Tiefe r ≥ d und tragfähig r − 1/K_perp < d geben ein Intervall der Länge 1: GENAU EIN Kandidat (z, r = z/K_perp) je K_perp; r(1) = r(2) = 1, r(3) = r(6) = 2/3, r(4) = 3/4; der r < 1-Zweig ist erstmals scanbar (k790: K fest; k793: r = 1 fest — beide sahen ihn nicht) | erfüllt, exakt |
| P3 Joint-Scan (k ≤ 2000, K_perp ≤ 100) | 708 Blatt-Fenstermitglieder, 11 203 Repräsentanten; **k = 1, 2, 3 und 5…9 LEER**; **k = 4 GENAU 4 Repräsentanten** {(2,1,1,1), (2,2,2,1), (3,3,2,2/3), (3,6,4,2/3)} — alle w = 1, alle β = 2/(4+c) **exakt identisch** (K·r = 2 = 2w); erstes Blatt-Mitglied nach k = 4: (w, k) = (26, 95) (Hand-Prognose vor dem Lauf bestätigt); 696 weitere Blatt-Mitglieder bis k = 2000 | erfüllt |
| P3.g (41, 75) blatt-tot | k = 75 ist KEIN Blatt-Gitter-Mitglied; exakte Begründung: K = 41 prim erzwingt, dass 41 K_perp teilt (ggT(41, 2w) = 1 für 2w ≤ 40), aber die tragfähig-Schranke gibt K_perp < 27,7 < 41 — Widerspruch; **(41, 75) ist tot in JEDER Repräsentation, ohne jedes Minimalitätsprinzip** | erfüllt (Ausschluss exakt) |
| P4 Achsen-Karte am k = 4 | K-minimal, z-minimal und K_perp-minimal wählen je (2, 1, 1, 1); r-maximal das k790-Paar {(2,1,1,1), (2,2,2,1)}; kein Rivale überlebt irgendeine Achse; die Rivalen teilen (β, k, n, w) **exakt** mit dem Ausgang — das dokumentierte Ausgang ist der DURCHSCHNITT aller natürlichen Achsen; die Repräsentations-Ebene (K, K_perp, z, r) ist achsenabhängig, die Invariante K·r = 2w nicht | erfüllt |
| P5 die 1418 k793-Exoten am Blatt-Filter | von 1419 Treffern (r = 1, ohne Blatt-Filter): **711 (50,1 %) blatt-tot** (ungerades K → w = K/2 ∉ ℤ), **708 (49,9 %) filter-lebendig** (gerades K) — diese bleiben **k-minimalitäts-tot** (k > 4 = k_min); erster Blatt-überlebender „Exot“ ist (2, 4) — die eigene k = 4-Lösung; der erste GENUIN NEUE ist (K, k) = (52, 95) (w = 26) | erfüllt |

Kern:
- **Hergeleitet (exakt):** die Identität w = K·r/2 samt Korollar (Blatt-Ganzzahligkeit
  ⟺ K·r ∈ 2ℤ; Invariante K·r = 2w = 2·w_min), die ceil-Familie z = ⌈d·K_perp⌉
  (genau ein Kandidat je K_perp, Intervall der Länge 1), der blatt-tote Ausschluss
  von (41, 75) OHNE Minimalitätsprinzip (K = 41 prim → 41 als Teiler von K_perp
  nötig; tragfähig-Schranke K_perp < 27,7 — Widerspruch), die Achsen-Karte am
  k = 4 (die Rivalen teilen (β, k, n, w) exakt mit dem Ausgang).
- **Scan-Ergebnisse (Joint-Scan k ≤ 2000, K_perp ≤ 100):** k = 1, 2, 3 und 5…9
  leer; k = 4 genau 4 Repräsentanten, alle w = 1 mit β = 2/(4+c) exakt identisch;
  erstes Blatt-Mitglied danach (w, k) = (26, 95); die 1418 k793-Exoten: 50,1 %
  blatt-tot (ungerades K), 49,9 % filter-lebendig aber k-minimalitäts-tot; erster
  genuin neuer Blatt-überlebender (52, 95).
- **Urteil:** H280/H283 folgen modulo (i) der Ganzzahligkeits-Lesart und
  (ii) k-Minimalität **auf dem Blatt-Gitter** — K-Minimalität ist kein
  selbstständiges Prinzip mehr. Die Wandkette nach k795: Monodromie-Struktur
  (erzwungen) + minimale Varianz K_perp ≠ 0 (erzwungen) + Rate K·r = 2w
  (hergeleitet — Ring- × Blatt-Kopplung, die Blatt-Ganzzahligkeit als
  Nebenbedingung an jede Lösung) + k-Minimalität auf dem Blatt-Gitter
  (Auswahlachse — liefert k = 4, w = 1, β = 2/(4+c) eindeutig) + Meridianrate
  K_perp ∈ {1, 2} (Richtung offen, V10) + Abkopplung (erzwungen, k791 + k792) +
  Träger-Lesart (getragen) + H540 offen.
- **Nicht bewiesen:** die K ∈ ℤ-Lesart des Rings ist Lesart geblieben (k793);
  das Minimalitätsprinzip ist als k-Minimalität auf dem Blatt-Gitter präzisiert,
  aber nicht aus dem Bestand gefolgt.
- **Grenzen:** der Joint-Scan cappt K_perp ≤ 100 (die ceil-Familie ist für alle
  K_perp bewiesen; das erste Blatt-Mitglied (26, 95) hat K_perp ≤ 6 — der Cap
  schneidet vor k = 95 nichts ab); die Wolfram-Gegenprobe stand bei der Runde
  aus (NACHHOL_WOLFRAM, k795 ergänzt) und wurde noch am 10.12.2026 nachgeholt
  (Sammelausgabe k790–k795, PR #899; Schranke im (41, 75)-Ausschluss dort
  ≈ 27,73178 < 41).

Guards unverändert; OP1–OP5, C5, C6/T2 offen (OP1 bleibt offen — Stelle nicht
gebaut, K_perp-Richtung {1, 2} entscheidbar (V10) aber offen, H540 offen).
Register v5.12.0 unverändert, Seed-Liste gleich.
Keine Veröffentlichung, kein Zenodo-Schritt.
Nächste Runde: v5-r60; nächste freie Nummern ab H543, k796, Punkt 114 (gegen main
und offene Zweige prüfen).
