# Vorab-Notiz H672: Liefert die Hopf-Kette S¹⁵→S⁸→S⁴→S² als direkte Zählung β_sym? (Kandidat 3)

**Stand:** 27.12.2026, vor der Rechnung festgelegt. **Teilweise blind** — Autor „Kandidat 3“. Nicht blind (lagen im Bestand vor): Hopf-Kette S¹⁵→S⁸→S⁴→S² mit Fasern S¹, S³, S⁷ (cascade_endpoint, thm:hopf); Hopf-Wert β = 1/√3 und β_sym = sin(θ_H/2) (H352, r61.1(b): Hopf-Wert liest reinen Zustand vom Photonpol, also R); Register-Readouts β_pair = √((γ_L−1)/(γ_L+1)) (H668), γ_L = cosh 2η (Matrix); Register-Werte Z1 β_sym = 0,5494056, γ_L = 1,8646996, η = 0,6175295. Blind ist der Scan selbst. Nachträglich bemerkt (kein Befund): H271 nennt artanh ½ = 0,549306 bereits als im m_W-Korridor liegend; H671 fand denselben Wert als nächsten Kaskaden-Wert (|d| = 9,9e-5) — die Schranke bleibt 5e-8.

## Vorwissen geprüft

- `notes/research/cascade_endpoint_2026_11_16/README.md`: Hopf-Kette S¹⁵→S⁸→S⁴→S² und Markov-Kette mit absorbierendem Zustand S² („photon ground state z⁻ = 0“); v4.8.0-r09: keine Verkettung von Hopf-Abbildungen.
- `notes/research/gedankenexperiment_proben_2026_11_26/hopf_ring_h352/`: Hopf-Wert 1/√3, β_sym = sin(θ_H/2), Hopf-Lücke = Casimir-Fläche √(j(j+1)) gegen j+½ (H288, H303).
- H660 (`zaehlregel_turm_gewichte_h660`): die Kopien-Zahlen des Turms legen die Zählregel nicht fest — deshalb wird hier die Hopf-Kette selbst (nicht der Turm) als β-Quelle gescannt.
- Frame-Werkzeug-Matrix: Zeile „Zählregeln“ (2.2, belegt; Z1 bleibt Setzung) und „Kaskaden-Attraktor“ (offen, H671); r61.1(b): Hopf-Wert liest in R.
- Register v5.16.0: 27 entries + model_state (17 numerische Werte) für die Zufallskontrolle.

## Aufbau

- Basiszahlen der Hopf-Kette: F = {1, 2, 3, 4, 7, 8, 15} (Faser-Dimensionen 1, 3, 7; Basis-Dimensionen 2, 4, 8, 15).
- Readout-Generatoren (festgelegt, nur die eigenen Lesarten des Bestands):
  - Paare (a,b) ∈ F×F, a > b: γ = a/b, dann β = √((γ−1)/(γ+1)) (Register-Readout H668); β = sin(π·b/(2a)) (H352-Lesart β = sin(θ/2) mit Winkel aus dem Verhältnis); β = (a−b)/(a+b).
  - Singles a ∈ F: β = 1/√a (Hopf-Wert-Generalisierung, H352); γ = a; η = ln a (Rapiditäts-Lesart).
- Ziele: T_β = β_sym = 0,5494056 (Z1, ±5e-8), T_γ = γ_L = 1,8646996 (±5e-8), T_η = η = 0,6175295 (±5e-8).
- Skript `k947_op1_hopf_kette.py`, Ausgabe `k947_out.txt` + `k947_daten.json`; Gegenprobe `k947b_gegenprobe.py` (unabhängig, math; Wolfram Engine nicht aktiviert, dokumentiert).

## Frame und Versatz

- Werkzeuge: „Zählregeln“ (Matrix 2.2, belegt) und „Kaskaden-Attraktor“ (offen, H671); r61.1(b): der Hopf-Wert liest in R (reiner Zustand vom Photonpol).
- Rechen-Frame: R (Hopf-Lesart); die Readouts sind Ablesungen von Zählverhältnissen, in M verglichen (β_sym, γ_L, η sind M-Größen). Kein Transportfaktor auf die Zählverhältnisse selbst (Zustandszahlen invariant, Matrix 2.2); Vergleich erst in M.
- Offene Wahl: keine — F ist die feste Kette, Generatoren sind die eigenen Lesarten.

## Hypothesen und Kriterien

- **H672a:** ∃ Generator g, Ziel T mit |g − T| ≤ 5e-8. Urteil „trägt“ genau dann, wenn mindestens ein Treffer.
- **Kontrolle K0:** der bekannte Hopf-Wert 1/√3 = 0,5773503 muss mit |d| = 0,0279448 zu β_sym erscheinen (H352), und 1/√2 = 0,7071068 — beide ohne Treffer; bestätigt, dass die Schranke 5e-8 nicht durch bekannte Werte verletzt wird.
- **Zufallskontrolle K1:** alle Generatorwerte gegen alle numerischen Register-Werte (entries + model_state) mit derselben Schranke 5e-8 zählen; Erwartungswert ≈ N_gen × N_reg × 1e-7 / Wertebereich ≈ N_gen × 27 × 5e-8 — Bericht observed vs. expected; ein einzelner Treffer bei H672a ist nur dann ein Befund, wenn er die Erwartung um Größenordnungen übersteigt.

## Folge, vorab festgelegt

- Trifft H672a: Hopf-Kette liefert β_sym innerhalb der Register-Rundung → OP1 global einen Schritt näher; Seed-Liste prüfen (Z1/S2 nur mit weiterer Herleitung, nicht allein aus H672).
- Trifft nichts: „widerlegt“ für die direkte Hopf-Kette als β-Quelle; OP1 bleibt global offen, S2/Z1 gesetzt, Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.16.0 unverändert. Kein OP wird als geschlossen dargestellt.
