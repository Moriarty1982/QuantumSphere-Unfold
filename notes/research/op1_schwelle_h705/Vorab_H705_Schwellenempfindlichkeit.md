# Vorab H705 (k980, v5-r219): Schwellen-Empfindlichkeit der gezwungenen Spaltung — bei welchem z-Schwelle T bzw. welcher zv-Toleranz kippt n_both?

**Datum:** 29.12.2026. **Autor:** „weiter". **Teilweise blind:** H694–H704 liegen vor (H700: n_both = 0 bei |z|≤2 und |zv|≤1e-9, z(γ_Z) = +2,268, zv(6φ) = +5,72e-4; H703: Massenseite weich).

## Frage

Die „gezwungene Spaltung" (H700) hängt an zwei Schwellen: PDG-Seite |z| ≤ 2 und Zählseite |zv| ≤ 1e-9. H703 hat gezeigt, dass die Massenseite weich ist (z(γ_Z) = 2,27 knapp über 2). Wie empfindlich ist n_both = 0 gegen diese Schwellen?

## Festgelegtes Verfahren (vor der Rechnung)

Kandidatenmenge wie k975 (190 Token-Kombinationen, 0.05 < γ ≤ 1.5); für jeden Kandidaten z(γ) und zv(γ) wie in k975.

- z-Schwelle: T* = kleinstes T im Gitter [1.5, 3.5] (Schritt 1e-3), bei dem ein Kandidat mit |z| ≤ T und |zv| ≤ 1e-9 existiert (n_both(T) ≥ 1). Erwartet: T* = |z(γ_Z)| = 2,268.
- zv-Toleranz: V* = kleinste Toleranz V im Gitter [1e-9, 1e-2], bei dem ein Kandidat mit |zv| ≤ V und |z| ≤ 2 existiert. Erwartet: V* = |zv(6φ)| = 5,72e-4.

**Entscheidung:**
- Falls T* ≤ 2 und V* ≤ 1e-9 → Spaltung robust gegen Schwellen. Urteil: **trägt**.
- Sonst → Bericht der Kipp-Schwellen T* und V*. Urteil: **trägt teilweise (Schwellenabhängigkeit quantifiziert)** — die Spaltung ist genau dann gezwungen, wenn die PDG-Seite strenger als T* und die Zählseite strenger als V* ist.

Zusatzbericht: n_both bei (T=2, V=1e-9), n_z2 bei T=2, n_zv0 bei V=1e-9, z(γ_Z), zv(6φ).

## Guard

Seed-Liste 6/1/8 und Register v5.16.0 bleiben unverändert; OP1 bleibt offen; kein OP wird als geschlossen dargestellt; nichts wird veröffentlicht.

**Kontrolle K0:** β(γ_Z/γ_T) = β_sym_voll auf ≤ 1e-10.
