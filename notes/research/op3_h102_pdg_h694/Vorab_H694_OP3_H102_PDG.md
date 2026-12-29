# Vorab H694 (k969, v5-r209) — OP3 #131: H102-Blindcheck gegen die PDG-2026-final-Masse von m_τ

**Zeitpunkt:** vor der Rechnung, 29.12.2026 (Commit dieses Vorabs).
**Autor:** „weiter“ (nach v5-r208/H693 und Issue-Pflege), nächster datum-getriebener Schritt: H691 hatte H102 formell offen bis zur ersten PDG-Edition nach dem 13.11.2026 — das ist die **PDG 2026** (final).
**Blindheit:** teilweise blind — H691/v5-r206 (H102 = 1777.134 fixed 13.11.2026; interim z = 2,283 vs 1776.86 ± 0.12; Koide H227 = 1776.969; Kriterium refuted_if |z| > 2 strikt, gültig bis Ende 2028) lag vor; blind ist die z-Rechnung gegen den finalen PDG-Wert.

## Vorwissen geprüft
- `notes/research/op3_biegung_h102_h691/` (H691, k966/k966b): H102-Prediktion m_τ = 1777.134 MeV (fixed 13.11.2026, Register-Token `H102=1777.134`); Daten of record damals interim m_τ = 1776.86 ± 0.12 (PDG); Koide H227 = 1776.969; z_interim = 2,2833.
- Entscheidendes Datum: erste PDG-Edition nach dem 13.11.2026 = **PDG 2026 (final)**: m_τ = **1776.93 ± 0.09 MeV** (Quelle: http://pdg.lbl.gov/2026/tables/rpp2026-sum-leptons.pdf, per Web-Recherche 29.12.2026 gelesen).
- wiki/Offene-Probleme.md, Forschungsstand: OP3 #131 offen; H102-Blindcheck als Kriterium von #131.

## Frame und Versatz (Pflicht)
- Ruhemassen sind Lorentz-Skalare — Frame-Werkzeug-Matrix, Zeile „Ruhemassen, Polmassen: invariant (Lorentz-Skalar)“; kein Frame-Faktor, Vergleich direkt. PDG-Wert ist die Ruhemasse des τ; H102 ist die Modell-Readung derselben Masse. Kein Versatz.

## Aufbau (k969)
- **K0:** Register v5.16.0 lädt (27 entries), H102-Token = 1777.134 vorhanden.
- **H694a:** z_H102 = (1777.134 − 1776.93) / 0.09 gegen PDG 2026 final. Kriterium (vorab, aus H691): |z| > 2 → **widerlegt**; |z| ≤ 2 → verträglich.
- **H694b:** Koide H227 = 1776.969 gegen PDG 2026 final (Kontrollwert): z = (1776.969 − 1776.93)/0.09.
- **H694c:** Sensitivität: z gegen PDG-interim (1776.86 ± 0.12) zum Vergleich (H691-Reproduktion, K0-artig).

## Hypothesen und Kriterien
- **H694a:** |z| strikt > 2 → H102 widerlegt durch PDG 2026 final; sonst verträglich. Schranke nicht ändern.
- **Kontrolle K0:** Register + H102-Token; z_interim reproduziert 2,2833 (H691).
- Gegenprobe k969b: unabhängige Implementierung (mpmath), vergleich.json.

## Folge, vorab festgelegt
- |z| > 2: H102 (m_τ = 1777.134) ist durch die PDG 2026 final **widerlegt** → OP3 #131 verliert diesen Kandidaten; OP3 bleibt offen (andere Kriterien: Überlappung ½, Drei-Generationen-Träger, Kerngröße). Seed-Liste/Register unverändert (H102 ist Register-Token, kein Seed-Eintrag; kein Eintrag fällt).
- |z| ≤ 2: H102 verträglich mit PDG 2026 final → bleibt Kandidat; OP3 offen.

## Guard
Register v5.16.0 und Seed-Liste unverändert; veröffentlichte TeX/PDF eingefroren; nichts veröffentlicht; Zenodo nur mit Freigabe des Autors.
