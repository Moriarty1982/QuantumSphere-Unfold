# Ergebnis H312 (k536): Beim HC des Bestands läuft es in beide Richtungen; nötig ist s = 0, nicht die Einseitigkeit

**Datum:** 2026-11-30. **Vorab:** `Vorab_H312_HC_Einbahn_Lichtanteil.md` (Commit 18f1b63, vor der Rechnung).
**Urteil: widerlegt** (nach der vorab festgelegten Regel: K1 scheitert ab drei Wänden; K2 und K3 sind nicht erfüllt). Teil A war **nicht
blind**. Blind waren die Muster mit drei und vier Wänden (B3, B4), die Zahlen aus C1 bis C3, Teil D und Teil E. OP1 bleibt offen, das
Register bleibt beim Zählpostulat.

Widerlegt ist damit zweierlei: dass der Übergang über den HC in den Operationen des Bestands nur in eine Richtung läuft, und dass
„einseitig“ und „Lichtanteil (s = 0)“ dasselbe sind. Der Kandidat des Autors ist dadurch nicht erledigt, sondern geschärft: Die Lesart
½ ln 3 braucht s = 0 und nicht mehr.

## Werkzeuge und Prüfungen
- `k536_test_h312.py` → `k536_out.txt` (Python: numpy, scipy; eigenes Wandprodukt wie k452/k535). Keine Warnungen.
- Qiskit 2.6.2 für die Runde aus k395 (sie enthält eine Messung): 100 zufällige Paare (b, α), Abweichung der Gewichte von Hinweg und
  Rückweg und von b cos 2α gegen die Formel 7,8·10⁻¹⁶.
- `k536b_gegenprobe.wl` → `k536b_out.txt` (Wolfram Language, exakt, eigene 2×2-Darstellung und eigenes Wandprodukt). Alle gemeinsamen
  Aussagen und Zahlen stimmen. Meldungen des Laufs (ein Hinweis auf freie Symbole, viermal Part::pkspec1 aus DSolve) stehen in der
  Ausgabedatei; kein Wert ist betroffen.
- HDL-Vergleich nicht einschlägig (kein RUN_TAPE, kein endlicher Such- oder Guard-Ablauf).
- Grenzen: Wandmuster mit zwei bis vier Wänden und äußerer Spiegelwand (in 𝕊 selbst ist e₈² = −1; die Spiegelwand ist die Lesart aus
  H276); schwacher HC als Dämpfung (selektiv) bzw. Dephasierung (nicht selektiv) auf einem Dublett; Schleifen L0, L2, L3 an ihren
  Fixpunkten; Teil E prüft das Prinzip nur an G und S(θ).

## Antworten auf die drei Fragen

**1. Läuft der Übergang über den HC im Bestand nur in eine Richtung?** Nein.
- Die Runde aus k395 ist Drehung, HC (nicht selektiv), Austausch. In der Basis des HC ist die Drehung U = cos α + sin α · i. Ihr Block für
  den Hinweg ist sin α, ihr Block für den Rückweg −sin α. Kohärent läuft die Runde in beide Richtungen gleich stark (reine Verdrehung,
  |B/A| = 1).
- In Gewichten: Hinweg p₊ sin² α, Rückweg p₋ sin² α. Das Verhältnis Rückweg zu Hinweg ist (1 − b)/(1 + b), also das Portgewicht x des
  Bestands. An den Fixpunkten von L0, L2 und L3 (b = ½) ist es ⅓, für den Zustand von M (b = 1/γ_L) ist es 0,301847 = β_sym².
- Der Kreis schließt sich über den Austausch: Am Fixpunkt ist der Netto-Strom über den HC (0,125) gleich der Rückführung durch den
  Austausch (0,125). Einseitig ist im Bestand also nur der Netto-Strom, nicht der Übergang.

