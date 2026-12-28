---
test: H685
blind: partial
not_blind: ["Issue #131-Formulierung (Biegung π/4−2/3 = 0,118731 als γ_M/2 gelesen, Koide K=⅔, Überlappung ½) lag vor", "H680/H682/H683-Ketten-Werte (γ_M = 0,237532957965920664 gezwungen, γ_T, γ_L, β_pair = β_sym_voll auf 2,5e-11) lagen vor", "Register v5.16.0 (83 numerische Werte) lag vor", "Autor „dann 2.“ (OP3 #131)"]
---

# Ergebnis H685: Die OP3-Biegung π/4 − 2/3 fällt nicht mit γ_M/2 zusammen — |d| = 3,50e-5 ≫ 5e-8; Koide-Größen binden nicht an die Kette (0 Dictionary-Treffer)

**27.12.2026. Vorab-Notiz `Vorab_H685_Koide_Biegung.md` (Commit d163897b, vor der Rechnung). Skript `k960_op3_koide_biegung.py` (mpmath 40), Ausgabe `k960_out.txt` + `k960_daten.json`; unabhängige Gegenprobe `k960b_gegenprobe.py` (float; Wolfram Engine nicht aktiviert, dokumentiert), `k960b_out.txt`; `vergleich.json` 8/8 in Toleranz. Status: H685a/b nach Wortlaut — Urteil: **widerlegt** (Biegung ≠ γ_M/2 auf 5e-8; kein Koide-Dictionary-Treffer; OP3 bleibt offen).**

## Kontrollen

- K0: k955/k957 reproduziert — γ_M = 0,237532957965920664, γ_T = 0,12738402314094803, γ_L = 1,86469976460937, β_pair = 0,54940564097452899867, |d| = 2,547e-11. PASS.
- Gegenprobe: 8/8 in Toleranz.
- Frame: M; kein Transportfaktor.

## Ergebnis (Tabelle: Teil | Messwert | Kriterium | Entscheidung)

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| H685a | π/4 − 2/3 = 0,118731496730782; γ_M/2 = 0,118766478982960; **\|d\| = 3,498e-5** | ≤ 5e-8 | **nicht erfüllt** (Faktor ~700 über Toleranz) |
| H685b | 15 Dictionary-Funktionen der Ketten-Werte × {2/3, 1/2, π/4}: **0 Treffer** (nächste: 1−γ_M vs 2/3 mit 0,0958) | ≤ 5e-8 | nicht erfüllt |
| H685c | 3 Generationen: nicht numerisch testbar — kein Träger nachgewiesen | Bericht | offen |
| K1 | 0 von 83 Register-Werten innerhalb 5e-8 von Biegung bzw. γ_M/2 | Bericht | nicht registriert |
| K0 | k955/k957 reproduziert | PASS | erfüllt |

## Was es leistet

Die in Issue #131 vermutete Identität „Biegung = γ_M/2“ hält nur auf 3,5e-5 — mit der nun gezwungen hergeleiteten γ_M (H683) ist sie als 5e-8-Aussage widerlegt. Auch die Koide-Größen (K = ⅔, Überlappung ½, π/4) binden in einem weiten Dictionary algebraischer Ketten-Funktionen nicht an β_pair/γ_M/γ_T/γ_L. Der OP3-Anteil „fällt mit OP1 zusammen“ ist damit nicht bestätigt; OP3 bleibt strukturell offen (Überlappung ½, Phase 2/3, 3 Generationen ohne Träger).

## Lesart / Guard

OP3 bleibt offen; Guard-Regel: kein OP als „geschlossen“ dargestellt. Seed-Liste gleich (6/1/8); Register v5.16.0 unverändert. OP1–OP5, C5, C6/T2 bleiben offen.
