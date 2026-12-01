# Ergebnis H319 (k543): c ist in jedem Frame gleich; β_sym → 0 ist die Welt mit nur Spin ½, β_sym → 1 bricht schon bei 0,922; ein Gesetz, das M bei 0,549 hält, lässt sich bauen, sein Gewicht ist aber β in anderer Schreibweise

**Datum:** 2026-12-01. **Vorab:** `Vorab_H319_Beta_Grenzfaelle.md` (Commit 04e95fd, vor der Rechnung; Nachtrag Teil E Commit c820d76, vor dem
Lauf k543c). **Urteil: trägt teilweise** (K1: „c anders in R“ widerlegt; K2 trägt; K3 trägt teilweise; KE nicht erfüllt, geht nicht ins Urteil ein).
**Überwiegend nicht blind:** Teil A, die Grenzwerte in B, Teil D und Teil E2 standen vor der Rechnung fest. **Blind** waren die Zahlen in B
(Ränder, m_τ), Teil C und die Zahlen in E1. OP1 bleibt offen, das Register bleibt beim Zählpostulat.

## Werkzeuge und Prüfungen
- `k543_test_h319.py` → `k543_out.txt` (Python: sympy für A und D, numpy/scipy für B und die Flüsse, mpmath 30 Stellen für C).
- `k543c_mode_faktor_i.py` → `k543c_out.txt` (Nachtrag Teil E).
- `k543b_gegenprobe.wl` → `k543b_out.txt` (Wolfram Language, unabhängig: A, D, E2 symbolisch; B, C, E1 numerisch mit eigener Lösung von H102
  und eigener Zählsumme). Alle gemeinsamen Zahlen stimmen. Meldungen (Symbol::undefined2, FindRoot::precw, General::messages) stehen in der
  Ausgabedatei; kein Wert ist betroffen.
- Wahl der Werkzeuge: Wolfram für die Möbius-Identitäten und die geschlossene Lösung des Flusses, Python für die Abtastung in β. Qiskit und
  HDL-Vergleich nicht einschlägig (keine Schaltung, kein endlicher Such- oder Guard-Ablauf).
- **Kontrollen:** m_W 80,3615 GeV, Ω_m 0,30185, m_τ 1777,134 MeV und γ_L = 1,8646998 kommen heraus. **Eine Kontrolle verfehlt die vorab
  gesetzte Schranke:** sin²θ₁₂ = 0,30868 gegen 0,30862 im Register. Der Grund ist bekannt (k525: die Registerzeile H9 ist mit β aus gerundeten
  Eingaben gedruckt); die Schranke in der Vorab-Notiz war für diese Zeile falsch gewählt. Kein Befund hängt daran.
- Offengelegt: Nach dem ersten Lauf von k543 wurden drei inhaltsleere Ausgabezeilen in Teil A gestrichen (Schreibfehler im Skript); keine
  Zahl hat sich geändert. Teil E kam als datierter Nachtrag dazu, nachdem k543 gelaufen war.
- Grenzen: Der β-Block ist mit seinen gesetzten Lesarten gerechnet (H9, H96, H15, H102). Die Flüsse in D leben auf der Höhenlinie aus r70
  mit der Lesart „Frame = Höhe“ (H285). Teil E benutzt die Normierung aus H317 (Kern der Norm 1) und die Zuordnung aus H318.

## Antworten auf die Fragen des Autors
**1. Gilt c nur für uns im Materie-Frame?** Nein. Im Modell ist der Lichtpunkt P (t = 1) unter jedem Wechsel des Beobachters fest: unter jedem
Schub (symbolisch exakt, numerischer Rest 0) und unter dem Tausch J. In der Karte von M liegt R bei −β, P bei 1, T am Gegenpol; in der Karte
von T liegt P wieder bei 1. Von jedem Frame aus ist der Lichtpunkt unendlich weit weg in der Rapidität. Das ist die Bemerkung „Why c is
constant“ des Hauptkorpus, hier auf der Höhenlinie nachgerechnet. Was sich zwischen R und M ändert, ist nicht c, sondern
- die Zählgröße: γ_string = 0,127384 in R, γ_M = γ_L·γ_string = 0,237533 bei uns (`thm:frame-offset`);
- das Verhältnis der Feldanteile: R sieht ein reines E-Feld, M sieht |B|/|E| = β (H296).

