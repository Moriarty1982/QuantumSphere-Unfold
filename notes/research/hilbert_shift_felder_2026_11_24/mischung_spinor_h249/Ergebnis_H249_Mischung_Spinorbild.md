# Ergebnis H249 (k466): Mischung im Spinorbild. Die Bausteine lassen sich exakt übersetzen, festgelegt wird nichts Neues

**Datum:** 2026-11-28. **Vorab:** `Vorab_H249_Mischung_Spinorbild.md` (Commit dcdfeab, vor der Rechnung). **Urteil nach Vorab: trägt teilweise**, wie vorab
erwartet. A ist erfüllt. Das Spinorbild legt aber weder die Majorana-Lesart fest (D1 nicht erfüllt) noch das Vorzeichen der θ₁₂-Richtung (C bleibt auf ein
gesetztes Bit angewiesen). Mit null Parametern verfehlt C zudem θ₁₃ (−3,3σ).

**Werkzeuge:**
- Python `k466_test_h249.py` → `k466_out.txt`, nutzt die Maschinerie k370/k371/k463 unverändert.
- Nachtrag `k466c_nachtrag.py` → `k466c_out.txt` (nachträglich, nicht gewertet); Hilfsmodul `k466_angles.py`.
- Wolfram `k466b_gegenprobe.wl` → `k466b_out.txt`:
  - A symbolisch;
  - B exakt;
  - C/D mit eigenem Massenfit und eigener Diagonalisierung.
  - Alle gemeinsamen Zahlen stimmen überein. Der erste C/D-Aufruf in Wolfram war falsch formuliert und ist verworfen.
- Qiskit und HDL-Vergleich nicht einschlägig.

## Teil A (nicht blind, exakt): Übersetzung der Mischungsbausteine
Die Kopien-Überlappe sind o_k = cos(δ_ν + 2πk/3), also die Feldrichtung aus H247 mit δ = θ/2.
- **Neutrale Form:** c = √2·o₁ und b² = −o₀·o₂ = ¾ − o₁² (Wolfram 0, Python ≤ 9·10⁻¹⁶).
- **v₀ ist der Zustand der negativen Wurzel.** Der Eigenwert von v₀ = (1,0,1)/√2 ist 1 + c = r₁. Bei δ_ν = π/6 − x ist r₁ = −0,1958, also ν₁.
  Die feste TM1-Spalte ist damit genau der Zustand mit negativer Wurzel (H99).
- **TM1 bedeutet: Die Feldrichtung steht senkrecht auf Kopie 2.** b = 0 genau bei o₂ = 0. Bei δ_ν = π/6 − x ist o₂ = −sin x exakt.
  Der Versatz ist also der Überlapp mit der senkrechten Kopie, und θ₁₃ ∝ b = √(−o₀o₂) ∝ √x.
- **Gültigkeitsbögen auf dem Kreis θ = 2δ:**
  - Re-Sektor θ ∈ [0, π/3], von Kopie zu Kopie; Baum auf einer Kopie.
  - Im-Sektor θ ∈ [0, π/6], von der Kopie bis zum Leck-Maximum; Baum auf dem Leck-Maximum.
  - θ_ν − θ_e = π/6 für jedes gemeinsame φ.

## Teil B (blind): ℤ₃ auf der θ₁₂-Ebene G_anti. Trägt
- Die Konjugation X ↦ T X Tᵀ dreht G_anti = span{K₂, e₂} um **genau −120°**. Die Matrix ist {{−½, √3/2}, {−√3/2, −½}} (Wolfram exakt). G_anti ist
  also ein ℤ₃-Dublett.
- Die exakte Form ist e₂ = (1/√3)·K+ − √(2/3)·K₁.
- Mit dem Vorzeichen −1 liegen die ℤ₆-Bilder von K₂ bei 0°, ±60°, ±120° und 180°. Die Halbschritte liegen bei ±30°, ±90° und ±150°; jeder steht senkrecht
  auf einem ℤ₃-Bild von K₂.
- **B2:** Der Datenwinkel aus H246, a = −29,47°, liegt 0,53° neben dem Halbschritt −30°.

## Teil C (Wert nicht blind, Vorzeichen gesetzt): Halbschritt a = −π/6
- **Lesart:** Die Re-Baum-Feldrichtung steht 30° neben Kopie 0 und senkrecht auf Kopie 2 (Teil A). Überträgt man das auf G_anti, ergibt sich a = ±30°. Das
  Vorzeichen folgt nicht aus dem Spinorbild; es wurde aus den Daten gesetzt (−30°, 1 Bit).
- **(i) κ an θ₁₃ gepinnt** (wie H246; Wert vorab aus k463c bekannt): sin²θ₁₂ = 0,30330 (−0,05σ), θ₂₃ 0,494 (+1,4σ), sin δ = 0,979, Massen erhalten.
  Bei +30° wäre sin²θ₁₂ = 0,335 (+4,9σ).
- **(ii) null Parameter** (Stärke tan x_lepton·|K₂| entlang der gedrehten Richtung): sin²θ₁₃ = 0,02065 (**−3,26σ**), sin²θ₁₂ = 0,30703 (+0,54σ),
  θ₂₃ 0,495 (+1,5σ), δ_CP = +100,0°. **Kriterium C nicht erfüllt** (θ₁₃).
