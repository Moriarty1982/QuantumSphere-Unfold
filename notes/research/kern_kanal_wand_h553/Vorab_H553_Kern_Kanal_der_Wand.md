# Vorab-Notiz H553 (k822): Der Kern-Kanal des Ring-Operators. Sagt er etwas über β oder über k?

**Stand:** 11.12.2026, vor der Rechnung festgeschrieben. Auftrag des Autors (Karte „D: Kern-Kanal aus H545“). Hypothese, Kriterium und Urteil:
Claude Fable 5.2 (Cloud-Thread); Rechnung: kleines Modell (Subagent), Gegenprobe Wolfram.

## Frage
H545 (k814) fand nachträglich: Die volle 16×16-Matrix H(p) = p·iΓ_n(0) + (K/2){Γ_n(0), G} hat neben ±|p| (je sechsfach) vier einzelne Zweige
±(p + 2) und ±|p − 2|. Der Rahmenversatz K = 2 wirkt genau auf die Moden, die mit dem Kern span{e₀, e₈} koppeln. H545 hatte nur die Kompression
auf H₋ auf dem Ring geprüft. Offen blieb, ob dieser Kern-Kanal auf dem geschlossenen Ring (Länge L = 2π/β, Naht τ₀) eine Aussage über β oder
über die Auswahl k = 4 enthält, die nicht schon in der Schließgleichung steckt.

## Vorwissen geprüft
- `notes/research/dirac_wand_h545/Ergebnis_H545…` (Zweige ±(p ± 2) nachträglich, „ungeprüft“; 4β₀ − 2 = 0,1977; Kompression: Spektrum ±|p|,
  erlaubte Impulse p = mβ (σ = +1) oder (m + ½)β (σ = −1), σ = ε(−1)^k), Skript `k814_dirac_wand.py` (Definitionen, Galerkin im ψ-Rahmen).
- H270/H274 (D₋ als Kompression bzw. Schur-Komplement; Kern-Ladung G = −(3/2)·L₈ auf dem Kern, H247), H288 (Gewicht ½ : 3/2).
- H548 bis H552 (Restannahmen: Verzweigungs-Lesart, „eine Rate“, Tiefe, k = 4 aus dem Fenster, Drehsinn).
- k777, k789 (Schließgleichung K·L = 2πk + τ₀).
Kein Vorbefund zum Kern-Kanal auf dem Ring gefunden.

## Nicht blind: was vor der Rechnung feststeht
Aus K·L = 2πk + τ₀ folgt für einen erlaubten Impuls p = mβ: p − K = (2π(m − k) − τ₀)/L. Der kleinste Betrag wäre |τ₀|/L = |c|·β (bei m = k), mit
Halbverschiebung (π − |τ₀|)/L = (½ − |c|)·β. Das Verhältnis zur Lücke der Richtungen (β bzw. β/2) hinge dann nicht von k ab. **Erwartung:** Der
Kern-Kanal schreibt die Schließgleichung nur um (Lücke = Nahtwinkel je Ringlänge) und wählt kein k. Blind ist: ob der volle Ring-Operator
wirklich diese Zweige mit diesen Impulsen hat (die Kern-Moden tragen die Ladung 3/2, ihre Nahtbedingung ist in H545 nicht gerechnet), welches
σ der Kern-Kanal sieht, und die Formen-Suche in Teil c.