Nur die Dualitätsdrehung verschiebt den Lichtpunkt (t = 1 ↦ tan(45° + α)). Sie ist nach H297 kein Wechsel des Beobachters, sondern eine
Wahl des Dualitätsrahmens.

**2. Bewegen wir uns dauerhaft mit 0,54 c gegen den Ruheframe?** In der Lesart des Bestands ja: β_sym = 0,5494 ist die Geschwindigkeit von M
gegen R (r66, H296). Zwei Frames mit +β und −β haben gegeneinander 2β/(1+β²) = 0,8440 c und den Lorentzfaktor γ_L = 1,8647. Das ist die
0,844 aus `thm:frame-offset`.

**3. Was geschieht bei β_sym → 0?** M fällt auf R. Das ist genau die Welt, in der nur der kleinste Spin zählt: Die Zählregel mit k_max = 1
(j = ½) gibt exakt γ_L = 1, also β = 0. Dann ist θ_W = 45°, m_W = m_Z/√2 = 64,48 GeV, Ω_m = 0, sin²θ₁₂ = 0, die Maske ist aus, und H102 gäbe
m_τ = 1541,4 MeV. Der Zustand ist rein (|b| = 1), das Feld rein elektrisch. Unsere Geschwindigkeit entsteht Spin für Spin:

| Spins bis | γ_L | β | m_W [GeV] | Ω_m |
|---|---|---|---|---|
| j = ½ | 1 | 0 | 64,480 | 0 |
| j = 1 | 1,584063 | 0,475421 | 77,109 | 0,2260 |
| j = 3/2 | 1,753523 | 0,523123 | 79,213 | 0,2737 |
| j = 2 | 1,816788 | 0,538490 | 79,886 | 0,2900 |
| j = 5/2 | 1,843159 | 0,544571 | 80,151 | 0,2966 |
| j = 5 | 1,864219 | 0,549299 | 80,357 | 0,3017 |
| j = 10 | 1,864699 | 0,5494056 | 80,3615 | 0,30185 |
| alle | 1,8646998 | 0,5494056 | 80,3615 | 0,30185 |

Schon Spin 1 liefert 87 % von β_sym; ab j = 10 steht der Wert auf acht Stellen (blind).

**4. Was geschieht bei β_sym → c?** M und T fallen beide auf den Lichtpunkt, der Zustand wird maximal gemischt (|b| = 1/γ_L → 0), das Feld ein
Nullfeld (E² : B² → 1 : 1), θ_W → 0, m_W → m_Z, Ω_m → 1. Der β-Block hält das nicht bis zum Ende durch (blind):
- bei β = 0,921941 (γ_M = π/2) wird θ_e = 0, zwei Leptonmassen werden gleich, und auf dem Ast des Registers läuft m_τ gegen unendlich
  (m_τ = 20,9 GeV schon bei β = 0,9);
- bei β = cos θ₁₃ = 0,988863 wird sin²θ₁₂ > 1.

Für das Zählpostulat gibt es keinen Weg dorthin: γ_L → ∞ verlangte ein unbegrenztes Gewicht je Spin.

