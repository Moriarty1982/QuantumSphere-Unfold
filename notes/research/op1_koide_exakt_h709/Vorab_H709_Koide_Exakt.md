# Vorab H709 (k984, v5-r223): Landet die Modell-Masse m_τ(6φ) auf dem Koide-exakten, PDG-verankerten m_τ*?

**Datum:** 29.12.2026. **Autor:** „weiter". **Teilweise blind:** H694–H708 liegen vor (H708: Koide K=2/3 extern bestätigt, m_τ* = 1776,969 MeV, z_K = −0,43; H699: 6φ einziger skalar kodierter Treffer; H706: c=6 selektiert).

## Frage

H708 hat aus den PDG-Massen das Koide-exakte m_τ* = 1776,969 MeV bestimmt. Die Modell-Masse m_τ(6φ) (Koide-Wurzel mit e/μ-Verhältnis, γ = 6φ) liegt bei z = +0,427 vs PDG, also m_τ(6φ) ≈ 1776,968. Stimmen Modell-Masse und extern verankertes m_τ* überein? Das ist ein interner-externer Konsistenzcheck des 6φ-Kanals (semi-zirkulär, da beide die Koide-Struktur nutzen — als Konsistenzbericht gedacht).

## Festgelegtes Verfahren (vor der Rechnung)

- m_τ(6φ) via Koide-Wurzel (r2 ∈ [0.49, 0.52], e/μ = 0,51099895/105,6583755), γ = 6·Z3.
- m_τ* = Wurzel von K(m_τ) = 2/3 mit PDG-Massen (wie k983), σ = 0,09 MeV.
- z_diff = (m_τ(6φ) − m_τ*)/0,09; z_model = (m_τ(6φ) − 1776,93)/0,09.

**Entscheidung:**
- Falls |z_diff| ≤ 0,1 → Modell-Masse und Koide-exaktes m_τ* stimmen innerhalb 0,1σ überein. Urteil: **trägt (Kanal konsistent)**.
- Sonst → Bericht von z_diff. Urteil: **trägt teilweise** mit quantifizierter Differenz.

## Guard

Seed-Liste 6/1/8 und Register v5.16.0 bleiben unverändert; OP1/OP3 bleiben offen; kein OP wird als geschlossen dargestellt; nichts wird veröffentlicht.

**Kontrolle K0:** β(γ_Z/γ_T) = β_sym_voll auf ≤ 1e-10.
