# Ergebnis H495 · Keine bekannte Korrektur erklärt den Abstand der Lepton-Phase zu 2/9

Datum 06.12.2026. Vorab `Vorab_H495.md` (Commit de938d4, vor der Rechnung, unverändert). Rechnung `k726_abstand_zwei_neuntel_h495.py` mit Ausgabe
`k726_out.txt` (Python, mpmath mit 40 Stellen, numpy und scipy für das volle Modell), Gegenprobe `k726b_gegenprobe.wl` mit Ausgabe `k726b_out.txt`
(Wolfram Language über den Wolfram-Evaluator, Ausgabe von Hand übertragen), Fundstellen `k726_fundstellen.md`. Hypothese, Kriterien, Vorwissen und
Urteil: Fable. Rechnung, Gegenprobe, Fundstellen und Notizen: Sonnet-Subagent.

## Urteil: widerlegt
Nach der Vorab-Regel: Kein Kandidat ohne freien Parameter hat richtiges Vorzeichen und passende Größe. C1 und C2 (Massen m_i(m_i)) haben das falsche
Vorzeichen (−1,94·10⁻⁵ und −1,08·10⁻⁵ gegen nötig +9,83·10⁻⁶). C3 (gemeinsame Skala) hat das richtige Vorzeichen, ist aber etwa 1900-mal zu groß
(je nach Variante das 1887- bis 2048-fache; passt zu H154). C4 (Störung P bei ρ = 1, δ = 2/9) verfehlt die Massen um 2 bis 14 Prozent (m_μ/m_e: +2,05,
+13,63 und +10,81 Prozent in den drei Klassen). In C5 wird ρ = 1 für keine Stärke t erreicht: ρ(t) − 1 ist auf [0, 1] überall negativ, also gibt es kein
gemeinsames t*.

Offen dazugesagt: Für δ allein gibt es in zwei Klassen ein t* (0,03925 und 0,04565). Dort liegt ρ − 1 bei −4,4·10⁻⁶ beziehungsweise −4,8·10⁻⁶, also
innerhalb der Unsicherheit aus m_τ (7,6·10⁻⁶). Das Kriterium „zugleich“ lässt sich mit der heutigen Genauigkeit von m_τ aber nicht schärfer entscheiden
als bei t = 0, wo (1, 2/9) ebenfalls innerhalb 0,42σ liegt. t* ist rückwärts bestimmt und wandert mit m_τ (bei m_τ − 0,09 MeV und m_τ + 0,09 MeV
liegen die Werte anders, siehe K3); es zählt nicht.

## Befunde
Kontrolle K0 bestanden (Python und Wolfram gleich): δ* = 0,2222220471, δ* − 2/9 = −1,751·10⁻⁷ (−442,0σ); bei (ρ, δ) = (1, 2/9) ist
m_μ/m_e = 206,770316 (442,02σ, relativ +9,834·10⁻⁶), Sollwert Δ_soll = 9,83358·10⁻⁶; das volle Modell mit P gibt ρ = 0,9993004 und δ_e = 132,6377°
(H429 bestätigt).

