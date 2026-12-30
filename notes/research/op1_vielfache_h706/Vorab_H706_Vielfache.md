# Vorab H706 (k981, v5-r220): Ist die 6 in 6·Z3 unter den Vielfachen von Z3 selektiert?

**Datum:** 29.12.2026. **Autor:** „weiter". **Teilweise blind:** H694–H705 liegen vor (H699: 6φ einziger skalar kodierter PDG-Treffer; H700: Spaltung gezwungen; H705: T* = 2,2684, V* = 4,72e-4).

## Frage

6φ = 6·Z3 trägt die Massenseite (z = 0,427). Aber warum die 6? Test: Scan über γ = c·Z3, c ∈ [4, 8] (Gitter 0,001 plus alle ganzen und halben c): Welche c sind PDG-konsistent (|z| ≤ 2)? Ist c = 6 das einzige *ganzzahlige* Vielfache im PDG-Fenster? Und ist irgendein ganzzahliges Vielfaches zähl-konsistent (|zv| ≤ 1e-9)?

## Festgelegtes Verfahren (vor der Rechnung)

- z(γ) wie k975/k980 (Koide-Wurzel, PDG 2026, |z| ≤ 2); zv(γ) wie k975 (Zählgleichung, |zv| ≤ 1e-9).
- PDG-Fenster: c_lo = kleinstes c mit z(c·Z3) = −2, c_hi = größtes c mit z = +2 (Brent, z monoton in γ); alle c ∈ [c_lo, c_hi] sind PDG-konsistent.
- Ganzzahlige Treffer: c ∈ ℤ ∩ [c_lo, c_hi] ∩ [4, 8].
- Zählseite: zv(c·Z3) für c ∈ ℤ ∩ [4, 8]; zähl-konsistente ganze c.

**Entscheidung:**
- Falls c = 6 das einzige ganzzahlige c im PDG-Fenster ist → die 6 ist unter den ganzen Vielfachen selektiert. Urteil: **trägt**.
- Sonst → Urteil: **widerlegt/offen** (6 nicht eindeutig unter ganzen Vielfachen).

Zusatzbericht: PDG-Fenster [c_lo, c_hi], zv-Werte der ganzen c, ob die Zählwurzel γ_Z = c_Z·Z3 ganzzahlig ist (c_Z = γ_Z/Z3 = 6,00175 — nicht ganzzahlig).

## Guard

Seed-Liste 6/1/8 und Register v5.16.0 bleiben unverändert; OP1 bleibt offen; kein OP wird als geschlossen dargestellt; nichts wird veröffentlicht.

**Kontrolle K0:** β(γ_Z/γ_T) = β_sym_voll auf ≤ 1e-10.
