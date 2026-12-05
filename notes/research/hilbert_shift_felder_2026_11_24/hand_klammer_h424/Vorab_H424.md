# H424 · Legt die Linkshändigkeit von G das Klammerungs-Bit aus H422 fest? Vorab

04.12.2026, vor der Rechnung festgeschrieben. Auftrag: Marc wählt auf der Entscheidungskarte „Händigkeit von G prüfen“ (Weggabel nach H423).
Hypothese, Kriterium und Urteil schreibt das starke Modell, Rechnung und Gegenprobe das kleine. Nummern H424, k654 (gegen `origin/main` und
alle offenen Zweige geprüft).

## Ausgangslage
- H422: Die Massenordnung der Kopien (U₀ schwerste im Fenster 0° bis 60°) lässt ein Bit offen. Linksklammerung (U₀U₁)U₂ ≡ U₂(U₁U₀) ergibt
  K = ⅔ genau bei π/12. Rechtsklammerung U₀(U₁U₂) ≡ (U₂U₁)U₀ ergibt es bei π/4.
- H267: G = −½L(e₈) − R(e₈), Gewichte L : R = ½ : 1 („links“, Lesart A). H405: Die absolute Hand ist Konvention. K spiegelt Hand und Uhr
  gemeinsam (R(e₈) → −L(e₈), G → KGK), und alle geprüften Relationen bleiben erhalten. Es bleibt eine relative Hand zwischen D_θ und der
  Ladung Q. H406 benutzt diese relative Hand in keinem Ergebnis.

## Vorab-Analyse (auf Papier, teilweise nicht blind)
- K ist die Konjugation, also ein Anti-Automorphismus: K(xy) = K(y)K(x). Damit wird aus (U₀U₁)U₂ das rechtsgeklammerte Wort
  K(U₂)(K(U₁)K(U₀)) in umgekehrter Reihenfolge. Die Massen hängen an cos θ_k und bleiben gleich.
- Erwartung: Das Bild ist wieder die Klasse „absteigend links ≡ aufsteigend rechts“. Dann ändert die Spiegelung der Hand das Bit nicht, und die
  Hand kann es nicht festlegen. Das ist auf Papier nicht sicher, weil K zugleich die Phasen der Felder spiegelt (δ → −δ, k → −k). Die Rechnung
  entscheidet es.
- Erwartetes Urteil: widerlegt oder trägt teilweise.

## Hypothese
Die Hand von G legt das Klammerungs-Bit fest. Genauer muss eines der beiden gelten:
- Die Spiegelung der Hand (K, G → KGK) vertauscht die beiden Klassen, und die relative Hand zu einem Bestandsobjekt bestimmt die Klasse.
- Ein mit den Gewichten von G gebautes Dreierprodukt wählt die Klasse mit π/12.

## Tests
Rahmen: Bausteine aus `k652_masse_generation_h422.py`, `k651_bruecke_h421.py` und `k650_vierter_bereich_h420.py`. K, KGK aus `k633_test_h405.py`
(H405). Alle 1344 (N)-Fälle, Kontrolle (G).
- **T1 Spiegelung:** Wirkung von K auf U_k und δ, auf die Massenordnung, auf die sechs massengeordneten Wörter und auf die Kernwinkel nach
  Transport (n₃·W und W·n₃, mit gespiegeltem n₃). Wird die Klasse „links ≡ π/12“ auf sich oder auf die Klasse „rechts ≡ π/4“ abgebildet? Liegt
  der Treffer des Bildes bei δ = π/12?
- **T2 G-gewichtete Produkte (blind):**
  - (p1) Gewichtete Klammer B_G = ½·(xy)z + 1·x(yz) und die gespiegelte B_{KGK} = 1·(xy)z + ½·x(yz), jeweils in absteigender und in aufsteigender
    Massenordnung.
  - (p2) Ableitungsdefekt D_G(x, y) = G(xy) − (Gx)y − x(Gy), mit den Bildungen D_G(D_G(U₀,U₁),U₂) und D_G(U₀,D_G(U₁,U₂)).

  Für jede Bildung: Anteil in R₄, Kernwinkel als Funktion von δ und die Liste der δ in (0°, 60°) mit cos² = ½.
- **T3 Relative Hand:** Wird G durch KGK ersetzt, Q aber festgehalten (relative Hand D_θ gegen Q, H405): Ändert sich die Klasse einer Bildung
  aus T2? Steht diese relative Hand mit Fundstelle als Regel im Bestand?
- **Gegenprobe Wolfram:** K auf die sechs Wörter und (p1) symbolisch in δ (kanonischer Fall).

## Urteil (vor der Rechnung festgelegt, in dieser Reihenfolge geprüft)
- **trägt:** Eine der beiden Bedingungen gilt, und sie braucht keine neue Setzung:
  - Eine G-gewichtete Bildung (T2) ist ohne weitere Wahl festgelegt und gibt im Ordnungsfenster K = ⅔ nur bei π/12, während die gespiegelte
    Bildung π/4 gibt.
  - Oder die Spiegelung vertauscht die Klassen (T1), und die relative Hand steht mit Fundstelle als Regel im Bestand (T3).

  Dann ist das Klammerungs-Bit hergeleitet. Der Im-Baumwert folgt aus K = ⅔, der Massenordnung und der Hand. Die Zahl der Seed-Liste sinkt
  trotzdem nicht, weil S3 auch den Re-Baum und den gemeinsamen Versatz enthält. Der Eintrag wird enger gefasst. Eine Senkung um 1 gibt es nur,
  wenn zusätzlich Z2 oder der ganze Eintrag S3 wegfällt.
- **trägt teilweise:** Das Bit hängt an der Hand, aber nur über die relative Hand, die nicht als Regel im Bestand steht. Oder eine G-gewichtete
  Bildung wählt π/12 nur mit einer weiteren Wahl (z. B. Ordnungsrichtung). Netto 0.
- **widerlegt:** K bildet jede Klasse auf sich ab, und keine G-gewichtete Bildung trennt π/12 von π/4 durch die Hand. Dann ist das Bit von der
  Hand unabhängig. Netto 0.

## Welcher Eintrag könnte sinken
S3 (Im-Baumwert, nur enger gefasst, siehe oben); keine Zahl.

## Vorwissen geprüft
H422 (Bit), H421, H420, H267 (Hand der Feldgleichung, Lesart A), H405 (absolute Hand Konvention, K, relative Hand D_θ gegen Q), H406, H400,
H401 (L statt R bei der Ablesung), H419 (Konjugation flippt Lage × δ).

## Werkzeuge
Python `k654_hand_klammer_h424.py` → `k654_out.txt`; Wolfram `k654b_gegenprobe.wl` → `k654b_out.txt`. Qiskit ungeeignet.
