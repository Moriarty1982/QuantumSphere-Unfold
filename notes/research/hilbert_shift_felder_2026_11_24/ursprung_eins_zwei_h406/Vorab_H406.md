# H406 · Haben die Gewichte L : R = 1 : 2 in der Ladung Q und im Erzeuger G einen gemeinsamen Ursprung? Vorab

03.12.2026, vor jeder Rechnung festgeschrieben. Auftrag: Marc, Karte „H406: Ursprung von 1 : 2 prüfen“ (nach H405). Hypothese, Kriterium und
Urteil schreibt das starke Modell. Katalog, Rechnung und Gegenprobe macht das kleine Modell.

## Ausgangslage
- **H405:** Die absolute Hand ist Konvention. S5 heißt jetzt „Feldgleichung D_θ und Ladung Q haben dieselbe Hand“, sichtbar an der exakten Identität Q(e₈) − ½ = (i/3)·G (H334 Teil B).
- **Q (r35.1(d)):** Q = ½ − (i/6)L(e₇) − (i/3)R(e₇) auf ℂ ⊗ 𝕆, gefunden durch einen Kleinste-Quadrate-Fit (Rest 2·10⁻¹⁶) an Fureys Ladung. Die innere Einheit ist J = L(e₇), die äußere i.
- **G (H288, H345):** G = −L(e₈)(½ + J) mit J = L(e₈)⁻¹R(e₈), also G = −½L(e₈) − R(e₈).
  - Das Gewicht ½ ist nach H288 in allen 28 nicht assoziativen Wandmustern eindeutig.
  - Der Erzeuger von D_θ ist eindeutig (H345, H405 A).
- **Vorsicht:** Die Ladung des Bestands ist Q(e₇) auf 𝕆. Die Identität aus H334 benutzt Q(e₈), eine Übertragung auf 𝕊, die die Erkundung H334 selbst gebaut hat. Ob Q(e₈) im Bestand als Ladung vorkommt oder sonst benutzt wird, ist offen.

## Vorab-Analyse (nicht blind)
- L(e) und R(e) vertauschen für imaginäres e und quadrieren zu −1. Auf span{1, e} gilt L = R, auf e^⊥ gilt L = −R.
- Für αL(e) + βR(e) ist das Spektrum also ±i(α + β) auf span{1, e} und ±i(α − β) auf e^⊥.
- **Q:** Die Ladungen 0, 1 auf den Singuletts und ⅓, ⅔ auf den Tripletts verlangen (bei Vorfaktor 1/6) α + β = 3 und |α − β| = 1. Also α : β ∈ {1 : 2, 2 : 1}.
- **G:** Kern zu Richtungen = 3 : 1 (H267) verlangt (α + β) : |α − β| = 3 : 1, also ebenfalls {1 : 2, 2 : 1}.
- Beide Beträge folgen damit aus derselben Forderung: einer Aufspaltung 3 : 1 zwischen der J-festen Ebene span{1, e} und ihrem Komplement. Gleichwertig haben beide die Form ½·L(e)(1 + 2J_e).
- Offen ist nur die Reihenfolge, 1 : 2 oder 2 : 1. Das ist die Hand. Sie ist je Objekt eine eigene Wahl, solange keine Konstruktion des Bestands beide verbindet.

## Hypothese
Die Gewichte haben einen gemeinsamen Ursprung, und dieselbe Hand ist im Bestand keine eigene Setzung. Dafür müssen zwei Dinge gelten:
- (i) Der Betrag 1 : 2 folgt in beiden aus der Aufspaltung 3 : 1 zwischen span{1, e} und e^⊥ und dem Gewicht ½ (H288).
- (ii) Für die Hand gilt eines von beiden:
  - (a) Eine Bestandskonstruktion baut Q und G aus derselben Wirkung. Beispiele: dieselbe Links-Wirkungsalgebra wie bei Furey und D_θ, eine Bestandsabbildung, die Q(e₇) auf Q(e₈) überträgt und dabei die Hand erhält, oder Q als Funktion von G bzw. des Symbols von D_θ.
  - (b) Kein Ergebnis des Bestands außerhalb der Erkundung H334 benutzt die relative Hand zwischen D_θ und Q. Dann ist sie nicht Teil des Modells.

In beiden Fällen entfällt S5, und die Zahl der strukturellen Setzungen sinkt von 10 auf 9.

