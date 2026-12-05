# Ergebnis H485 · In der Spiegel-Lesart wird „positive Frequenz“ zu „abklingend“, und der zweite Zustand kommt von der anderen Seite der Wand; die Abkling-Regel steht aber nicht im Bestand

Datum 06.12.2026. Vorab `Vorab_H485.md` (Commit 5dd2c3c, vor der Rechnung, unverändert). Rechnung `k716_s6_spiegel_lesart_h485.py` →
`k716_out.txt` (Python, sympy exakt und numpy, 4 s), Gegenprobe `k716b_gegenprobe.wl` → `k716b_out.txt` (Wolfram, exakt: K1, K3 bis k = 6,
K4(b), K5; alle gemeinsamen Zahlen gleich; K2 nur in Python). Fundstellen zu K4 in `k716_k4_fundstellen.md`. Hypothese, Kriterium, Vorwissen
und Urteil: Fable. Rechnung, Gegenprobe und Fundstellen: Sonnet-Subagent.

## Urteil: trägt teilweise
K1, K2 und K3 sind erfüllt, K4 nicht. Das Wörterbuch ist exakt: In der Spiegel-Lesart ist die Uhr der Schub, den der Frame-Tausch J_B
selbst erzeugt; „positive Frequenz“ wird „abklingend“, und der Partner kommt vom Seitentausch statt vom Frame-Tausch. Der Bestand führt aber
weder einen Fluss längs J_B noch eine Abkling-Regel für alle Grade. S6 ist damit übersetzt, nicht ersetzt.

## Befunde
| Teil | Befund | Status |
|---|---|---|
| K1 | V·Rot·V⁻¹ = i·S, V·S·V⁻¹ = i·Rot. G ist auf dem Kern −3/2·Rot; V·e^{tG}·V⁻¹ = cos(3t/2) + i·sin(3t/2)·S, mit t ↦ it der reelle Schub cosh(3t/2) + sinh(3t/2)·S. Frequenzen ∓ik auf (x₀ ± i·x_e)^k werden Raten ∓k auf (x₀ ± x_e)^k. Kern-Paar: J_B und κ vertauschen, κ·J_B hält fest. P-Paar: J_B hält fest, κ und κ·J_B vertauschen (k = 1 … 8). J_B lässt den Schub fest und kehrt die Drehung um; κ kehrt beide um. | erfüllt (nicht blind) |
| K2 | Im Turm erhält die Lie-Ableitung längs J_B die Spiegel-Leiter W_k (Rest ≤ 3·10⁻¹⁵) mit den reellen Raten −k, −k + 2, …, k; die Enden sind auf der Kern-Ebene genau (x₀ ± x_e)^k. G, L(e), R(e) erhalten W_k nur für k = 1. Umgekehrt erhalten G, L(e), R(e) die Leiter S_k (Frequenzen von G gleich −3/2 mal denen von L(e)), J_B nur für k = 1. Es gilt C·J_B = −L(e) exakt. | erfüllt (blind) |
| K3a | Unter den Frame-Zuständen sind genau t = ±1 Eigenzustände des Schubs, und genau einer klingt ab (Rate −k). Ohne die Bedingung „Frame-Zustand“ klingen ⌈k/2⌉ Stufen ab. | erfüllt (blind) |
| K3b | κ·S·κ⁻¹ = −S: Der Seitentausch kehrt die Richtung der Tiefe um und macht aus dem abklingenden den anwachsenden Zustand. Von der jeweils eigenen Seite gesehen klingt je Seite genau ein Frame-Zustand ab. | erfüllt |
| K3c | Ein abklingender Frame-Zustand je Seite: N = 2, β = 0,5494056. Alle abklingenden Stufen je Seite: 0,5879 (ohne Rate 0) bzw. 0,6182 (mit), außerhalb. | erfüllt |
| K4a | Die Abklingraten aus H375 (Kern 3/2·μ, Richtungen ½·μ) sind die Beträge von G auf Kern und Richtungen (1,5 und 0,5), auf dem Kern also die Schub-Rate aus K1. | passt |
| K4b | Die Raten ∓k sind die Tiefen-Exponenten innen bei w = 0 (r^k) und außen bei w = 2 (r^(−k)); für beide ist die Fläche genau der Casimir. Ein einzelnes w gibt nie beide. | passt (siehe nachträglich) |
| K4c | Keine Fundstelle führt e^{sJ_B} als Fluss der Zeit oder der Tiefe; J_B tritt als Sprung (H438) und als Symmetrie auf. Eine Abkling-Regel für alle Grade gibt es nicht; in H375 ist die Wand (Vorzeichenwechsel der Masse) gesetzt und trägt nur Grad 1. | nicht erfüllt |
| K5 | N = 2: 0,5494056; N = 2j + 1: 0,6044682. | Kontrolle bestanden |

