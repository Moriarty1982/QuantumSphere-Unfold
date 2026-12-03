# H378 · Fällt S11 („N̂ reell“) mit S4 (Lage „keine Gerade“) zusammen? Vorab-Notiz

03.12.2026, vor der Rechnung. Auftrag: Weggabel nach H377, Wahl des Autors „Erst H378: S11 gleich S4?“. Rechnung k606.
Seed-Eintrag, den der Test senken könnte: **S11** (N̂ reell aus den Brannen-Wurzeln gebaut; legt mit S3 den Zweig π/6 − φ fest).

## Frage
Die Seed-Liste vermerkt bei S11: „zu prüfen, ob es mit S4 zusammenfällt“. S11 wirkt im Re-Sektor (neutrale Form N̂, H173, H245),
S4 im Im-Sektor (Vorzeichen s der Störung, über σ = ℓ, H293/H295). Beide legen ein Vorzeichen der ℤ₂ in ℤ₆ fest. Legt die Lage der
Generationen, angewandt auf **beide** Sektoren mit demselben Feldbild, auch den Zweig im Re-Sektor fest?

## Vorwissen geprüft
- H173 (`mischung_h173/`): N̂ = {{1, b, c}, {b, 1, −b}, {c, −b, 1}}, b² = cos δ (cos δ − √3 sin δ)/2; reell nur für bestimmte δ; Setzung.
- H245 (`z6_zweig_h245/`): Zweigvorzeichen folgt aus √m ≥ 0 (Im) und N̂ reell (Re); von π/6 ∓ φ ist nur π/6 − φ reell; zusammen φ > 0.
- H257 (`diagnose_schliessen_h257/`): b² = −o₀o₂ (N̂ kennt die Knotenkopie nur unter einer Wurzel).
- H265 (`kopie_generation_h265/`): die Restwahl π(0) ↔ π(2) ist dasselbe wie s_b zusammen mit dem Bit.
- H272 (`bit_spiegel_h272/`): Â = sign⟨κ, (F₀F₁)F₂⟩ ∝ −τ cos 3δ; Spektrum gerade in s.
- H293/H295 (`lage_generationen_h293/`, `lage_vertraeglich_h295/`): Ströme = Kommutatoren der Generationsfelder U_k = u(2πk/3 − δ, n_k);
  σ·λ = 2ℓ sin 6δ exakt (ℓ = +1 für „keine Gerade“ (N), −1 für „Gerade“ (G)); Rest² = cos² 6δ; σ unabhängig von π und von L/R.
- H357 (`ordnung_bit_h357/`): reelles N̂ nur für δ innerhalb 30° um 0°, 120°, 240°.

## Ansatz
Dasselbe Feldbild für beide Sektoren: dieselben drei Richtungen n_k (also dieselbe Lage ℓ), dasselbe ℂ-lineare i (S8), Phasen
2πk/3 − δ mit δ = δ_e = π/12 − φ (Im) bzw. δ = δ_ν (Re). Für den Re-Sektor wird σ_Re aus derselben Prüfgleichung gelesen
(σ·λ aus der Projektion, Rest angegeben, λ > 0).

Teile:
- **A (Lage-Abhängigkeit):** σ_Re bei δ_ν = π/6 − φ und π/6 + φ für alle 1344 Konfigurationen (N) und 336 (G) (alle Tripel der
  14 Richtungen mit Lage N bzw. G, Vorzeichen, Reihenfolge), exakt in δ. Hängt die Zweigwahl im Re-Sektor von ℓ ab?
- **B (Zweig):** Welche der beiden Zweige erfüllt „σ_Re = σ_Im“ (eine Flavor-Algebra mit gleicher Orientierung in beiden Sektoren)?
  Für φ ∈ [0,01; 0,06] und φ ∈ [−0,06; −0,01].
- **C (ganzer Kreis):** Menge der δ mit σ-Regel erfüllt gegen Menge mit b² ≥ 0 (N̂ reell, Sortierung wie H173/k370). Anteil der Übereinstimmung.
- **D (s_b):** Sieht das Feldbild das Vorzeichen s_b von b? (Erwartung: nein, s_b ist Teil von B2.)

## Kriterien (vor der Rechnung)
- **trägt:** σ_Re hängt so von ℓ ab, dass ℓ = +1 (S4) allein im Re-Sektor π/6 − φ wählt und φ < 0 ausschließt, und die Regel deckt sich
  auf dem ganzen Kreis mit b² ≥ 0. Dann folgt der Zweig-Anteil von S11 aus S4 (mit S3, S8); S11 fällt, sofern die Ein-Feld-Form dabei
  nicht als eigene Setzung übrig bleibt (sonst trägt teilweise).
- **trägt teilweise:** Eine Regel des Feldbilds wählt π/6 − φ, aber sie hängt nicht an ℓ (braucht eine eigene Gleichsetzung der Sektoren)
  oder deckt sich nicht auf dem ganzen Kreis mit b² ≥ 0. Zahl der Seed-Einträge gleich.
- **widerlegt:** Keine Regel des Feldbilds trennt π/6 − φ von π/6 + φ, oder sie wählt π/6 + φ.

## Erwartung (offen: weitgehend nicht blind)
Aus σ·λ = 2ℓ sin 6δ (H295) folgt auf Papier: ℓ ist ein gemeinsamer Faktor beider Sektoren und fällt aus „σ_Re = σ_Im“ heraus.
Erwartet: A nein (S4 entscheidet den Re-Zweig nicht), B wählt π/6 − φ (sin 6δ_ν > 0) und schließt φ < 0 aus, C stimmt nur auf der
Hälfte des Kreises (sin 6δ ist ungerade in δ, b² gerade), D nein. Erwartetes Urteil: **trägt teilweise**, Seed-Zahl gleich.
Blind sind nur die Abzählung über alle Konfigurationen und die Restwerte.

## Werkzeuge
Hauptrechnung Wolfram (`k606_zweig_lage.wl` → `k606_out.txt`), exakt in δ (Maschinerie aus k512b). Gegenprobe Python durch einen
unabhängigen Subagenten (`k606b_gegenprobe.py` → `k606b_out.txt`). Qiskit nicht einschlägig.