**5. Kommen wir deshalb nicht heraus, weil wir stetig beschleunigen oder bremsen?** Das Bild lässt sich im Modell genau fassen, aber es
erklärt den Wert nicht. Auf der Höhenlinie gibt es drei Erzeuger: Drehung V_i, Schub V_k, Dehnung V_j (H285). Unter dem Frame-Tausch J ist
der Schub gerade, Drehung und Dehnung sind ungerade (exakt).
- Reiner Schub (stetiges Beschleunigen im E-Feld von R): fest sind nur ±1. M bleibt nicht stehen, alles läuft zum Lichtpunkt.
- Dehnung (Frame-Leiter aus H276): fest sind R und der Gegenpol, R stößt ab.
- Null-Fluss (H276): kein fester Punkt außer dem Gegenpol.
- **Jeder J-ungerade Fluss a·V_i + c·V_j hat zwei feste Punkte mit Produkt 1**, also ein Paar (t*, 1/t*), das J vertauscht: einen
  Anziehungspunkt und sein Dual als Abstoßungspunkt. Mit c/a = −(1+β²)/(2β) = −1/0,8440 = −1,184777 sind das genau M und T. Der Fluss läuft
  dann von R, von P und von knapp unter T nach M (t(60) = 0,5494056410), von jenseits T über den Gegenpol und die negative Seite ebenfalls
  nach M (folgt aus den zwei festen Punkten auf dem Kreis; numerisch ist dort nur der Anfang gezeigt). Rate der Annäherung: (1/β − β)/2 = 1/sinh 2ε = 0,635372 je Einheit der Tiefe. In diesem Bild ist M der Ort, an dem Beschleunigen
  und Bremsen sich aufheben, und wer daneben liegt, wird zurückgeführt.
- Mit Schub statt Dehnung (c = 0) ist M fest für Schub : Drehung = −γ_L : 1; der zweite feste Punkt ist dann −β, nicht T.
- Die Feder aus `thm:spring` ist im Gleichgewicht für jedes β; sie hält eine Lage, legt sie aber nicht fest. Die Zählsumme ist eine
  Gleichung (S(γ) fällt monoton durch 1), kein Fluss.

Das Gewicht 1/v mit v = tanh 2ε = √(1 − 1/γ_L²) ist β in anderer Schreibweise. Der Bestand enthält keinen J-ungeraden Fluss mit diesem
Gewicht. Nach der Bilanz-Regel ist das eine Umbenennung, kein Grund.

**6. Lichtartige Mode und der Faktor i (Hinweis aus H318, Auftrag des Autors von 12:39 MEZ).**
- **Die lichtartige Mode ist nicht der Grenzfall β_sym → 1.** In der Lesart aus H317/H318 ist q² = cos 2κ = (1 − v_m²)/(1 + v_m²) mit der
  Geschwindigkeit v_m = k/ω der Mode, und β = ρ(p₀; q²) bei der Tiefe p₀ = ½ ln 3. Über alle Moden überstreicht β nur das Stück von
  tanh p₀ = ½ (ruhende Mode, v_m = 0; der Stoß selbst) über p₀ = 0,549306 (v_m = 1) bis tan p₀ = 0,612151 (v_m → ∞). Weder 0 noch 1 ist über
  die Mode erreichbar. Die Grenzfälle hängen an der Tiefe: Bei lichtartiger Mode ist β = Tiefe = artanh(Stoß), also β = 0 beim Stoß 0 und
  β = 1 beim Stoß tanh 1 = 0,7616; größere Stöße legten M jenseits des Lichtpunkts. Der Unterschied zwischen ½ und 0,5493 ist in dieser
  Sprache der Unterschied zwischen ruhender und lichtartiger Mode.
- **Wie lichtartig muss die Mode sein?** Das Fenster von m_W verlangt v_m ∈ [0,995805; 1,008678] (blind). Das Zählpostulat entspräche
  v_m = 1,001802, einer leicht raumartigen Mode.
- **Der Faktor i ist verortet.** Mit t = Koeffizient der Einheit : Koeffizient der 1 hat der Koide-Kern t = ±1 und die Lichtpolarisation
  t = ∓i. Das sind genau die festen Punkte der zwei Gruppen: ±1 für Schub und J, ±i für Dualitätsdrehung und Tachyon-Abbildung (z ↦ iz, auf
  der Höhe t ↦ −1/t). Die Abbildung S: t ↦ it macht aus dem Schub die Drehung (Rest 0), aus J die Tachyon-Abbildung und umgekehrt, und sie
  vertauscht die zwei Paare fester Punkte. Dazu gilt cos 2κ = Höhe h des Kerns (Rest 0): u² = n²·cos 2κ aus H317 heißt „u² = n² mal Höhe des
  Kerns“, und der Koide-Kern liegt mit h = 0 **auf dem Lichtpunkt der Höhenlinie**. Das passt zum Bestand: K = ⅔ ist dort der feste Punkt
  θ = π/4 des Tauschs J (r63.2, r63.7), und P ist der feste Punkt von J. Der Schub erreicht t = 1 erst bei unendlicher Rapidität, die
  Drehung bei 45°.
