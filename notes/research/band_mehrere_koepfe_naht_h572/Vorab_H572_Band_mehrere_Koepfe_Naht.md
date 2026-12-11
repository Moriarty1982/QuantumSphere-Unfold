# Vorab H572 (k845): Band als Spirale mit einfügender Naht und mehreren Köpfen. Wählt das k = 4 oder den Drehsinn?

**Stand:** 11.12.2026, vor jeder Rechnung festgeschrieben. Auftrag des Autors (Karte nach Runde v5-r84): „Mehrere Köpfe, einfügende
Naht“. Hypothese, Kriterium und Vorwissen: Claude Fable 5.2. Rechnung und Gegenprobe folgen (Sonnet-Subagent, Python und Wolfram).
Nummern: H571 und k844 vergibt ein paralleler Thread (Hinweis des Koordinators), daher H572 und k845.

## Anlass
H563 (k832): Ein Band mit **einem** Kopf sieht von der Wandkette nur den Nahtwinkel c = τ₀/2π = −0,359781; die Gitterzahl k und der
Drehsinn s fallen heraus, weil der Ring (k, s) genau k + s·c Zellen der Länge π hat und ganze Zellen den Kopf nicht versetzen. Das
Band der Kette ist dort beschränkt; unbeschränktes Wachsen braucht die einfügende Naht aus H310. Offen blieb, ob **mehrere** Köpfe
und die einfügende Naht daran etwas ändern. H565, H567 und H568 haben die Rückwärtssuche mit einer und zwei Zahlen ausgeschöpft.

## Lesart (gesetzt, vorab)
- **Spirale.** Die Ringe (k, s) der Kette sind die aufeinanderfolgenden Windungen k = 1, 2, 3, … einer Spirale. Windung k hat
  ℓ_k = k + s·c Zellen (Zelle = Ganghöhe π, wie H563). Die **einfügende Naht** fügt je Umlauf genau eine Zelle ein (H310, Variante Ln
  mit c = 1), die **Phasennaht** der Kette bleibt als Bruchteil s·c je Windung. Damit ist k keine Wahl mehr, sondern die Nummer der
  Windung; die Frage wird, ob eine Windung ausgezeichnet ist.
- **Köpfe.** n Köpfe sitzen in festem **Winkelabstand** 1/n eines Umlaufs (H309: drei Köpfe im Drittelabstand; n = 4 entspricht den
  vier Blättern des Strangs, H551). Auf Windung k ist der Abstand benachbarter Köpfe ℓ_k/n Zellen.

## Teil a (exakt, nicht blind)
Versatz benachbarter Köpfe gegen das Zellenraster: δ_n(k, s) = (k + s·c)/n mod 1. Behauptung: δ_n hängt von s und von k mod n ab
(anders als bei einem Kopf), hat in k die Periode n, und ist für kein k, s, n ≥ 2 gleich 0, ¼ oder ½ (c irrational, k793).
Folge, vorab benannt: Köpfe im Winkelabstand können k höchstens **modulo n** auszeichnen, nie k = 4 allein. „k = 4“ kann nur als
„kleinste Windung der Klasse 0 mod 4 bei n = 4“ herauskommen, und das wäre die Setzung n = 4 unter anderem Namen.
**H572a** erfüllt, wenn die drei Aussagen exakt gelten (zwei Werkzeuge).

