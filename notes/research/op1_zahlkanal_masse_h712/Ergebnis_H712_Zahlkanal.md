---
test: H712
blind: partial
not_blind: ["H694–H711 lagen vor (H708: K = 2/3 extern bestätigt, sigma_K = 5,08e-6; H710: Doppel-Anker-Selektion; H711: d3/P8 isoliert)", "Autor: „weiter“ — Kanal-Klassen-Wahl strukturell prüfen", "Überschlag vorab: gamma_T-Wurzel unter 0,49 erwartet"]
---

# Ergebnis H712: Der Zählkanal kann keine frame-neutrale Masse tragen — γ_T liegt außerhalb der Existenzregion [0,1873; 0,3326], der T-Zweig ist 2815σ_K Koide-widrig, die Frame-Spreizung beträgt 2620σ

**30.12.2026. Vorab `Vorab_H712_Zahlkanal.md` (Commit 8421732f, vor der Rechnung). Skript `k987_h712_zahlkanal.py` (`k987_out.txt`, `k987_daten.json`); Gegenprobe `k987b_gegenprobe.py` (mpmath 50, Bisektion) (`k987b_out.txt`, `k987b_daten.json`); `vergleich987.json` 19/19. Status: H712a–d — Urteil: **trägt (struktureller Zwang)**: Die Massenformel hat eine Wurzel in der Koide-Region [0,49; 0,52] (r2 = ½ ⟺ K = 2/3, Identität gegen direktes K verifiziert, Rest 3,3e-16) nur für g ∈ [0,1872521; 0,3325609]; γ_T = 0,1273840 liegt weit außerhalb (keine Wurzel). Der T-Zweig im weiten Intervall [0,30; 0,52] (H494-Konvention, alle s_k > 0): r2 = 0,4785508, m_τ(γ_T) = 1541,375 MeV (z = −2617σ), K = 0,6523672 (z_K = −2815σ — massiv wider den extern bestätigten Koide-Anker). Die Zählkanal-interne Frame-Spreizung |m_τ(γ_M) − m_τ(γ_T)|/σ_PDG = 2620. Damit ist der Zählkanal strukturell als Massenkanal ausgeschlossen — frame-indiziert (γ_T ≠ γ_M per r67.P-Regel, Verhältnis γ_L = 1,8646998), im T-Zweig Koide-widrig und datenfern, im M-Zweig (einziger Innen-Kandidat) um +2,27σ (H694) bzw. +1,835σ_K am Anker vorbei. Die Kanal-Klassen-Wahl (Massen = Skalar-Kanal 6φ, Zählung = Zähl-Kanal γ_Z) ist damit dreifach erzwungen: durch Daten (H710), durch den Koide-Anker (H708/H709) und durch Struktur (H712); die H699-Prämisse (Masse = Skalar) ist in der Frame-Indizierung der Zählwerte fundiert, nicht frei gesetzt. OP1/OP3 bleiben offen; Seed-Liste 6/1/8, Register v5.16.0 unverändert.**

## Kontrollen

- K0: β(γ_Z/γ_T) = β_sym_voll auf |d| = 5,93e-11; T-Gleichung Rest 0 (γ_T = ln 2/(π√3)); M-Zählgleichung zv = −2,82e-10 (|zv| ≤ 1e-9); m_τ(6φ) z = +0,427 — PASS.
- Gegenprobe: vergleich987.json 19/19 (float vs mpmath 50 digits).
- Identität K = (1 + 2·r2)/3 gegen direktes K aus den Massen: max. Rest 3,3e-16 — PASS.
- Kreuzcheck: Die K-Karte reproduziert die Anker der Vorrunden exakt: z_K(6φ) = −0,0065 (H709), z_K(γ_W) = +0,3137 (H710-Margin), z_K(γ_M) = +1,8350 (H710 z_diff(γ_Z)) — der K-Anker und der Koide-exakte Massenanker erweisen sich als dieselbe Information, über den r2/K-Formalismus unabhängig verifiziert.

## Ergebnis (Tabelle)

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| K0 | β \|d\| = 5,93e-11; zv = −2,8e-10; m_τ(6φ) z = +0,427 | ≤ 1e-10 bzw. 1e-9 | PASS |
| H712a Frame-Indizierung | γ_T = 0,1273840 (T-Regel), γ_M = γ_Z = 0,2375329580 (M-Regel), γ_L = 1,8646998 | Bericht | Zählwerte per Regel frame-gebettet |
| H712b Existenzregion | g ∈ [0,1872521; 0,3325609]; γ_T: keine Wurzel; 6φ/γ_W/γ_M innen (r2 = 0,49999995/0,50000239/0,50001398) | γ_T außerhalb | **erfüllt** |
| H712c T-Zweig (weit) | r2 = 0,4785508, m_τ = 1541,375 MeV (z = −2617), K = 0,6523672 (z_K = −2815) | \|z_K\| ≥ 100 | **erfüllt** (2815) |
| H712d Frame-Spreizung | \|m_τ(γ_M) − m_τ(γ_T)\|/σ = 2620 (Kontrolle \|m_τ(γ_M) − m_τ(6φ)\|/σ = 1,84 ✓ bekannt) | ≥ 100 | **erfüllt** (2620) |

## Lesart

Die Frage der Kanal-Klassen-Wahl, die H699 noch unter einer freien Prämisse („Masse ist ein Skalar") und H710 aus den Daten beantwortet hatte, ist jetzt strukturell beantwortet: Die Zählwerte sind per Regel frame-gebettet (r67.P: T zählt Spin ½, M zählt alle Spins — γ_T ≠ γ_M um den Faktor γ_L = 1,865), und eine Masse, die den Zählkanal trüge, wäre frame-abhängig mit einer Spreizung von 2620σ. Schon der T-Zweig allein scheitert doppelt: Er liegt außerhalb der Existenzregion der Massenformel (die Wurzel r2 verlässt die Koide-Region [0,49; 0,52], weil bei θ(γ_T) = 0,2406 das e/μ-Verhältnis nur bei r2 ≈ 0,4786 erreichbar ist), und sein Tripel verletzt den extern bestätigten Koide-Anker (K = 0,6524, z_K = −2815) ebenso wie die τ-Masse (1541 MeV, z = −2617). Der einzige Innen-Kandidat des Zählkanals, γ_M, verfehlt die Daten (+2,27σ, H694) und den Anker (+1,835σ_K). Die Existenzregion [0,1873; 0,3326] ist schmal (relative Breite 0,61) und enthält alle drei Massen-Kandidaten der letzten Runden — die Massenformel kann ihren Eingang nur aus diesem Fenster ziehen, und im Fenster sind Zählwert (γ_M) und Skalarwert (6φ) unterschieden allein durch die Daten (H710) und den Anker (K-Karte: −0,0065 gegen +1,84). Damit ist die Spaltung Zählkanal/Massenkanal nicht mehr nur daten-konsistent (H696), prämissengestützt (H699) oder daten-erzwungen (H710), sondern auch strukturell erzwungen — die H699-Prämisse hat ihr Fundament in der Frame-Indizierung der Zählwerte. Offen bleibt d3/P8 (H711): nicht die Kanal-KLASSE, sondern der Wert des Versatzes (warum Z3) und die Winkel-Rolle des Skalars. OP1/OP3 offen — kein OP geschlossen. Teilweise blind — kein Mensch hat geprüft.
