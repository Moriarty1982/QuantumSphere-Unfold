# H378 · Fällt S11 („N̂ reell“) mit S4 (Lage „keine Gerade“) zusammen? Ergebnis

03.12.2026. Vorab-Notiz: `Vorab_H378.md` (vor der Rechnung committet, e590dea). Hauptrechnung Wolfram (`k606_zweig_lage.wl` →
`k606_out.txt`), Gegenprobe Python (`k606b_gegenprobe.py` → `k606b_out.txt`).

**Urteil nach Vorab: trägt teilweise.** Die Antwort auf die Auftragsfrage ist **nein**: S11 und S4 sind zwei verschiedene Setzungen.
Die Lage ℓ der Generationen steht in beiden Sektoren als gemeinsamer Faktor vor σ·λ = 2ℓ sin 6δ und fällt aus jedem Vergleich der Sektoren
heraus. Den Zweig im Re-Sektor wählt eine andere Regel: dieselbe Orientierung der Flavor-Algebra in beiden Sektoren (σ_Re = σ_Im). Sie wählt
am Baum genau den reellen Zweig π/6 − |φ|, deckt sich auf dem ganzen Kreis aber nur zur Hälfte mit „N̂ reell“. Die Seed-Liste bleibt gleich.
Die Rechnung war weitgehend **nicht blind** (Erwartung in der Vorab-Notiz). Blind waren nur die Abzählungen über alle Konfigurationen und die Restwerte.

## Befunde

| Teil | Befund |
|---|---|
| A Lage | Für alle 1344 Konfigurationen (N) und 336 (G) gilt σ·λ = 2ℓ sin 6δ und Rest² = cos² 6δ (symbolisch exakt, numerisch auf 4·10⁻¹⁵). Bei π/12 − φ (Im): σλ = ±1,94388, Rest² 0,0553. Bei π/6 − φ (Re, Daten): ±0,47048, bei π/6 + φ (Re, verworfen): ∓0,47048, Rest² jeweils 0,9447. Die Lage dreht in beiden Sektoren dasselbe Vorzeichen um. |
| B Zweig | Regel σ_Re = σ_Im, direkt aus der Maschine: Für φ ∈ [0,01; 0,06] erfüllt π/6 − φ die Regel in allen Fällen, π/6 + φ in keinem (N 1152, G 288 Fälle). Für φ ∈ [−0,06; −0,01] ist es umgekehrt. Die Regel wählt also immer den Zweig unterhalb von 30°, in beiden Lagen gleich. φ < 0 schließt sie nicht aus. |
| C Kreis | sin 6δ ist ungerade in δ, b² gerade (k370-Sortierung; Rest 1,3·10⁻¹⁵). Übereinstimmung von „sin 6δ > 0“ und „b² ≥ 0“ auf 1440 Punkten: 50 %, je 60°-Abschnitt abwechselnd 100 % und 0 %. Auf [0°, 60°] (Bereich der Bäume) 100 %. Mit der H173-Formel bei fester Eigenwert-Zuordnung (b² ≥ 0 auf 2/3 des Kreises) ebenfalls 50 % gesamt und 100 % auf [0°, 60°]. |
| D s_b | σ·λ bei π/6 − φ ist für alle 6 Bijektionen π gleich (+0,47048 für N, −0,47048 für G). Das Feldbild sieht den Tausch π(0) ↔ π(2), also s_b (H265), nicht. |

Gegenprobe (Python, Sonnet-Subagent, ohne Einblick in das Wolfram-Skript): alle Zahlen bestätigt, Abweichungen ≤ 4·10⁻¹⁵; B mit je 8
Konfigurationen und 6 φ-Werten je Lage (48/48), C mit Bisektion der Randpunkte (30°, 90°, 150°, 210°, 270°, 330°).

## Einordnung

1. **S4 entscheidet den Re-Zweig nicht.** Die Lage ist eine Eigenschaft der drei Richtungen und damit beiden Sektoren gemeinsam. Sie steht
   als Faktor ℓ vor σ·λ in beiden Sektoren. Jede Regel, die die Sektoren vergleicht, kürzt ℓ heraus; jede Regel, die nur den Re-Sektor
   ansieht, müsste σ_Re selbst festlegen, und dafür gibt es dort keine Störung wie P im Im-Sektor.
