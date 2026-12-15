# H603 · Hat die Stelle einen eigenen Winkel? Ergebnis-Notiz

15.12.2026. Vorab-Notiz: `Vorab_H603_Winkel_der_Stelle.md` (Commit f2bdcd66, vor der Rechnung). Rechnung `k876_test_h603.py` →
`k876_out.txt` (5 PASS, 2 FAIL), Wolfram `k876b_gegenprobe.wl` → `k876b_out.txt` (W0–W2), Nachtrag `k876c_nachtrag.py` → `k876c_out.txt`
(nachträglich, ohne Vorab). Modell: Claude Opus 5.5 (Hypothese, Vorab, Rechnung, Urteil).

## Urteil: trägt teilweise (nach Wortlaut der Vorab-Regel, über K2), in der Sache nur verschoben

Keine Bestandsgröße legt den Winkel θ der Stelle auf πℤ. Ein Kandidat macht ihn bedeutungslos: läuft die Stelle genau längs der Tiefe
(k ∥ e₈), fällt θ aus D_θ heraus und die feste Strafe J_B trägt den Deckel für jedes θ (exakt, nicht blind). Das steht im Bestand nur mit
einer neuen Lesart („Stelle = HC-Schritt in die Tiefe“, H345 + H559; H559 sagt ausdrücklich, dass die Tiefe in der Stelle nicht vorkommt),
und es gilt nur genau auf der Achse: jede Querkomponente spaltet die Jordan-Blöcke für θ ∉ πℤ auf. Die Wahl „θ = 0“ wird zur Wahl
„k ∥ e₈“.

| Kandidat | Befund | Status |
|---|---|---|
| K1 Zeitumkehr C | C16 ist Automorphismus; C16 L(u_θ) C16 = L(u_{−θ}), C16 L8 C16 = −L8 (exakt, W0). Die Einheiten-Familie ist (bis auf Vorzeichen je Einheit) unter C geschlossen für θ ∈ (π/2)ℤ, nicht πℤ (Vorab-Erwartung falsch, a1' FAIL). Bei θ = π/2, 3π/2 ist die feste Strafe instabil (max Re 0,99), kein Deckel. Keine Fundstelle verlangt, dass das M–T-Paar unter C geschlossen ist (b2), H582 sagt nur „C tauscht M und T“ | widerlegt |
| K2 Tiefe k ∥ e₈ | {J_B, L8} = 0; S0(θ, e₈) hängt nicht von θ ab; feste Strafe für 12 θ × 2 λ stabil mit 16/32 Jordan (Wolfram: charpoly (1 + x²)³², 16/32). Robustheit a5: Querkomponente ε: bei θ = π/6 und Im gemessen stabil für alle ε, bei π/3 (Re-Baum) instabil ab ε = 0,1959π, Re gemessen 0,2076π, π/2 ab π/6; Jordan-Blöcke nur auf der Achse (k876c: ab ε = 10⁻³π 0/0 für θ ≠ 0; bei θ = 0 bleibt 16/32 für jedes ε) | a erfüllt, Bestand nur mit Lesart |
| K3 Kompensator längs der G-Drift | Spektrum der Strafe auf dem transportierten Kern exakt {2 − 2cos θ (28-fach), 2 − 2cos 3θ (4-fach)} (λ = 1; Raster 97 Werte 9·10⁻¹³, Wolfram bei π/5). Null für den ganzen Kern nur bei θ ∈ 2πℤ, bei θ = π Maximum 4; die vier Kern-Moden allein null bei θ ∈ (2π/3)ℤ. Vorab-Erwartung πℤ falsch (a3 FAIL) | wählt 2πℤ, nicht πℤ |
| K4 Kopien kπ/3 | Deckel mit festem J_B genau bei m = 0 und 3 (θ = 0, π), sonst max Re 0,856 | nur Wiederholung der Forderung |
| b1 | Fundstellen: H345 (Lösungen homogen in x₁…x₇, ∂₈f = L(e₈)∂₀f, HC als Schritt in die Tiefe) betrifft den HC-Schritt; H559 Ergebnis Z. 50: „Die Tiefe ½ ln 3 kommt in der Stelle nicht vor“; kein Text legt die Ausbreitung der Stelle längs x₈ fest | nicht erfüllt (nur Lesart) |
| b2, b3 | keine Fundstelle zur C-Abgeschlossenheit des Paars oder zur Kopie der Stelle (H501/H455: C der Kopien θ → −θ, ohne Stelle) | nicht erfüllt |

Python 5 PASS, 2 FAIL: die zwei FAIL sind Vorab-Erwartungen der Mengen (a1' (π/2)ℤ statt πℤ, a3 2πℤ statt πℤ), keine Rundungsschwellen.

## Hergeleitet / gesetzt / nicht blind
- Hergeleitet (exakt, zwei Werkzeuge): C-Wirkung auf D_θ (θ → −θ, k₈ → −k₈); θ-Freiheit der Stelle auf der Tiefen-Achse; Spektrum der
  Kompensator-Energie längs der G-Drift mit den Raten ½ (Richtungen) und 3/2 (Kern).
- Nicht blind: K2 (θ fällt bei k = e₈ heraus) und die Grundform von K1 standen per Handrechnung fest; blind waren die Mengen in K1/K3,
  die Robustheit a5 und die Fundstellen b.
- Gesetzt bleibt: „Kompensator als Strafe auf das Feld“ (H600), Winkel der Stelle θ = 0 bzw. neu gleichwertig die Lesart „Stelle längs
  der Tiefe (k ∥ e₈)“, T-Vorzeichen (H77 Lesart B), u² = 0.
- Rückwärts bestimmt: nichts.

## Einordnung
Die Spannung aus H597/H602 (fester J_B gegen Feldwinkel) lässt sich nicht durch eine Bestandsgröße auflösen, die θ festlegt: Zeitumkehr
gibt (π/2)ℤ, der Kompensator längs der Drift gibt 2πℤ, die Kopien wiederholen die Forderung. Sie verschwindet nur, wenn die Stelle
keinen Querimpuls hat, also wie der HC-Schritt (H345) längs der Tiefe läuft. Das passt zur Wandkette (Tiefe ½ ln 3, H276/H288), ist aber
nicht gebaut: die Stelle (H559) und die Tiefe der Wand sind im Bestand nicht verbunden.

## Buchführung
Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen). Register v5.13.0 unverändert. OP1–OP5 offen.

## Grenzen
- Querrichtungen n zufällig (8 Stück), λ = ½ für a5; Jordan-Zählung mit Rang-Toleranz 10⁻⁶ (bei ε = 10⁻⁴π noch 16/32, Aufspaltung unter
  der Toleranz).
- C nur als C16 (linear) auf der Einheiten-Familie; eine antilineare Zeitumkehr in Z2 (C16 ∘ Konjugation) nicht als Strafe gerechnet.
- Suche b nach fester Begriffsliste.

## Möglicher Folgetest
Die Stelle längs der Tiefe bauen: trägt der HC-Schritt in die Tiefe (H345, κ = cσ(½ + T₈)) das M–T-Paar der Stelle mit Deckel, und gibt
die Wandtiefe ½ ln 3 dann die fehlende Zahl ε (H559)?