## Was das heißt
1. **S6 hat ein exaktes Spiegelbild.** Uhr-Lesart: Zeit ist der Fluss von G, positive Frequenz wählt eine Kern-Mode, der Frame-Tausch gibt
   die zweite (H474). Spiegel-Lesart: Tiefe ist der Fluss des Schubs, „klingt ab“ wählt einen P-Zustand, der Seitentausch gibt den zweiten.
   Der Frame-Tausch hält dort jeden der zwei fest (H483).
2. **Der Schub ist der Frame-Tausch als Erzeuger.** Auf der Kern-Ebene ist die Matrix des Schubs die von J_B. Im Turm erhält sein Fluss
   e^{sJ_B} = cosh s + sinh s·J_B genau die Spiegel-Leiter, so wie der Fluss von G genau die Leiter der Uhr-Lesart erhält. Keiner der beiden
   Flüsse erhält die Leiter des anderen (außer für k = 1). Die zwei Lesarten sind also zwei getrennte Welten mit je eigener Uhr.
3. **Gewicht 2 heißt dort „zwei Seiten der Wand“.** Das ist die Frage vom Anfang dieses Strangs (H480: innen und außen): je Seite ein
   abklingender Zustand, für jeden Spin. Die Zählsumme ist dieselbe.
4. **Was fehlt.** Der Bestand hat S6 (Fluss von G) und keine Regel „die Tiefe ist der Fluss von J_B, gezählt wird, was abklingt“. Wer Z2 und
   C1 in einer Lesart führen will, muss diese Regel setzen, also S6 für die Zählung durch sie ersetzen, und braucht den Seitentausch als
   zweite Eingabe.

## Hergeleitet / gesetzt / nur umbenannt / nachträglich
- Hergeleitet (exakt bzw. im Turm numerisch): das Wörterbuch aus Punkt 1; J_B als Erzeuger erhält W_k mit Raten −k … k; genau ein
  abklingender Frame-Zustand je Seite; C·J_B = −L(e).
- Gesetzt (wäre neu): Fluss längs J_B als Tiefe und die Abkling-Regel; „Frame-Zustand“ (H482); die Spiegel-Lesart selbst.
- Nur umbenannt: C1 als „je Seite der abklingende Frame-Zustand“.
- Nachträglich: Die Raten ∓k sind die Exponenten innen bei w = 0 und außen bei w = 2, und w ↦ 2 − w ist die Tiefen-Spiegelung (H472, H480).
  Das P-Paar ist damit „Mode und ihr Bild auf der anderen Seite“ aus H480 (b), beide mit Casimir-Fläche. Das passt zu „m_W gehört zu
  w ∈ {0, 2}“ aus H472; geprüft ist nur die Gleichheit der Exponenten, nicht eine Abbildung der Moden.

## Seed-Liste
Zahl der Einträge **gleich** (6 Zahlen, 1 Bit, 8 Setzungen). S6 ist übersetzt, nicht hergeleitet oder ersetzt; C1 und Z2 bleiben. Vermerk bei
S2 und S6: Spiegel-Fassung (Tiefe = Fluss von J_B, abklingender Frame-Zustand je Seite) gibt dieselbe Zählung, verlangt aber eine neue Regel.

## Grenzen
K2 nur numerisch in Python (n = 4, k ≤ 5; n = 8, k ≤ 3). W_k ist über V_C definiert. Der Wert c_G = −3/2 ist in Wolfram aus Python
übernommen. In Wolfram lieferte ein erster Lauf wegen eines Fehlers in einer Hilfsfunktion den Faktor 1 statt i; beide Läufe stehen in
`k716b_out.txt`, der fehlerhafte ist markiert, die `.wl`-Datei enthält die berichtigte Fassung (als ganze Datei nicht erneut ausgeführt).
Die Wolfram-Ausgabe ist aus der Werkzeugausgabe übertragen, einige Zeilen zusammengefasst. Hinweise `Symbol::undefined2` ohne Folgen.
K4(c) ist eine Textprüfung an den genannten Notizen.

## Mögliche nächste Frage (nicht gerechnet)
Ist der Tiefen-Erzeuger D des Bestands (H371, Tiefe = ln r) auf der Spiegel-Leiter der Fluss von J_B? Dann stünde der Schub als Fluss doch im
Bestand, und offen bliebe nur die Abkling-Regel. Zu prüfen wären die Eigenwerte von D auf W_k gegen die Raten −k … k und die Gewichte
w = 0 und w = 2 auf den zwei Seiten.
