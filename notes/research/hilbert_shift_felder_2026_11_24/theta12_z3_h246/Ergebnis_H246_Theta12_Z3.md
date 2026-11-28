# Ergebnis H246 (k463): Senkt die ℤ₃-Regel den θ₁₂-Boden (OP4)?

**Datum:** 2026-11-28. **Vorab:** `Vorab_H246_Theta12_Z3.md` (Commit 1a88c76, vor der Rechnung). **Urteil nach Vorab: trägt teilweise.**
- Im rein ℤ₃-geladenen Störraum G liegt der Boden bei erhaltenen Massen und |sin δ| > 0,99 bei sin²θ₁₂ = 0,2637 (−6,2σ). Er liegt also **unter** den
  Daten statt bei ihnen.
- Die ℤ₃-Regel legt θ₁₂ damit nicht fest. Sie macht den Datenwert aber zusammen mit maximaler CP erreichbar.
- Zwei Befunde wiegen schwerer als das Urteil:
  1. **Korrektur zu H208:** Der dort genannte „Boden“ 0,3155 und die Korrelation „zentrales θ₁₂ nur mit |sin δ| ≈ 0,65“ gelten nur für Einzelrichtungen und
     Paare. Mit mehr als zwei Richtungen fällt beides.
  2. **Nachträglich (k463c):** In der Ebene G_anti, die rein ℤ₃-geladen und antisymmetrisch ist (wie K₂), gibt es eine Ein-Parameter-Familie. Sie trifft
     sin²θ₁₂ = 0,3036 mit |sin δ| = 0,980, θ₂₃ = 0,494 und erhaltenen Massen.

## Rechnung
- Python `k463_test_h246.py` → `k463_out.txt`: Suche über 2000 Richtungen in G und in DIRS, je 400 in G_sym und G_anti, dazu Verfeinerung.
- Nachtrag `k463c_g_anti.py` → `k463c_out.txt`.
- Wolfram `k463b_gegenprobe.wl` → `k463b_out.txt`:
  - exakt: dim G = 6, Klassen der DIRS-Richtungen, Klasse-0-Teil von S+d = 1/3;
  - unabhängige Nachrechnung des Datenpunkts aus k463c, Massen exakt, Winkel auf 10 Stellen.
- Qiskit ist nicht einschlägig.

## Befunde
| Raum | dim | ohne Zwang | Massen (ρ = 1) | Massen + \|sin δ\| > 0,99 |
|---|---|---|---|---|
| G (rein ℤ₃-geladen) | 6 | 0,1545 | 0,2418 | 0,2766 Raster, **0,2637** verfeinert (θ₂₃ +1,8σ) |
| DIRS (Kontrolle, wie H208) | 8 | 0,1716 | 0,1956 | 0,2743 Raster, 0,2131 verfeinert (κ = 0,30 am Rand) |
| G_sym | 4 | 0,1496 | 0,1533 | 0,2769 |
| G_anti | 2 | 0,2471 | 0,2726 | **0,3094 (+0,9σ)** |
| nur K₂ (in G) | 1 | | | 0,3195 (+2,5σ) |

- **Zugehörigkeit zu G (exakt):**
  - In G liegen K₂, S+b und S−q.
  - S+d hat den Klasse-0-Teil (1/3)·1, also genau eine Einheitsverschiebung. Diese fangen Skala und ρ von C auf, S+d wirkt daher bis auf eine
    Umskalierung wie seine Projektion in G.
  - Gemischt sind S+c, S−p, K+ und K₁.
- **Familie G_anti (nachträglich):** e = cos a·K₂ + sin a·e₂ mit e₂ = 0,577·K+ − 0,816·K₁, rein ℤ₃-geladen und von der Form i·(reell antisymmetrisch).
  - Die Stärke ist an θ₁₃ gepinnt, die Massen sind exakt nachgeführt, ρ = 0,999.
  - sin²θ₁₂ läuft fast linear mit a: 0,3195 bei a = 0 (K₂ allein), 0,3036 bei a = −29,47°.
  - θ₂₃ bleibt bei 0,494 (+1,4σ), |sin δ| fällt nur langsam (0,980 am Datenpunkt, > 0,99 bis 0,3089).
- **Klasse-0-Kontrolle:** Eine Störung, die mit T kommutiert, lässt die Eigenvektoren unverändert. Der ausgegebene Wert sin²θ₁₃ = 0,0143 kommt aus einer
  anderen Zuordnung der Eigenvektoren nach dem Massenfit, nicht aus einer echten Drehung. Die Beschriftung „bleibt 0“ in k463_out ist an dieser Stelle falsch.
- **DIRS verfeinert:** Der Wert 0,2131 liegt bei κ = 0,30 am Rand des Suchbereichs, also bei einer großen Störung. Gewertet wird er nur als Beleg, dass
  0,3155 kein Boden ist.

## Hergeleitet, gesetzt, nicht blind, nachträglich
- **Hergeleitet (exakt):**
  - dim G = 6, die Zugehörigkeiten und der Klasse-0-Teil von S+d;
  - G_anti ist 2-dimensional und von K₂ und e₂ aufgespannt.
- **Gerechnet (numerisch, blind):** die Böden in G, DIRS, G_sym und G_anti.
- **Gesetzt:**
  - ℤ₃-Regel „nur rein geladene Korrekturen“ und Ladungsbasis;
  - Maschinerie k370/k371 (TM1-Baum, Massenfit), x = x_lepton;
  - Filter wie H208.
- **Nicht blind:** K₂ ergibt 0,3195.
- **Nachträglich:** die Familie G_anti und ihr Datenpunkt; die Korrektur zu H208.

## Korrektur zu H208 (append-only)
- H208 hatte nur Einzelrichtungen und Paare abgesucht. Daraus folgten der Boden 0,3155 und die Weggabel „θ₁₂ ≳ 0,315 mit maximaler CP oder zentrales θ₁₂
  mit |sin δ| ≈ 0,65“.
- Mit Kombinationen aus mehr als zwei Richtungen ist der zentrale Wert bei erhaltenen Massen und nahezu maximaler CP erreichbar. In G_anti genügen dafür
  drei DIRS-Richtungen (K₂, K+, K₁).
- Diese Korrelation aus H208 ist damit keine Strukturvorhersage mehr.
- Was von H208 bleibt:
  - v₀ ist exakt Eigenvektor, also |U_e1|² = 2/3 am Baum;
  - die Minimalvorhersage mit K₂ allein, sin²θ₁₂ = 0,3195.

## Folgen
- OP4 bleibt offen. Die ℤ₃-Regel schränkt die Korrekturen ein, legt θ₁₂ aber nicht fest.
- Mit einer Richtung mehr als K₂ (Winkel a in G_anti) wird θ₁₂ ein freier Parameter. Der Winkel a ist nicht hergeleitet.
- Möglicher nächster Schritt: Folgt der Winkel a in G_anti aus einer Regel (H242/H245) oder aus der Feldgleichung (Strang 1 der Warteschlange)?
- Die φ-Ruheregel ist unberührt.
