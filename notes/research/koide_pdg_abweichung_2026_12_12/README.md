# Koide mit PDG-Massen: Abweichung von 2/3 und ihr Grund (Erkundung, 12.12.2026)

Auftrag des Autors (12.12.2026): Koide mit den konkreten PDG-Massen nachrechnen, die kleine
Abweichung von 2/3 untersuchen und festhalten; dann nach einem Grund für die Abweichung suchen.
Art: Erkundung, Rechnung und Einordnung, keine H-Nummer. Seed-Liste unverändert (6 Zahlen, 1 Bit,
8 Setzungen). Betroffener Eintrag: Z2 (K = ⅔). Status des Rückwärtsschlusses: **rückwärts bestimmt**,
nicht hergeleitet.

## 1. Koide mit PDG-Massen (MeV, PDG 2024)

m_e = 0,51099895000 ± 2,2·10⁻⁹, m_μ = 105,6583755 ± 2,3·10⁻⁶, m_τ = 1776,86 ± 0,12.

K = (m_e + m_μ + m_τ) / (√m_e + √m_μ + √m_τ)² = **0,6666605115**

2/3 = 0,6666666667; Abweichung **−6,16·10⁻⁶ absolut, −9,2·10⁻⁶ relativ** (≈ 1 Teil in 10⁵).

## 2. Grund der Abweichung: Messunsicherheit der τ-Masse

Partielle Ableitungen (je MeV): ∂K/∂m_e = −1,72·10⁻², ∂K/∂m_μ = −8,66·10⁻⁴, ∂K/∂m_τ = +5,65·10⁻⁵.
Propagierte Unsicherheit: σ_K = √(Σ (∂K/∂m_i · σ_i)²) = **6,77·10⁻⁶** — allein getragen von
σ(m_τ) = 0,12 MeV (Beitrag 6,77·10⁻⁶; e und μ vernachlässigbar).

**Die Abweichung von 2/3 beträgt 0,91 σ_K** — liegt also vollständig innerhalb der Messunsicherheit
der τ-Masse. Kein neuer Effekt nötig.

## 3. Modell-Lesart (rückwärts)

Modell-Parametrisierung K = 1/(3 cos²θ) (H471/H582): K_PDG = 0,6666605115 ↦ **θ = 44,999735°**,
also **0,95 arcsec neben dem 45°-Strahl**. Rückwärts gelesen: die gemessenen Massen zeigen auf die
strukturelle 45°-Stelle (faire Kernbedingung b_S = 0, H380; J_B = i·z̄-45°-Spiegelung, H385;
H386: S1 + Vorzeichen ⇒ K = ⅔ exakt bei θ = 45°). Damit ist K = ⅔ im Modell keine angepasste
Zahl mehr, sondern der Wert der 45°-Geometrie — vorausgesetzt, das Vorzeichen/der Kanal ist
gesetzt (offene Weggabel H388/H389, OP3 offen).

## 4. Literatur-Hinweis (RG-Running)

Unter Standardmodell-Renormierungsgruppen-Lauf erreicht der Koide-Wert bei hohen Skalen
(≈ 280 TeV) exakt 2/3 (Koide-Running, Literatur 2025). Die kleine Abweichung auf
Leptonen-Massenskala ist damit konsistent mit laufender Korrektur, nicht mit neuer Physik.

## 5. Status

- K = ⅔ bleibt gesetztes Bit Z2; die PDG-Abweichung ist 0,91 σ (Messfehler m_τ), der
  Rückwärtsschluss auf θ ≈ 45° ist rückwärts bestimmt.
- Seed-Liste unverändert (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.13.0 unverändert, OP3 offen.
- Nichts rückwärts als Herleitung darstellen (AGENTS-Regel); Vorwärts-Vorhersagen bleiben
  H96 (Ω_M = β_sym² gegen DESI DR2).
