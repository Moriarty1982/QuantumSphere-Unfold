# Ergebnis H253 (k470): Wirkung mit Kommutator-Kopplung der Sektorfelder

**Datum:** 2026-11-29. **Vorab:** `Vorab_H253_Wirkung_Kopplung.md` (Commit d33b77b). **Rechnung:** `k470_test_h253.py` → `k470_out.txt`;
**Gegenprobe:** `k470b_gegenprobe.wl` → `k470b_out.txt` (Wolfram, eigener Aufbau und Massenfit; alle Werte stimmen).

**Urteil nach Vorab: widerlegt** (beide Varianten). Die Kommutator-Kopplung V = ‖[M_e, M_ν]‖² legt weder G_anti noch die Lage a noch die Stärke fest.
Keine der Setzungen aus H246–H252 wird ersetzt.

## Befunde
| | W1: ‖[M_e, M_ν]‖² | W2: ‖[M_e², M_ν²]‖² | Kriterium |
|---|---|---|---|
| Anteil des Gradienten außerhalb G (neutral) | 0,677 | 0,990 | Bericht |
| G_anti-Anteil in G (f_anti) | **0,811** | 0,621 | A: ≥ 0,9, nicht erfüllt |
| Lage a_W | **+105,9°** | +108,5° | B: Fenster [−40°, −18°], nicht erfüllt |
| Lage bei umgekehrtem Vorzeichen der Kopplung | −74,1° | −71,5° | Kontrolle, ebenfalls außerhalb |
| Linienminimum κ_W entlang X(a_W) | keins | keins | C: nicht erfüllt |
| κ*(a_W) (θ₁₃ = H207-Wert) | 0,1191 | 0,1242 | – |
| θ₁₂ bei (a_W, κ*) | +12,2σ | +12,6σ | – |

- **Teil C:** V fällt entlang X(a_W) gleichmäßig bis zum Ende des stetigen Massenfit-Zweigs bei κ ≈ 0,27. Danach springt ρ von 0,988 auf 1,042.
  - Ein stationärer Punkt nahe κ* existiert nicht.
  - Der erste Lauf meldete κ_W = 0,2744. Das war dieser Zweigsprung, kein Minimum. Das Skript prüft jetzt die Stetigkeit des Zweigs.
- **Kontrolle volle Richtung in G (ohne Beschränkung auf G_anti):**
  - W1 läuft bis zum Rasterrand: θ₁₃ +177σ.
  - W2 hat ein Minimum bei κ = 0,361 mit θ₁₃ −2,7σ, θ₁₂ +4,2σ und δ_CP ≈ 0°. Das ist ebenfalls weit weg von den Daten.
- **Wolfram** bestätigt f_anti, a_W, den Anteil außerhalb G und die Kurve V(κ) mit eigenem Massenfit (V(0,2) = 5,555350, monoton fallend).

**Warum es scheitert (Lesart, nach der Rechnung):**
- Der T-ungerade Anteil des Gradienten kommt nur aus Im C, der T-gerade aus Re C. Bei δ_e ≈ 133° sind beide groß, deshalb ist f_anti < 1.
- Die Kopplung will die Basen der Sektoren angleichen (PMNS → 1). Sie hat keinen Grund, bei einem kleinen Winkel stehen zu bleiben, und keine Größe,
  die φ bevorzugt.

## Vor der Vorab-Notiz geklärt (exakt, nicht blind)
- Die Nabe von G_anti ist das **Elektron**: Ladung 0, 1, 2 entspricht e, μ, τ (Eigenwerte von C: 0,0404 / 0,5802 / 2,3794).
- Die komplexe Konjugation in der Ortsbasis fixiert e und tauscht μ ↔ τ. G_anti ist also „ℤ₃-geladen und T-ungerade“: Das Elektron koppelt mit gleichem
  Betrag κ/2 an μ und τ.
- G ist genau der Tangentialraum der unitären Bahn von C, also die in erster Ordnung massenerhaltenden Störungen.
- **Eichkopplung ausgeschlossen:** Orts-Eichtransformationen i[χ, C] liegen in G, haben aber stets P_μτ ≠ 0, liegen also nicht in G_anti.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (numerisch, zweifach gerechnet):** Die Kommutator-Kopplung der Sektorfelder trägt nicht (f_anti 0,81, a = +106°, kein Minimum).
- **Hergeleitet (exakt, nicht blind):** Nabe = Elektron; G_anti = geladen und T-ungerade; G = massenerhaltender Tangentialraum; Eichkopplung scheidet aus.
- **Gesetzt:** wie in H252. Unverändert bleiben `z3-charged-perturbation`, `anchor-hub-or-tree`, `dual-kernel-phase`, `copy-index-labeling` und
  `theta13-fixed-by-phi`.
- **Nachträglich:** nur die Lesart „warum es scheitert“.

## Zwei-Feld-Form (eingeordnet, nicht gerechnet)
Die Alternative ist ein eigenes neutrales Störfeld neben der Ein-Feld-Form, sodass θ₁₂ aus einer Korrektur im ν-Sektor statt aus G_anti käme.
- Sie gibt `one-field-form` auf (H173: TM1-Baum und v₀ hängen daran).
- Sie bringt eine eigene Richtung und Stärke mit, also mindestens zwei neue Setzungen. Ersetzt würden G_anti, Anker und die θ₁₃-Regel (drei).
- Die Bilanz wäre also bestenfalls knapp positiv, und das nur, wenn ein Prinzip die neutrale Richtung festlegt.
- Ohne ein solches Prinzip ist das keine Verbesserung. Sie bleibt als Weggabel für den Autor stehen (Bilanz der Setzungen, Abschnitt 6).

## Was bleibt
- Punkt A der Bilanz (eine Wirkung für G_anti, Lage und Stärke) ist mit der einfachsten parameterfreien Kopplung nicht erreicht.
- Ein nächster Kandidat müsste T-ungerade sein. Er müsste also an einen Strom koppeln, nicht an einen Kommutator der Massenmatrizen, und eine Skala
  in φ tragen, damit die Stärke klein bleibt.
- Naheliegend ist der K₂-Term aus k290 direkt am Spinorfeld der drei Kopien statt an den 3×3-Matrizen. Das wäre ein eigener Test.
- OP4 bleibt offen, φ bleibt Messzahl.

Vergeben: H253, k470. Nächste frei: H254, k471.
