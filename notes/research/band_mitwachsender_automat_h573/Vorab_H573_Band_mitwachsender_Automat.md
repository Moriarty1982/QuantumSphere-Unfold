# Vorab H573 (k846): Mitwachsender Automat auf der Spirale der Wandkette. Lebt die Rechnung, und zeichnet sie k = 4 oder den Drehsinn aus?

**Stand:** 11.12.2026, vor jeder Rechnung festgeschrieben. Auftrag des Autors (Karte nach H572): „Mitwachsenden Automaten testen“.
Hypothese, Kriterium und Vorwissen: Claude Fable 5.2. Rechnung und Gegenprobe folgen (Sonnet-Subagent, Python und Wolfram).
Nummern: H573 und k846, geprüft gegen main und die offenen Zweige (H572/k845 sind dieser Thread, PR #938).

## Anlass
H572 (k845) hat die Spirale der Wandkette mit n Köpfen im Winkelabstand geprüft. Teil c war dort ein schwacher Test: Der gesetzte
Automat (Köpfe schreiben nur vorwärts) stirbt in allen Läufen aus, auch in der Referenz c = 0. Gemessen wurde nur der Anfang. H310
(k534) hatte dagegen gezeigt: Werden je Umlauf **alle** Zellen fortgeschrieben („Windung = Zeitschritt“) und entsteht an einer Naht je
Umlauf eine leere neue Zelle (Variante Ln), rechnet Regel 110 auf der Spirale wie auf dem unbegrenzten Band. H573 setzt diesen
mitwachsenden Automaten auf die Spirale der Kette.

## Lesart (gesetzt, vorab)
- L1 Spirale = Folge der Ringe (k, s) als Windungen k = 1, 2, …, Länge ℓ_k = k + s·c Zellen, Zelle = Ganghöhe π, c = τ₀/2π =
  −0,359781… (cos τ₀ = −7/11), s = ±1 (wie H563, H572).
- L2 Windung = Zeitschritt: Der Zustand der Windung k + 1 entsteht aus dem der Windung k durch Regel 110 (wie H310 Ln).
- L3 Einfügende Naht bei Bogenlänge 0: Weil ℓ_{k+1} − ℓ_k = 1 exakt gilt, entsteht je Umlauf genau eine neue Zelle. Sie ist leer
  (Wert 0) und belegt [0, 1) der neuen Windung. Der Rest ist nach Bogenlänge ausgerichtet: Stelle x ≥ 1 der Windung k + 1 liegt über
  Stelle x − 1 der Windung k.
- L4 Raster der Köpfe: n Köpfe teilen jede Windung in n Sektoren der Länge ℓ_k/n. Kopf j rastert seinen Sektor ab j·ℓ_k/n in ganze
  Zellen, am Sektorende bleibt eine Teilzelle der Breite δ_n(k, s) = (k + s·c)/n mod 1 (die Größe aus H572a). Die Köpfe übergeben nur
  (sie legen das Raster fest), fortgeschrieben wird jede Zelle.
- L5 Lesen über ungleiche Zellen wie in k845: Unterraster nsub = 200 je Zelle, eine Zelle [a, b) der Breite w liest die Fenster
  [a − w, a), [a, b), [b, b + w) der Vorgänger-Windung (umlaufend modulo ℓ_k), ein Fenster hat Bit 1, wenn der Anteil der Einsen
  ≥ Schwelle ist. Zellen, die ganz in der neuen Zelle [0, 1) liegen, sind 0.

## Teil a (exakt, nicht blind)
**H573a:** Die Kette geht in diesen Automaten nur über die Teilzellen-Breiten δ_n(k, s) ein. Wegen ℓ_{k+1} − ℓ_k = 1 ist die Folge
der Raster in k periodisch mit Periode n; bei n = 1 hat jede Windung dieselbe eine Teilzelle der Breite f_s = (s·c) mod 1 (f₊ =
0,640219, f₋ = 0,359781 = 1 − f₊). Der Automat sieht also k nur modulo n und (s, c) nur über die Breiten. Zu prüfen: exakt in zwei
Werkzeugen (Breiten, Periode, f₊ + f₋ = 1, Symmetrie δ_n(k, s) = 1 − δ_n(n − k, −s)). Das Ergebnis steht vor der Rechnung fest.
Folge, ebenfalls vorab: Der Tausch s ↦ −s ist dasselbe wie c ↦ −c. Eine Bevorzugung eines Drehsinns ist deshalb gleichbedeutend mit
einer Bevorzugung der Teilzellen-Breite f gegenüber 1 − f, also eine Eigenschaft der Schwelle. Meine Erwartung für Teil c ist
negativ.

## Teil b (Automat, blind): Lebt die Rechnung?
Läufe: s ∈ {+1, −1}, n ∈ {1, 2, 3, 4}, Schwelle ∈ {0,4; 0,5; 0,6}, Start S1 (eine 1-Zelle) und S2 (110100), gesetzt auf die
Startwindung k₀ = 8 gegenüber der Naht; T = 600 Windungen. Referenz: ganzzahliger Ring (c = 0, n = 1, k Zellen), das ist H310 Ln.
Messgröße Q = mittlerer Anteil der Einsen über das letzte Viertel der Windungen (bezogen auf die Windungslänge).
**H573b erfüllt**, wenn in mindestens 32 der 48 Läufe Q ≥ ½·Q_Ref (Referenz mit gleichem Start und gleicher Schwelle) gilt und die
Zahl der Einsen im letzten Viertel weiter wächst (Mittel im letzten Achtel > Mittel im vorletzten Achtel). Stirbt auch die Referenz
aus, ist Teil b nicht auswertbar und wird so benannt.

## Teil c (Automat, weitgehend nicht blind in der Erwartung, blind in den Zahlen)
- **H573c-s (Drehsinn):** Je Konfiguration (n, Schwelle, Start; 24 Stück) heißt der Drehsinn mit größerem Q bevorzugt (Unterschied
  unter 0,01: gleich). Erfüllt, wenn derselbe Drehsinn in mindestens 22 von 24 Konfigurationen bevorzugt ist **und** in der Kontrolle
  höchstens 5 % der Zufallswerte dasselbe leisten. Kontrolle: 20 Werte |c′| gleichverteilt in (0, ½), Saat 573, je mit c′ = −|c′|,
  gleiche Konfigurationen; gezählt wird, wie oft s = +1 bzw. s = −1 in mindestens 22 von 24 bevorzugt ist.
- **H573c-k (Windung 4):** Start S1 auf den Startwindungen k₀ ∈ {3, 4, 5, 6, 7, 8}, s = +1, n ∈ {2, 3, 4}, drei Schwellen. Wegen Teil
  a wird nur nach Klassen k₀ mod n geurteilt (Symmetrie der Messgröße vorab ausgenommen, Lehre aus H572). Erfüllt, wenn für jedes n
  und jede Schwelle die Klasse von 4 mod n das größte mittlere Q hat, mit Abstand über 0,05 zur nächsten Klasse, und das in der
  Kontrolle (dieselben 20 Werte) in höchstens 5 % der Fälle vorkommt.

## Urteil nach Vorab-Regel
- **trägt:** H573b und mindestens eines von H573c-s, H573c-k erfüllt.
- **trägt teilweise:** H573b erfüllt (die Rechnung lebt auf der Spirale der Kette), aber keine Auszeichnung.
- **nur umbenannt:** nur H573a; die Rechnung lebt nicht anders als auf dem ganzzahligen Ring oder die Bevorzugung folgt nur der
  Breite f.
- **widerlegt:** die Rechnung stirbt auf der Spirale der Kette, obwohl die Referenz lebt.
Alles Automatische ist gesetzt (L1 bis L5, Regel 110, Schwellen, Starts). Kein Befund hier senkt für sich eine Restannahme; er
könnte höchstens einen Grund für „k = 4“ oder den Drehsinn (H540) nahelegen.

## Vorwissen geprüft
- H309/H310 (k533, k534, `drei_kopf_maschine_h309/`): Ln rechnet unbeschränkt, verteilte Einfügung (Lv) stört ab Schritt 127/27/1;
  Naht und Länge je Zelle gesetzt.
- H563 (k832): ein Kopf sieht nur ‖m·c‖, Kette im Automaten beschränkt, Wachsen braucht die einfügende Naht.
- H572 (k845): δ_n(k, s), Symmetrie (k, s) ↔ (n − k, −s), Automat „nur vorwärts“ stirbt aus; Bevorzugung folgte der Größe von |c′|.
- H565, H567, H568: Rückwärtssuche am Band ausgeschöpft; Lehren: Toleranz 0, zufällige Zielwerte, Symmetrien ausnehmen.
- H551: „vier Köpfe“ wäre die Setzung k = 4 unter anderem Namen.
- Nicht gefunden: ein mitwachsender Automat mit Teilzellen auf der Spirale der Kette (Suche nach „mitwachs“, „Ln“, „Teilzelle“ in
  `notes/research/`).

## Seed-Liste
Kein Eintrag der Seed-Liste (6 Zahlen, 1 Bit, 8 Setzungen) kann durch diesen Test fallen. Berührt sind die Restannahmen der
Wandkette „Auswahl k = 4“ und „Drehsinn H540“; ein „trägt“ wäre ein Kandidat für einen Grund, keine Herleitung.

## Frame und Versatz
Reine Zählung in Zellen der Ganghöhe π auf der Wand (Wandalgebra, kein Frame-Vergleich, keine Abbildung zwischen M, T, P). Das
m_W-Fenster wird nicht benutzt. Der Versatz ½ aus H270 und die Monodromie gehen nicht ein.

## Werkzeuge
Python (`k846_test_h573.py`, Ausgabe `k846_out.txt`) für Teil a bis c; Wolfram (`k846b_gegenprobe.wl`) für Teil a exakt und einen
kleinen unabhängigen Lauf (n = 1, T klein) als Gegenprobe des Automaten. Qiskit passt nicht (klassischer Automat). RAM vor dem Lauf
prüfen.
