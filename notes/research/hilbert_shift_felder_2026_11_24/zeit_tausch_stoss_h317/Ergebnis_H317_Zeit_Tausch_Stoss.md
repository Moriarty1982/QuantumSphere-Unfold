# Ergebnis H317 (k541): „t = it“ als Tausch von Drehung und Schub legt den Kern auf 45° (Koide) und den Wand-Erzeuger auf u² = 0; die Kopplung beider bleibt gesetzt

**Datum:** 2026-12-01. **Vorab:** `Vorab_H317_Zeit_Tausch_Stoss.md` (Commit 6bc9c2d, vor der Rechnung).
**Urteil: trägt teilweise** (K1 und K2 erfüllt, K3 nicht). Teil A war **nicht blind**, ebenso E1 bei zwei Wänden und die Tendenz von Teil C.
**Blind** waren E1 bis E4 in den nicht assoziativen Mustern (drei und vier Wände), alle Zufallsrichtungen, die Kontrolle E6 bis E11 und die
Zahlen von Teil C. OP1 bleibt offen, das Register bleibt beim Zählpostulat.

## Werkzeuge und Prüfungen
- `k541_test_h317.py` → `k541_out.txt` (Python: numpy, scipy `expm`, sympy für Teil A, mpmath 30 Stellen für Teil C; eigenes Wandprodukt wie
  k452/k505). 28 Muster (2, 3, 4 Wände; je 14 mit äußerer Spiegelwand und äußerer Verdrehung), je Muster alle inneren Basiseinheiten und
  20 Zufallsrichtungen, Kernwinkel 0° bis 180° in Schritten von 5°.
- `k541b_gegenprobe.wl` → `k541b_out.txt` (Wolfram Language, exakt, eigenes Wandprodukt): M² = n²(cos²κ − e²sin²κ)·1 **symbolisch** für
  E1 bis E4 mit allgemeiner innerer Richtung n und allgemeinem κ in allen 28 Mustern; Teil A und Teil C. Alle gemeinsamen Aussagen und Zahlen
  stimmen. Meldungen (Symbol::undefined2 des Vorab-Prüfers, General::messages) stehen in der Ausgabedatei; kein Wert ist betroffen.
- Wahl der Werkzeuge: Wolfram für die exakten Identitäten, Python für die volle Aufzählung und die Flüsse. Qiskit und HDL-Vergleich nicht
  einschlägig (keine Schaltung, kein endlicher Such- oder Guard-Ablauf).
- Offengelegt: Der erste Python-Lauf wurde nach den Mustern mit drei Wänden abgebrochen (zu langsam); das Skript rechnet seitdem die
  Strukturtafel je Muster einmal und prüft den Fluss nur dort, wo M² = 0 ist. Kriterien und Erzeuger sind unverändert.
- Grenzen: Wandmuster bis vier Wände, nicht 𝕊 mit der vollen Feldgleichung D_θ. Die Fassung von „t = it“ als Tausch X ist eine Wahl des Prüfers.

## Antworten auf die Fragen des Autors
**1. Kann das Modell selbst keine Zeitrichtung bevorzugen?** Richtig, und es steht im Bestand: HS(0) ist genau die zeitumkehrinvariante
Familie a = b, ein ungerader Stoß erzeugt a ≠ b, der Drehsinn bleibt gesetzt (k253). Für die Wand bringt die Zeitumkehr allein nichts:
Sie schickt u nach −u und lässt u² fest (A1).

**2. Sind t und it dasselbe?** Für das ganze Modell nein, für zwei Objekte ja, und dort ist es eine scharfe Bedingung.
- Global (A4): β² ↦ −β² schickt γ_L nach 1/γ_L und damit m_W/m_Z = cos θ_W nach sin θ_W (0,8813 ↦ 0,4726). Fest ist nur β = 0. Unser
  Frame M ist also nicht tauschinvariant; die Abweichung des Weinberg-Winkels von 45° misst gerade, wie weit M vom Tauschpunkt weg ist.
- Lokal (A2): Der Tausch X der zwei Achsen (Koeffizient von 1 ↔ Koeffizient der Einheit; am Erzeuger Drehung ↔ Schub) hat bis aufs
  Vorzeichen genau diese festen Lagen: am Kern κ = ±45°, also K = ⅔ (Koide); am Erzeuger a = ±b, also u² = 0; auf der Höhenlinie
  t(i·s) = i·t(s) genau für B = 0 (Wolfram: t(iS) = iA·tanh(√(AB)S)/√(AB), Differenz −(2i/3)A²B·S³ + …).
- Der Tausch der Frames J_B aus dem Bestand ist **nicht** dieser Tausch (A3): Er gibt (a, b) ↦ (−a, b) und lässt u² fest. Das Postulat der
  Frame-Gleichberechtigung liefert u² = 0 also nicht.