- In Normen: Der Koide-Kern hat die Norm 1 und sein Quadrat ist e (Achteldrehung); 1 ∓ i·e₈ hat die Norm 0 und (1 ∓ i·e₈)/2 ist ein
  Projektor. Mit j = i·e₈ (j² = +1) ist 1 ∓ i·e₈ = 1 ∓ j: Das ist die Spiegel-Lesart aus H318.
- **KE nicht erfüllt.** Der Bestand hält J und die Tachyon-Abbildung ausdrücklich auseinander (r51, r81) und führt S nicht als Symmetrie
  (H317 A4: für das ganze Modell gilt der Tausch nicht). Der Faktor i ist damit kein unabhängiges Rätsel mehr, sondern die Frage, ob der
  feste Punkt von J (Koide, Lichtpunkt) und der feste Punkt der Tachyon-Abbildung (Lichtpolarisation) gleichgesetzt werden dürfen. Gesetzt
  bleibt er.

## Ergebnis nach Teilen

| Teil | Befund | Kriterium | Entscheidung |
|---|---|---|---|
| A | t = ±1 fest unter jedem Schub und unter J; Karten von R, M, T zeigen P bei 1. Dualitätsdrehung verschiebt P (Konvention). | K1 | „c anders in R oder T“ **widerlegt** (nicht blind) |
| B | β → 0: Ω_m = 0, sin²θ₁₂ = 0, θ_W = 45°, m_τ(H102) = 1541,4 MeV. β → 1: Ränder bei 0,921941 (θ_e = 0, m_τ → ∞) und 0,988863 (sin²θ₁₂ = 1). | K2 | **trägt** (Grenzwerte nicht blind, Ränder blind) |
| B | 2σ-Bereiche in β: m_W [0,549074; 0,549784], m_τ über H102 [0,549126; 0,549388], Ω_m [0,5294; 0,5610], θ₁₂ [0,5333; 0,5562]. Das Zählpostulat liegt im m_τ-Bereich nicht (bekannt: +2,3σ, k527), ½ ln 3 liegt in allen (bekannt). | Bericht | deckt sich mit k527/k532 |
| C | k_max = 1 gibt β = 0 exakt; Tabelle oben. | Bericht | blind |
| D | J-ungerade Flüsse halten ein J-Paar fest; M und T für c/a = −1/v, v = 0,8440405; M zieht an (Rate 0,635372). Bestand: kein Fluss mit diesem Gewicht; Feder hält jede Lage. | K3 | **trägt teilweise** (nicht blind) |
| E1 | β ∈ [½; 0,6122] über alle Moden bei Tiefe p₀; Fenster v_m ∈ [0,9958; 1,0087]. | Bericht | Zahlen blind |
| E2 | S: t ↦ it tauscht Schub ↔ Drehung, J ↔ Tachyon-Abbildung, feste Punkte ±1 ↔ ±i; cos 2κ = Höhe des Kerns. | KE | **nicht erfüllt** (verortet, gesetzt) |

Gesamturteil nach der Vorab-Regel: K2 trägt und K3 trägt teilweise, also **trägt teilweise**.

## Hergeleitet, gesetzt, nachträglich