| Teil | Befund | Status |
|---|---|---|
| K0 | Polmassen: δ* − 2/9 = −1,751·10⁻⁷ (−442σ); (1, 2/9) gibt m_μ/m_e = 206,770316 (relativ +9,834·10⁻⁶), m_τ/m_μ = 16,818047 (relativ +2,11·10⁻⁵), m_τ = 1776,9675 MeV (0,42σ). Freier Fit der Brannen-Form ohne P: ρ₀ = 0,9999966951 ± 7,6·10⁻⁶ (ρ₀ − 1 = −3,3·10⁻⁶), δ₀ = 0,2222247619 ± 6,3·10⁻⁶ (δ₀ − 2/9 = +2,5·10⁻⁶), beide innerhalb der Unsicherheit aus m_τ. Drei Lesarten bei festem m_e, m_μ: K = ⅔ gibt m_τ = 1776,9690 MeV (0,43σ), δ = 2/9 gibt 1776,9665 MeV (0,41σ, K − ⅔ = −1,42·10⁻⁷), beide gibt 1776,9675 MeV (0,42σ). | gerechnet, Wolfram gleich |
| K1, C1 | m_i(m_i) = M_i(1 − α/π), Leptonschleifen: Änderung von m_μ/m_e −1,937·10⁻⁵ (Verhältnis zu Δ_soll −1,97; mit α_eff −1,633·10⁻⁵, −1,66; mit grober Hadronen-Näherung −1,959·10⁻⁵, −1,99); m_τ/m_μ −2,087·10⁻⁵; δ* − 2/9 = −5,20·10⁻⁷ statt −1,75·10⁻⁷. Falsches Vorzeichen. | gerechnet, Wolfram gleich |
| K1, C2 | Zwei Schleifen (QED, n = 1, 2, 3): Änderung von m_μ/m_e −1,079·10⁻⁵ (Verhältnis −1,098); m_τ/m_μ −1,198·10⁻⁵; δ* − 2/9 = −3,67·10⁻⁷. Falsches Vorzeichen; der Betrag liegt etwa 10 Prozent über dem Sollwert. | gerechnet, Wolfram gleich; Formel nicht am Original geprüft |
| K1, C3 | Gemeinsame Skala (μ = m_e, m_μ, m_τ, M_Z), eine Schleife: Änderung von m_μ/m_e +1,88·10⁻² (Verhältnis zu Δ_soll 1915 bei Polmassen als Start, über alle Varianten 1887 bis 2048); m_τ/m_μ +1,00·10⁻²; Fit ρ − 1 = +1,74·10⁻³, K − ⅔ = +1,16·10⁻³ (H154: 1,2·10⁻³); m_τ weicht um etwa 190 bis 200σ ab. Richtiges Vorzeichen, die Nähe zu 2/9 geht ganz verloren. | gerechnet, Wolfram gleich |
| K2, C4 mit P | (a) ρ = 1, δ = 2/9 fest: m_μ/m_e = 211,0031 (+2,05 Prozent), m_τ = 1782,058 MeV (+57σ) in der Klasse 2/9; in den Klassen 2/9 + 120° und 2/9 + 240° m_μ/m_e = 234,9507 (+13,63 Prozent) und 229,1122 (+10,81 Prozent). (b) ρ = 1, δ frei: m_τ = 1785,209 MeV (+92σ). (c) δ = 2/9 fest, ρ frei: ρ − 1 = −4,371·10⁻⁴, m_τ = 1780,031 MeV (+34σ). (d) beide frei: ρ = 0,9993004 (ρ − 1 = −6,996·10⁻⁴), δ − δ_t = +2,157·10⁻⁴ rad (Klasse 2/9), −1,652·10⁻³ rad (Klasse +120°), −1,222·10⁻³ rad (Klasse +240°). s = +1 und s = −1 geben dieselben Massen. | gerechnet, Wolfram gleich für (a) und (d) |
| K2, ohne P | (a) m_μ/m_e = 206,7703160 (+442,0σ), m_τ = 1776,9675 MeV; (b) δ − 2/9 = −1,751·10⁻⁷, m_τ = 1776,9690 MeV; (c) ρ − 1 = −2,13·10⁻⁷, m_τ = 1776,9665 MeV; (d) ρ − 1 = −3,305·10⁻⁶, δ − 2/9 = +2,540·10⁻⁶. | gerechnet |
| K3, C5 | ρ(t) − 1 fällt von −3,305·10⁻⁶ (t = 0) auf −6,996·10⁻⁴ (t = 1), ohne Vorzeichenwechsel: kein t**, bei dem ρ = 1 gilt. δ(t) − δ_t: Klasse 2/9 kein t* (Werte wachsen bis +2,157·10⁻⁴ rad); Klasse +120° t* = 0,03925 mit ρ − 1 = −4,377·10⁻⁶; Klasse +240° t* = 0,04565 mit ρ − 1 = −4,755·10⁻⁶. Kein gemeinsames t*. Bei m_τ = 1777,02 MeV hat ρ ein t** = 0,0787 und δ in der Klasse 2/9 ein t* = 0,1321, also ebenfalls keine Übereinstimmung; bei m_τ = 1776,84 MeV hat ρ keinen Wechsel. | gerechnet |
| K4 | Z2 und Z3 stehen im Bestand an der ungestörten Form: `phi_from_masses` (k525_modell.py) löst φ bei festem K = ⅔ (ρ = 1) aus m_e/m_μ, das ist das δ* von H166a. Der volle Fit `solve_charged` gibt ρ und δ_e frei. ρ = 0,9993 steht als Zahl in H272, H429 (und H246 als „ρ = 0,999“), ist aber nirgends als Abweichung von K = ⅔ bewertet; H208 nennt nur eine Toleranz ρ = 1 ± 10⁻³. | Fundstellen gelesen |

