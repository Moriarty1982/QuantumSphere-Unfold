# Ergebnis H305: Die Abhängigkeitskarte hat keine Teichmüller-Geometrie; sie ist fast flach und wird von einer Richtung (K) getragen

**30.11.2026. Vorab-Notiz `Vorab_H305_Geometrie_der_Abhaengigkeitskarte.md` (Commit 3dc9e57, dort noch als H304/k528; Nummern später umgestellt,
Inhalt unverändert). Skript `k529_geometrie.py`, Ausgabe `k529_out.txt`. Status: H305a nicht erfüllt, H305b nicht erfüllt, Urteil nach
Vorab-Regel: widerlegt. H305c (nicht blind): Dehnung statt Schub.** Register v5.7.0 unverändert; kein Status eines offenen Problems ändert sich.

Anlass war die Idee des Autors, die Tabelle „welcher Wert geht wo ein und wie stark“ (k525) als Geometrie zu lesen und mit Teichmüller zu
untersuchen.

## Kurz

- **Dimension:** Die Karte ist nicht dreidimensional. In der Tabelle selbst trägt eine Richtung fast alles (K, Eigenwert 199 gegen 8,3 als
  nächsten). Mit Messfehlern gewichtet sind es zwei Richtungen, K und β_sym.
- **Krümmung:** Auf dem ganzen lösbaren Gebiet ist die Karte fast flach. Die Fläche aus den zwei stärksten Richtungen ist überall leicht
  negativ gekrümmt, aber nicht konstant (Faktor 23 über das Gebiet) und so schwach, dass das Gebiet 10⁻⁵ Krümmungsradien² groß ist.
  Mit der dritten Richtung wird die Krümmung überall positiv.
- **Zufall:** Negative Krümmung wie in S₂ zeigen 78 % der Zufallskarten mit demselben Muster; das Vorzeichen sagt nichts.
- **Grund (nachträglich):** K und β_sym wirken auf getrennte Zeilen. Eine Karte aus getrennten Blöcken ist ein Produkt von Linien, und ein
  solches Produkt ist flach. Eine hyperbolische Ebene bräuchte zwei Stellwerte, die in denselben Zeilen miteinander verschränkt sind.
- **Anschluss an H285:** Längs β ist der Abstand der Tabelle ds = 2,84 · dβ/β. Er ist unter der Dehnung t ↦ c·t invariant (die Frame-Leiter
  aus H276/H285), nicht unter dem Schub.

## Kontrollen

| Kontrolle | Wert | Schranke | Entscheidung |
|---|---|---|---|
| Elastizitätsmatrix (Differenzen) gegen k526 (Autograd) | 1,5·10⁻⁶ | 10⁻⁵ | erfüllt |
| Krümmung bei halber Schrittweite, S₂-Gitter | 1,2·10⁻⁴ | 2·10⁻² | erfüllt |
| Krümmung bei halber Schrittweite, S₃-Gitter | 2,8·10⁻⁵ | 2·10⁻² | erfüllt |
| S₂ aus vollem Hesse-Tensor gegen S₂ direkt | −2,77113·10⁻⁵ gegen −2,771·10⁻⁵ | | stimmt |
| Wolfram W1: Eigenwerte, Teilnahmezahl, Lücken von EᵀE | alle Stellen | | stimmt |
| Wolfram W2: Gauß-Krümmung eines Teilblocks symbolisch gegen das Differenzenverfahren (`k529c`) | 2,9·10⁻⁵ relativ | | stimmt |

## Ergebnis

**H305a, effektive Dimension (Registerpunkt, logarithmische Koordinaten)**

| Metrik | Eigenwerte | größte Lücke | Teilnahmezahl | Richtungen |
|---|---|---|---|---|
| A: alle 25 Zeilen, gleiches Gewicht | 199; 8,32; 5,90; 3,62; 2,35; 1,24; 1,18; 0,99; 0,39; 0,23; 0,095; 0,014; 0,008 | nach dem 1. (1,38 Dekaden) | 1,26 | v₁ = K (0,998); v₂ = β_sym (0,995); v₃ = Mischungsdaten θ₁₂ mit Δm²₃₁, θ₁₃-Daten, φ |
| B: sechs Messzeilen mit Messfehler, 13 Eingaben | 1,75·10¹⁰; 1,19·10⁸; 4,5·10³; 2,4·10³; 7,8; 0,033 | nach dem 2. (4,42 Dekaden) | 1,01 | |
| C: sechs Messzeilen, vier Setzungen, φ läuft mit | 1,72·10¹⁰; 9,6·10⁶; 290; 6,1 | nach dem 2. (4,52 Dekaden) | 1,00 | K; β_sym; λ; a0 (fast rein) |

