---
test: H684
blind: partial
not_blind: ["k951/H676-Befunde (D₋ selbstadjungiert, Spektrum ±|k| 6-fach + ±k₈, Versatz ½, 0 nonzero-Treffer bei 5e-8, min|ev−β_sym| = 5,2e-4) lagen vor", "H680/H682/H683-Ketten-Werte (β_pair_voll = 0,54940564097452899867, γ_L/T/M/P, ln3/2, 1/√3, Fixpunkt, 2^(1−γ_L); Bit j₀=½) lagen vor", "Register v5.16.0 (83 numerische Werte) lag vor", "Autor „dann 1.“ (OP2 #189, D3)"]
---

# Ergebnis H684: D₋-Spektrum liest keine Ketten-Werte (0 Treffer, min|ev−β_pair| = 6,0e-4), aber der Spektralversatz ½ ist gezwungen und gleich dem Zähl-Bit j₀=½ — D3-Brücke teilweise

**27.12.2026. Vorab-Notiz `Vorab_H684_D3_Spektral.md` (Commit 8df905fe, vor der Rechnung). Skript `k959_op2_d3_spektral.py` (numpy, Saat 684), Ausgabe `k959_out.txt` + `k959_daten.json`; unabhängige Gegenprobe `k959b_gegenprobe.py` (rekursiver CD-Multiplikationspfad, Saat 9590; Wolfram Engine nicht aktiviert, dokumentiert), `k959b_out.txt`; `vergleich.json` 3/3 in Toleranz (Ketten-Treffer 0 = 0 exakt). Status: H684a/b/c nach Wortlaut — Urteil: **trägt teilweise** (Versatz ½ = Bit j₀=½ gezwungen und über H683c mit der OP1-Kette verbunden; Spektralauslesung von β_pair/β_sym widerlegt). OP2 bleibt offen.**

## Kontrollen

- K0: H676/k951-Struktur reproduziert — Clifford < 1e-12, J² = 1, Rang C/A = 2/14, J = −1 auf dem 14-dim Sektor. PASS.
- Gegenprobe: 3/3 in Toleranz.
- Frame: M; D₋ auf dem J-antisymmetrischen Sektor; kein Transportfaktor.

## Ergebnis (Tabelle: Teil | Messwert | Kriterium | Entscheidung)

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| H684a | 12001 Spektralwerte × 93 Kandidaten (83 Register + 10 Kette): **0 Ketten-Treffer**; 2 Register-Treffer nonzero (Zufall, erwartet ~4e-3 … Dichte bei kleinen ev höher); min\|ev−β_pair_voll\| = 5,96e-4 (k959b: 1,19e-3, saatabhängig, beides ≫ 5e-8) | ≤ 5e-8 auf Ketten-Werte | **nicht erfüllt — Spektralauslesung liest β_pair/β_sym nicht** |
| H684b | R(2π) = e^{iπJ} = −I auf dem 14-dim Sektor (J = −1 dort) → halbzahlige Ladungen → Versatz ½ gezwungen | Bericht | erfüllt (gezwungen) |
| H684c | Versatz ½ = Bit j₀ = ½ (H683c: eindeutig) → Brücke Versatz ↔ Zähl-Bit | \|versatz−½\| ≤ 5e-8 | erfüllt — D3-Brücke dokumentiert |
| K0 | H676 reproduziert | PASS | erfüllt |

## Was es leistet

Die D3-Frage (Brücke D₋ → Spektralauslesung) ist zweigeteilt beantwortet: Das Spektrum liest weder β_sym noch β_pair noch irgendeinen Ketten-Wert (0 Treffer bei 5e-8, nächster Abstand ~6e-4). Aber der Spektralversatz ½ ist kein Zufall: Auf dem 14-dim antisymmetrischen Sektor ist R(2π) = −I, die Ladungen sind halbzahlig, der Versatz ½ ist gezwungen — und exakt das ist das Zähl-Bit j₀ = ½, das in H683c eindeutig β_sym liefert. Damit ist die Brücke OP2 ↔ OP1 hergestellt: Versatz ½ = Bit ½.

## Lesart / Guard

OP2 bleibt offen (D3 bleibt teilweise offen: Spektralauslesung liefert keine Register-Zahl); Guard-Regel: kein OP als „geschlossen“ dargestellt. Seed-Liste gleich (6/1/8); Register v5.16.0 unverändert. OP1–OP5, C5, C6/T2 bleiben offen.
