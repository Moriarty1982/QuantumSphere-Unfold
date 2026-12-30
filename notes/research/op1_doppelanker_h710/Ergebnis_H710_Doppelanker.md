---
test: H710
blind: partial
not_blind: ["H694–H709 lagen vor (H708: m_tau* = 1776,96903 MeV; H709: z_diff(6phi) = −0,0065; H699: 6phi und gamma_W die einzigen PDG-Treffer; H698: z(gamma_W) = 0,75; H706: PDG-c-Fenster)", "Autor: „weiter“ — Doppel-Anker-Selektion gegen die Skalar-Prämisse"]
---

# Ergebnis H710: PDG 2026 und das Koide-exakte m_τ* selektieren zusammen eindeutig den 6φ-Kanal — ohne die Skalar-Prämisse; Margin zu γ_W 0,314σ

**29.12.2026. Vorab `Vorab_H710_Doppelanker.md` (Commit a4278e95, vor der Rechnung). Skript `k985_h710_doppelanker.py` (`k985_out.txt`, `k985_daten.json`); Gegenprobe `k985b_gegenprobe.py` (mpmath 50, Bisektion) (`k985b_out.txt`, `k985b_daten.json`); `vergleich985.json` 23/23. Status: H710a–d — Urteil: **trägt (Daten-Zwang)**: n_both(|z_PDG|≤2 und |z_diff|≤0,1) = 1, einziger Treffer 6φ; Margin zum besten Nicht-6φ-Kandidaten (γ_W) = 0,3137 ≥ 0,2; Doppel-Anker-c-Fenster [5,9999113, 6,0001011] enthält als einzige ganze Zahl c = 6; Breitenverhältnis zum PDG-Fenster 20,0007. Die Kanalwahl der Massenseite ist damit ohne die Skalar-Prämisse von H699 durch zwei externe Anker erzwungen; die Prämisse wird von „Selektor“ zu „Konsistenz-Lesart“ entlastet. Einschränkung: γ_W liegt nur 0,314σ vom Koide-Anker (kein hartes 2σ-Ausschließen; Eindeutigkeit gilt für Toleranzen bis 0,3137). OP1/OP3 bleiben offen; Seed-Liste 6/1/8, Register v5.16.0 unverändert.**

## Kontrollen

- K0: β(γ_Z/γ_T) = β_sym_voll auf |d| = 5,93e-11; m_τ(6φ) = 1776,96844197 MeV (z = +0,427); m_τ* = 1776,96902708 MeV reproduziert — PASS.
- Gegenprobe: vergleich985.json 23/23 (float vs mpmath 50 digits).
- Kandidatenmenge identisch zu H699/k974 (Tokens {γ_Z, 6·Z3, γ_W, Z3, ln 3, π/12, π/4, β_sym, 1/2, γ_T}, Paar-Kombinationen, 6a/2a-Vielfache; Filter 0,05 < g ≤ 1,5).

## Ergebnis (Tabelle)

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| K0 | β via γ_Z, \|d\| = 5,93e-11; m_τ* = 1776,96903 | ≤ 1e-10 | PASS |
| H710a Anker-Tabelle | γ_Z: z_PDG = +2,2684, z_diff = +1,8348; 6φ: z_PDG = +0,4271, z_diff = −0,0065; γ_W: z_PDG = +0,7473, z_diff = +0,3137 | Bericht | γ_Z doppelt ausgeschlossen, γ_W nur am Koide-Anker |
| H710b Doppel-Anker-Scan | n_z2 = 2 (6φ, γ_W); n_both(0,1) = 1 (6φ); Margin = 0,3137 | n_both = 1, 6phi, Margin ≥ 0,2 | **erfüllt** |
| H710c c·Z3-Fenster | Doppel-Anker c ∈ [5,9999113, 6,0001011], ganze Zahlen: {6}; PDG c ∈ [5,9976962, 6,0014927]; Breiten-Verhältnis 20,0007 | c = 6 drin, keine zweite ganze Zahl | **erfüllt** |
| H710d Schwellen-Robustheit | Eindeutigkeit für \|z_diff\| ≤ 0,3137 (0,05/0,1/0,2/0,3 → 1 Treffer; 0,5/1,0/2,0 → 2 Treffer) | Bericht | Eindeutigkeit bricht erst bei γ_W-Toleranz |

## Lesart

H703 hatte gezeigt, dass PDG allein die Massenseite nicht diskriminiert (γ_Z mit Skalen-Parametern PDG-ok machbar). Mit dem Koide-exakten Anker aus H708/H709 ist die Selektion jetzt eindeutig: Unter der H699-Kandidatenmenge erfüllt genau ein Kanal (6φ) beide externen Anker; der nächste Konkurrent γ_W liegt mit z_diff = +0,314 um Faktor 3,1 über der 0,1-Schwelle, γ_Z mit z_diff = +1,83 vollständig außerhalb. Die Frage „welcher Wert wann genommen wird“ ist damit auf der Massenseite daten-erzwungen beantwortet — ohne die gesetzte Skalar-Prämisse, die damit entlastet und zur Konsistenz-Lesart wird (6φ ist zugleich der einzige skalar kodierte Kanal, H699). Beidseitig ist die Aufteilung damit erstmals eindeutig verankert: Zählseite γ_Z (einziger zähl-konsistenter Wert, H700/H704), Massenseite 6φ (einziger Doppel-Anker-Treffer, H710). Offen bleibt der Modell-interne Selektor (H696: 0 Treffer) — der Zwang kommt aus den Daten, nicht aus der Dynamik. Das Breiten-Verhältnis 20,0007 ≈ 20 ist erwartbar (beide Anker auf derselben m_τ-Skala, 2σ/0,1σ = 20) und bestätigt die konsistente Skalierung. OP1/OP3 offen — kein OP geschlossen. Teilweise blind — kein Mensch hat geprüft.
