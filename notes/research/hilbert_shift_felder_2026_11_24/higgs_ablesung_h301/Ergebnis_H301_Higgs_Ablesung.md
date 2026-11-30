# Ergebnis H301 (k518): Ein Boost bringt β_sym nicht in den Higgs-Sektor. Ein Feld mit Ruhesystem liest sich Higgs-artig, liefert aber keine Higgs-Zahl und keine zweite Übersetzung

Stand 30.11.2026. Vorab-Notiz: `Vorab_H301_Higgs_Ablesung.md` (Commit bcc2d8e, vor der Rechnung). Anlass: Idee des Autors vom 30.11.2026
(„was ist, wenn das unser higgsfeld in anderer form ist? wir messen das higgsfeld ja aus unserer perspektive, das fundamentalfeld könnte
anders sein“). **Teilweise nicht blind:** Teil A, die Identitäten in B1, B3 und drei der zwölf Vorhersagen standen vorab fest. Blind waren
die Landau-Geschwindigkeit, die Ablesung aus M (V9), die Liste N und neun der zwölf Vorhersagen.

Werkzeuge: Python (sympy exakt, mpmath, numpy), `k518_test_h301.py`. Gegenprobe Wolfram Language mit eigener Herleitung in Polarvariablen
(Radius und Phase), `k518b_gegenprobe.wl`: alle symbolischen Reste exakt 0, alle Zahlen stimmen auf die ausgegebenen Stellen überein.
Qiskit nicht eingesetzt (keine Schaltung). Kein RUN_TAPE betroffen. Nachtrag `k518c_nachtrag.py` (nach der Hauptrechnung, ohne Kriterium).

## Urteil
**Widerlegt als Quelle der Zahlen** (nach der Vorab-Regel: weder H301a noch H301b erfüllt).
- **H301a nicht erfüllt.** Kein Mechanismus legt m_H/m_Z, m_H/m_W oder m_H/v ohne eine neue Eingabe fest.
- **H301a′ nicht erfüllt.** Ein Treffer unter zwölf (√γ_L · m_Z = 124,52 GeV, −0,54 %), der nicht blind war, eine neue Setzung braucht und
  auf Zufallsniveau liegt (E1 = 0,18).
- **H301b nicht erfüllt.** In der Liste der nativen Größen ist kein Anteil identisch β² und kein Verhältnis identisch γ_L.
- Das Register bleibt beim Zählpostulat. OP1 bis OP5 bleiben offen, kein Guard ist berührt.

Getrennt davon, als Lesart (zählt nicht als Bestätigung): Die Idee lässt sich in einem einfachen Modell exakt hinschreiben, und dabei
fällt eine Aussage ab, die vorher nicht im Bestand stand (Abschnitt „Was als Lesart bleibt“).

## Antwort auf die Frage des Autors
1. **Kann unser Higgs-Vakuum die geboostete Ablesung eines Fundamentalfelds sein?** Nicht, wenn das Fundamentalfeld ein gewöhnliches Vakuum
   ist. Ein konstanter Erwartungswert hat kein Ruhesystem; jeder Beobachter liest dieselben Zahlen (A1). Die Idee braucht ein Feld, das ein
   Ruhesystem trägt, also einen Zustand, der sich bewegt.
2. **Gibt es so ein Feld?** Ja, das einfachste ist ein rotierendes Kondensat (Modell K). Darin ist das negative Massenquadrat des
   Higgs-Potentials tatsächlich nur eine Ablesung: Das Feld selbst hat eine gewöhnliche positive Masse, und erst seine Bewegung macht daraus
   −μ² = m₀² − ω². Die Higgs-Masse und der Erwartungswert sind dann genau die Energie- und die Impulskomponente einer geboosteten
   Grundfrequenz. So weit trägt das Bild.
3. **Kommen damit Zahlen heraus?** Nein. Das Modell tauscht β_sym gegen eine andere Eingabe (m₀²/ω² = 0,1353) und lässt die Kopplung λ₀ frei.
   Es erzeugt weder cot θ_W = γ_L noch einen Anteil β².
4. **Kann es in unserer Raumzeit liegen?** Nein. Dann wäre die Higgs-Kinematik grob verletzt (bei 1 TeV Impuls käme eine rekonstruierte
   Masse von 336 GeV heraus). Wenn das Bild einen Platz hat, dann in einer inneren Richtung, nicht als Bewegung durch den Raum.

## Befund