| Größe | Status |
|---|---|
| Lichtpunkt fest unter Schub und J; c in R, M, T gleich | **hergeleitet** (exakt; nicht blind; steht sinngemäß im Hauptkorpus) |
| β = 0 ⇔ nur Spin ½ in der Zählregel; β(k_max) | **hergeleitet** aus dem Zählpostulat (Zahlen blind) |
| Ränder 0,921941 und 0,988863 | gerechnet (blind); hängen an den gesetzten Lesarten H102 und H9 |
| J-ungerade Flüsse haben ein J-Paar fester Punkte; M zieht an, T stößt ab | **hergeleitet** (exakt; nicht blind) |
| Gewicht c/a = −1/v des Flusses, der M hält | **gesetzt** (β in anderer Schreibweise; kein solcher Fluss im Bestand) |
| β ∈ [½; tan p₀] über alle Moden; Fenster in v_m | gerechnet in der Lesart H317/H318 (blind) |
| S tauscht J und Tachyon-Abbildung; Koide-Kern auf dem Lichtpunkt der Höhenlinie | **hergeleitet** (exakt; nicht blind); die Zuordnung Kern-Ebene ↔ Höhenlinie ist die aus r63 |
| Faktor i zwischen Koide-Kern und Lichtpolarisation | **gesetzt** (unverändert seit H317/H318) |
| Zählpostulat, H9, H96, H15, H102, Tiefe ½ ln 3 | **gesetzt** (unverändert) |

## Bilanz der Setzungen (Regel in AGENTS.md; Fortschreibung H311 bis H318)
- **Gesetzt war:** der Wert von β_sym (Zählpostulat im Register; ½ ln 3 mit u² = 0 als Alternativlesart), dazu in H317/H318 „die speisende
  Mode ist lichtartig“ und der Faktor i.
- **Hergeleitet ist jetzt:** dass c nicht vom Frame abhängt; was die zwei Grenzfälle bedeuten (nur Spin ½ bzw. Zusammenbruch ab 0,922);
  dass ein Halte-Gesetz die Form „J-ungerader Fluss“ haben muss, wenn es M und T als Paar halten soll; dass die lichtartige Mode und der
  Grenzfall β_sym → 1 zwei verschiedene Dinge sind; dass der Faktor i die Verwechslung von J mit der Tachyon-Abbildung ist.
- **Die offene Wahl ist gewandert:** für das Halten von „warum 0,5494“ zu „warum Dehnung : Drehung = 1/0,8440“. Das ist eine Umbenennung
  und zählt nicht. Für u² = 0 gilt weiter die Kette aus H318 („warum trägt die Mode keinen Impuls in die Tiefe“); sie heißt jetzt auch
  „warum v_m = 1 auf ein halbes Prozent“. Auch das ist ein Name.
- **Ist das Ziel selbst gesetzt?** Ja: β_sym ist Postulat, ½ ln 3 nachträglich.
- **Entsteht die Frage nur in einer gewählten Zerlegung?** Die Frage nach c: ja. Sie entsteht, wenn man β_sym als gewöhnliche Geschwindigkeit
  liest und P als etwas, das mitbewegt werden könnte; auf der Höhenlinie ist P der feste Punkt der Beobachterwechsel.
- **Neu und kein Name:** die Zerlegung von β_sym nach Spins (Teil C). Sie sagt, was „β fällt auf 0“ physikalisch wäre.

## Festschreibung (unverändert, kein Nachjustieren)
Zählpostulat β = 0,5494056, m_W = 80,3615 GeV (Register). Lorentz-Lesart β = ½ ln 3, m_W = 80,3572 GeV (Alternativlesart). Keine Änderung
am Register, keine neue Vorhersage.

## Weggabel für den Autor
1. **Strang „Grund für β_sym“ angehalten lassen (Empfehlung)** und H319 als Klärung ablegen: c ist frame-fest, die Grenzfälle sind typisiert,
   das Halte-Gesetz hätte die Form eines J-ungeraden Flusses.
2. **Ein Folgetest zum Halte-Gesetz:** in der Feldgleichung D_θ (H247, H318) nach einem J-ungeraden Tiefen-Erzeuger suchen (Drehung plus
   Dehnung) und prüfen, ob sein Gewicht aus dem Bestand folgt. Fällt das Gewicht frei aus, ist der Strang wieder angehalten.
3. **Zählregel Spin für Spin weiterlesen:** ob die Folge β(j_max) eine Lesart als Leiter der Frames oder der HS-Stufen hat (Erkundung).

## Nummern
H319, k543, k543b, k543c. Nächste freie Nummern: H320, k544 (vor Vergabe gegen `main` und offene Zweige prüfen).
