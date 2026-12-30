# Vorab H708 (k983, v5-r222): Koide-Regel K = 2/3 direkt gegen PDG 2026 — Fehlerfortpflanzung und exaktes m_τ*

**Datum:** 29.12.2026. **Autor:** „weiter". **Teilweise blind:** H694–H707 liegen vor (H694: Koide modellseitig z_K = −0,43; H706: c = 6 selektiert).

## Frage

Die Koide-Relation K = (m_e + m_μ + m_τ)/(√m_e + √m_μ + √m_τ)² = 2/3 wird im Modell über die Winkelregel reproduziert. Externer Check: Rechnen die PDG-2026-Massen selbst K = 2/3 innerhalb der Unsicherheit? Und welches m_τ* ergäbe K = 2/3 exakt — wie viele σ liegt das von PDG entfernt?

## Festgelegtes Verfahren (vor der Rechnung)

- m_e = 0,51099895 MeV, m_μ = 105,6583755 MeV (exakt, PDG), m_τ = 1776,93 ± 0,09 MeV (PDG 2026 final).
- K(m_τ) wie oben; σ_K = |∂K/∂m_τ| · 0,09 (numerische Ableitung, zentraler Differenzenquotient mit h = 1e-4·m_τ).
- z_K = (K − 2/3)/σ_K.
- m_τ* = Wurzel von K(m_τ) = 2/3 (Brent in [1700, 1850]); z* = (m_τ* − 1776,93)/0,09.

**Entscheidung:**
- Falls |z_K| ≤ 2 → PDG 2026 bestätigt K = 2/3 innerhalb 2σ. Urteil: **trägt (Koide extern bestätigt)**.
- Sonst → Urteil: **widerlegt (Koide extern nicht bestätigt)**; Bericht von z_K und z*.

## Guard

Seed-Liste 6/1/8 und Register v5.16.0 bleiben unverändert; OP1/OP3 bleiben offen; kein OP wird als geschlossen dargestellt; nichts wird veröffentlicht. Reiner Daten-Check, keine Modell-Änderung.

**Kontrolle K0:** β(γ_Z/γ_T) = β_sym_voll auf ≤ 1e-10 (Modell-Anker unverändert).