**A1, A2 (exakt, nicht blind).** Für ein Medium mit p = wρ liest ein Beobachter mit Geschwindigkeit β die Dichte ρ′ = γ²(1 + wβ²)ρ und
den strömenden Anteil β(1 + w)/(1 + wβ²). Für w = −1 (Vakuum) ändert sich nichts. γ_L = ρ′/ρ verlangt w = +1 längs des Schubs; das ist
das Feld aus H296, bei dem für M 84,4 % der Energie strömen.

**B1 Modell K (exakt, nicht blind; zwei unabhängige Herleitungen).** L = |∂Φ|² − m₀²|Φ|² − λ₀|Φ|⁴, Φ = (v/√2) e^(−iωt).
- λ₀v² = ω² − m₀²; Dispersion ω±² = k² + (3ω² − m₀²) ± √((3ω² − m₀²)² + 4ω²k²).
- Mit der Schallgeschwindigkeit c_s = tanh η: **m_gap = 2ω cosh η, √(2λ₀) v = 2ω sinh η, m₀²/ω² = 2 − cosh 2η**, für jedes η.
- Skalenfrei (m₀ = 0): c_s = 1/√3 und cosh 2η = 2, der Hopf-Wert. Mit cot θ_W = 2 wäre m_W = 81,56 GeV (z = +90); das scheidet aus.
- Mit c_s = β_sym (gesetzt): m₀²/ω² = 2 − γ_L = 0,135300. Mit m_gap = m_H wären ω = 52,31 GeV, m₀ = 19,24 GeV, λ₀ = 0,0390 (gegen 0,1293
  in der Standardmodell-Lesart, Faktor β²).

**B2 (blind).**
- (i) Die Landau-Geschwindigkeit ist genau c_s (ω₋/k wächst mit k). Ein Beobachter mit β_sym = c_s sitzt an der Schwelle, über der ein
  Körper im Kondensat Anregungen abstrahlt.
- (ii) Die schwere Mode hat für diesen Beobachter die kleinste Energie E′_min = 1,081046 · m_gap. Der Faktor ist mit keiner Form der
  Liste identisch.
- (iii) Liste N, Werte bei β_sym:

| Größe | exakt (t = β) | Wert | identisch mit |
|---|---|---|---|
| A1 Kinetik/ρ | (1 − t²)/(2 − 3t²) | 0,6379 | |
| A2 Massenterm/ρ | (1 − 3t²)/(2 − 3t²) | 0,0863 | |
| A3 Quartik/ρ = A4 p/ρ | t²/(2 − 3t²) | 0,2758 | |
| A6 strömender Anteil in M | 2t/(2 − t²) | 0,6471 | |
| A7 (ρ − 3p)/ρ | 2(1 − 3t²)/(2 − 3t²) | 0,1726 | |
| A8 p/(ρ + p) | t²/(2(1 − t²)) | 0,2162 | |
| A9 (ω² − m₀²)/ω² | 2t²/(1 − t²) | 0,8647 | (γ_L − 1) |
| A10 m₀²/ω² | (1 − 3t²)/(1 − t²) | 0,1353 | (2 − γ_L) |
| A11 2λ₀v²/m_gap² (nicht blind) | t² | 0,3018 | β² |
| V1 m_gap/ω | 2/√(1 − t²) | 2,3936 | 2γ |
| V2 m_gap/√(ω² − m₀²) | √2/t | 2,5741 | √2/β |
| V3 m_gap/(√(2λ₀) v) (nicht blind) | 1/t | 1,8201 | 1/β |
| V4 ω/√(ω² − m₀²) | √(1 − t²)/(√2 t) | 1,0754 | |
| V5 ρ′/ρ in M | (2 − t²)/(2 − 3t²) | 1,5516 | |
| V6 n′/n | 1/√(1 − t²) | 1,1968 | γ |
| V7 (ρ + p)/(ρ − p) | (1 − t²)/(1 − 2t²) | 1,7616 | |
| V8 ρ/p | 2/t² − 3 | 3,6259 | |
| V9 E′_min/m_gap | numerisch | 1,0810 | |
| V10 dω₊²/dk² bei k = 0 (nicht blind) | 2 − t² | 1,6982 | |
| V11 ω²/(ω² − m₀²) | (1 − t²)/(2t²) | 1,1565 | |

  β² erscheint nur in A11, und das ist dieselbe Tatsache wie c_s = β (Verhältnis der zwei Komponenten). γ_L erscheint nur in A9 und A10,
  also in der Eingabe m₀²/ω² selbst, nicht als Verhältnis zweier Messgrößen. Die Energiedichte, die M liest, ist das 1,55-fache, nicht das
  γ_L-fache. In Modell K gilt 0 ≤ w ≤ ⅓; w = +1 wird nie erreicht. **Das Higgs-artige Feld (Modell K) und das Feld, an dem γ_L = u_M/u_R
  hängt (H296), können nicht derselbe Zustand sein.**