**2. Folgt die Einseitigkeit aus einem schwachen, wiederholten HC?** Nein.
- Selektiv (kein Klick auf einer Seite): Der Erzeuger ist ω i − (κ/2) e₋, sein spurfreier Teil ω i + (κ/4) j mit dem Quadrat κ²/16 − ω².
  Hinweg und Rückweg bleiben für jedes κ gleich stark (A = B = ω). Am Null-Punkt κ = 4ω ist der Erzeuger ω (i + j): eine Null-Einheit aus
  der Verdrehung und der HC-Einheit selbst, nicht n₊. Von R aus ist das Verhältnis ωs/(1 + ωs), bei der Tiefe ½ ln 3 also 0,354550, nicht
  linear und weit außerhalb des Fensters. Über alle einseitigen Dämpfungen bleibt der Winkel zum Strahl n₊ mindestens 45°, weil eine
  Dämpfung nur j beiträgt und k fehlt.
- Nicht selektiv (Dephasierung): Die Raten für Hinweg und Rückweg sind gleich. Der Grenzfall liegt bei Γ = 4ω (dieselbe Zwei wie in H311);
  sein nilpotenter Teil hat den Kern bei 45° zwischen HC-Achse und Kohärenz, nicht längs einer Seite des HC.
- Eingestellte Punkte, die nicht zählen: Die Ablesung trifft ½ ln 3 bei κ/ω = 0,72268 bzw. Γ/ω = 0,94581. Beide Zahlen haben keine Auszeichnung.
- Der einzige wirklich einseitige Kanal ist der Sprungoperator n₊ = i e₊ (HC, dann Schritt, nur auf einem Ausgang). Sein Gesetz ist
  exponentiell: p₊ = e^(−s), Gewichtsverhältnis e^s − 1 (bei ½ ln 3: √3 − 1 = 0,732). Die Amplitude wächst wie die Wurzel der Tiefe. Linear
  in der Amplitude ist nur die nicht normierte Feldregel ψ′ = n₊ψ selbst.

**3. Läuft es über den Lichtanteil, dort wo s = 0 ist?** Als Bild ja, als Grund nein; und das Bild korrigiert die Setzung.
- Wörterbuch (nicht blind, exakt): Mit j = σ_x (HC-Achse), i = iσ_z (B) und k = σ_y (E) sind n₊ und n₋ die beiden Nullfelder, die längs
  der HC-Achse gegeneinander laufen. Jedes Nullfeld mit Laufrichtung n erfüllt f = P₊(n) f P₋(n): Es ist einseitig über den Projektor längs
  seiner Laufrichtung. B/A ist die Amplitude der Gegenwelle.
- Die Frames als Felder: R ist die stehende Welle (Gegenwelle 1 : 1), M hat die Gegenwelle 0,290818 = (1 − β)/(1 + β) (Energieanteil
  7,80 %), P ist die reine laufende Welle, T hat −0,290818.
- Leiter: Der Fluss der HC-Einheit skaliert die beiden Lichtanteile gegenläufig, n± ↦ e^(∓η) n± (Doppler). Ein Erzeuger mit beiden
  Anteilen hat einen eigenen Gleichgewichtspunkt t* = 1/√|B/A|; ein reiner Lichtanteil hat keinen.
- **Blind, B3 (14 Muster):** In allen Mustern hat ad_e die Eigenwerte −2, 0, +2 (Vielfachheiten 1/2/1, 3/2/3, 7/2/7). Der Raum zu −2 ist
  genau der Hin-Raum (e x = −x, x e = +x), der zu +2 der Rück-Raum, und alle Elemente darin sind Null-Elemente. Einseitig ⇒ s = 0 gilt überall.
- **Blind, B4:** Die Umkehrung gilt nur bei zwei Wänden. Ab drei Wänden hat die Paarung zwischen Hin-Raum und Rück-Raum den Rang 3 bzw. 7,
  und es gibt Null-Elemente mit Hin- **und** Rückanteil (alle zwölf Muster, u² = 0 exakt). Sie zeichnen eine Sprosse aus, und trotzdem gilt
  für sie exp(s L_u)·1 = 1 + s u exakt: Verhältnis = Tiefe.
- Folge: Die Lesart ½ ln 3 braucht „der Erzeuger hat s = 0“, nicht „der Erzeuger ist einseitig“. Die Formulierung des Autors ist die
  genauere. Sie ist zugleich die alte Setzung u² = 0 (H296: Feld des Lichtpunkts); ein Grund ist sie nicht.

## Ergebnis nach Teilen

