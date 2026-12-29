# Vorab H695 (k970, v5-r210) — OP1 via Koide-Pfad: β_pair(γ_M/γ_T) mit γ_M = 6·Z3 statt γ_Z

**Zeitpunkt:** vor der Rechnung, 29.12.2026 (Commit dieses Vorabs).
**Autor:** „OP1 mit der jetzt bestätigten Koide-Regel nochmal versuchen“ (nach H694: PDG 2026 final bestätigt K = ⅔, z_K = −0,43; H102/Zählregel-γ widerlegt mit z = 2,27).
**Blindheit:** teilweise blind — H683 (β_sym = β_pair(γ_M/γ_T), |d| = 2,547e-11 mit γ_M = γ_Z = 0,2375330), H494 (K=⅔ exakt und γ_Z schließen sich bei Polmassen aus, ~438σ), H694 (Koide trägt, H102 widerlegt) lagen vor; blind ist die β-Rechnung mit dem Koide-γ.

## Vorwissen geprüft
- `notes/research/op1_zaehlregel_zwang_h683/` (k958/k958b): GAMMA_T_HALF = ln2/(π√3) = 0,127384023141; γ_L = γ_M/γ_T(½); β = sqrt((γ_L−1)/(γ_L+1)); γ_M = γ_Z = 0,2375329580 → β = 0,54940564103…, |d| zu β_sym_voll = 5,9e-11 (float) / 2,547e-11 (mpmath).
- H694/v5-r209 (k969): PDG 2026 final m_τ = 1776,93 ± 0,09; Koide-Rückwärts K = 0,66666446 (K−⅔ = −2,2e-6, z_K = −0,43); Koide-γ = 6·Z3 = 0,2374638 liefert m_τ = 1776,969.
- Register: Z3 = φ = 0,0395773 (Messzahl); β_sym = 0,5494056410.

## Frame und Versatz (Pflicht)
- β_sym, γ_L, γ_M, γ_T sind M-Frame-Größen; β_of(γ_L) = sqrt((γ_L−1)/(γ_L+1)) ist die Frame-Abbildung M (T6, thm:symmetric-frame); kein zusätzlicher Faktor. Vergleich in M.

## Aufbau (k970)
- **K0:** γ_T(½) = ln2/(π√3); γ_Z reproduziert β auf 5,9e-11 (float) — H683-Kontrolle.
- **H695a:** γ_M = 6·Z3 = 0,2374638 (Koide-Lesart) → γ_L = 6·Z3/γ_T(½) → β; Kriterium: |β − β_sym_voll| ≤ 5e-8 (wie H683).
- **H695b (Rückwärts):** γ_M\* aus β_sym_voll exakt: γ_L\* = (1+β²)/(1−β²), γ_M\* = γ_L\*·γ_T(½); berichten γ_M\*/Z3 (6 wäre Koide) und |γ_M\* − γ_Z|.
- **H695c:** z-Abstand: |β(6·Z3) − β_sym| in Einheiten der PDG-σ-Kette (informativ).

## Hypothesen und Kriterien
- **H695a:** |d| ≤ 5e-8 → Koide-Pfad liefert β_sym (OP1 hätte Koide-Herleitung). Sonst widerlegt.
- **H695b:** γ_M\*/Z3 = 6.0000…? (Bericht; 6,001747 erwartet nach Vorschau — nicht blind, Vorschau lokal vor dem Commit gelaufen und hier offengelegt).
- **Kontrolle K0:** γ_Z-Pfad reproduziert β_sym innerhalb 1e-10.
- Gegenprobe k970b (mpmath 50 digits), vergleich.json.

## Folge, vorab festgelegt
- Trifft H695a: β_sym = β_pair(6·Z3/γ_T) wäre hergeleitet aus K=⅔+Versatz → Seed-Eintrag S2 könnte fallen (OP1-Schritt). Aber: H494 (Selbstbezug vs K=⅔ ~438σ) widerspricht — daher wird erwartet: kein Treffer.
- Kein Treffer: OP1 bleibt offen; S2 bleibt gesetzt; β_sym verlangt γ_Z, Koide verlangt 6φ — die Spannung bleibt Restdefekt (H692/H693). Seed-Liste/Register unverändert.

## Guard
Register v5.16.0 und Seed-Liste unverändert; veröffentlichte TeX/PDF eingefroren; nichts veröffentlicht; Zenodo nur mit Freigabe des Autors.
