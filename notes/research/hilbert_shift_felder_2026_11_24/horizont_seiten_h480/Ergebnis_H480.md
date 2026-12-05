# Ergebnis H480 · Innen und außen an der Wand: dieselbe Fläche auf beiden Seiten, aber der Tausch der Seiten trennt Kern und Richtungen

Datum 05.12.2026. Vorab `Vorab_H480.md` (Commit 0affaad, vor der Rechnung, unverändert). Rechnung `k710_horizont_seiten_h480.py` → `k710_out.txt`
(Python, sympy/mpmath/numpy, etwa 25 s), Gegenprobe `k710b_gegenprobe.wl` → `k710b_out.txt` (Wolfram, über den Wolfram-Evaluator in vier Stücken
ausgeführt; K1, K2, K3b, K4, K5 gleich auf alle ausgewiesenen Stellen; K3a und K3c nur in Python). Erkundung `k711_tachyon_horizont_erkundung.py` →
`k711_out.txt`. Hypothese, Kriterium, Vorwissen und Urteil: Fable. Rechnung und Gegenprobe: Sonnet-Subagent.

## Urteil: trägt teilweise
Nach der Vorab-Regel: Kein Teil von S2 ist hergeleitet (K1, K2, K3c nicht erfüllt), aber K3a, K3b und K4 gelten exakt.
- **(a) Herleitung: widerlegt.** Die Inversion an der Wand vertauscht Casimir und glatt nicht, und keine einseitige Zählung liegt im Fenster.
- **(b) Darstellung: trägt.** Der Tausch innen ↔ außen ist im Bestand eine einzige Operation (Algebra-Inversion x ↦ x⁻¹, auf der Wand die
  Konjugation). Sie tauscht die zwei ruhenden Seiten der Wand aus H479 und kehrt die Zeit (G) genau auf dem Kern um.

## Befunde
| Teil | Befund | Status |
|---|---|---|
| K1 | Eine Inversion mit Faktor r^(−s) bildet das Gewicht w auf w′ = 2 − w − s ab. Casimir → glatt gibt es nur bei s = +1 (von w = 0) und s = −1 (von w = 2). Für die Gewichte des Bestands (s = 0 Spiegelung, s = 2 Kelvin der harmonischen Funktion, s = 3 Spinor) nie. Bei s = 0 und bei s = 2 auf w = 0 bleibt die Fläche gleich. | nicht erfüllt (nicht blind) |
| K2a | Von 49 Paaren (f_M, f_T) liegt genau eines im Fenster: (G₀, G₀), das Register. Die nächsten: (L₂, L_{3/2}) 0,5580514; (L_{1/2}, L_{1/2}) 0,5383384. | blind in den Zahlen |
| K2b | „M eine Seite, T die andere“: w = 0: M innen 0,8077557, M außen γ_L = 0,7618 < 1 (kein β). w = 3/2: 0,3569508 und 0,7094647. w = 2: Spiegelbild von w = 0. Keine im Fenster [0,549074; 0,549784]. | nicht erfüllt |
| K2c | Stetig in w: Fenstermitte bei w* = 1,083573 (M innen) und w* = 0,916427 (M außen), spiegelbildlich (w*_A = 2 − w*_B). Abstand zum nächsten Bestandsgewicht (w = 1): 0,0836. | nicht erfüllt (Schranke 10⁻³) |
| K3a | r⁻²·w₀^k(x⁻¹) = conj(w₀)^k / r^(2k+2), Rest 0 (n = 4: k ≤ 4; n = 8: k ≤ 3). κ = C auf dem Kern. In ℝ⁴ ist das Bild harmonisch, in ℝ⁸ nicht (dort wäre der Kelvin-Faktor r⁻⁶). | erfüllt für n = 4 (nicht blind) |
| K3b | κGκ⁻¹ = −G auf dem Kern und +G auf den Richtungen (Rest 0; n = 4, 8, 16). C und J_B geben −G überall. κL(e)κ⁻¹ = −R(e): κ ist der Handtausch mit Vorzeichen, κGκ⁻¹ = −G_getauscht. G entkoppelt Kern und Richtungen exakt. | erfüllt (auf Papier erwartet) |
| K3c | V_k (Moden, deren Ladung κ umkehrt): bei k = 1 genau das Kern-Paar (n = 4 und n = 8). Für k ≥ 2 größer: n = 4 Dimension k + 1 (Ladungen −3k/2 … 3k/2 in Schritten von 3), n = 8, k = 2 Dimension 11. U_k (κ = Phase·J_B): die Kern-Moden sind immer Eigenvektoren (λ ∈ {±i, ±1}), die Eigenräume sind für k ≥ 2 aber größer als das Paar. | nicht erfüllt (blind) |
| K4 | conj(e±) = e∓, conj(n±) = −n±, conj(xy) = conj(y)conj(x). Aus L_{n₊}e₋ = 0 wird e₊·n₊ = 0: Die Konjugation tauscht die ruhende Seite und links gegen rechts, die Einbahn bleibt dieselbe. Unter D1: 45° ↔ 135°. | erfüllt (blind) |
| K5 | (G₀, G₀): β = 0,5494056 (|Δ| = 4·10⁻⁸); (L₁, L₁): 1/√3. | Kontrolle bestanden |

