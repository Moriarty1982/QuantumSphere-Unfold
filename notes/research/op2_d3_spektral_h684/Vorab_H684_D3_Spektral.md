# Vorab-Notiz H684: D3-Brücke — liest das D₋-Spektrum β_pair/β_sym, und ist der Spektralversatz ½ das Zähl-Bit j=½?

**Stand:** 27.12.2026, vor der Rechnung festgelegt. **Teilweise blind** — Autor „dann 1.“ (OP2 #189, D3). H676/v5-r191 (k951) bestätigte D₋ = ALA unabhängig selbstadjungiert, fand aber 0 Spektral-Treffer auf nonzero Register-Werte bei 5e-8 (min|ev−β_sym| = 5,2e-4, Versatz ½ ≠ β_sym). Mit der OP1-Kette (H680/H682: β_pair = β_sym_voll auf 2,5e-11; H683: Bit eindeutig j=½) ist jetzt testbar, ob das Spektrum die Ketten-Werte liest und ob der Versatz ½ das Bit j=½ ist.

## Vorwissen geprüft

- k951/H676: 16-dim Cayley-Dickson (Fano), L8/R8, Gammas(th), J = −L8@R8, C/A-Projektoren, idx = 14 antisym Sektor; D₋ = A H A, K = A H C H A; Spektrum ±|k| 6-fach + ±k₈; Versatz ½ (S(2π) = −1 auf H₋); 11201 Spektralwerte × 16 nonzero Register: 0 Treffer bei 5e-8; min|ev−β_sym| = 5,2e-4.
- H680/H682/H683 (v5-r195–r198): β_pair_voll = 0,54940564097452899867 = β_sym_voll auf 2,5e-11; γ_L = 1,86469976460937, γ_T = 0,12738402314094803, γ_M = 0,237532957965920664, γ_P = 0,27406685823283; Bit eindeutig j₀ = ½; ln3/2 = artanh(½) = 0,5493061443 im m_τ-Korridor.
- Register v5.16.0 (83 numerische Werte).

## Aufbau

- K0: H676/k951 reproduziert (Clifford 2e-16, J²=1, Rang 2/14, Anteil ungerade 7/32, Versatz ½, min|ev−β_sym| ≈ 5,2e-4, 0 nonzero-Treffer bei 5e-8).
- **H684a:** erweiterter Spektral-Scan (D₋- und K-Eigenwerte über 400 Versuche + {½, |k₈|, |k|}) gegen erweiterte Kandidatenmenge = 83 Register-Werte + Ketten-Werte {β_pair_voll, β_sym_voll, γ_L, γ_T, γ_M, γ_P, ln3/2, 1/√3, Fixpunkt, 2^(1−γ_L)} bei 5e-8. Treffer zählen; min|ev − β_pair_voll| berichten.
- **H684b (Versatz gezwungen?):** J-Eigenwerte ±1; auf dem 14-dim Sektor (idx) J = −1, also R(2π) = e^{iπJ} = −I dort → halbzahlige Ladungen → Spektralversatz ½ gezwungen (projektive Darstellung). Check: |versatz − ½| und diag(J) auf idx.
- **H684c (D3-Brücke):** Versatz ½ = Bit j₀ = ½ (H683c eindeutig). Kriterium: |versatz − 0.5| ≤ 5e-8 UND H683c-Bit = ½ → Brücke Versatz ↔ Zähl-Bit. Bericht min|ev − β_pair_voll|.
- **K1:** Zufall — Treffer des erweiterten Scans vs. Erwartung.
- Skript `k959_op2_d3_spektral.py` (numpy, Saat 684) → `k959_out.txt` + `k959_daten.json`; Gegenprobe `k959b_gegenprobe.py` (rekursiver CD-Codepfad wie k951b; Wolfram Engine nicht aktiviert, dokumentiert).

## Frame und Versatz

- M-Frame; D₋ auf dem J-antisymmetrischen Sektor (14 Richtungen); kein Transportfaktor.

## Folge, vorab festgelegt

- H684a Treffer auf Ketten-Werte → D3-Brücke zur Spektralauslesung; sonst widerlegt für „Spektrum liest β_pair/β_sym“. H684b/c präzisieren den Versatz ½ als gezwungenes Bit. OP2 bleibt offen (Guard); Seed-Liste/Register unverändert; kein OP geschlossen dargestellt.
