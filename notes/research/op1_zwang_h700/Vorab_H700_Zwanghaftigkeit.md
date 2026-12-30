# Vorab H700 (k975, v5-r214): Zwanghaftigkeit der Skalar-Prämisse — erzwingt das Modell die Spaltung Zählkanal ≠ Massenkanal?

**Datum:** 29.12.2026. **Autor:** „ja“ (Kandidat nach H699). **Teilweise blind:** H694–H699 liegen vor (Koide 6φ z=0,427; Selektor-Scan H696 0 Treffer; H697 Frame-Transport 0/15; H698 γ_W Zählverletzung 4,72e-4; H699: 6φ einziger skalar kodierter Treffer unter der Prämisse „m_τ ist Lorentz-Skalar“).

## Frage

H699 hat gezeigt: unter der *gesetzten* Prämisse (m_τ Skalar) selektiert die Invarianz 6φ eindeutig. Offen ist, ob die Prämisse *zwingend* ist — d. h. ob das Modell aus sich heraus erzwingt, dass der Massen-Kanal nicht der Zählkanal γ_Z sein kann.

## Festgelegtes Kriterium (vor der Rechnung)

Kandidatenmenge C = Token-Werte {γ_Z, 6·Z3, γ_W, Z3, ln3, π/12, π/4, β_sym, 1/2, γ_T} plus alle Summen/Differenzen/Produkte/Quotienten zweier Token-Werte sowie {6a, a/6, 2a, a/2} — wie in k974.

Für jedes γ ∈ C mit 0,05 < γ ≤ 1,5:
- (i) Zählgleichung (wie k973/H698): zv(γ) = Σ_j 2·exp(−2πγ√(j(j+1))) − 1, j = 1/2·(1..3999); Zähl-konsistent ⇔ |zv| ≤ 1e-9 (γ_Z erfüllt auf 2,8e-10).
- (ii) Massenseite: m_τ(γ) via Koide-Wurzel (r2 ∈ [0,49, 0,52], Verhältnis e/μ = 0,51099895/105,6583755), z = (m_τ − 1776,93)/0,09 vs PDG 2026; PDG-konsistent ⇔ |z| ≤ 2.

**Entscheidung:**
- **n_both = 0** (kein γ ∈ C gleichzeitig zähl-konsistent und PDG-konsistent) und n_z2 ≥ 1 → die Spaltung ist gezwungen: der Zählkanal (γ_Z, zv≈0) ist PDG-inkonsistent, der Massenkanal (6φ, |z|≤2) ist zähl-inkonsistent → Massen-Kanal kann notwendig nicht der Zählkanal sein; zusammen mit H699 (6φ einziger skalar kodierter PDG-Treffer) ist die Skalar-Prämisse im Modell erzwungen. Urteil: **trägt**.
- Sonst (n_both ≥ 1) → Spaltung nicht gezwungen, Prämisse bleibt gesetzt. Urteil: **widerlegt/offen**.

## Guard

Seed-Liste 6/1/8 und Register v5.16.0 bleiben unverändert; OP1 bleibt offen; kein OP wird als geschlossen dargestellt; nichts wird veröffentlicht.

**Kontrolle K0:** β(γ_Z/γ_T) = β_sym_voll auf ≤ 1e-10.