- Kriterium stark (d_gap = 3, Lücke ≥ 1 Dekade): **nicht erfüllt** (d_gap = 1).
- Kriterium schwach (d_gap ∈ {2, 3} in A und in B oder C): **nicht erfüllt**, weil A d_gap = 1 hat; B und C haben 2.
- Zufall (1000 Matrizen mit demselben Muster, 99 von 325 Einträgen belegt): Teilnahmezahl im Median 2,46 (5 bis 95 %: 1,58 bis 2,70);
  nur 0,1 % sind so einseitig wie die echte Tabelle. d_gap = 1 mit so großer Lücke kommt in 0,0 % vor. Die Vorherrschaft von K ist also eine
  Eigenschaft der Karte, nicht des Blockmusters.
- Hinter der ersten Richtung fällt das Spektrum in A gleichmäßig ab (Lücken 0,02 bis 0,4 Dekaden über neun Eigenwerte). Eine ausgezeichnete
  Zahl 3 gibt es nicht.

**H305b, Krümmung**

| Fläche | Gebiet (Metrik-Größe ℓ) | Krümmung | Kriterium | Entscheidung |
|---|---|---|---|---|
| S₂ (K, β_sym) | \|Δln K\| ≤ 0,02; \|u₂\| ≤ 0,2 (ℓ = 0,28; 0,58) | Gauß-Krümmung −3,1·10⁻⁴ bis −1,4·10⁻⁵, Mittel −7,9·10⁻⁵, Streuung 1,24; am Registerpunkt −2,77·10⁻⁵; \|Mittel\|·ℓ² = 2,6·10⁻⁵ | alle negativ (ja), Streuung ≤ 0,2 (nein), \|Mittel\|·ℓ² ≥ 0,1 (nein) | **nicht erfüllt** |
| S₃ (dazu v₃) | wie oben, \|u₃\| ≤ 0,2 (ℓ₃ = 0,49) | Ricci-Eigenwerte überall positiv (0,0016 bis 0,021); alle drei Haupt-Schnittkrümmungen positiv an 100 % der 125 Punkte | H² × ℝ: Muster (0, −κ, −κ) | **nicht erfüllt** (0 % der Punkte); H³ 0 % |
| Nebenrechnung Metrik C, (K, β_sym) | Registerpunkt | exakt 0 (gemischte zweite Ableitungen 0) | | flach |

- Das Gebiet in K-Richtung endet bei ±2 %: Jenseits davon wechselt eine Zeile das Vorzeichen oder ist nicht mehr lösbar (m₁ liegt nahe der
  Nullstelle der Brannen-Wurzel). „Global“ heißt hier also: auf dem ganzen Gebiet, auf dem das Modell in dieser Form existiert.
- Zufall (500 quadratische Zufallskarten mit dem echten E und dem Muster der echten zweiten Ableitungen): K_G < 0 in 78 %, und 68 % haben
  betragsmäßig größere Krümmung als die echte Karte. Das Muster von H² × ℝ zeigen am Punkt 64 % der Zufallskarten, die echte Karte nicht.
  Weder das negative Vorzeichen in S₂ noch ein H² × ℝ-Muster wäre also ein Hinweis gewesen; die Kontrolle hätte H305b auch bei erfülltem
  Kriterium nicht durchgelassen.

**H305c, β-Linie und Möbius-Gruppen (nicht blind, `k529d_beta_linie.py`)**

| Zeilen | Schub ds ∝ dβ/(1−β²) | Drehung ds ∝ dβ/(1+β²) | Dehnung ds ∝ dβ/β |
|---|---|---|---|
| Ω_m, H9, m_W | Schwankung 178 % | 62 % | **0,4 %, invariant** (Verhältnis 2,83 bis 2,84) |
| dazu H102 | 149 % | 58 % | 81 % |

- Wie vorab erwartet: Ω_m = β² und H9 machen die Tabelle längs β zu einem Potenzgesetz. Der natürliche Abstand ist ln β, das ist die
  Dehnung V_j = t∂ aus H285, nicht die Rapidität artanh β des Schubs.
- Mit H102 gilt auch das nicht mehr, weil m_τ(H102) über γ_M bei großem β stark anzieht.
- Teil 6 des Hauptskripts scheiterte an einer zu engen Klammer der Nullstellensuche für H102; der Nachtrag `k529d` rechnet es richtig. Das
  Urteil hängt nicht daran.

**Modulgruppe:** nicht prüfbar (Vorab-Notiz). Nachweislich hat die Karte nur die endlichen Symmetrien der Brannen-Phase.

## Warum es scheitert (nachträglich)

1. **Blöcke geben Produkte, Produkte sind flach.** K wirkt auf Neutrinomassen, Koide und R; β_sym auf Ω_m, H9, m_W, H102. Keine Zeile hängt
   an beiden. Die Fläche (K, β_sym) ist deshalb das Produkt zweier Kurven und hat keine eigene Krümmung. In Metrik C ist das exakt, in
   Metrik A bleibt nur der kleine Rest aus den Beimischungen der Eigenrichtungen (m_μ in v₂ mit 0,086, θ₁₂-Daten in v₁ mit −0,053).
