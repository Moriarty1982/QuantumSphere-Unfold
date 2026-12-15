# H606 · Gibt der Bestand einen Grund für „Verstimmung = Frequenz“ (μ = |k|, λ = ½)? Ergebnis

15.12.2026. Vorab `Vorab_H606_Verstimmung_gleich_Frequenz.md` (Commit 6df90b47, vor der Rechnung). Hauptrechnung k879 (Python,
`k879_test_h606.py` → `k879_out.txt`), Gegenprobe k879b (Wolfram-MCP, `k879b_gegenprobe.wl` → `k879b_out.txt`).
Modell: Hypothese, Vorab, Rechnung und Urteil Claude Opus 5.5 (Denktiefe nicht dokumentiert).

**Urteil: nur umbenannt** (nach Wortlaut der Vorab-Regel: b und c nicht erfüllt, a erfüllt). λ = ½ hat zwei exakte gleichwertige
Fassungen: (i) der ℂ-lineare Teil der Hesse-Form S0 + 2λ·1 hebt den negativen Zweig (T, H597) genau auf Energie 0
(„T-Zweig ruht“, Eigenwerte −|k| + 2λ und |k| + 2λ); (ii) der Rand sin θ* = 1/(4λ) ist ein Jordan-Punkt bei Frequenz 0 (Mode ruht).
Keiner der zwei Kandidaten mit eigener Rechnung gibt λ = ½, und keine Bestandsstelle legt die Stärke der Strafe in Einheiten der
Frequenz fest. Seed-Liste: **gleich** (6 Zahlen, 1 Bit, 8 Setzungen).

## Teil a (nicht blind) — erfüllt
- **a1:** S0 + 2λ·1 hat exakt die Eigenwerte ±|k| + 2λ (je 32), geprüft bei λ = ¼, ½, 1; bei λ = ½ liegen 32 Eigenwerte auf 0
  (Wolfram W1 gleich). „Verstimmung = Frequenz“ heißt also: die Verstimmung hebt den T-Zweig genau auf Energie 0.
- **a2:** Auf der Achse e₁ ist der Rand θ* = arcsin(1/(4λ)) ein Jordan-Punkt bei 0: algebraische Vielfachheit 32, dim Kern A = 16,
  dim Kern A² = 32 (λ = ½, 1, 2; Wolfram W2 exakt bei λ = ½, θ = π/6). Am Rand ruht eine Mode (statischer Jordan-Block).
- **a3 (Buchführung):** In der Lesart von H599 d (μ·1 = Rate eines mitdrehenden Rahmens E − μQ, H594) heißt λ = ½: der Rahmen
  dreht mit der Frequenz der Mode (ν = ω − Ω = 0). Auch das ist nur ein Name.

## Teil b (blind) — nicht erfüllt
- **b1 (Energie-Schwelle, Lesart „positive Energie“ auf Z2 übertragen):** Die volle Hesse-Form S0 + pen ist für kein λ ≤ 10 positiv
  semidefinit, bei keinem θ ∈ {0, π/12, π/6, π/4, π/3, π/2} und keiner der 28 Richtungen (λ_PSD = ∞). Nachtrag (nachträglich, kein
  Kriterium): bei θ = 0 ist der kleinste Eigenwert exakt 2λ − √(4λ² + 1) < 0 (Wolfram W3, 30 Stellen), er geht nur für λ → ∞ gegen 0.
  Auf dem Kern der Strafe (F = J_B F̄, Dimension 32) ist S0 bei θ = 0 null (H597: E₁ ≡ 0), bei θ > 0 indefinit (e₁: ±sin θ).
  Die Energie in Z2 ist indefinit (Krein-Paar, H599); „positive Energie“ wählt kein λ.
- **b2 (Strafe mit |G| gewichtet, Koeffizient 1; |G| = ½ auf 14 Richtungs-, 3/2 auf 2 Kern-Dimensionen):** Deckel bei θ = 0 bleibt
  (Jordan 16/32, max Re 4·10⁻⁸), aber der Rand liegt im Minimum über die Richtungen bei θ*/π = 0,093215, nicht bei 1/6.
  Nachträglich: auf den Achsen e₁…e₇ gilt sin θ* = 1/(2√3) (Python 0,28867566, Wolfram W4 θ*/π = 0,09321474934, stabil 0,002π
  darunter, max Re 0,144 darüber). Die Kern-Gewichtung 3/2 verschiebt den Rand; das Gewicht ½ von G allein gibt nicht π/6.
- **b3 (Kontrolle):** Skalierung λ_PSD(|k| = 2) = 2 λ_PSD(|k| = 1) und C bei π/2 gegen J_B bei 0 stimmen, aber nur trivial
  (alle Werte ∞); als Kontrolle damit schwach.

## Teil c (Bestand) — nicht erfüllt
Suche nach „chemisches Potential“, „Verstimmung = Frequenz“, „μ = |k|“, „Rate des Rahmens“, „λ_H =“ in notes/research und
sources/research (ohne H600–H605): einzige Stelle mit Bezug ist H599 d (μ·1 = Rate des mitdrehenden Rahmens, dort ausdrücklich
gesetzt, Wert frei). Die Bestandsstrafe λ_H Tr(H − Λ)² wirkt auf das Hilfsfeld 𝓗_C (H387) und hat keinen Wert (H600 c2).

## Hergeleitet / gesetzt / nachträglich
| Aussage | Status |
|---|---|
| λ = ½ ⇔ T-Zweig der ℂ-linearen Hesse-Form auf Energie 0 ⇔ Rand bei π/6 auf den Achsen ⇔ Rahmenrate = Frequenz | hergeleitet (exakt, nicht blind) |
| Rand = Jordan-Punkt bei Frequenz 0 (alg 32, geo 16) | hergeleitet (exakt, Wolfram) |
| Hesse-Form nie semidefinit, min Eigenwert 2λ − √(4λ²+1) bei θ = 0 | blind (b1), Formel nachträglich |
| |G|-gewichtete Strafe: sin θ* = 1/(2√3) auf den Achsen | blind (b2), Formel nachträglich |
| Stärke λ, „Kompensator als Strafe auf das Feld“, Winkel der Stelle, u² = 0, T-Vorzeichen | gesetzt |
Nichts rückwärts bestimmt.

## Folgen
- **Seed-Liste:** gleich (6 Zahlen, 1 Bit, 8 Setzungen). λ = ½ heißt jetzt auch „T-Zweig ruht“ (Umbenennung, kein Wegfall).
- **Register v5.14.0** unverändert, OP1–OP5 offen.
- **Möglicher Folgetest:** Ist „T-Zweig auf Energie 0“ (Ruhe der T-Mode) die Lichtpunkt-Bedingung P (ν = 0, H594 Bandkante) im Bestand,
  also ein Bild des Frames P, das die Ruhe begründen könnte?

## Grenzen
Kandidaten nur b1 (Semidefinitheit) und b2 (|G|-Gewicht); andere denkbare Gewichtungen (z. B. nur Richtungsanteil von |G|) nicht geprüft.
b3 als Kontrolle schwach (nur ∞-Werte). Stabilität mit Schwelle 10⁻⁶ auf max Re.
