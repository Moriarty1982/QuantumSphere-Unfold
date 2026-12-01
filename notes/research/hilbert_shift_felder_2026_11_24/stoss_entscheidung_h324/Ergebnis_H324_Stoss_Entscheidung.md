# Ergebnis H324 (k551): Eine 50:50-Entscheidung des ersten Stoßes ist im Bestand zulässig und exakt symmetrisch; nichts im Bestand legt die Richtung fest, und gebunden wird nur das Vorzeichen von δ_CP

**Datum:** 2026-12-01. **Vorab:** `Vorab_H324_Stoss_Entscheidung.md` (Commit d3a5418, vor der Rechnung).
**Urteil: trägt teilweise** (K1 erfüllt, K2 und K3 nicht; so erwartet). **Überwiegend nicht blind:** Teil A, B1, B3, C·G·C = −G und die
Geradheit von SÂ standen fest. **Blind** waren das Bild von G unter der vollen Konjugation K und den Wörtern aus C, K, ψ (Teil C), alle
Registerzeilen im Spiegelzweig (Teil D) und die Zahlen in B2. OP1 bleibt offen, das Register bleibt unverändert.

Antwort auf die Frage des Autors („hast du geprüft …?“): Bisher nicht. Jetzt geprüft, mit diesem Ergebnis.

## Werkzeuge und Prüfungen
- `k551_test_h324.py` → `k551_out.txt` (Python: numpy, scipy, sympy; 𝕊 mit dem Produkt aus k253/k550; Registermodell `k525_modell.py`).
  Keine Warnungen.
- Qiskit 2.6.2 für den HC als Messung (Teil B4, Schaltung mit Hilfs-Qubit, Gewichte aus dem Zustandsvektor): Abweichung von ½ und von der
  Kraus-Formel höchstens 1,5·10⁻⁸ (der Wert entsteht bei m = 1 durch die Abrundung in artanh; sonst 10⁻¹⁶).
- `k551c_nachtrag_sb.py` → `k551c_out.txt` (Nachtrag nach der Hauptrechnung, nur für eine Zeile der Tabelle in Teil E: s_b allein umgeklappt).
- `k551b_gegenprobe.wl` → `k551b_out.txt` (Wolfram Language, exakt: Teil A, B und C symbolisch bzw. rational; Teil D mit eigener
  Mischungsrechnung, FindRoot mit 25 Stellen). Alle gemeinsamen Aussagen und Zahlen stimmen. Meldungen (Symbol::undefined2 für das freie
  Symbol A, General::messages) stehen in der Ausgabedatei; kein Wert ist betroffen.
- HDL-Vergleich nicht einschlägig (kein RUN_TAPE, kein endlicher Such- oder Guard-Ablauf).
- Grenzen: Der HC ist als Messung auf dem Dublett der zwei Drehsinne modelliert (wie H312); Teil C nutzt nur C, K, ψ, J und X_T; Teil D
  spiegelt das Registermodell k525 (Mischung, Massen, m_W, Ω_m), nicht den ganzen Companion.

## Antworten auf die drei Fragen

**1. Ist „50 % in beide Richtungen“ ein zulässiger Anfang?** Ja, in genau einer Fassung.
- Als **Überlagerung der Felder** (F1) nicht: ψ₊ + e^{iχ}ψ₋ hat für jede Phase χ und jede Stoßstärke die Ladung null. Es ist wieder eine
  Linie, also HS(0) (bei χ = 0 der Zustand vor dem Stoß, bei χ = π die Linie quer dazu). Eine Überlagerung beider Stöße ist kein Stoß.
- HS(0) selbst **ist** schon die Überlagerung beider Drehsinne zu gleichen Teilen (a = b, stehende Welle, Frame R; k253, H312).
- Als **Entscheidung** (F3): Ein HC längs der Laufrichtung gibt aus HS(0) für jede Stärke m exakt ½ : ½ (Wolfram symbolisch; Qiskit).
  Die beiden Ausgänge sind Zeitumkehr-Bilder voneinander. Das Gemisch (F2) ist dasselbe ohne Buchführung über den Ausgang.
- Die zwei Zweige sind von innen nicht zu unterscheiden: Alle 24 Betragszeilen des Registermodells stimmen im Zweig und im Spiegelzweig
  überein (größte relative Abweichung 1,4·10⁻¹⁴). Einzig δ_CP wechselt das Vorzeichen (101,51° ↔ 258,49°, sin δ_CP = ±0,97989).

