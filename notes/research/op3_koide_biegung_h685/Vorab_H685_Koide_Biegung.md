# Vorab-Notiz H685: Fällt die OP3-Biegung π/4 − 2/3 mit γ_M/2 aus der OP1-Kette zusammen? Koide K = ⅔, Überlappung ½

**Stand:** 27.12.2026, vor der Rechnung festgelegt. **Teilweise blind** — Autor „dann 2.“ (OP3 #131). Issue #131: Koide K = ⅔ lesbar als mittlere quadratische Überlappung ½ dreier Zustände (Gram-Lesart); die Biegung π/4 − 2/3 = 0,118731 „fällt mit OP1 zusammen“ (gelesen als γ_M/2). Mit H680/H682/H683 ist γ_M = 0,237532957965920664 gezwungen aus der Zählregel — jetzt testbar, ob die Biegung γ_M/2 auf 5e-8 trifft.

## Vorwissen geprüft

- Issue #131: Überlappung ½ (Fubini–Study π/4), Phase 2/3, Träger 3 Generationen nicht hergeleitet; Biegung π/4 − 2/3 = 0,118731 als γ_M/2 gelesen, fällt mit OP1 (#10) zusammen.
- H680/H682/H683: γ_M = 0,237532957965920664 (Zählregel gezwungen), γ_T = 0,12738402314094803, γ_L = 1,86469976460937, β_pair = 0,54940564097452899867 = β_sym_voll auf 2,5e-11; Bit j₀ = ½ eindeutig.
- π/4 − 2/3 = 0,11873149655…; γ_M/2 = 0,11876647898… — Differenz ~3,5e-5 (blind, wird getestet).
- Register v5.16.0; Koide K = ⅔ = 0,666666…

## Aufbau

- K0: k955/k957 reproduziert (γ_M, γ_T, γ_L, β_pair, |d| = 2,547e-11).
- **H685a (Biegung):** |(π/4 − 2/3) − γ_M/2|; Kriterium ≤ 5e-8 → Treffer. Bericht exakter Wert.
- **H685b (Koide/Überlappung):** kleines Dictionary algebraischer Funktionen der Ketten-Werte {β_pair, β_sym_voll, γ_M, γ_T, γ_L, ½} gegen {2/3, 1/2, π/4}: {γ_M/2, 1−β_pair, (1−β_pair)/(1+β_pair), β_pair², 1−γ_M, γ_M/γ_L, γ_T·π, 2γ_M·β_pair, (1+β_pair)/2, …} — Treffer bei ≤ 5e-8 zählen.
- **H685c (Generationen):** nicht numerisch testbar — Bericht: Träger mit genau 3 Generationen weiterhin nicht nachgewiesen.
- **K1:** wie viele der 83 Register-Werte innerhalb 5e-8 von (π/4 − 2/3) bzw. γ_M/2?
- Skript `k960_op3_koide_biegung.py` (mpmath 40) → `k960_out.txt` + `k960_daten.json`; Gegenprobe `k960b_gegenprobe.py` (float; Wolfram Engine nicht aktiviert, dokumentiert).

## Frame und Versatz

- M-Frame; kein Transportfaktor.

## Folge, vorab festgelegt

- H685a Treffer: Biegung = γ_M/2 auf 5e-8 → OP3-Anteil von OP1 geschlossen (Kette). Sonst Bericht des Abstands.
- H685b: Treffer → Koide-Größe an Kette gebunden. Sonst offen.
- OP3 bleibt offen (Guard); Seed-Liste/Register unverändert; kein OP geschlossen dargestellt.