## Teil b (Zahlen, nicht blind)
Abstand D_{n,t}(k, s) = | ‖(k + s·c)/n‖ − t | (‖·‖ Abstand zur nächsten ganzen Zahl) für n ∈ {2, 3, 4} und die Sollwerte
t ∈ {0, ¼, ½} (Köpfe im Raster; Viertelzelle aus H565/H567; halbe Zelle, Ablesung B). Je n die 2n Gitterpunkte k = 1 … n, s = ±1.
**H572b** erfüllt, wenn für mindestens eine der neun Ablesungen (n, t) der Punkt (k ≡ 4 mod n, s = +1) das eindeutige Minimum ist
**und** D < 0,02 **und** die Kontrolle p_b ≤ 0,01 gibt. Kontrolle: 2000 zufällige c′ gleichverteilt in (−½, ½), Saat 572; p_b =
Anteil der c′, bei denen mindestens so viele Ablesungen dieselbe Bedingung (eindeutiges Minimum bei (4 mod n, +1), D < 0,02)
erfüllen wie beim wahren c.
Handwerte vorab (daher nicht blind): bei (4, +1) ist ‖(4 + c)/n‖ = 0,1799 (n = 2), 0,2134 (n = 3), 0,0899 (n = 4). Kleinster
Abstand zu einem Sollwert: 0,0366 (n = 3, t = ¼). Bei n = 4, t = 0 haben s = +1 und s = −1 denselben Abstand |c|/4 = 0,0899.
**Erwartung: nicht erfüllt.** Mit einer Zahl c und neun Ablesungen wäre selbst ein Treffer unter 0,02 durch Zufall häufig.

## Teil c (Automat, blind)
Gesetzte Maschine, Fortsetzung von k832 (`lauf_spirale`), jetzt mit Geometrie:
- Band = Linie in Zellen, Windung k belegt [X_k, X_k + ℓ_k) mit X_k = Σ_{i<k} ℓ_i, Inhalt in [0, 1], nsub = 200 Stützpunkte je
  Zelle. Zellenraster je Windung von der Naht aus gezählt (Grenzen X_k + 0, 1, 2, …); die letzte Zelle jeder Windung ist die
  **Teilzelle** der Phasennaht mit Länge frac(ℓ_k) (0,640 bei s = +1; 0,360 bei s = −1; bei c = 0 keine). Neue Windungen sind leer
  (0); die Linie wird nach Bedarf verlängert (das ist die einfügende Naht: unbegrenztes Band).
- Kopf 0 steht je Schritt auf einer Zelle des Rasters seiner Windung und rückt je Schritt eine Zelle vor (Teilzelle zählt als ein
  Schritt mit verkürztem Fenster). Kopf j steht bei x_0 + j·ℓ_k/n (k = Windung von Kopf 0), Fenster eine Zelle, nicht gerastert.
- Je Schritt handeln die Köpfe nacheinander j = 0 … n − 1: Lesen = Mittel über (linke Nachbarzelle, Fenster, rechte Nachbarzelle),
  jeweils gegen die Schwelle zu einem Bit gerundet; Schreiben = Regel 110 überschreibt das Fenster mit 0 oder 1.
- Start S1 (eine 1 in der ersten Zelle von Windung 4) und S2 (Muster 1, 1, 0, 1, 0, 0 ab dort), Kopf 0 startet am Anfang von
  Windung 1; T = 4000 Schritte von Kopf 0; Schwellen 0,4 / 0,5 / 0,6; n ∈ {1, 2, 3, 4}.
- **Referenz** je (n, Start, Schwelle): dieselbe Maschine mit c = 0 (ganze Windungen).
- Messgrößen: (i) H(s) = Anteil abweichender Zellen gegen die Referenz am Ende, gelesen auf dem Raster der ganzen Zellen je
  Windung (Windungen paarweise nach Nummer und Zellenindex verglichen); (ii) k_dev(s) = erste Windung, deren Inhalt am Ende von der
  Referenz abweicht; (iii) Aktivität = Zahl der Windungen im letzten Viertel, die noch Einsen tragen (wächst die Rechnung mit?).

**H572c-s (Drehsinn)** erfüllt, wenn in **allen** 18 Läufen mit n ≥ 2 (3 n × 3 Schwellen × 2 Starts) dasselbe Vorzeichen das
strikt kleinere H hat **und** die Kontrolle zeigt, dass das am Wert von c hängt: unter 20 zufälligen |c′| ∈ (0,05; 0,45) (Saat 572,
n = 3, Schwelle 0,5, S2, je ±c′) haben höchstens 2 dieselbe einheitliche Bevorzugung. Bevorzugt die Maschine für fast jedes c′
dasselbe Vorzeichen, ist das eine Eigenschaft der Teilzelle (größer oder kleiner als die halbe Zelle), keine Auswahl durch die
Kette; das zählt als „nur allgemein“, nicht als erfüllt.
**H572c-k (Windung 4)** erfüllt, wenn k_dev(+1) = 4 in allen 18 Läufen mit n ≥ 2 und in höchstens 2 der 20 Kontrollen.
Bericht ohne Wertung: Aktivität je Fall, die Läufe mit n = 1, und ob n = 4 sich von n = 2, 3 unterscheidet.