**2. Was legt die Richtung danach fest?** Im Bestand nichts außer der Entscheidung selbst.
- **G legt sie nicht fest.** Die Zeitumkehr C ist ein Automorphismus mit C·G·C = −G, und C·ψ(−x₈) löst die Feldregel ψ′ = Gψ wieder
  (exakt). G ist unter der Zeitumkehr kovariant. Was G bricht, ist die volle Konjugation K (sie tauscht Links- und Rechtsmultiplikation):
  K·G·K = L(e₈) + ½R(e₈), weder G noch −G. Das Verhältnis Kern : Richtungen geht dabei von −3 : 1 nach +3 : 1. Über alle Wörter aus C, K, ψ
  bis Länge 3 gilt: Die Zahl der C bestimmt das Vorzeichen, die Zahl der K die Hand, ψ ändert nichts. **Hand und Zeitrichtung sind zwei
  getrennte Bits; G kennt nur die Hand.**
- **Keine Instabilität.** Bei festem Hub a + b ist E = A²ω²(1 + ε²)/2, also minimal bei ε = 0; für jedes Potential V(|ψ|²) geht die
  Tangentialgeschwindigkeit quadratisch ein, ohne ungeraden Term. Längs der Tiefe hat G rein imaginäre Eigenwerte (±3i/2, ±i/2): Drehung,
  kein Wachstum. HS(0) kippt nicht von selbst. Im üblichen Sinn ist das also **keine spontane Symmetriebrechung** (kein entartetes
  Minimum abseits des symmetrischen Zustands), sondern eine Anfangsbedingung oder der Ausgang einer Messung.
- **Die Entscheidung ist erst im Grenzfall endgültig.** Jeder HC-Ausgang wirkt auf z = (a² − b²)/(a² + b²) wie die Addition von
  Geschwindigkeiten, z ↦ (z ± m)/(1 ± m z), mit den Gewichten (1 ± m z)/2; z ist ein Martingal (exakt). Nach einem ersten Stoß bleibt
  deshalb das Gewicht des Gegenausgangs b²/(a² + b²) stehen: 10 % bei ε = ½, **7,80 % für M** (ε = β_sym). Das ist der Energieanteil der
  Gegenwelle aus H312. Simulation mit 20 000 Verläufen: 0,4982 / 0,8982 / 0,9219 gegen 0,5 / 0,9 / 0,9220 (alle unter einer
  Standardabweichung). Endgültig festgelegt ist die Richtung erst am Lichtpunkt P (b = 0).

**3. Folgt etwas Neues?** Wenig, und keine Setzung fällt.
- **SÂ:** unter der Zeitumkehr gerade. Der Spiegel ist in der Schreibweise des Modells (δ_e, s) ↦ (−δ_e, −s) und lässt alle Winkel fest
  (wie H268); das Umklappen von s allein ändert sie in beiden Zweigen gleich (|U_e1|² 0,6808 → 0,6490). Der Stoß legt SÂ nicht fest.
- **Hand von G:** unter der Zeitumkehr gerade (siehe 2.). Der Stoß legt sie nicht fest.
- **s = 0 (u² = 0):** Die Zeitumkehr lässt u² fest (H317 A1). Ein scharfer Ausgang gibt den einseitigen Kanal, aber mit exponentiellem
  Gesetz statt „Verhältnis = Tiefe“ (H312 C3). Kein Grund für s = 0.
- **Materie gegen Antimaterie:** Das Vorzeichen des Stoßes ist das Vorzeichen der Ladung Q = A²ωε. In der 50:50-Fassung ist „Materie
  oder Antimaterie“ der Ausgang der ersten Entscheidung, kein Ergebnis einer Dynamik. Das ist eine Lesart, keine Herleitung einer
  Asymmetrie innerhalb eines Zweigs.
- **Vorzeichen von δ_CP:** die einzige Registergröße, die am Stoß hängt. Das Register nennt deshalb zu Recht nur |δ_CP| = 101,5°.
  Offen und prüfbar ist das Produkt der zwei ungeraden Vorzeichen: Legt das Modell fest, welches Vorzeichen von δ_CP zum Zweig mit
  positiver Ladungsrichtung (unserer Materie) gehört? Das wäre eine Vorhersage (101,5° gegen 258,5°); dieser Test liefert sie nicht.

## Ergebnis nach Teilen

