---
test: H695
blind: partial
not_blind: ["H683 (beta_sym = beta_pair(gamma_M/gamma_T) mit gamma_Z, |d| = 2,547e-11) lag vor", "H494 (K=2/3 exakt und gamma_Z unvereinbar, ~438 sigma) lag vor", "H694/v5-r209 (PDG 2026 final bestaetigt K=2/3, z_K = -0,43; H102 widerlegt z=2,27) lag vor", "Autor: OP1 mit der Koide-Regel nochmal versuchen", "lokale Vorschau vor dem Vorab-Commit offengelegt (Vorab H695b)"]
---

# Ergebnis H695: OP1 via Koide-Pfad widerlegt — beta_pair(6*Z3/gamma_T) verfehlt beta_sym um 1,2e-4; beta_sym verlangt exakt gamma_Z

**29.12.2026. Vorab-Notiz `Vorab_H695_OP1_Koide.md` (Commit 2ae4e63b, vor der Rechnung). Skript `k970_op1_koide.py`, Ausgabe `k970_out.txt` + `k970_daten.json`; Gegenprobe `k970b_gegenprobe.py` (mpmath 50 digits), `k970b_out.txt`; `vergleich.json` 5/5 in Toleranz. Status: H695a nach Kriterium (|d| <= 5e-8) — Urteil: **widerlegt** (Koide-Pfad gamma_M = 6*Z3 liefert beta = 0,5492851912, |d| = 1,204e-4 = Faktor 2409 ueber 5e-8). OP1 bleibt offen; S2/Zaehlregel bleibt gesetzt. Seed-Liste 6/1/8, Register v5.16.0 unverändert, nichts veroeffentlicht.**

## Kontrollen

- K0: gamma_Z-Pfad reproduziert beta_sym innerhalb 1e-10 (H683-Kontrolle) — PASS in beiden Implementierungen.
- Gegenprobe: vergleich.json 5/5 (float vs mpmath 50 digits).
- Frame/Versatz (Pflicht): beta_of(gamma_L) = sqrt((gamma_L-1)/(gamma_L+1)) ist die M-Frame-Abbildung (T6, thm:symmetric-frame); gamma_T(1/2) = ln2/(pi*sqrt(3)) wie in H683; kein zusaetzlicher Faktor.

## Ergebnis (Tabelle)

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| K0 gamma_Z | beta = 0,54940564103..., \|d\| = 3,4e-11 | <= 1e-10 | reproduziert |
| H695a Koide gamma_M = 6*Z3 | beta = 0,549285191243499, \|d\| = 1,204e-4 | <= 5e-8 | **widerlegt** |
| H695b Rueckwaerts | gamma_M* = 0,23753295796592067 = gamma_Z (d = 3,4e-11); gamma_M*/Z3 = 6,001747 (nicht 6) | Bericht | beta_sym verlangt gamma_Z |

## Warum es scheitert

Der Koide-Pfad (gamma_M = 6*phi = 0,2374638, von PDG 2026 fuer m_tau bestaetigt) liefert beta = 0,5492852 — 1,2e-4 neben beta_sym. Umgekehrt verlangt beta_sym exakt gamma_M* = 0,2375329580 = gamma_Z (Zaehlregel), mit gamma_M*/Z3 = 6,00175 (nicht 6). Koide (K=2/3) und Zaehlregel-gamma sind damit auch in der beta-Kette unvereinbar — dieselbe Spannung wie in H494 (~438 sigma bei Polmassen), hier direkt in beta ausgedrueckt. OP1 bleibt offen; der Restdefekt (H692/H693: 7 LB set-Items) bleibt; S2 bleibt gesetzt. Seed-Liste gleich (6/1/8), Register v5.16.0 unverändert.

## Lesart

Die Daten (PDG 2026 final) bestaetigen K = 2/3 fuer m_tau (Koide-Lesart, z = 0,43), aber beta_sym folgt nicht aus gamma = 6*phi — beta_sym braucht die Zaehlregel-gamma. Koide erklaert m_tau, die Zaehlregel erklaert beta_sym/gamma_L; keine von beiden ist aus dem Bestand herleitbar (H693). Naechste Frage nur mit neuer Vorab-Notiz. Teilweise blind — kein Mensch hat geprueft.
