---
test: H657
blind: partial
not_blind: [Teile A bis C (Gruppen der Teilungsalgebren sind Lehrbuchwissen, Zahlen von Hand vorab angesagt und so eingetroffen), Teil D1 (Zahlentreffer α ≈ c·d² beim Entwurf der Vorab-Notiz gesehen), Lehrbuchwerte der Kopplungen aus Vorwissen]
---
# Ergebnis H657 (k932): Die Stufe ℝ trägt die Gravitation nicht; die Lorentz-Algebra sitzt im Produkt ℂ ⊗ ℍ

**Stand:** 25.12.2026. Vorab-Notiz `Vorab_H657_Stufen_Grundkraefte.md` (Commit 98827a8f, vor der Rechnung, unverändert). Rechnung
`k932_stufen_grundkraefte.py` → `k932_out.txt` (Python, numpy, wenige Sekunden). Gegenprobe `k932b_gegenprobe.wl` → `k932b_out.txt`
(Wolfram, eigene Cayley-Dickson-Konstruktion, exakt; Teile A, C, D1 bis D3). Zufallscheck `k932k_krypto_out.txt`. Wahl des Autors
vom 25.12.2026 (Karte nach H656). Hypothese, Kriterien, Rechnung und Urteil: Claude Fable 5.2. Kein Mensch hat geprüft.

## Urteil

Urteil: **widerlegt** nach Wortlaut der Vorab-Regel (b, c und d nicht erfüllt; Nebenbefund a ebenfalls nicht). Alle
Handvorhersagen trafen zu.

Drei der vier Stufen tragen im Bestand je eine Eichkraft (T7), aber die vierte Kraft passt nicht auf die vierte Stufe: ℝ hat
unter jeder geprüften Regel keine stetige Symmetrie, und die Raumzeit-Symmetrie entsteht erst im Produkt ℂ ⊗ ℍ.

## Kontrollen

- Normen multiplikativ auf 2·10⁻¹⁵; ℝ, ℂ, ℍ assoziativ, 𝕆 alternativ und nicht assoziativ; Der(ℍ) = 3, Der(𝕆) = 14; Killing-Form von
  ℝ ⊗ ℍ negativ definit (0, 3).
- Python und Wolfram stimmen in allen verglichenen Zahlen überein (`vergleich.json`).
- Frame und Versatz: Teile A bis C sind reine Algebra; Teil D vergleicht Lehrbuchzahlen im M-Frame ohne Übersetzung. Die
  Übersetzung ändert das Urteil nicht.
- Zufallscheck (diagnostisch, geht nicht in das Urteil ein): siehe D4.

## Ergebnis

| Teil | Messwert | Kriterium | Entscheidung |
| --- | --- | --- | --- |
| A | Dimensionen auf (ℂ, ℍ, 𝕆): Einheiten (1, 3, 7), Automorphismen (0, 3, 14), Stabilisator einer imaginären Einheit (0, 1, 8), Normgruppe (1, 6, 28), Linksmultiplikationen (1, 3, 28) | eine Regel gibt (1, 3, 8) | a nicht erfüllt |
| B | größte Dimension auf ℝ unter allen fünf Regeln: 0 | > 0 | b nicht erfüllt |
| C | ℝ ⊗ ℝ, ℝ ⊗ ℂ, ℂ ⊗ ℂ: 0; ℝ ⊗ ℍ: so(3) (Dimension 3, Killing (0, 3)); ℂ ⊗ ℍ: so(1, 3) (Dimension 6, Killing (3, 3)) | so(1, 3) aus ℝ allein oder erst durch ℝ | c nicht erfüllt |
| D1 (nicht blind) | α = c·d^k auf (ℂ, ℍ, 𝕆) bei M_Z: Rest in ln 0,700 (k = 1), **0,071 (k = 2, c = 0,00197)**, 0,758 (k = 3) | geht nicht in das Urteil ein | berichtet |
| D2 | dasselbe Gesetz bei d = 1: 0,00197 gegen α_G = 5,9·10⁻³⁹, Abstand 81,8 in ln (35,5 Zehnerpotenzen) | ≤ ln 2 | d nicht erfüllt |
| D3 (blind) | Rest von k = 2 je Skala: 0,155 (10 GeV, außerhalb der Gültigkeit des Laufs), 0,071 (M_Z), 0,237 (1 TeV), 0,709 (10⁸ GeV), 1,077 (10¹⁶ GeV) | berichtet | Treffer nur nahe M_Z |
| D4 (blind) | Anteil zufälliger Tripel mit so gutem Rest: 0,18 % (feste Reihenfolge), 1,07 % (sortiert); mit 3 Versuchen 0,54 % | berichtet | auffällig, nicht tragend |

## Warum es scheitert

1. **ℝ hat nichts, was eine Kraft tragen könnte.** Einheiten {±1}, keine Automorphismen, keine imaginäre Einheit, so(1) = 0. Das
   passt zu H147 (die HS(0)-Linie ist ein Skalar, kein Spin 2) und zu k405 (unter ℝ nur ℤ₂).
2. **Die Lorentz-Algebra gehört keiner einzelnen Stufe.** Sie entsteht aus ℂ und ℍ zusammen (Biquaternionen, T2; in H656 die Wirkung
   auf z = E + iB). Wenn die Gravitation im Bestand irgendwo algebraisch sitzt, dann dort, nicht in einer vierten Stufe.
3. **Auch die drei Eichkräfte folgen nicht aus einer Regel.** U(1) und SU(2) sind die Einheiten von ℂ und ℍ, SU(3) ist der
   Stabilisator einer imaginären Einheit in Aut(𝕆). Das sind zwei verschiedene Regeln; die Wahl der Einheit in 𝕆 ist eine der
   benannten Wahlen von T7.
4. **Die Stärke passt um 35 Zehnerpotenzen nicht.**

## Der Zahlentreffer α ≈ c·d² (nachträglich gesehen, keine Vorhersage)

Bei M_Z liegen α_em, α₂, α_s innerhalb von 7 % bei 0,00197·d² mit d = 2, 4, 8, also im Verhältnis 1 : 4 : 16. Einordnung:
- Der Treffer wurde vor der Vorab-Notiz gesehen und ist nicht blind.
- Er gilt nur in der Nähe von M_Z: bei 1 TeV ist der Rest 24 %, bei 10¹⁶ GeV ein Faktor 3. Der Bestand zeichnet M_Z als Skala nicht aus.
- Er hängt an der Wahl α_em statt der Hyperladungs-Kopplung; die Konstante c hat keinen Grund im Bestand.
- Zufall: etwa 0,2 % bis 1 % je nach Zählung, mit der Wahl von Skala und Kopplung eher mehr. Auffällig, aber kein Beleg.
Er kommt in kein Register. Ob er einen eigenen Test wert ist, entscheidet der Autor.

## Seed-Liste

Zahl der Einträge **gleich**. Kein Eintrag betroffen.

## Lesart

- „Vier Stufen = vier Kräfte“ trägt für die Gravitation nicht. T7 bleibt unverändert: drei Eichkräfte in ℂ ⊗ ℍ ⊗ 𝕆, konstruiert
  unter benannten Wahlen.
- Nachträglich, nicht geprüft: ℝ ist die einzige Stufe, die in jedem Produkt steckt und keine eigene Richtung hat. Ein Bild
  „Gravitation = was alle Stufen gemeinsam haben“ wäre eine neue Lesart und kein Befund dieses Tests.
- Kein Register ändert sich. OP1–OP5, C5, C6/T2 bleiben offen; die Stränge W und Graviton bleiben ruhend.