| Teil | Befund | Kriterium | Entscheidung |
|---|---|---|---|
| A1 | Überlagerung beider Stöße: Q = 0 für jedes χ und ε; \|a\|² = \|b\|² = A²(1 + ε² + (1 − ε²)cos χ)/2 | – | exakt, nicht blind |
| A2 | Q = A²ωε ungerade, E = A²ω²(1 + ε²)/2 gerade, Minimum bei ε = 0; allgemeines V: d²E/dv² = 1 | K2 | keine Instabilität |
| B1, B4 | Gewichte ½ : ½ für jedes m (Rest 2·10⁻¹⁶; Wolfram exakt; Qiskit); Ausgänge sind Zeitumkehr-Bilder; ε = tanh(½ artanh m) | K1 | **erfüllt** |
| B2 | m = 2ε/(1 + ε²). ε = ½: m = ⅘, Kraus-Gewichte 9 : 1, Rest-Kohärenz ⅗, Rapidität von z = ln 3. ε = β_sym: m = 0,8440405, Rest-Kohärenz 0,5362794 = 1/γ_L (exakt), Gegengewicht 0,077980 | Bericht | Zahlen blind; Umrechnung |
| B3 | z ↦ (z ± m)/(1 ± m z), Martingal exakt; Anteil der Enden bei + gleich dem Born-Gewicht (−0,5σ, −0,9σ, −0,1σ) | – | nicht blind |
| C | C: G ↦ −G, D_θ ↦ D_−θ, Feldregel kovariant mit x₈ ↦ −x₈ (Rest 0). K: G ↦ L(e₈) + ½R(e₈) (Hand, −3 : 1 ↦ +3 : 1), D_θ ↦ −R(u_θ). ψ und J lassen G fest. 39 Wörter: Vorzeichen = Zahl der C, Hand = Zahl der K | K2 | **nicht erfüllt** (kein Bruch der Zeitrichtung); Liste blind |
| D | 24 Betragszeilen gleich (≤ 1,4·10⁻¹⁴); δ_CP ↦ 360° − δ_CP; SÂ gerade; Wolfram: gleiche Winkel, sin δ_CP = ±0,97988767 | K1, K3 | K1 **erfüllt**; blind |
| E | siehe Tabelle der Zweier-Wahlen unten | K3 | **nicht erfüllt** |

### Die Zweier-Wahlen des Bestands unter der Zeitumkehr (Teil E)

| Wahl | unter Zeitumkehr | an den Stoß gebunden? | Status danach |
|---|---|---|---|
| Drehsinn u = ±i, Vorzeichen von Q (k253) | ungerade | ist der Stoß | gesetzt bzw. Ausgang der Entscheidung |
| Vorzeichen von δ_CP | ungerade | ja (Teil D) | folgt dem Stoß; absolutes Vorzeichen offen |
| SÂ = s · sign(δ_e), Lage „keine Gerade“ (H272, H295) | gerade | nein | gesetzt, unverändert |
| Hand von G (Links- gegen Rechtsmultiplikation, H267) | gerade (ungerade unter K) | nein | gesetzt, unverändert |
| s_b (Vorzeichen in N̂, H173, H265) | N̂ bleibt reell; Umklappen von s_b allein ist im vollen Modell kein Spiegel (Winkel ändern sich, Nachtrag k551c) | nein | gesetzt, unverändert |
| Frame-Tausch J, Kompensator ½(1 + J), g = ½ + J | gerade (C·J·C = J) | nein | Postulat, unverändert |
| u² = 0 an der Wand zu M | gerade (u² fest) | nein | gesetzt (Alternativlesart), unverändert |

## Urteil nach den festen Kriterien
- **K1 erfüllt.** Gewichte exakt ½, Ausgänge sind Zeitumkehr-Bilder, alle Betragszeilen gleich.
- **K2 nicht erfüllt.** G und D_θ sind unter der Zeitumkehr kovariant, und HS(0) ist stabil. Der Bestand zeichnet keine Richtung aus.
- **K3 nicht erfüllt.** Keine gesetzte Wahl wird an den Stoß gebunden; es folgt keine Zahl.
- **trägt teilweise.**

## Was davon Fortschritt ist und was nur ein Name
- **Fortschritt (blind):** Hand und Zeitrichtung sind im Bestand zwei getrennte Bits. G bricht nur die Hand (K), nicht die Zeitumkehr (C).
  Die Hoffnung, das linkshändige G könne die Stoßrichtung auswählen, ist damit für den Bestand erledigt.
- **Fortschritt (blind):** Die zwei Zweige sind im Registermodell exakt entartet bis auf das Vorzeichen von δ_CP. Die Zeile |δ_CP| im
  Register hat damit eine Begründung für den Betrag.