## Was das heißt
1. **Casimir und glatt sind nicht „außen“ und „innen“.** Beide Flächen benutzen beide Seiten. Mit den Exponenten a_in = k + w (innen, regulär)
   und a_out = k + 2 − w (außen, abfallend) ist die Fläche das geometrische Mittel √(a_in·a_out)/2, und die glatte Fläche ist das arithmetische
   Mittel (a_in + a_out)/4 = j + ½ für jedes w. Bei w = 0 ist das geometrische Mittel der Casimir √(j(j+1)), bei w = 1 fallen beide Mittel
   zusammen. Der Unterschied Casimir gegen glatt ist das Gewicht (H471), nicht die Seite. Eine Inversion ändert die Seite, und unter ihr ist die
   Fläche fest (H472).
2. **Eine Seite allein gibt j oder j + 1.** Liest eine Zählung wirklich nur innen oder nur außen, sind die Flächen bei w = 0 gleich j bzw. j + 1.
   Keine Verteilung auf M und T liegt in der Nähe des Fensters (0,81 bzw. kein Schub). Der Treffer bei w* ≈ 1,084 liegt bei keinem Gewicht des
   Bestands.
3. **Der Seitentausch ist die Konjugation, und sie sieht den Kern.** Die Algebra-Inversion x ↦ x⁻¹ ist auf der Wand |x| = 1 die volle
   Konjugation κ. Auf dem Kern ist sie die Zeitumkehr C, und sie macht aus der inneren Mode w₀^k den äußeren Partner von conj(w₀)^k. Das Paar
   „Gewicht 2“ aus H474 ist also auch „Mode und ihr Bild auf der anderen Seite“. Anders als C und J_B kehrt κ die Ladung G nur auf dem Kern um
   und lässt sie auf den Richtungen stehen. In der Wand-Algebra tauscht dieselbe Operation die zwei ruhenden Seiten e± aus H479.
4. **Für C1 reicht das nur bei Spin ½.** „Der Seitentausch kehrt die Zeit um“ wählt bei k = 1 genau die zwei Kern-Moden, bei k ≥ 2 kommen die
   richtungsneutralen Moden dazu (in n = 4 dieselben k + 1 Moden wie beim Kern-Stabilisator in H475). C1 („M zählt nur den Kern“) folgt nicht.
5. **Welche Seite M liest, bleibt gesetzt.** K4 zeigt nur, dass die Wahl der Seite aus H479 und die Wahl innen/außen dieselbe Wahl sind.
   Einen Grund für eine der beiden gibt die Rechnung nicht.

## Teil E (Erkundung, kein Test): Tachyon am Horizont
Standard-Kinematik einer Testsonde, hier nur nachgerechnet (`k711_out.txt`).
- **Heraus kommt nur, was schneller als Licht ist.** Gegen den frei fallenden Beobachter gilt dr/dT = v − √(2M/r); am Horizont quert eine Sonde
  genau für v > 1 nach außen. Ein Horizont hält Tachyonen also kinematisch nicht.
- **Umkehrpunkt.** Für eine radiale raumartige Geodäte gilt ṙ² = ε² + 1 − 2M/r mit ε = Energie je Tachyonmasse; sie taucht bis
  r_min = 2M/(1 + ε²) ein und kommt wieder heraus. Für ε → 0 (unendlich schnell, Energie → 0) liegt r_min am Horizont (ε = 0,01: 0,9999·2M,
  Eigenlänge unter dem Horizont 0,08 M); für ε → ∞ (lichtnah) reicht sie bis zur Mitte. Das Bild des Autors „zwei Objekte extrem nahe am
  Horizont“ passt auf die zwei Schenkel einer solchen Bahn mit kleinem ε. Wo der zweite Schenkel endet, hängt von der globalen Raumzeit ab (in der
  ewigen Lösung im anderen Außengebiet).
- **Rindler.** Die Querung des Horizonts ist η ↦ η + iπ/2 (mit ρ ↦ −iρ): cosh und sinh tauschen die Rollen, x² − t² wechselt das Vorzeichen.
  Das ist dieselbe Abbildung wie die Tachyon-Abbildung z ↦ iz des Bestands und die Viertelphase aus H472 (w ↦ 2 − w, Fläche fest). Insofern liest
  T im Bestand schon „die andere Seite“, und zwar mit derselben Fläche (Punkt 1).