- **Look-elsewhere:**
  - Das 1σ-Fenster von θ₁₂ deckt 6,9 % des a-Kreises (−40° bis −20°). Darin liegt nur ein Halbschritt, −30°.
  - Bei heutiger Genauigkeit (a = −29,5° ± etwa 12°) fällt ein Halbschritt mit etwa 40 % Wahrscheinlichkeit zufällig in das Fenster.
  - So nah (< 0,53°) läge ein gleichverteiltes a mit 1,9 % an einem Halbschritt. Diese Nähe wird erst mit genauerem θ₁₂ aussagekräftig (JUNO).

## Teil D (blind in der Zahl): Majorana-Lesart und m_ββ
| Modell (ii) | Σm | m_β | m_ββ, M = μ²N̂² (η = +,+,+) | m_ββ, M = μ²N̂\|N̂\| (η = Vorzeichen der Wurzeln) | α₂₁ / α₃₁ (PDG) |
|---|---|---|---|---|---|
| a = 0 (H207) | 59,30 meV | 8,87 meV | 4,09 meV | 3,59 meV | −11,1° / +172,4° |
| a = −π/6 | 59,30 meV | 8,68 meV | 3,90 meV | 3,40 meV | −8,7° / +173,8° |

- **D1 nicht erfüllt.** S(2π) bildet N̂ auf −N̂ ab. N̂² bleibt dabei invariant, N̂|N̂| wechselt nur das globale Vorzeichen; |m_ββ| ist in beiden Lesarten
  unverändert. Das ℤ₆-Element mit mitgedrehtem Kern benennt die Wurzeln um und kehrt das globale Vorzeichen um; mit festem Kern wechselt es den Zweig
  (r → 2 − r, H245). **Das Spinorbild legt die relative Majorana-Parität also nicht fest.**
- Die beiden Lesarten liegen nur 13 % auseinander (3,4 gegen 3,9 meV). Beide sind weit unter heutigen Schranken (KamLAND-Zen 28–122 meV).
- Neu gegenüber H227: Die Phasen kommen aus dem Modell selbst, also aus der komplexen Ladungsrichtung K₂. Statt des Bereichs 1,29–4,00 meV gibt es zwei
  feste Werte je Lesart. Nur Bericht: α₃₁ liegt nahe 180°.

## Teil E (nicht blind): Stärke als halber Winkel. Trägt
κ = tan(n·x) in K₂-Richtung, Spektrum bei x_lepton:
- n = 1 (Feld, halber Winkel): sin²θ₁₃ = 0,02164 (−1,5σ, H207).
- n = 2 (Operatorwinkel θ): 0,03068 (+14,6σ).
- n = 3 (Kern, 3δ): 0,04158 (+34,1σ).

Nur der halbe Winkel ist mit θ₁₃ verträglich. Das stützt die Lesart δ = θ/2 aus H247 auch auf der Mischungsseite.

## Nachträglich (k466c, nicht gewertet)
- Bleibt der K₂-Anteil bei tan x (κ = tan x / cos a), liegen bei a = −π/6 alle Winkel innerhalb 1,5σ, ohne weiteren stetigen Parameter:
  - sin²θ₁₃ = 0,02187 (−1,09σ);
  - sin²θ₁₂ = 0,30451 (+0,14σ);
  - sin²θ₂₃ = 0,49443 (+1,44σ);
  - δ_CP = +101,2°.
  - Dazu m_ββ = 3,92 meV (η = +) bzw. 3,43 meV (Vorzeichen) und m_β = 8,84 meV.
- Dafür wurden zwei Wahlen nach Sicht der Daten getroffen: das Vorzeichen von a und die Normierungsregel. Es ist daher **kein Test**. Ein Test bräuchte eine
  Vorab-Notiz mit Begründung beider Wahlen und würde sich an künftigen θ₁₂- und δ_CP-Messungen entscheiden (JUNO, DUNE, Hyper-K).

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt):**
  - die Übersetzung c = √2·o₁, b² = −o₀o₂;
  - v₀ = Zustand der negativen Wurzel; o₂ = −sin x;
  - G_anti ist ein ℤ₃-Dublett mit Drehung −120°;
  - die Majorana-Lesart ist unter S(2π) nicht festgelegt.
- **Gesetzt:**
  - das Vorzeichen von a;
  - die Zuordnung „Re-Objekte ↔ G_anti“ als Lesart;
  - die beiden Majorana-Lesarten;
  - alles aus H173, H205–H207, H227, H246 und H247.
- **Nicht blind:** A, C(i), E für n = 1.
- **Nachträglich:** k466c (Normierungsregel), α₃₁ nahe 180°.

## Folgen
- Kein früheres Urteil kippt. OP4 bleibt offen; φ bleibt Messzahl.
- Für das Vorhersage-Register gibt es nichts Neues, das festzuschreiben wäre. Die m_ββ-Werte sind Kandidaten, solange die Majorana-Lesart offen ist.
- **Möglicher nächster Test (braucht Vorab und Nummer):** eine Orientierungsabbildung zwischen dem Halbwinkel-Raum der Kopien und G_anti herleiten (z. B. über
  die Ladungsphasen der T-Eigenbasis). Damit würde das gesetzte Bit in C zu einer Folge, und die Kombination aus k466c wäre eine Vorhersage.

Vergeben: H249, k466. Nächste frei laut Fragenliste: H250, k467 (vor Vergabe gegen `main` prüfen).