**B3 und k518c (nicht blind bzw. Nachtrag, Folgerungen des Spielzeugmodells).** Naive kubische Selbstkopplung κ_λ = β² = 0,302 des
Standardmodell-Werts. Die schwere Mode hat ω₊² = m_gap² + (2 − β²)k² + …; rekonstruierte Masse √(E² − k²): 131,4 GeV bei k = 50 GeV,
144,6 GeV bei 100 GeV, 200,5 GeV bei 300 GeV, 335,8 GeV bei 1 TeV. Gemessen wird 125,20 ± 0,11 GeV unabhängig vom Impuls. Als Feld in der
Raumzeit ist Modell K damit ausgeschlossen.

**H301a, Zählung.** Modell K: (m₀²/ω², λ₀) ↦ (c_s², m_gap²/v²) hat Rang 2. Mechanismus G (H82): m_H/m_Z hängt an λ, das sonst nirgends
vorkommt. In beiden Fällen stehen gleich viele Eingaben wie Ausgaben; nichts bindet die Quartik an eine andere Größe.

**Teil D, zwölf Vorhersagen** (Fenster 123,95 bis 126,45 GeV):

| Mechanismus | R1 m_Z | R2 m_W | R3 √2 m_W | R4 2 m_W |
|---|---|---|---|---|
| K-Ruhe (Faktor 1/β) | 165,98 | 146,28 | 206,88 | 292,57 |
| K-aus-M (Faktor V9/β) | 179,43 | 158,14 | 223,64 | 316,28 |
| G (Faktor √γ_L) | **124,52** (−0,54 %, z = −6,2) | 109,75 | 155,21 | 219,49 |

**Teil E, Zufall.** E1: Für 17,7 % der zufälligen β′ in [0,30; 0,80] liegt mindestens eine der zwölf Vorhersagen im Fenster. E2: Im
breiten Katalog (128 Kandidaten) gibt es bei β_sym genau einen Treffer (denselben); im Mittel erwartet man 1,5, und 83 % der β′ haben
mindestens einen. E3: 2 − γ_L = 0,135300 liegt 2,6·10⁻⁴ neben e⁻² = 0,135335; es ist keine Identität (β wäre 0,549398 statt 0,549406)
und wird nicht weiter verwendet.

## Was als Lesart bleibt (nachträglich eingeordnet, kein Teil des Urteils)
1. **Das negative Massenquadrat als Ablesung.** W2 führt −μ² als Eingabe mit einer Lesart (Konnektor k185). In Modell K ist es eine Folge:
   ein Feld mit positiver Masse, das rotiert, hat −μ² = m₀² − ω². Das ist der Teil der Idee des Autors, der exakt trägt.
2. **Higgs-Masse und Erwartungswert als ein Vektor.** (m_gap, √(2λ₀)v) = 2ω(cosh η, sinh η): Energie- und Impulskomponente derselben
   Grundfrequenz. Das ist genau die Struktur „Amplitude, Anteil, Lorentz-Faktor aus einer Rapidität“, aber nur innerhalb des Higgs-Sektors.
3. **Der Hopf-Wert als skalenfreier Fall.** Ein Fundamentalfeld ohne eigene Masse hat c_s = 1/√3, den Wert, den k245 als Nullpunkt mit
   halbklassischem Flächenspektrum fand. In dieser Lesart misst die Hopf-Lücke eine Masse des Fundamentalfelds: m₀²/ω² = 2 − γ_L.
   Zwei verschiedene Rechnungen landen beim selben Nullpunkt; ob das mehr als Zufall ist, ist nicht geprüft.
4. **Eine Schwelle statt eines Werts.** β_sym = c_s hieße: M bewegt sich mit der Landau-Geschwindigkeit. Schneller würde gebremst, langsamer
   nicht. Das ist eine einseitige Aussage (≤), wie in H286, und kein Grund für den Wert.

## Hergeleitet, gesetzt, nachträglich