- **Was der Bestand dagegen hält.** Gravitation als überlichtschnelles Teilchen ist mit GW170817 nicht verträglich (H412: masselos bleibt
  lichtschnell unter allen Frame-Abbildungen; massiv verfehlt um 14–15 Größenordnungen). Ein Tachyon als frei laufendes Teilchen ist im Bestand
  eine Instabilität (r06, I4), und der Vakuumzerfall verlangt einen Cutoff (H76). „Masse als Sprungamplitude“ und das Leck M ↔ T sind widerlegt
  (H436, H442). Das Tunnel-Bild selbst steht als Lesart schon in `thm:core` und `thm:hawking-triolic` (T11), mit dem Vermerk aus r64/r65, dass
  die Zähl-Lesart es nicht stützt.
- **Nicht im Bestand:** ein „4. Schalenbrennen“, eine induzierte Masse, die ein Tachyon kurz annimmt, und ein Bezug dieser Bahn zu OP5 (H95 und
  I3: Λ aus dem T-Zweig ist in beiden geprüften Formen gescheitert). Dafür fehlt eine Regel, die sich testen ließe: Welche Größe bestimmt die
  Masse und die Rate? Ohne sie bleibt der Teil eine Lesart.

## Hergeleitet / gesetzt / nur umbenannt / nachträglich
- Hergeleitet (exakt): w′ = 2 − w − s; κ = Algebra-Inversion auf der Wand; κGκ⁻¹ = −G auf dem Kern, +G auf den Richtungen; κ tauscht die
  ruhenden Seiten e±; V₁ = Kern-Paar.
- Blind gerechnet: 49er-Gitter (ein Treffer, das Register), K2b, w*, V_k und U_k für k ≥ 2.
- Gesetzt wie bisher: C1 (nur Kern), C2 (Gewicht w = 0, Casimir), die Seite der Wand.
- Nur umbenannt: „Gewicht 2“ als Mode und Bild auf der anderen Seite; „Wahl der Seite“ (H479) als „innen oder außen“.
- Nachträglich (zählt nicht): Bei Spin ½ wählt der Seitentausch genau das Kern-Paar. Das ist die einzige Stufe, die T zählt. Geprüft ist kein
  Zusammenhang.

## Seed-Liste
Zahl der Einträge **gleich** (6 Zahlen, 1 Bit, 8 Setzungen). Vermerk bei S2: Casimir und glatt sind geometrisches und arithmetisches Mittel der
Exponenten beider Seiten der Wand; keine Inversion des Bestands vertauscht sie, keine einseitige Zählung liegt im Fenster; der Seitentausch
(Konjugation) kehrt G nur auf dem Kern um, wählt die Kern-Moden aber nur bei k = 1.

## Zurückgestellte Ideen
I1 (Auslöser 3 und 4) und I4 (Auslöser 2) sind berührt: β_sym als Verhältnis zweier Zählungen, ein Träger zwischen getrennten Sektoren und
Tachyon-Moden an einer Schwelle. Die Rechnung gibt keinen neuen Grund, eine davon aufzunehmen; sie werden dem Autor nur genannt.

## Grenzen
Wand = Sphäre r = 1 im flachen ℝ⁴ bzw. Zwei-Wand-Algebra, kein Horizont einer gekrümmten Raumzeit in K1–K4. Der Kelvin-Faktor r⁻² passt nur in
ℝ⁴ (wie der Casimir in H471). Nur das Muster mit allen Wänden −1. K3c numerisch (Toleranz 10⁻⁹), n = 4 bis k = 4, n = 8 bis k = 2; K3a und K3c
ohne Wolfram-Gegenprobe. Unbrauchbare Zwischenläufe (alle vor der ausgewiesenen Ausgabe behoben, Kriterien unverändert): K3a zuerst zu langsam
(r² dann als freies Symbol), eine K4-Prüfung zuerst mit AB ≠ 0, in k711 zuerst ein Integral mit Endpunkt-Singularität. Teil E ist Kinematik
einer Testsonde und kein Test des Modells.

## Mögliche nächste Frage (nicht gerechnet)
Der Seitentausch κ unterscheidet sich von C und J_B genau auf den Richtungen. Folgt aus S1 und S6 eine Bedingung „die Zählung von M ist unter κ
und unter J_B zugleich fest“, und wählt sie für alle k den Kern? K3c spricht für k ≥ 2 eher dagegen (richtungsneutrale Moden bleiben).