| Teil | Befund | Kriterium | Entscheidung |
|---|---|---|---|
| A Algebra | X e₊ ist Hinweg, e₊ X Rückweg, e₊ X e₊ = 0, X e₊ + e₊ X = X; Reversion tauscht n₊ und n₋; n± = gegenläufige Nullfelder längs der HC-Achse | – | nicht blind, exakt |
| B1/B2 Leiter | n± ↦ e^(∓η) n±; t ↦ 1/t und t ↦ −1/t lassen die Regel nur für (B/A)² = 1 fest, die Dehnung nur für AB = 0; t ↦ −t stellt keine Bedingung | – | exakt |
| B3 Muster | einseitig ⇒ Null-Element, in 14 von 14 Mustern | K1, erster Teil | gilt; blind ab drei Wänden |
| B4 Muster | Null-Element ⇏ einseitig, in 12 von 14 Mustern (alle mit drei und vier Wänden) | K1 („genau“) | **scheitert**; blind |
| C1 scharfer HC | kohärent beide Richtungen gleich; Gewichte Rückweg : Hinweg = x (⅓ an den Fixpunkten, 0,3018 für M) | K2 | nicht erfüllt; blind in den Zahlen |
| C2 schwacher HC | Null nur am eingestellten Punkt, längs i + j, Ablesung ωs/(1 + ωs); n₊ wird nie erreicht | K2 | nicht erfüllt |
| C3 Sprungkanal | einseitig, aber exponentiell; keine lineare Ablesung | K2 | nicht erfüllt; blind |
| D Zahlen | Fenster: Gleichgewichtspunkt des Erzeugers bei t* ≥ 10,8 (obere Kante) bzw. 15,4 (untere), Zählpostulat 23,6; das sind 4,0 bis 4,6 (Zählpostulat 5,3) Leiterschritte jenseits von P. Energieanteil der Gegenwelle höchstens 7,4·10⁻⁵ | – | Umrechnung, keine Herleitung |
| E Bestand | Der Bestand enthält die Forderung „der Erzeuger zeichnet keine Sprosse aus“ nicht. Sein Postulat der Frame-Gleichberechtigung ist ein Tausch und verlangt (B/A)² = 1. G und S(θ) vertauschen mit L_e in allen 28 Mustern, sind aber aus e allein gebaut | K3 | nicht erfüllt (zweite Folge gilt, ist aber nicht unabhängig) |

## Urteil nach den festen Kriterien
- **K1 scheitert.** Der erste Teil gilt in allen Mustern (einseitig ⇒ s = 0), und genau die einseitigen Erzeuger zeichnen keine Sprosse
  aus. Die Gleichheit „einseitig = Lichtanteil“ gilt aber nur bei zwei Wänden. Nach dem Wortlaut der Vorab-Notiz ist K1 damit nicht erfüllt.
- **K2 nicht erfüllt.** Keine Operation des Bestands gibt in einem offenen Bereich einen Erzeuger längs n₊ mit linearer Ablesung.
- **K3 nicht erfüllt.** Das Prinzip steht nicht im Bestand. Seine zweite Folge (G, S(θ)) gilt, prüft es aber nicht, weil beide nur aus der
  Leiter-Einheit gebaut sind.
- **widerlegt.**

## Was davon Fortschritt ist und was nur ein Name
- **Fortschritt (blind):** Die Setzung S2 aus H311 war zu stark formuliert. Nötig ist nicht „nur in eine Richtung“, sondern s = 0. Bei zwei
  Wänden ist das dasselbe, ab drei Wänden nicht. Damit steht die Setzung wieder in der Form von H276 (u² = 0).
- **Fortschritt (blind):** Die Frage des Autors ist für den Bestand entschieden. Der HC als Messung läuft in beide Richtungen; einseitig ist
  nur der Netto-Strom, den der Austausch schließt.
- **Nur Namen:** „keine Gegenwelle“, „kein eigener Gleichgewichtspunkt auf der Leiter“ und „reflexionsfreie Wand“ sagen B = 0 und begründen
  nichts. Sie werden nicht als siebter und achter Name geführt, sondern als Bild zu H277 und H296.