| Größe | Status |
|---|---|
| Vakuum (w = −1) hat kein Ruhesystem; γ_L = ρ′/ρ verlangt w = +1 | **hergeleitet** (exakt, Standardphysik) |
| Modell K: −μ² = m₀² − ω², Dispersion, (m_gap, √(2λ₀)v) = 2ω(cosh η, sinh η), Landau-Geschwindigkeit = c_s | **hergeleitet** (exakt, zwei Werkzeuge; Standardphysik des relativistischen Suprafluids) |
| In K gilt 0 ≤ w ≤ ⅓; K und das Feld aus H296 sind nicht derselbe Zustand | **hergeleitet** |
| Modell K als Fundamentalfeld | **gesetzt** (einfachstes Feld mit Ruhesystem; dem Standardmodell fehlt die ungeeichte Phase dafür) |
| c_s = β_sym | **gesetzt**; tauscht β_sym gegen m₀²/ω² |
| λ₀, Urrelationen R1 bis R4 | **gesetzt**, frei |
| K/P = 1/γ_L (Mechanismus G) | hergeleitet in H82 unter der zweiten Lesart; erzeugt cot θ_W = γ_L nicht |
| √γ_L · m_Z = 124,52 GeV | **nachträglich**, nicht blind, Zufallsniveau; braucht m_H⁰ = m_Z als neue Setzung und eine Schleifenrechnung |
| Lesarten 1 bis 4 oben | **nachträglich** |

## Bilanz der Setzungen
Die Wahl hat sich verschoben, nicht verringert: β_sym (Zählpostulat) ↦ m₀²/ω² (Modell K), dazu neu λ₀ und die Wahl des Modells. Keine
der fünf Übersetzungen wird erzeugt. u² = 0 kommt in dieser Runde nicht vor; es ist keine sechste Umbenennung. Geprüft wurde auch, ob das
Ziel selbst gesetzt ist: Die Forderung „Higgs-Zahl aus β“ setzt voraus, dass der Higgs-Sektor an β hängt. Dafür gibt es im Bestand nur
cot θ_W = γ_L (H15), und das wird von keinem der zwei Mechanismen erzeugt.

## Weggabel (Entscheidung des Autors)
1. **Strang anhalten (Empfehlung).** Der Higgs-Sektor liefert keine neue Definition von β_sym. Die Lesarten 1 bis 3 bleiben als Notiz stehen.
2. **Modell K in die innere Richtung legen.** Die Rotation nicht in der Zeit, sondern in der Tiefe der Feldregel ψ′ = uψ (k253, H296) lesen.
   Blinde Frage wäre: Hat die Zählgleichung einen Term, der wie m₀²/ω² wirkt (Lücke zwischen √(j(j+1)) und j + ½)? Das berührt OP1 direkt,
   ist aber offen im Ausgang und braucht eine eigene Vorab-Notiz.
3. **Den Zahlentreffer √γ_L · m_Z verfolgen.** Dafür müsste ein Grund für m_H⁰ = m_Z im Ruhesystem her (Quartik aus der Eichkopplung) und eine
   Schleifenrechnung. Nach E1 und E2 liegt der Treffer auf Zufallsniveau; nicht empfohlen.

## Grenzen
- Modell K ist ein Spielzeugmodell mit einem komplexen Feld. Eichfelder sind nicht eingebaut; im Standardmodell sind alle vier Komponenten
  des Dubletts geeicht, eine freie Phase für die Rotation gibt es dort nicht. κ_λ = β² ist ohne die Mischung mit der Phasenmode gerechnet.
- Baumniveau. Das Fenster ±1 % steht für nicht gerechnete Schleifen. z-Werte gegen den Messfehler von m_H sind nur zur Orientierung angegeben.
- Die Urrelationen R1 bis R4 und die Formenliste sind meine Wahl; E1 und E2 hängen am Bereich [0,30; 0,80].
- Die Grenzen zur Selbstkopplung des Higgs sind nicht nachgeschlagen; das Urteil hängt nicht daran.
- In der Vorab-Notiz steht γ = 1,196806; richtig ist 1,196808 (Tippfehler, gerechnet wurde mit dem exakten Wert).
- Lauf 1 des Skripts brach in Teil C mit einem Formatfehler ab und gab in B1 wegen fehlender Vorzeichen-Annahmen `Abs` und `nan` aus
  (`k518_out_lauf1_abgebrochen.txt`). Berichtigt wurde nur die Auswertung; die blinden Zahlen aus B2 standen schon in Lauf 1 und sind gleich.
- Wolfram: Warnungen `Infinity::indet` und `NSum::nsnum` aus der Vorauswertung der Zählgleichung in `FindRoot`; γ_L stimmt auf 12 Stellen.

Vergeben: H301, k518 (k518, k518b, k518c). Nächste frei: H302, k519; Companion-Runde r85 ist durch PR #512 belegt, nächste freie Runde r86
(vor Vergabe gegen `main` und offene Zweige prüfen).

## Dateien
`Vorab_H301_Higgs_Ablesung.md`, `k518_test_h301.py` (`k518_out.txt`, `k518_out_lauf1_abgebrochen.txt`), `k518b_gegenprobe.wl`
(`k518b_out.txt`), `k518c_nachtrag.py` (`k518c_out.txt`).