- **Umrechnung, kein Befund:** Der Zustand von M aus H312 (b = 1/γ_L) ist genau der Zustand nach einem HC-Ausgang der Stärke
  m = 2β/(1 + β²) = 0,8440 aus R; dieselbe Zahl ist in H319 die Relativgeschwindigkeit der Frames +β und −β. Der erste Stoß ½ als
  Achsenverhältnis entspricht m = ⅘ (Dreieck 3 : 4 : 5, Rapidität ln 3). Keine dieser Zahlen ist im Bestand als Stärke eines HC ausgezeichnet.
- **Nur ein Name:** „Der Drehsinn ist gesetzt“ (k253) heißt jetzt „der Drehsinn ist der Ausgang der ersten Entscheidung, mit ½ : ½“.

## Hergeleitet, gesetzt, nachträglich

| Größe | Status |
|---|---|
| Überlagerung beider Stöße = HS(0); HS(0) = gleiche Überlagerung beider Drehsinne | **hergeleitet** (exakt, nicht blind) |
| HC längs der Laufrichtung gibt aus HS(0) exakt ½ : ½ für jede Stärke; Ausgänge als Geschwindigkeitsaddition; Martingal | **hergeleitet** (exakt, nicht blind) |
| G unter Zeitumkehr kovariant, unter K gebrochen; Hand und Zeitrichtung getrennt | **hergeleitet** (exakt; Liste blind) |
| Registerzeilen im Spiegelzweig gleich, δ_CP ↦ −δ_CP, SÂ gerade | **hergeleitet** (blind für die Zeilen; SÂ nicht blind) |
| HS(0) stabil gegen den Stoß (kein ungerader Term, kein Wachstum) | **hergeleitet** (nicht blind) |
| Dass am Anfang ein HC längs der Laufrichtung steht, und mit welcher Stärke | **gesetzt** (neu, Idee des Autors; Lesart) |
| Stärke des ersten Stoßes (½ bzw. β_sym) | **gesetzt** (unverändert) |
| m = ⅘, 3 : 4 : 5, ln 3; 0,8440 = Relativgeschwindigkeit aus H319 | **nachträglich** |

## Bilanz der Setzung (Regel in AGENTS.md; Fortschreibung H317, H318, H322)
- **Gesetzt war:** der Drehsinn (k253) und, in der Alternativlesart, u² = 0, die Rapidität von G, die Spiegel-Lesart, der Stoß ½.
- **Hergeleitet ist jetzt:** dass der Drehsinn als 50:50-Ausgang widerspruchsfrei ist und dass er mit keiner anderen gesetzten Wahl
  zusammenhängt außer dem Vorzeichen von δ_CP.
- **Die offene Wahl ist gewandert** von „Drehsinn gesetzt“ zu „am Anfang steht eine Entscheidung (HC) mit einer Stärke“. Die Zahl der
  gesetzten Stücke sinkt nicht; für u² = 0 und ½ ln 3 ändert sich nichts.
- **Ist das Ziel selbst gesetzt?** Für OP1 ja, unverändert (½ ln 3 nachträglich). **Entsteht die Frage nur in einer gewählten Zerlegung?**
  Ja: Sie braucht die Lesart „HC als Messung auf dem Dublett der Drehsinne“.

## Festschreibung (unverändert, kein Nachjustieren)
Zählpostulat β = 0,5494056, m_W = 80,3615 GeV (Register). Alternativlesart β = ½ ln 3, m_W = 80,3572 GeV. |δ_CP| = 101,5° (Register).
Keine Änderung am Register, keine neue Vorhersage.

## Weggabel für den Autor
1. **Strang angehalten lassen** (Empfehlung für OP1): Die 50:50-Fassung ist zulässig, bringt für u² = 0 und β aber nichts.
2. **Vorzeichen von δ_CP gegen die Ladungsrichtung prüfen** (einziger neuer, prüfbarer Punkt; gehört zu OP4): Legt die Feldgleichung fest,
   welches Vorzeichen von δ_CP zum Zweig unserer Materie gehört? Dazu braucht es ein Wörterbuch „Vorzeichen von Q ↔ Teilchen gegen
   Antiteilchen in der PMNS-Konvention“. Neuer Test mit eigener Vorab-Notiz; würde 101,5° von 258,5° trennen.
3. **Übergang HS(0) → HS(1) dynamisch machen** (offener Punkt aus k253, Drei-Mulden-Modell k248): prüfen, ob ein nichtlineares Modell des
   Bestands doch ein entartetes Minimum abseits von ε = 0 hat. Hier nicht gerechnet; der lineare Bestand hat keines.

## Nummern
H324, k551, k551b, k551c. Nächste freie Nummern: H325, k552 (k546 bis k549 liegen beim Thread zu den β_sym-Grenzfällen; vor Vergabe gegen `main`
und offene Zweige prüfen).