**3. Hängt, was bei uns Materie wird, nur am ersten Stoß ½?** Nur in einer von drei Lesarten des Stoßes, und nur mit u² = 0:
Spiegel-Lesart tanh p = ½ gibt die Tiefe ½ ln 3 (H271, H288); als HC-Zustand b = ½ gäbe der Stoß β = 1/√3 (außerhalb); mit Kern der
Norm 1 ist das Komponentenverhältnis p₀/√2 = 0,3884 (außerhalb), der Betrag des Richtungsteils p₀. Der Anschluss „1 in der Mitte“ (H275)
bleibt also gesetzt.

## Ergebnis nach Teilen

| Teil | Befund | Kriterium | Entscheidung |
|---|---|---|---|
| A1 | Θ: u ↦ −u, u² fest; keine Bedingung an κ | K1 | erfüllt (nicht blind) |
| A2 | X fest bis aufs Vorzeichen: Kern ±45° (K = ⅔), Erzeuger a = ±b (u² = 0), Höhenlinie B = 0 | K1 | erfüllt (nicht blind) |
| A3 | J_B: (A, B) ↦ (−B, −A), u² = −AB fest | K1 | erfüllt (nicht blind) |
| A4 | global: γ_L ↦ 1/γ_L, cos θ_W ↔ sin θ_W; fest nur β = 0 | – | globale Fassung ausgeschlossen |
| B | E1 n·z, E2 z·n, E3 L(n)L(z), E4 L(z)L(n): **M² = n²·(cos²κ − e²·sin²κ)·1** exakt, alle 28 Muster, allgemeines n. Äußere Spiegelwand: M² = n²·cos 2κ, null genau bei 45° und 135°, Fluss dort exakt linear (Rest ≤ 10⁻¹²). Äußere Verdrehung: M² = n², nie null. | K2 | **erfüllt; blind ab drei Wänden** |
| D | Ebenfalls null bei 45°: E6 n·z̄, E7 n·z², E9 z(nz). Nicht: E5 Im z + n (additives Feld; null höchstens bei 90°), E8, E10, E11 (nur dort, wo sie verschwinden) | Kontrolle | multiplikativ ja, additiv nein |
| C | K = 0,6666644634 ± 5,1·10⁻⁶ ⇒ κ = 44,99981°, cos 2κ = 6,6·10⁻⁶ ± 1,5·10⁻⁵ ⇒ β = 0,5493065 bzw. 0,5493058 (p₀ = 0,5493061). Das Zählpostulat (q² = −0,0018) verlangte in dieser Lesart K = 0,66607 oder 0,66727, also 117 bzw. 119 Standardabweichungen neben dem gemessenen K | Bericht | Zahlen blind |
| E | Feldregel k253: w ist eine reelle Rate, kein Kern; das Feld des Bestands ist additiv, F = z + u_δ(p) (H290), und der additive Erzeuger E5 ist bei 45° nicht null. Die Spiegel-Lesart der äußeren Einheit ist seit H276 gesetzt (e₈² = −1 in 𝕊). | K3 | **nicht erfüllt** |

## Urteil nach den festen Kriterien
- **K1 erfüllt.** „Keine bevorzugte Zeitrichtung“ allein trägt nichts bei; nötig ist der Tausch X, und er ist kein Tausch des Bestands.
- **K2 erfüllt.** Ist der Erzeuger der Wand „Richtung mal Kern“ (in jeder der vier Reihenfolgen, auch als Feldregel ψ′ = n(zψ)), dann ist
  bei äußerer Spiegelwand u² = n²·cos 2κ. Der Null-Fluss liegt genau beim Koide-Winkel und nur dort.
- **K3 nicht erfüllt.** Weder „Erzeuger = Richtung mal Kern“ noch die Spiegel-Lesart steht im Bestand.
- **trägt teilweise.**

## Was die Rechnung zeigt
1. **Eine Annahme, zwei Setzungen.** „Kern zu gleichen Teilen in 1 und e₈“ (K = ⅔, aus den Daten abgelesen, H247) und „Drehung und Schub
   gleich stark“ (u² = 0, H276) sind dieselbe Bedingung an zwei Objekten: fest unter dem Tausch der zwei Achsen. Bisher standen sie
   unverbunden nebeneinander.
2. **Die Kopplung ist exakt und über den Turm fest.** u² = n²·cos 2κ gilt in allen Mustern mit Spiegelwand, assoziativ oder nicht. Derselbe
   Faktor cos 2κ steht in H290 A7 vor dem Richtungsteil von (F/√2)³. Grund: Bei 45° ist der Kern in der Spiegel-Lesart √2-mal der Projektor
   ½(1 + e), also der HC-Projektor aus H311; „Richtung mal Projektor“ ist das Null-Element n₊ = i·e₊ aus H312.
3. **Die Feinabstimmung wandert auf eine Messzahl.** H276 verlangte |u²| unter etwa 0,5 % ohne Grund. In der gekoppelten Lesart ist u² durch
   die Koide-Zahl festgelegt: |u²| ≤ 2·10⁻⁵, β = ½ ln 3 auf 4·10⁻⁷ genau. Dann sind Zählpostulat und Wand-Lesart nicht mehr stetig
   verbunden: Das Zählpostulat läge 117 Standardabweichungen neben dem gemessenen K. Das trennt die zwei Pakete schärfer als m_W (H308).