## Was das heißt
1. **Keine bekannte Korrektur erklärt den Abstand.** Die Massen m_i(m_i) der Quantenelektrodynamik schieben in die falsche Richtung, mit ähnlichem Betrag
   (Faktor 1,1 bis 2); eine gemeinsame Skala zerstört die Nähe ganz. Die Nähe zu 2/9 gehört zu den Polmassen (wie H1 und H166).
2. **Mit allen drei Polmassen frei angepasst (ohne P) liegt der Punkt bei ρ₀ − 1 = −3,3·10⁻⁶ und δ₀ − 2/9 = +2,5·10⁻⁶**, beides innerhalb der
   Unsicherheit aus m_τ. Die 442σ entstehen erst, wenn man eine der zwei Aussagen exakt setzt. Ob 2/9 oder ⅔ (oder beide nicht) exakt gilt, entscheidet
   erst m_τ auf etwa 1 keV (H166).
3. **Beobachtung zum vollen Modell (gemeldet, nichts geändert).** Die Störung P wirkt additiv auf die Matrix der geladenen Leptonen. Mit P und ρ = 1
   wären die Massen um 2 bis 14 Prozent falsch; der volle Fit gibt deshalb ρ und δ_e frei und landet bei ρ = 0,9993004 (K der ungestörten Form
   = ⅔ − 4,66·10⁻⁴) und δ_e 1,65·10⁻³ rad neben 2/9 in der Klasse des Fits. Die Nähe zu 2/9 auf 10⁻⁷ und der Wert K = ⅔ gelten also für die gemessenen
   Massen und die ungestörte Form, nicht für die Parameter des vollen Modells. Z2 und Z3 sind in der Seed-Liste an der ungestörten Form definiert
   (`phi_from_masses`, ρ = 1), der volle Fit (`solve_charged`) passt ρ und δ_e an die Massen an. ρ = 0,9993 steht als Zahl in H246, H272 und H429, ist
   aber nirgends als Abweichung von K = ⅔ bewertet. Ob das volle Modell damit zwei angepasste Zahlen (ρ, δ_e) statt der einen Messzahl φ benutzt, oder
   ob K = ⅔ der gemessenen Massen im vollen Modell eine Folge oder ein Fit ist, ist eine offene Frage zur Buchführung der Seed-Liste; das Register und
   die Liste bleiben unverändert, die Einordnung ist Sache des Autors.
4. **Für H494 heißt das:** Der Selbstbezug Φ_e = K kann mit Z2 nicht exakt zugleich gelten, und es gibt keine Korrektur, die das heilt. φ bleibt
   Messzahl.

Das Register bleibt unverändert. Eine Empfehlung, den Strang anzuhalten, wird nicht ausgesprochen; der Strang φ bleibt, wie der Autor ihn gelassen
hat.

## Hergeleitet / gesetzt / nur umbenannt / nachträglich
- Hergeleitet (Rechnung): alle Zahlen der Tabelle; das Vorzeichen der QED-Verschiebung (C1, C2 negativ); ρ(t) < 1 für alle t auf [0, 1].
- Gesetzt: nichts Neues.
- Nur umbenannt: nichts.
- Rückwärts bestimmt: t* (je Klasse, wandert mit m_τ); zählt nicht als Herleitung.
- Nachträglich: die Beobachtung (3) zum vollen Modell; der Hinweis, dass C2 mit umgekehrtem Vorzeichen den Betrag auf etwa 10 Prozent träfe (nicht
  gewertet, kein Kandidat, das Vorzeichen ist falsch).