2. **Potenzgesetze sind in Logarithmen gerade.** Die meisten Kanten der Karte sind Potenzen (Ω_m = β², Massen ∝ √Δm²₃₁, m_W ∝ m_Z). Krümmung
   kommt nur aus den wenigen nichtlinearen Stellen. Der Teilblock (K, φ) → Neutrinomassen hat für sich K_G = +7,8·10⁻⁴, also positiv.
3. **Das Gebiet ist klein gegen jeden Krümmungsradius.** Der Krümmungsradius liegt bei 60 bis 270 in Einheiten der Metrik, das Gebiet
   bei 0,6. Selbst eine echte konstante Krümmung dieser Größe ließe sich auf diesem Gebiet nicht von flach unterscheiden.
4. **Teichmüller-Räume haben gerade Dimension.** Zu „3D“ hätte ohnehin nur H² × ℝ gepasst.

## Hergeleitet / gesetzt / nachträglich

- **Hergeleitet (gerechnet):** Spektren der drei Metriken, Krümmungen auf den Gittern, Zufallsverteilungen, Linienelement längs β.
- **Gesetzt (Wahl des Tests, in der Vorab-Notiz festgelegt):** logarithmische Koordinaten; gleiche Gewichte der 25 Zeilen in Metrik A;
  S_d aus den obersten Eigenrichtungen; Schranken der Kriterien. Eine andere Gewichtung ändert Spektrum und Fläche, nicht aber die
  Produktstruktur aus Punkt 1.
- **Nachträglich:** die vier Gründe oben; die Beobachtung, dass der Abstand längs β die Dehnung aus H285 auszeichnet (vorab erwartet,
  nicht blind).

## Lesart

- Die Abhängigkeitskarte ist eine Buchhaltung getrennter Blöcke, kein gekrümmter Raum. In dieser Lesart gibt es keine Teichmüller-Geometrie.
- Das sagt nichts gegen die Teichmüller-Sprache der Frames im Companion (`sec:teichmuller`, anderer Gegenstand, mit dem Statusvermerk aus r70)
  und nichts gegen die Möbius-Gruppen auf der Höhenlinie (H285). Dort wirkt eine sl(2,ℝ) schon auf einer Koordinate; die Karte der
  Registerzeilen sieht davon nur die Dehnung.
- **Mögliche nächste Frage (nicht gerechnet, bräuchte eine eigene Vorab-Notiz):** Die obere Halbebene dort suchen, wo zwei Stellwerte in
  denselben Größen verschränkt sind. Ein Kandidat im Bestand ist die Ebene der Brannen-Form (Gewicht w und Phase δ als Polarkoordinaten
  einer komplexen Zahl w·e^{iδ}); ein zweiter ist die Zustandsscheibe aus r70 mit der Höhenlinie als Rand.

## Werkzeuge, Prüfungen, Grenzen

- **Python** (numpy, scipy; Modell aus `k525_modell.py`): Hauptrechnung. PyTorch stand in dieser Umgebung nicht zur Verfügung; die
  Ableitungen sind zentrale Differenzen und gegen die Autograd-Matrix aus k526 geprüft.
- **Wolfram** (`k529b_gegenprobe.wl`, `k529b_out.txt`): Spektrum exakt nachgerechnet; Krümmungsverfahren an einem geschlossen angebbaren
  Teilblock symbolisch geprüft. Rückgabewerte, keine symbolischen Nullreste; eine Warnung des Kerns zu lokalen Namen, ohne Einfluss.
- **Qiskit, HDL:** nicht einschlägig.
- **Läufe:** Lauf 1 (noch als k528) wurde nach 30 Minuten abgebrochen, weil das Skript das Modell je Auswertung 25-mal aufrief
  (`k529_out_lauf1_abgebrochen.txt`, Zahlen bis dahin gleich). Lauf 2 mit behobenem Fehler ist die Ausgabe `k529_out.txt`.
- **Grenzen:** Fläche und Spektrum hängen an den gewählten Koordinaten und Gewichten; diskrete Setzungen kommen nicht vor; das Gebiet ist
  durch die Lösbarkeit des Modells begrenzt; die Teichmüller-Fakten (gerade Dimension, Kandidatenräume) stammen aus Vorwissen und sind
  nicht gegen ein Literaturwerkzeug geprüft.

## Vergeben

H305, k529 (k529, k529b, k529c, k529d). H306 bis H308 und k530 bis k532 sind parallel vergeben (PR #520 ff.); nächste freie Nummer vor Vergabe gegen `main` und offene Zweige prüfen.