- **Folge für H311:** Die Herleitung der Zwei (Projektor ⇒ ½ : ½ ⇒ K = 2) bleibt richtig; sie gilt für den einseitigen Anteil hinter einem
  scharfen Projektor. Für die Null-Elemente mit beiden Anteilen ab drei Wänden ist sie nicht geprüft.

## Hergeleitet, gesetzt, nachträglich

| Größe | Status |
|---|---|
| Ordnungssatz; n± = gegenläufige Nullfelder längs der HC-Achse; Leiter skaliert sie gegenläufig | **hergeleitet** (exakt, nicht blind) |
| einseitig ⇒ s = 0 in allen 14 Mustern; s = 0 ⇏ einseitig ab drei Wänden; 1 + s u für jedes Null-Element | **hergeleitet** (blind) |
| Runde aus k395: kohärent 1 : 1, Gewichte Rückweg : Hinweg = x; Netto-Strom = Rückführung durch den Austausch | **hergeleitet** (blind in den Zahlen) |
| schwacher HC: Null bei κ = 4ω längs i + j, Ablesung ωs/(1 + ωs); Dephasierung seitensymmetrisch | **hergeleitet** (Richtung vorab erwartet) |
| Sprungkanal n₊: p₊ = e^(−s), e^s − 1 | **hergeleitet** |
| Der Erzeuger an der Wand zu M hat s = 0 | **gesetzt** (unverändert seit H276; Formulierung „einseitig“ aus H311 zurückgenommen) |
| Die Wand zu M trägt den Kopienwechsel (H288) | **gesetzt** (unverändert) |
| Spiegelwand als äußere Wand; Dublett-Modelle für den schwachen HC | Lesart bzw. Modell |
| ½ ln 3 im Fenster | **nachträglich** (H271) |

## Bilanz der Setzung (Fortschreibung aus H311)
- H276 bis H311: sechs Namen für u² = 0, dazu die Herkunft der Zahlen ½ (H288) und 2 (H311).
- H312: Die Verengung auf „einseitig“ war nicht nötig. Die Setzung lautet wieder „s = 0 an der Wand zu M“. Im Bestand gibt es dafür weiter
  keinen Grund; seine einzige unumkehrbare Operation, der HC als Messung, läuft in beide Richtungen.
- Ist das Ziel selbst gesetzt? Ja, unverändert. Entsteht die Frage nur in einer gewählten Zerlegung? Ja, nur in der Lesart ½ ln 3.

## Festschreibung (unverändert, kein Nachjustieren)
Zählpostulat β = 0,5494056, m_W = 80,3615 GeV (Register). Lorentz-Lesart β = ½ ln 3, m_W = 80,3572 GeV (Alternativlesart).

## Weggabel für den Autor
1. **Strang anhalten** (Empfehlung). Seit H276 sind es mehr als zehn Runden zur selben Setzung; der Bestand enthält weder einen Grund für s = 0 noch
   eine einseitige Operation. Zwischen beiden Lesarten entscheidet eine m_W-Messung mit 1 bis 2 MeV.
2. **Den Rückweg ernst nehmen:** Im Bestand ist Rückweg : Hinweg = x. Geprüft werden könnte, ob die Runde mit diesem Rückweg eine eigene
   Zahl für β liefert (eine dritte Lesart neben Zählpostulat und ½ ln 3). Das wäre ein neuer Test mit eigener Vorab-Notiz.
3. **Umgekehrt fragen** (aus H311): das Zählpostulat als Erzeuger mit kleiner Gegenwelle lesen (B/A = +0,0018, Energieanteil 3·10⁻⁶) und
   prüfen, ob die Casimir-Fläche eine solche Gegenwelle bedeutet.

## Folge (wie vorab festgelegt)
Register bleibt beim Zählpostulat. OP1 bleibt offen. Keine Companion-Runde aus diesem Thread. Der Kurztext für die Artikel bekommt einen Satz
(`../null_fluss_h276/Kurzfassung_fuer_Artikel.md`, „Ergänzung H312“).

## Vergeben
H312, k536, k536b. Nächste freie Nummern: H313, k537 (vor Vergabe gegen `origin/main` und offene Zweige prüfen).