## Rechnung (k822)
Definitionen wörtlich wie k814 (Sedenionen per Cayley–Dickson, G = −½L₈ − R₈, J = −L₈R₈, A, C, S(t) = exp(tG), Γ_n(θ), K = 2,
τ₀ = −2·arctan(3/√2), β_k = 2/(k + τ₀/2π)). Richtungen: e₁ … e₇ und 20 zufällige (Saat 822). k = 3, 4, 5, 6; ε = ±1.
- **V0:** Kontrollen aus k814 (Clifford, J² = 1, Ränge, Hermitizität); Reproduktion des H₋-Spektrums von k814 (Abweichung < 10⁻⁸); β₄.
- **Teil a (volles Spektrum auf dem Ring):** Direkte Galerkin-Diskretisierung des vollen H_Ring im ψ-Rahmen wie in k814, aber ohne Kompression
  (alle 16 Komponenten). Vergleich mit der Formel: Eigenwerte ±|p| (je sechsfach), ±(p + K), ±(p − K) über die erlaubten Impulse. Die erlaubten
  Impulse je Zweig aus der Rechnung bestimmen (gleiches σ für Kern-Kanal und Richtungen oder nicht). Je Eigenvektor der Zweige ±(p ± K) das
  Gewicht auf dem Kern (C) und auf H₋ (A).
- **Teil b (Lücke und Auswahl von k):** g_Kern(k, ε) = kleinster Betrag der Kern-Zweige; g_Richt(k, ε) = kleinster von null verschiedener
  Betrag der Richtungs-Zweige. Tabelle g_Kern, g_Kern/β_k, g_Kern/g_Richt für k = 1 … 8 (aus der Formel, an k = 3 … 6 gegen Teil a geprüft).
  Dazu: Gibt es ein k und ε mit exakter Nullmode im Kern-Kanal?
- **Teil c (Aussage über β ohne Ringlänge):** Feste Formenliste, vor der Rechnung: g_Kern(4, ε) und g_Kern(4, ε)/β₄ je gegen die 11 Zahlen
  ½, ¼, ⅓, ⅔, β₄ − ½, 2β₄ − 1, 1 − β₄, β₄², β₄/2, ½ ln 3 − ½, 1/(2π). Treffer nur bei relativem Abstand < 10⁻⁶ (exakte Identität gesucht,
  kein Fenster). Look-elsewhere: 2 Größen × 2 ε × 11 Formen = 44 Vergleiche.
- **Teil d (Schur-Komplement, H274):** D_eff(E) = AHA − AHC(CHC − E)⁻¹CHA auf H₋ für festes p: sind seine Eigenwert-Lösungen genau die Zweige
  der vollen Matrix mit Gewicht auf H₋ (dann nichts Neues gegenüber Teil a)?

## Kriterien
- **H553a:** Der volle Ring-Operator hat die Zweige ±|p|, ±(p + K), ±(p − K) mit Impulsen aus der Nahtbedingung (Abweichung < 10⁻⁸).
  Erwartung: erfüllt.
- **H553b (Auswahl):** g_Kern/β_k oder g_Kern/g_Richt hängt von k ab, oder es gibt eine exakte Nullmode für genau ein k ≤ 8. Erwartung: nicht erfüllt.
- **H553c (β ohne Ringlänge):** ein Treffer der Formenliste. Erwartung: nicht erfüllt.
- **H553d:** Das Schur-Komplement liefert Eigenwerte, die nicht im vollen Spektrum stehen. Erwartung: nicht erfüllt.

## Urteilsregel
- **trägt:** H553a und (H553b oder H553c).
- **nur umbenannt (zählt als widerlegt nach Wortlaut):** H553a erfüllt, b und c nicht, und g_Kern = |2π(m − k) − τ₀|/L bzw. mit Halbverschiebung.
- **widerlegt:** H553a nicht erfüllt (die Zweige gibt es auf dem Ring nicht) oder b, c nicht erfüllt ohne die Umbenennungs-Form.

## Frame und Versatz
Rechnung in Wandeinheiten im Feldraum der Sedenionen, rahmenfrei im Sinn der Konvention F; nichts wird nach M übersetzt. Die Frame-Werkzeug-Matrix
ist nicht berührt (kein Lehrbuchgesetz, kein Vergleich mit Daten). Das m_W-Fenster geht in kein Kriterium ein.

## Seed-Liste
Könnte senken: nichts direkt. Bei „trägt“ über b wäre die Auswahl k = 4 (heute rückwärts aus dem Fenster) begründet, das beträfe Z1/S2 nur mittelbar
(Registerwert bleibt Zählpostulat). Erwartung: Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen).