2. **Was den Zweig wählt, ist eine Gleichsetzung der Sektoren.** „Eine Flavor-Algebra mit gleicher Orientierung in beiden Sektoren“
   (σ_Re = σ_Im) gibt sign sin 6δ_ν = sign sin 6δ_e, also δ_ν unterhalb von 30°. Das ist genau die Wahl, die S11 am Baum trifft. Die Regel
   ist neu und steht nicht im Bestand. S8 (ℂ-lineares Wörterbuch) legt nur das i fest, nicht dass beide Sektoren dieselbe Orientierung haben.
3. **Global sind die beiden Regeln verschieden.** b² ist gerade in δ (Spektrum unter δ → −δ gleich), sin 6δ ungerade. Die Regeln stimmen deshalb
   nur auf der Hälfte des Kreises überein. Das Feldbild unterscheidet δ von −δ, die neutrale Form nicht. Das ist das ℤ₂ aus B2 (Vorzeichen
   von δ_CP), das N̂ offenlässt.
4. **Schwäche des Feldbilds im Re-Sektor.** Bei π/6 ± φ ist der Rest der Prüfgleichung 0,945: Die Ströme bilden dort fast keine
   Flavor-Algebra, σ_Re ist nur das Vorzeichen einer Projektion. Im Im-Sektor ist der Rest 0,055 (sin² 6φ, H293).
5. **s_b bleibt draußen.** Das Feldbild sieht die Bijektion π nicht (wie H295 für den Im-Sektor) und damit auch s_b nicht.

## Hergeleitet, gesetzt, nachträglich

| Aussage | Status |
|---|---|
| σ·λ = 2ℓ sin 6δ und Rest² = cos² 6δ für alle Konfigurationen, auch bei δ_ν | **hergeleitet** (exakt; H295 auf den Re-Sektor übertragen) |
| ℓ fällt aus jedem Sektorvergleich heraus; S4 legt den Re-Zweig nicht fest | **hergeleitet** |
| σ_Re = σ_Im wählt π/6 − \|φ\|, deckungsgleich mit b² ≥ 0 auf [0°, 60°], global 50 % | **hergeleitet** (Regel selbst **gesetzt**, neu) |
| S11 (N̂ reell) | **gesetzt**, unverändert |
| Unterschied gerade/ungerade in δ ist das ℤ₂ von B2 | **nachträglich** |

## Folgen

- **Seed-Liste:** Zahl gleich (7 Zahlen, 2 Bits, 11 Setzungen). Der Vermerk bei S11 „zu prüfen, ob es mit S4 zusammenfällt“ wird durch
  „fällt nicht mit S4 zusammen (H378)“ ersetzt. S11 und S4 bleiben getrennt. Den Zweig-Anteil von S11 könnte man in „gleiche Orientierung
  der Flavor-Algebra in beiden Sektoren“ umbenennen; das senkt die Zahl nicht und deckt den ganzen Kreis nicht.
- Register v5.9.0 unverändert. OP4 offen.
- H377 und H378 kommen zusammen in die Runde v5-r08.

## Werkzeuge und Grenzen

Wolfram (Cloud-Kern) für die exakte Form σ·λ(δ), Rest²(δ) und die Abzählungen. Lauf 1 (exakt, 20 Stellen) brach an der 60-s-Grenze des Kerns ab;
danach Maschinengenauigkeit in vier Aufrufen. In Aufruf 2 war eine Kontrolle von b² bei exakter Eingabe falsch (SortBy ordnet exakte Ausdrücke
kanonisch); mit numerischer Eingabe wiederholt, das Gitter war nicht betroffen. Python als unabhängige Gegenprobe. Qiskit nicht einschlägig.
Grenzen: nur das Feldbild aus H293/H295 (Ströme = Kommutatoren der Generationsfelder); andere Feldbilder des Re-Sektors sind nicht geprüft. Der
Ein-Feld-Anteil von S11 (gleiche Diagonale, H173) ist nicht Gegenstand des Tests.