4. **Was fehlt.** Der Bestand baut das Feld additiv (Kern plus Richtung), und additiv gibt es bei 45° keinen Null-Erzeuger. Dass die Wand zu M
   multiplikativ aus Richtung und Kern entsteht, ist neu gesetzt. Dazu kommt wie bisher die Spiegel-Lesart: In 𝕊 ist e₈² = −1, und dann ist
   u² = n² für jeden Kernwinkel. Die Spiegel-Lesart ist selbst ein Tausch dieser Art (Kreis gegen Hyperbel an der äußeren Einheit).
5. **Nachträglich (zählt nicht):** Der Tauschpunkt des ganzen Frames wäre β = 0 mit cos θ_W = sin θ_W = 1/√2, dieselbe √2 wie cos 45° am Kern.

## Hergeleitet, gesetzt, nachträglich

| Größe | Status |
|---|---|
| X-feste Lagen: Kern ±45°, a = ±b, B = 0; Θ und J_B lassen u² fest | **hergeleitet** (exakt; nicht blind) |
| Global: cos θ_W ↔ sin θ_W, fest nur β = 0 | **hergeleitet** (exakt; nicht blind) |
| u² = n²(cos²κ − e²sin²κ) für E1 bis E4 in allen 28 Mustern | **hergeleitet** (blind ab drei Wänden) |
| β = ½ ln 3 ± 4·10⁻⁷ aus K in der gekoppelten Lesart; 117σ für das Zählpostulat | gerechnet (Zahlen blind) |
| „t und it austauschbar“ (Tausch X) als Annahme für Kern und Wand-Erzeuger | **gesetzt** (neu, Idee des Autors) |
| Erzeuger der Wand zu M = Richtung mal Kern | **gesetzt** (neu; ersetzt „u² = 0“) |
| Spiegel-Lesart der äußeren Einheit; Wand zu M trägt die Rapidität von G; Anschluss 1 | **gesetzt** (unverändert, H275, H276, H288) |
| K = ⅔ | gemessene Eingabe (Koide 0,43σ, H227); mit X als Annahme wäre es Folge |
| ½ ln 3 im Fenster von m_W | **nachträglich** (H271) |

## Bilanz der Setzung (Regel in AGENTS.md; Fortschreibung der Bilanz H311 bis H316)
- **Gesetzt war:** u² = 0 an der Wand zu M, unter sieben Namen (kleinste Verdrehung, gleiche Gewichte, Haftung, Leck, Feld des Lichtpunkts,
  s = 0), ohne Grund; dazu die Rapidität von G und die Spiegel-Lesart.
- **Hergeleitet ist jetzt:** dass „t = it“ als Tausch genau u² = 0 bedeutet, dass derselbe Tausch am Kern K = ⅔ bedeutet, und dass beide
  über „Richtung mal Kern“ exakt gekoppelt sind.
- **Die offene Wahl ist gewandert** von „warum u² = 0“ zu „warum entsteht die Wand zu M als Richtung mal Kern“. Für u² = 0 allein ist „t = it“
  ein achter Name. Der Unterschied zu den sieben anderen: Dieser Name bindet die Setzung an eine zweite, unabhängig gemessene Tatsache
  (K = ⅔ auf 3·10⁻⁶). Die Zahl der offenen Punkte sinkt von vier (K = ⅔ ohne Grund, u² = 0, Rapidität von G, Spiegel-Lesart) auf drei
  (Tausch X, Rapidität von G, Spiegel-Lesart), **falls** man X als Annahme aufnimmt.
- **Ist das Ziel selbst gesetzt?** Ja, unverändert: ½ ln 3 ist nachträglich.
- **Entsteht die Frage nur in einer gewählten Zerlegung?** Zum Teil: Der Tausch braucht die Spiegel-Lesart, und die ist gewählt.

## Festschreibung (unverändert, kein Nachjustieren)
Zählpostulat β = 0,5494056, m_W = 80,3615 GeV (Register). Lorentz-Lesart β = ½ ln 3, m_W = 80,3572 GeV (Alternativlesart). Keine Änderung
am Register, keine neue Vorhersage.

## Weggabel für den Autor
1. **Ein Folgetest an der Feldgleichung (Empfehlung):** an D_θ aus H247/k452 prüfen, ob der Erzeuger quer zur äußeren Wand die Form
   „Richtung mal Kern“ hat oder additiv ist. Das entscheidet K3 am echten Objekt. Fällt er additiv aus, ist der Strang wieder angehalten.
2. **Strang angehalten lassen** (Stand der Bilanz H311 bis H316) und H317 als Erkundung zum Zusammenhang Koide ↔ Wand ablegen.
3. **Tausch X als Postulat der Alternativlesart aufnehmen** (nur mit Freigabe; ändert das Register nicht).

## Nummern
H317, k541, k541b. Nächste freie Nummern: H318, k542 (vor Vergabe gegen `main` und offene Zweige prüfen).