- Nicht blind: das Vorzeichen von C1 (von Fable beim Schreiben der Vorab-Notiz überschlagen, etwa −1,9·10⁻⁵); blind waren C2, die genauen Werte,
  m_τ/m_μ, C4 und C5.

## Seed-Liste
Zahl der Einträge **gleich** (6 Zahlen, 1 Bit, 8 Setzungen). Der Test konnte keinen Eintrag senken und hat es nicht getan. Z2 und Z3 bleiben wie
geführt; die Beobachtung (3) betrifft die Definition der beiden Einträge an der ungestörten Form, nicht die Tabelle.

## Grenzen
- Pannen im Python-Erstlauf (vom Rechner gemeldet, Einzelheiten stehen nicht in den Ausgabedateien): die K-Konvention (K = (1 + ρ²)/3 gegen die
  Form rr = ρ/√2 in k359), die Form der C1-Rechnung und die Wurzelsuche wurden berichtigt oder ersetzt. `k726_out.txt` ist die Ausgabe des berichtigten
  Laufs; seine Zahlen für K0 und C1 bis C4 stimmen mit der Wolfram-Gegenprobe überein.
- C2-Zerlegung: Der Erstlauf zerlegte mit n_l = Zahl der leichten Flavours und lag bei der QCD-Gegenprobe um genau 1,0414 zu hoch; berichtigt auf
  n = alle Flavours einschließlich des schweren (beide Lesarten stehen in `k726_out.txt`).
- Wolfram-Erstlauf: Die Iteratorsyntax von `Do` war in Lauf 1 falsch (`{{lab, mm}, {...}}`), der C1/C2-Block gab keine Ausgabe; Lauf 2 mit korrigierter
  Scan-Fassung. Warnungen: Symbol::undefined2 (nur die in Module nicht lokalisierten Namen M, L), $MaxPrecision::prec in Lauf 1 (Cos/Sin von
  Pi/6-Termen bei WorkingPrecision 45, Ergebnisse auf die gedruckten Stellen stabil), FindRoot::precw in Lauf 2 (δ* − 2/9 auf die gedruckten fünf
  Stellen unberührt).
- `k726b_out.txt` ist von Hand aus der Dienstausgabe übertragen (Exponentenformat 10^−n statt der zweizeiligen Textdarstellung).
- Literaturformeln (arXiv:hep-ph/9803493 für die Zwei-Schleifen-Beziehung, 0712.1419 für den Lauf der Massen, 1910.09525 für die hadronische
  Vakuumpolarisation) nur aus Zusammenfassungen des Abrufs, nicht am Original gelesen. Der C2-Koeffizient (QCD-Gegenprobe 13,4434 − 1,0414·n_l) stammt
  zum Teil aus dem Gedächtnis des Rechners und ist nicht am Original geprüft; der QED-Grenzwert 51,647 stimmt mit der Zusammenfassung überein.
- Hadronische Vakuumpolarisation nur grob (Gitter-Tabelle, bei m_μ lineare Extrapolation als Untergrenze, bei m_e vernachlässigt). Entkopplung der
  schwereren Leptonen und der Hadronen nicht gerechnet. C1 und C2 sind daher Abschätzungen des Vorzeichens und der Größenordnung, keine genaue
  Vorhersage.
- Die Zahlen für die Verhältnisse 1,1 bis 2 und etwa 10 Prozent gelten für diese Näherung.
- K4 ist eine Textprüfung (Fundstellen nur gelesen); H208 nennt die Zahl 0,9993 nicht, sondern eine Toleranz.

## Mögliche nächste Frage (nicht gerechnet)
Ist K = ⅔ der gemessenen Massen im vollen Modell (mit P) eine Folge oder ein Fit, das heißt lässt sich ρ = 0,9993 aus der Stärke von P herleiten
(dann bliebe Z2 an der ungestörten Form eine Setzung mit Folge), oder braucht das volle Modell ρ als weitere angepasste Zahl?
