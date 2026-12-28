---
test: H689
blind: partial
not_blind: ["Issue #189/#10-Formulierung lag vor", "H270/H676 (D₋ selbstadjungiert, Versatz ½ gezwungen) lagen vor", "H683c (Zähl-Bit j₀=½) und H684 (min|ev−β_pair_voll| = 5,96e-4) lagen vor", "Restdefekt-Inventur v5-r184 (13 set / 44 set-Items) lag vor", "Autor „dann versuchen wir das als nächstes zu schließen“"]
---

# Ergebnis H689: OP2/D3-Rest-Scan — „½ + Register-Rest = β_sym“ widerlegt; Restdefekt-Inventur bestätigt v5-r184

**28.12.2026. Vorab-Notiz `Vorab_H689_OP2_D3_Rest.md` (Commit 924ef1be, vor der Rechnung). Skript `k964_op2_d3_rest.py`, Ausgabe `k964_out.txt` + `k964_daten.json`; unabhängige Gegenprobe `k964b_gegenprobe.py` (Rohtext-Regex statt JSON-Walk, umgekehrte Target/Shift-Reihenfolge), `k964b_out.txt`; `vergleich.json` 18/18 in Toleranz. Status: Audit/Scan nach Wortlaut — Urteil: **trägt teilweise** (Kandidat „Versatz ½ + Register-Rest = β_sym_voll“ widerlegt: 0 Treffer bei 5e-8 in allen sechs Shift/Target-Kombinationen, nächster Abstand 5,94e-4 — konsistent mit H684; Restdefekt-Inventur trägt: 21 model-state, 44 set-Items = v5-r184). OP2 und OP1 bleiben offen — kein OP wird als geschlossen dargestellt.**

## Kontrollen

- K0: β_sym im Register, v5-r184-Label in v5-research-layers.tex, 83 reine Float-Werte extrahierbar. PASS.
- Gegenprobe: 18/18 in Toleranz.

## Ergebnis (Tabelle: Teil | Messwert | Kriterium | Entscheidung)

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| H689a shift=0 | 1 Treffer = der β_sym-Token selbst (0.549405641, d=0 bzw. 2,55e-11 vs β_pair_voll) | ≤5e-8 | nur Eigenwert, keine Kette |
| H689a shift=±½ | 0 Treffer; min\|d\| = 5,94e-4 (shift +½) bzw. 3,90e-2 (shift −½) | ≤5e-8 | Kandidat **widerlegt** |
| H689b Inventur | 21 model-state (14 set, 3 measured, 3 derived, 1 derived-under-S6/S8/B4), 44 set-Items | Abgleich v5-r184 (21 / 44) | **trägt** (14 set = 13 standalone + 1 β-Kette unter S2) |
| H689c offene Punkte | D3-Spektralauslesung, ART/QFT-Sondenzuordnung, Reparaturterm, Brücke ½ = j₀=½ (H684) | Bericht | OP2 offen |
| K0 | Register + Label + 83 Werte | PASS | erfüllt |

## Lesart

Der gezwungene OP2-Spektralversatz ½ lässt sich nicht mit einem Register-Rest auf β_sym_voll schließen: in keinem der sechs Scans (2 Targets × 3 Shifts) ein Treffer innerhalb 5e-8, der nächste Abstand 5,94e-4 — konsistent mit H684 (5,96e-4). Die Brücke ½ = Zähl-Bit j₀=½ (H683c/H684) bleibt dokumentiert, der Rest β_sym − ½ bleibt derselbe offene Rest wie in OP1 (H270). Die Restdefekt-Inventur bestätigt v5-r184 (21 model-state-Einträge, 44 set-Items; 14 class=set = 13 standalone set + 1 β-Kette). OP2 bleibt offen; OP1 bleibt lokal geschlossen im erklärten Rahmen (v5-r184), global offen. Guard-Regel: kein OP wird als geschlossen dargestellt. Seed-Liste gleich (6/1/8); Register v5.16.0 unverändert.