## Vorwissen geprüft
- H405 (`hand_konvention_h405/`, Katalog-Zeilen 5 und 41/42).
- H334 (`mechanismus_koide_reihe_h334/`, Teil B mit Berichtigung 2).
- r34.1, r35.1 (`v490-post-release-layers.tex` Z. 4875 ff.; Q, P±, innere/äußere Einheit, Konvention F).
- v5-r01.1 (Anomalie-Auswahl).
- H288 (Gewicht ½ eindeutig), H267 (−3 : 1), H345 (Erzeuger eindeutig).
- H290 (ℂ ⊕ ℂ⁷).
- H140, H343 (Q mit abstraktem i).
- r59.12 (Anomalie wählt die Hand „bis auf den Frame-Spiegel“).
- `QSFormal.Ladungen`.

## Test
- **A (nicht blind, exakt):**
  - Familie αL(e) + βR(e) auf 𝕆 und auf 𝕊. Welche (α, β) geben das Ladungsspektrum 0, ⅓, ⅔, 1 mit den Dimensionen 1, 3, 3, 1, und welche geben das Verhältnis Kern zu Richtungen 3 : 1?
  - Bestätigen, dass beide Mengen gleich {1 : 2, 2 : 1} (bis auf Skala) sind.
  - Bestätigen, dass Q(e) = ½ − (i/3)·½L(e)(1 + 2J_e) gilt.
- **B (blind) · Katalog:** Wie entsteht Q im Bestand (r34, r35, r48, QSFormal.Ladungen, Furey-Leiteroperatoren), und mit welcher Wirkung (L, R, beide)? Wie entsteht D_θ?
  - Gibt es eine Bestandsstelle, die Q und D_θ bzw. G aus derselben Wirkung oder demselben Objekt baut?
  - Wird Q(e₈) außerhalb der Erkundung H334 benutzt?
  - Gibt es eine Bestandsabbildung 𝕆 → 𝕊 mit e₇ → e₈, etwa die Cayley-Dickson-Verdopplung, ein Automorphismus oder eine Einbettung, die Q(e₇) auf Q(e₈) abbildet und die Hand erhält?
- **C (blind, rechnend):**
  - Gibt es ein Ergebnis des Bestands, etwa die Anomalie-Auswahl, die Ladungen der Generationen, H140/H343 oder die Kantenströme, das sich ändert, wenn man nur Q spiegelt (Q → Q′_K) und D_θ lässt, oder umgekehrt? H405 C fand das nur für die H334-Identität. Hier wird nachgeprüft, ob es mit Q(e₇) statt Q(e₈) eine Stelle gibt.
  - Lässt sich Q(e₇) als Polynom oder Funktion in G, L(e₈), R(e₈) und den Bestandsoperatoren auf 𝕊 schreiben, wobei 𝕆 ⊂ 𝕊 eingebettet ist?
- **D:** Tabelle Weg × (Betrag 1 : 2 erzwungen? | Hand verbunden? | durch welche Konstruktion? | gesetzt oder hergeleitet?).

## Kriterium
- **trägt:**
  - (i) Der Betrag folgt in beiden aus 3 : 1 und dem Gewicht ½ ohne weitere Wahl.
  - (ii) Entweder (a) eine Bestandskonstruktion verbindet die Hände ohne neue Setzung, oder (b) kein Ergebnis außerhalb von H334 hängt an der relativen Hand.
  - Dann entfällt S5, und die Zahl sinkt auf 9.
- **trägt teilweise:** Der Betrag hat den gemeinsamen Ursprung (i), aber die Hände sind nur über eine Regel verbunden, die selbst eine Setzung ist, etwa „eine Wirkungsalgebra für Ladung und Feldgleichung“. Oder ein Ergebnis außerhalb von H334 hängt an der relativen Hand, und keine Konstruktion legt sie fest. Dann wird S5 umbenannt, und die Zahl bleibt gleich.
- **widerlegt:** Schon die Beträge haben keinen gemeinsamen Ursprung. Das wäre der Fall, wenn 3 : 1 bei Q und bei G aus verschiedenen Forderungen käme oder einer der Beträge nicht erzwungen ist. Dann ist die Übereinstimmung 1 : 2 Zufall, und S5 bleibt wie nach H405.

## Seed-Liste
Senken könnte der Test S5: Bei „trägt“ ergibt sich 7 Zahlen, 2 Bits, 9 Setzungen. Für Konventionen gilt die Abgrenzung aus H404 und H405 unverändert.

## Werkzeuge
- Katalog `k634_katalog.md`.
- Python `k634_test_h406.py` → `k634_out.txt`. Bausteine kommen aus `../hand_konvention_h405/k633_test_h405.py`.
- Wolfram-Gegenprobe `k634b_gegenprobe.wl` → `k634b_out.txt`.
- Kein Qiskit.
