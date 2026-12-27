# Vorab-Notiz H680: Ist β_sym identisch mit dem Zählwert β_pair (DL/M–ABCK-Paar) auf volle Präzision?

**Stand:** 27.12.2026, vor der Rechnung festgelegt. **Teilweise blind** — Autor „alle drei“ (Kandidat 2 von 3 für OP1 global). H668 (v5-r183, k943) verglich β_pair mit dem 7-stelligen Registerwert β_sym = 0,5494056 und fand |d| = 4,1e-8 (Rundungsfenster, Kriterium 1e-9 verfehlt). Gegen den vollen r67-Referenzwert β_sym = 0,5494056410 (10 Stellen) liegt β_pair = 0.54940564097452899867 jedoch nur 2,5e-11 entfernt — das ist hier blind und wird getestet.

## Vorwissen geprüft

- H668/k943: Zählgleichungen — DL/M (Gewicht 2): Σ_{n=1}^{2000} 2·exp(−2πγ_M·√(n/2·(n/2+1))) = 1 → γ_M = 0,23753295796592066; ABCK (j=½): 2·exp(−2πγ_T·√(3)/2) = 1 → γ_T = ln2/(π√3) = 0,12738402314094803; Casimir/glatt: Σ (n+1)·exp(−2πγ_P·A_n) = 1 → γ_P = 0,27406685823282999. γ_L = γ_M/γ_T = 1,86469976460937, β_pair = √((γ_L−1)/(γ_L+1)) = 0,54940564097452899867.
- r67-Referenz: β_sym = 0,5494056410 (10 Stellen, aus dem Postulat), γ_L = 1,8646997646. Register Z1: β_sym = 0,5494056 (7 Stellen, Rundung ±5e-8); γ_M = γ_BI = 0,2375330 (Postulat-Wert, 7 Stellen).
- v5-r184: OP1 lokal geschlossen im erklärten Rahmen; global offen = Herleitung von β_sym.

## Aufbau

- K0: H668/k943-Werte auf 15+ Stellen reproduziert (γ_M, γ_T, γ_P, γ_L, β_pair, Residuen < 1e-30).
- **H680a (Kern):** |β_pair − β_sym_voll| mit β_sym_voll = 0,5494056410. Kriterium: ≤ 5e-8 → Treffer (Herleitung auf volle Präzision); zusätzlich Bericht von |d| (erwartet ~2,5e-11).
- **H680b (Kette):** |γ_M(Zählung) − γ_BI(Postulat, 7 Stellen)| und |γ_L(Zählung) − γ_L(r67, 1,8646997646)|; Bericht, ob die Zählregel den Postulat-Wert innerhalb der Register-Rundung reproduziert. Vergleich γ_L(Zählung) vs γ_L(β_sym_voll) = (1+β²)/(1−β²).
- **H680c (Uniqueness):** wie viele der 83 numerischen Register-Werte liegen innerhalb 5e-8 von β_pair bzw. β_sym_voll? Zufallserwartung.
- **H680d (Spezifität):** β_pair unter Varianten — Fläche j+½ statt √(j(j+1)) (bekannt: β = 1/√3), Gewicht w ∈ {1,2,3,4}, nur j=½-Anteil variiert: min|β_Variante − β_sym_voll| je Variante. Treffer nur bei (Gewicht 2, Fläche √(j(j+1)))?
- Skript `k955_op1_beta_pair.py` (mpmath 40 wie k943) → `k955_out.txt` + `k955_daten.json`; Gegenprobe `k955b_gegenprobe.py` (float, eigene Bisektion; Wolfram Engine nicht aktiviert, dokumentiert).

## Frame und Versatz

- Alles in M (β, γ_L, η sind M-Größen); Zählgleichungen sind dynamics-intern. Kein Transportfaktor.

## Folge, vorab festgelegt

- Trifft H680a (≤ 5e-8): β_sym ist auf volle Präzision der Zählwert β_pair des DL/M–ABCK-Paars → OP1 global erheblich näher (Herleitung über die Zählregel); Guard-Regel bleibt: OP1 wird nicht als „geschlossen“ dargestellt, nur „lokal geschlossen im erklärten Rahmen (v5-r184)“; Seed-Liste/Register unverändert, es sei denn die Kette H680b zeigt eine echte Doppelung.
- Trifft nicht: widerlegt — β_pair ≠ β_sym auf volle Präzision; OP1 global offen.