## Urteil nach Vorab-Regel
- **trägt:** H572c-s oder H572c-k erfüllt samt Kontrolle (dann hätte die Maschine eine Restannahme der Kette ausgewählt; die
  gesetzte Lesart bliebe zu benennen).
- **trägt teilweise:** H572a erfüllt und in c eine einheitliche Bevorzugung, die aber allgemein ist (Kontrolle), oder nur H572b.
- **nur umbenannt:** nur H572a erfüllt und die einzige Auszeichnung von k = 4 ist „n = 4 Köpfe“.
- **widerlegt:** H572a nicht erfüllt, oder a erfüllt und weder b noch c zeigt irgendeine einheitliche Abhängigkeit von s oder k.
Erwartung (offen gesagt): „nur umbenannt“ oder „trägt teilweise (allgemein)“; Teil c ist nicht vorhersehbar.

## Vorwissen geprüft
- `drei_kopf_maschine_h309/` (H309, k533: drei Köpfe, Drehung allein = Z3-Schleife; H310, k534: Spirale mit Längenzellen und
  einfügender Naht rechnet wie ein unbegrenztes Band, Winkelzellen nicht, starre Köpfe stören; „Spirale nicht als Geometrie mit
  drei Köpfen gerechnet“ steht dort als Grenze).
- `band_ein_kopf_h563/` (H563, k832: k und s fallen bei einem Kopf heraus; Automat und Schwellenabhängigkeit).
- `band_rueckwaerts_h565/`, `viertelzelle_kern_ruhe_h567/`, `band_zwei_zahlen_h568/` (Ablesungen, Kontrollverfahren mit
  zufälligen Zielwerten; Viertelzelle = Wahl des Wörterbuchs; halbe Zelle = Monodromie).
- H551 (k820: Strang schließt nach 4 Umläufen, für alle k), H549 (kein Grund für k = 4), H550/H557 (Drehsinn relational, H540
  bleibt Bit), k793 (c irrational), k795 (k-Minimalität auf dem Blatt-Gitter).
- Zurückgestellte Ideen I1–I6: kein Auslöser trifft neu zu (I1 Blatt/Sektor ist durch H546/H550 behandelt).
Kein Vorbefund rechnet mehrere Köpfe auf der Spirale der Kette.

## Seed-Liste
Der Test könnte keinen Eintrag der Seed-Liste senken (6 Zahlen, 1 Bit, 8 Setzungen). Er zielt auf zwei Restannahmen der Wandkette
hinter Z1/S2: Auswahl k = 4 (Fenster) und Drehsinn H540 (Fenster). Neu gesetzt würden: Spirale = Folge der Ringe, Winkelabstand der
Köpfe, Kopfzahl n, der Automat. `Seed_Liste.md` wird nicht geändert.

## Frame und Versatz
Rechen-Frame: Wandeinheiten der Kette, Länge in Zellen (Ganghöhe π), Ringkoordinate. Die Köpfe sind Zähler mit Fenster, keine
Felder; nichts wird nach M, T oder P übersetzt. Das m_W-Fenster geht in kein Kriterium ein (β steht nur hinter „k = 4, s = +1“).
Invariant: c, die Periodizität in k; gesetzt und nicht übersetzt: der Automat.

## Werkzeuge
Python (sympy/mpmath für a und b, numpy für c), Wolfram als Gegenprobe für a und b. Qiskit nicht einschlägig. Kein HDL-Vergleich
(`RUN_TAPE` unberührt); der Automat ist ein eigener endlicher Ablauf und wird als gesetzt geführt. Speicher vor dem Lauf prüfen.
Fehlerhafte Läufe bleiben als `k845_out_laufN_fehlerhaft.txt` erhalten; Kriterien werden nicht nachträglich geändert.
