---
test: H676
blind: partial
not_blind: ["H270/k487 (D_- = A L0 A, J = -L(e8)R(e8), Clifford, Rang 2/14, 7/32, D_-^2=|k|^2-K Rang 2, char. Polynom, Versatz 1/2, beta_sym-1/2=0,0494) lag vor", "Issue #189 (fehlender unabhaengiger Existenz-/Selbstadjungiertheitsnachweis, fehlende Spektralauslesung) lag vor", "H545 (D_- auf der Wand, freies Spektrum +-|p|) lag vor", "Autor-Wahl Kandidat 2 (OP2)"]
---

# Ergebnis H676: D₋ nativ selbstadjungiert (unabhängig bestätigt); das Spektrum liest keine Register-Zahl aus

**27.12.2026. Vorab-Notiz `Vorab_H676_Dirac_Dminus.md` (Commit db918f38, vor der Rechnung). Skript `k951_op2_dirac_dminus.py` (eigene 16-dim Cayley–Dickson-Implementierung über Fano-Tabelle), Ausgabe `k951_out.txt` + `k951_daten.json`; unabhängige Gegenprobe `k951b_gegenprobe.py` (rekursive CD-Multiplikation, anderer Codepfad; Wolfram Engine nicht aktiviert, dokumentiert), `k951b_out.txt`; `vergleich.json` 10/10 in Toleranz. Status: H676a/b nach Wortlaut — Urteil: **trägt teilweise** (a erfüllt: unabhängiger Existenz-/Selbstadjungiertheits-Nachweis; b: Spektrum liest keine Register-Zahl aus, OP2 bleibt offen).**

## Kontrollen

- K0: reproduziert H270 exakt — Anteil J-ungerade 7/32 = 0,21875, Rang K = 2, Versatz ½, β_sym − ½ = 0,0494. PASS.
- Gegenprobe: 10/10 in Toleranz.
- Frame: Sektor frame-neutral (Algebra); Spektralauslesung in M (Matrix 2.3/2.2). Kein Transportfaktor auf Spektralwerte.

## Ergebnis (Tabelle: Teil | Messwert | Kriterium | Entscheidung)

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| H676a Clifford | max 2,2e-16 | < 1e-12 | erfüllt |
| H676a Hermitezitaet | H hermitesch 0; D₋ hermitesch auf H₋ 0 | < 1e-12 | erfüllt |
| H676a H² | 3,6e-15; J² = 1 exakt; Rang C/A = 2/14; [J,H] ≠ 0 | < 1e-10 | erfüllt |
| H676a D₋² | \|D₋² − \|k\|² + K\| = 1,1e-14, Rang K ∈ {0,2} | < 1e-10 | erfüllt |
| H676a char. Polynom | (x−k₈)(x+k₈)(x²−\|k\|²)⁶ auf < 1e-8; Spektrum ±\|k\| 6-fach + ±k₈ | < 1e-8 | erfüllt |
| H676b Versatz | ½ auf dem Kopien-Kreis (S(2π) = −1) | Bericht | ½, nicht β_sym |
| H676b Scan | 11 201 Spektralwerte × 16 nonzero Register-Werte: **0 Treffer** (5e-8); alle 4800 Roh-Treffer sind das 0-Artefakt (K-Eigenwerte 0 vs Register 0); min\|ev − β_sym\| = 5,2e-4 | Bericht | keine Auslesung |

Python PASS (K0), H676a erfüllt.

## Warum es teilweise trägt / was es leistet

Zweite, unabhängige Implementierung (Fano-Tabelle vs. rekursive CD) bestätigt H270 nativ und ohne Riemann-Quelle: D₋ = A L₀ A ist auf H₋ (14 Richtungen) hermitesch und wesentlich selbstadjungiert (hermitesches Symbol mit konstanten Koeffizienten zwischen konstanten Projektoren), mit D₋² = |k|² − K (Rang 2) und Spektrum ±|k| je 6-fach plus ±k₈. Das ist der unabhängige Existenz-/Selbstadjungiertheitsnachweis, den #189 fordert — als dokumentierter Rechencheck. Aber die Brücke zur Spektralauslesung liest nichts: kein Eigenwert, keine K-Eigenmode, nicht der Versatz ½ trifft β_sym oder eine andere nonzero Register-Zahl innerhalb 5e-8 (nächster Abstand zu β_sym 5,2e-4). Der native Spektralversatz bleibt ½, nicht β_sym — D3 von OP2 bleibt offen, genau wie H270 fand.

## Lesart

OP2 bleibt offen (D3: Versatz ½ ≠ β_sym; kein Spektralwert = Register-Zahl); OP1 unverändert (lokal geschlossen v5-r184, global offen). Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.16.0 unverändert. OP1–OP5, C5 und C6/T2 bleiben offen; kein OP wird als geschlossen dargestellt.
