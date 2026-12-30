# Vorab H711 (k986, v5-r225): Ist das Zähl-γ ein Winkel? Der d3-Kandidat „2π im Zählexponenten" und das Winkel-Inventar des Bestands

**Datum:** 30.12.2026. **Autor:** „weiter" (Fortsetzung des Selektions-Bogens; H633 benannte als fehlendes Stück d3: „ein Grund, dass die Zählgröße γ_M im Im-Sektor als Winkel wirkt", CT-001 Z. 161: „γ_M als Winkel eingeordnet, nicht hergeleitet"). **Teilweise blind:** H633 (d1–d4-Audit, L1–L4), H547 (Im-Baum-Phase π/12, Tripel bei 15° + n·30°), H582 (Koide-Lesart K = 1/(3cos²θ), 45°-Strahl exakt ⅔), H695–H710 (Massenseite doppelt verankert, Kanalwahl daten-erzwungen) lagen vor; blind sind die Bit-Zerlegung des Zählexponenten und der Winkel-Inventar-Scan.

## Frage

Die Massenformel der geladenen Leptonen enthält den Versatz θ_e = π/12 − γ/6 (H633: exakt, Teil a): ein γ wird von einem Winkel (π/12) abgezogen — γ wirkt als **Winkel** im Im-Sektor. Dieser Winkel-Gebranch ist laut H633 (d3) eingeordnet, nicht hergeleitet; die Bindung ist die gesetzte Relation P8. Der nächsteliegende Erklärungskandidat: In der Zählgleichung des Bestands (r67.P) steht im Exponenten der Faktor **2π** — T zählt 2·exp(−2πγ_T·√3/2) = 1, M zählt Σ_j 2·exp(−2πγ_M√(j(j+1))) = 1. Falls das 2π ein Kreis-/Phasenfaktor ist, wäre γ strukturell „Radiant pro Flächenquant", und die Winkel-Rolle im Im-Sektor hätte eine Wurzel im Zählschema — d3 wäre teilweise getragen.

Gegenkandidat aus demselben Bestand (r67.P, input (v)): die Zählgleichung ist zugleich eine **Bit-Summe**: Σ_{k≥1} 2·2^{−γ_L·c_k} = 1 mit Casimir-Fläche c_k = √(k(k+2)/3), k = 2j. Dann ist das 2π reine Basis-e-Notation (2πγ_M√(j(j+1)) = ln 2·γ_L·c_k) und γ_L ein Bits-pro-Fläche-Koeffizient — nichts Winkelförmiges.

## Festgelegtes Verfahren (vor der Rechnung)

- K0: β(γ_Z/γ_T) = β_sym_voll auf ≤ 1e-10; m_τ(6φ) z = +0,427 gegen PDG 2026.
- H711a Bit-Zerlegung: γ_T = ln 2/(π√3); prüfe (i) die T-Gleichung 2·exp(−π√3·γ_T) − 1 = 0 (Rest ≤ 1e-15), (ii) die Identität 2π·γ_Z·√(j(j+1)) = ln 2·γ_L·c_k mit γ_L = γ_Z/γ_T, c_k = √(k(k+2)/3), k = 2j, über j = ½, 1, …, 100 (maximaler Rest; Kriterium ≤ 1e-12). Nur wenn die Identität exakt aufgeht, verschwindet das 2π vollständig in ln 2 — dann ist das 2π Notation und γ_L Bits-pro-Fläche.
- H711b Winkel-Inventar: Inventar der verwurzelten Bestandswinkel: k·π/12 für k = 1, …, 24 (enthält die Im-Baum-Phase π/12 und das Tripel-Raster 15° + n·30° aus H547, den Koide-Strahl π/4, die Holonomie-Phasen π/2, π aus exp(2πG) = −1 und S(2π) = −1, die Ordnung-4-Phasen von d(π)) sowie zusätzlich ½ ln 3 als Bogenmaß (Wandtiefe, H621-Kandidat). Ziele: Z3 = 0,0395773407 (L2-Messzahl; Skript-Konvention 0,0395773), γ_Z/6 = 0,0395888263 (Register-Lesart), θ_e(6φ) = π/12 − Z3, θ_e(γ_Z) = π/12 − γ_Z/6. Treffer, falls ein Inventarwinkel ein Ziel auf ≤ 5e-8 trifft.
- H711c Methode-Kontrolle: K(π/4) = 1/(3·cos²(π/4)) = 2/3 exakt (Rest 0) — das Inventar-Verfahren findet verwurzelte Winkel (positiv), damit ist ein negatives Ergebnis für die Versätze aussagekräftig.

## Entscheidung (vor der Rechnung festgelegt)

- **Widerlegt (Kandidat)**, wenn: die Bit-Identität exakt gilt (max. Rest ≤ 1e-12; das 2π geht vollständig in ln 2 auf — kein Phasenrest) UND die T-Gleichung erfüllt ist UND n_hits = 0 (kein verwurzelter Bestandswinkel trifft einen der Versätze auf 5e-8). Dann hat der Winkel-Kandidat keine Substanz: Das Zähl-γ ist ein Bits-pro-Fläche-Koeffizient, der 2π-Faktor ist Notation, und die Winkel-Rolle im Im-Sektor bleibt unvermittelt. d3/P8 ist damit das **isolierte** verbleibende Setzungsstück der Massenformel — alles andere im Massen-Bogen trägt inzwischen Anker (K = 2/3 extern PDG, H708; Kanalwahl daten-erzwungen, H710; π/12 Im-Baum verwurzelt, H547; Masse doppelt verankert, H709).
- **Trägt teilweise**, wenn die Identität exakt gilt, aber n_hits ≥ 1 — dann hätte ein Versatz eine verwurzelte Winkel-Quelle (echter Fund, d3-Beitrag).
- **Trägt**, wenn die Identität nicht exakt aufgeht (Rest > 1e-12) — dann bliebe ein Phasenrest als Kandidat-Substanz.

## Guard

Seed-Liste 6/1/8 und Register v5.16.0 bleiben unverändert; OP1/OP3 bleiben offen; kein OP wird als geschlossen dargestellt; nichts wird veröffentlicht. Keine neue Λ-Rechnung (OP5-Sperre unberührt); keine Daten-Änderung an H96 (dessen Auslöser DESI DR3/Euclid steht noch aus).
