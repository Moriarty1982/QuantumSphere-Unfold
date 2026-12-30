---
test: H711
blind: partial
not_blind: ["H633 (d1–d4-Audit; d3: gamma_M als Winkel eingeordnet, nicht hergeleitet; L1–L4) lag vor", "H547 (Im-Baum-Phase pi/12, Tripel bei 15° + n·30°), H582 (Koide-Lesart am 45°-Strahl), H695–H710 (Massenseite doppelt verankert) lagen vor", "Autor: „weiter“ — Fortsetzung des Selektions-Bogens"]
---

# Ergebnis H711: Das Zähl-γ ist kein Winkel — der 2π-Kandidat für d3 ist widerlegt; die Bit-Zerlegung schluckt das 2π vollständig, und kein verwurzelter Bestandswinkel trifft die Versätze

**30.12.2026. Vorab `Vorab_H711_Winkel.md` (Commit 339ffd47, vor der Rechnung). Skript `k986_h711_winkel.py` (`k986_out.txt`, `k986_daten.json`); Gegenprobe `k986b_gegenprobe.py` (mpmath 50) (`k986b_out.txt`, `k986b_daten.json`); `vergleich986.json` 14/14. Status: H711a–c — Urteil: **widerlegt (Kandidat)**: Die Bit-Identität 2π·γ_Z·√(j(j+1)) = ln 2·γ_L·c_k gilt exakt (max. Rest 5,7e-14 über j = 0,5…100, Kriterium ≤ 1e-12); die T-Gleichung ist exakt erfüllt (Rest 0, γ_T = ln 2/(π√3), T zählt buchstäblich ein Bit: 2·2⁻¹ = 1); das 2π im Zählexponenten ist reine Basis-e-Notation einer Bit-Summe (Σ 2·2^(−γ_L·c_k) = 1, r67.P), γ_L = 1,8646997649 ist Bits-pro-Casimir-Fläche (bestätigt den Registerwert 1,8646998) — nichts Winkelförmiges. Der Winkel-Inventar-Scan (k·π/12, k = 1…24, plus ½ ln 3 als Bogenmaß) trifft **keinen** der vier Versätze (Z3, γ_Z/6, θ_e(6φ), θ_e(γ_Z)) auf 5e-8; nächster Inventarwinkel ist stets π/12, die Abstände sind genau die Versätze selbst (0,0396–0,2222). Methode-Kontrolle positiv (K(π/4) = 2/3 exakt). Damit ist der nächsteliegende Mechanismus für d3 („γ wirkt über das 2π als Phasen-/Winkelkoeffizient") ausgeschlossen; d3/P8 bleibt als **isoliertes** Setzungsstück der Massenformel übrig — alles andere im Massen-Bogen trägt inzwischen Anker (K = 2/3 extern, H708; Kanalwahl daten-erzwungen, H710; π/12 Im-Baum verwurzelt, H547; Masse doppelt verankert, H709). OP1/OP3 bleiben offen; Seed-Liste 6/1/8, Register v5.16.0 unverändert.**

## Kontrollen

- K0: β(γ_Z/γ_T) = β_sym_voll auf |d| = 5,93e-11; m_τ(6φ) z = +0,427 gegen PDG 2026 — PASS.
- Gegenprobe: vergleich986.json 14/14 (float vs mpmath 50 digits).
- Methode-Kontrolle: K(π/4) = 1/(3·cos²(π/4)) = 2/3 exakt (Rest 1,1e-16) — das Inventar-Verfahren findet verwurzelte Winkel (Koide-Strahl π/4, Im-Baum-Phase π/12), damit ist das negative Ergebnis für die Versätze aussagekräftig.

## Ergebnis (Tabelle)

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| K0 | β via γ_Z, \|d\| = 5,93e-11; m_τ(6φ) z = +0,427 | ≤ 1e-10 | PASS |
| H711a T-Gleichung | 2·exp(−π√3·γ_T) − 1, Rest = 0 | ≤ 1e-15 | **exakt** (T zählt ein Bit) |
| H711a Bit-Identität | max. Rest 5,7e-14 über j = 0,5…100 (γ_L = 1,8646997649) | ≤ 1e-12 | **exakt** (2π vollständig in ln 2 aufgegangen) |
| H711b Winkel-Scan | 0 Treffer für Z3, γ_Z/6, θ_e(6φ), θ_e(γ_Z); nächste Winkel π/12, Abstände 0,0396–0,2222 | Treffer ≤ 5e-8 | **0 Treffer** |
| H711c Methode-Kontrolle | K(π/4) − 2/3, Rest 1,1e-16 | ≤ 1e-15 | **exakt** (Verfahren valide) |

## Lesart

H633 benannte als das fehlende Stück der Massenformel d3: einen Grund, dass die Zählgröße γ im Im-Sektor als Winkel wirkt (θ_e = π/12 − γ/6). Der nächsteliegende Kandidat — das 2π im Exponenten der Zählgleichung (r67.P) als Kreis-/Phasenfaktor — ist widerlegt: Die Bestand-Form der Zählgleichung ist eine Bit-Summe, Σ 2·2^(−γ_L·c_k) = 1 mit Casimir-Fläche c_k = √(k(k+2)/3); das 2π der Basis-e-Schreibweise geht exakt in ln 2 auf (nachgerechnet über j = 0,5…100), γ_L ist ein Bits-pro-Fläche-Koeffizient, und das 2π hinterlässt keinen Phasenrest. Das Zählschema trägt also keinerlei Winkelstruktur, die in den Im-Sektor transportierbar wäre; der Winkel-Inventar-Scan bestätigt das von der anderen Seite: Kein verwurzelter Bestandswinkel (Im-Baum-Raster, Koide-Strahl, Holonomie-Phasen, Ordnung-4-Phasen, ½ ln 3 als Bogenmaß) trifft irgendeinen der Versätze — die Leptonenphase θ_e liegt um genau den gesetzten Versatz unter dem verwurzelten Im-Baum-Raster (π/12 − θ_e = Z3). Damit steht nach dem Massen-Bogen (H695–H710) das Reststück fest: **d3/P8 — die Bindung des Zähl-skalars an den Winkel der Leptonenphase — ist das isolierte verbleibende Setzungsstück der Massenformel.** Die Zahl der freien Stücke ist damit auf eines benannt; eine Herleitung müsste eine Fläche-/Bit-Größe in einen Winkel überführen (Monodromie, Berry, Gauss-Bonnet — im Bestand nicht vorhanden, H633 d-Audit). OP1/OP3 offen — kein OP geschlossen. Teilweise blind — kein Mensch hat geprüft.
