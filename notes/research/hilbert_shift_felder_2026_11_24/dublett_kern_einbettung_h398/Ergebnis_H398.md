# H398 · Ist das Skalardublett (c ⊗ e₀, c ⊗ e₇) aus H147 in HS(5) über den Turm dasselbe Objekt wie der Kern span{e₀, e₈} in 𝕊? Ergebnis

03.12.2026. Die Vorab-Notiz `Vorab_H398.md` (a28544f) wurde vor der Rechnung committet.

Rechnungen:
- Python: `k626_test_h398.py` → `k626_out.txt`. Die Tabelle C steht am Ende.
- Wolfram exakt, Auswahl (0, 1, 5, 8): `k626b_gegenprobe.wl` → `k626b_out.txt`.
  - Ein erster Wolfram-Lauf hatte die Matrix des Nullraums falsch transponiert. Das ist in der Datei vermerkt.
  - Die Ausgabe in der Datei stammt vom zweiten Lauf. Er entspricht dem vorliegenden Skriptstand.
  - Es gab nur die Lint-Warnung `Symbol::undefined2`.
- Python und Wolfram stimmen überein. Kein Qiskit.

## Urteil: widerlegt

Das Dublett ist im Bestand **kein Objekt in HS(5)**, sondern lebt im Trägerraum V = ⊕ₖ 𝕆 der vier Kopien (4 × 8 Koordinaten, `k328_rest_hs0.py`, `place`). Die Einbettung der Kopien Φ: V → HS(5) (k325/k326) bildet es auf **null** ab:
- Es gilt Φd₀ = Φd₇ = 0 in allen 9 Auswahlen, in Wolfram exakt.
- Das Dublett liegt im Kern von Φ. Genau das macht es zur „Restlinie“, also zur linearen Abhängigkeit der vier Kopien.

Der Kern span{e₀, e₈} ist dagegen ein echter Unterraum von 𝕊 ⊂ HS(5). Seine Einheit e₈ steht senkrecht auf allen Kopien. Keine Abbildung des Turms verbindet die beiden Räume. Die Übereinstimmung aus H397 ist rein strukturell: gleiche Gruppe D4, gleiche 2 × 2-Matrizen.

## A · Wie das Dublett gebaut ist
- d₀ = place(c, 0) und d₇ = place(c, 7) im Raum V mit x[8k + comp] = c_k.
- Es gilt c = ±(1, 1, −1, −1) oder ±(1, −1, −1, 1), mit |c_k| = 1.
- Φ = hstack(B_kᵀ) hat einen Kern der Dimension 10. Das Dublett liegt im stabilen Teil davon (Dimension 8).
- Auch die Kombinationen mit den Kopiengewichten verschwinden: Σ c_k ι_k(e₀) = Σ c_k ι_k(e₇) = 0.

## B · Kandidaten
| Kandidat | im Turm definiert? | Kern → Dublett? | C ↦ T1? | L8 ↦ L_{e₇}? |
|---|---|---|---|---|
| Standard-Einschluss (x, 0) | ja | nein; Φ bildet das Dublett auf 0 ab, eine gemeinsame Lage in HS(5) gibt es nicht | C₃₂ wirkt, aber auf einem anderen Raum | L(E₈) wirkt, aber auf einem anderen Raum |
| Verdopplung (0, x): e₀ → E₁₆, e₈ → E₂₄ | ja | nein | nein | ja (anderer Raum) |
| Blockeinheiten mit Gewicht c (Identifikation V = HS(5), Träger k ↔ Block k) | **nein**, steht nicht im Bestand | nur per Konstruktion; Hauptwinkel zu span{E₀, E₈} 45° und 90° für alle 24 Zuordnungen | nein (C₃₂ lässt das Dublett nicht invariant, Leck 0,866) | nein (L(E₈) gibt 0, Leck 1) |
| Φ = Σ c_k ι_k | ja | nein (Bild 0) | ja auf dem Bild (C₃₂Φ = ΦT1_V exakt) | nein (L_V steigt nicht über Φ ab) |

**E3:** Die Isometrien mit C ↦ T1 und L8 ↦ L_{e₇} sind U = ±1. Die Matrizen sind dieselben, das ist also eine reine Konvention. Unter 3673 Turmoperatoren (L, R, C₃₂, LL, LR, RR) realisiert keiner die Abbildung Kern → Dublett, auch nicht isometrisch.

**E4:** Auf V selbst sind T1_V = ⊕ conj und L_V = ⊕ L_{e₇} Symmetrien des Dubletts. T1_V steigt über Φ auf C₃₂ ab. L_V steigt nicht ab, weil die vier Kopien verschiedene L(ι_k e₇) haben.

## Hergeleitet / gesetzt / nachträglich
- **Hergeleitet:**
  - Das H147-Dublett ist der Kern von Φ (Abhängigkeit der Kopien) und verschwindet in HS(5).
  - Der Kern span{e₀, e₈} ist ein Teilraum von HS(5); e₈ liegt in keiner Kopie.
  - Keine Abbildung des Turms verbindet die beiden.
  - Nur die Zeitumkehr steigt über Φ ab, die Drehung L_{e₇} nicht.
- **Gesetzt (wäre nötig für „gleich“):**
  - die Identifikation V = HS(5),
  - eine Zuordnung der Träger zu den Blöcken,
  - der Basiswechsel e₇ ↔ e₈.

  Selbst dann passen C₃₂ und L(E₈) nicht.
- **Nachträglich:** Das Dublett ist eine Beziehung *zwischen* Kopien, der Kern ein Objekt *neben* den Kopien. Die gleiche Struktur D4 heißt hier nicht dasselbe Objekt.

## Seed-Liste
Die Zahl bleibt gleich. Kein Eintrag fällt weg. Die W-Setzung Ψ_⊥ = Kern folgt nicht aus dem Turm. Z2 und die Koide-45° bleiben über H379/H386 gleichgesetzt, nicht über ein gemeinsames Objekt.

## Bilanz (Strang W, H393–H398)
Fünf Rechnungen in Folge haben nur teilweise getragen oder sind widerlegt: H394, H395, H396, H397 teilweise, H398 widerlegt. Der Endstand bleibt der aus H396/H397:

W ist der Austauschteil des Summenfelds von vier gleich gekoppelten Moden. Davon gesetzt:
- D4 → S₄,
- Abzug des Eigenanteils,
- Z2,
- dazu jetzt ausdrücklich die Zuordnung „Ψ_⊥ = Kern“. Sie hat im Turm kein Gegenstück, das H147-Dublett ist es nicht.

## Grenzen
- Wolfram exakt nur für eine Auswahl.
- Die Operatorbibliothek ist auf Produkte zweiter Ordnung begrenzt (3673 Operatoren).
- Andere Einbettungen von V (nicht im Bestand) sind nicht abgesucht.

## Weggabel (für den Autor)
(a) **Strang W anhalten** und H393–H398 mit Bilanz und Endstand als Runde v5-r11 einbauen (Empfehlung; seit H393 kein „trägt“).
(b) D4 → S₄ aus den 9 HS(5)-Kopien.
(c) Den Abzug des Eigenanteils im Bestand suchen.
