---
test: H705
blind: partial
not_blind: ["H694–H704 lagen vor (H700 n_both=0; H703 Massenseite weich; H704 γ_W frei)", "Autor: „weiter“ — Schwellenempfindlichkeit quantifizieren"]
---

# Ergebnis H705: Die gezwungene Spaltung ist schwellen-empfindlich quantifiziert — Kipp-Punkte T* = z(γ_Z) = 2,268σ und V* = zv(γ_W) = 4,72e-4; bei 2σ / 1e-9 bleibt n_both = 0

**29.12.2026. Vorab `Vorab_H705_Schwellenempfindlichkeit.md` (Commit 6897c7d0, vor der Rechnung). Skript `k980_h705_schwelle.py` (`k980_out.txt`, `k980_daten.json`); Gegenprobe `k980b_gegenprobe.py` (mpmath 50, T*/V* exakt als Minima) (`k980b_out.txt`, `k980b_daten.json`); `vergleich980.json` 9/9. Status: H705a-c — Urteil: **trägt teilweise (Schwellenabhängigkeit quantifiziert)**: In der 190-Kandidaten-Menge bleibt n_both = 0 bei (T=2, V=1e-9); n_both kippt auf 1 erst ab z-Schwelle T* = 2,2684 = |z(γ_Z)| (PDG-Seite) bzw. ab zv-Toleranz V* = 4,72e-4 = |zv(γ_W)| (Zählseite; 6φ mit zv = 5,72e-4 folgt bei 5,72e-4). Die Spaltung ist also genau dann gezwungen, wenn PDG strenger als 2,27σ und die Zählseite strenger als ~5e-4 ist — beides erfüllt, aber knapp. robust = 0 nach Vorab-Kriterium. OP1 bleibt offen; Seed-Liste 6/1/8, Register v5.16.0 unverändert.**

## Ergebnis (Tabelle)

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| K0 | β via γ_Z, \|d\| = 5,93e-11 | ≤ 1e-10 | PASS |
| H705a Basis | n_both(2, 1e-9) = 0; n_z2 = 2; n_zv0 = 1 | = H700 | konsistent |
| H705b T* | 2,2684 (= \|z(γ_Z)\|) | T* ≤ 2? | nein → PDG-seitig knapp |
| H705c V* | 4,72e-4 (= \|zv(γ_W)\|); 6φ bei 5,72e-4 | V* ≤ 1e-9? | nein → Zählseite braucht Toleranz ~5e-4 |

## Lesart

Die Spaltung ist keine harte, schwellen-unabhängige Tatsache: Sie wird gezwungen erst durch die konkrete Wahl 2σ (PDG) und 1e-9 (Zählung). γ_Z verfehlt PDG nur mit z = 2,27 — bei 2,5σ wäre γ_Z PDG-konsistent und (als zähl-konsistenter Wert) gäbe es einen both-Kandidaten. Umgekehrt braucht die Zählseite eine Toleranz von ~5e-4, um 6φ/γ_W aufzunehmen. Beides ist physikalisch vertretbar (2σ ist die übliche Grenze; die Zählgleichung ist exakt nur für γ_Z erfüllt), aber die „Zwanghaftigkeit“ aus H700 ist damit als schwellen-abhängig quantifiziert, nicht absolut. OP1 offen — kein OP geschlossen. Teilweise blind — kein Mensch hat geprüft.
