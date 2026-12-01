# Vorab-Notiz H315 (k539): Hat der Katalogtreffer (1/γ_L − ½)·(p₁ − ½) aus H314 Gewicht?

Stand 30.11.2026, vor der Rechnung. Anlass: Auftrag des Autors nach H314 („dann verfolge den erst weiter“). Bezug: OP1; r67
(Zählpostulat), k396, H271, H288, H313, H314. Nummern H315, k539 gegen `main`, offene PRs und die offenen Thread-Zweige geprüft (frei).

## Frage
In H314 traf von 114 Katalogwerten einer die Gegenwelle r_Z = 0,0018005 des Zählpostulats: c = (1/γ_L − ½)·(p₁ − ½) = 0,0017835 mit
p₁ = 2^(1−γ_L), Abstand 0,94 % (Schwelle 1 %). Ist das eine Beziehung der Zählregel oder ein Zufallstreffer?

## Vorwissen geprüft
- **H314 (k538):** r_Z = 0,00180049497516, c = 0,00178351808028, c/r_Z = 0,990571. Die Kontrolle mit 16 verschobenen Zielen gab einen
  Treffer. Entlang des Abzugs λ hat r die Steigung −0,609 bei λ = 1 und geht bei λ₀ = 1,002954 durch null.
- **k396:** b − ½ = 1/γ_L − ½ = 0,036279 ist der Überschuss des Portgewichts über die glatte Regel; p₁ − ½ = 0,049161 ist der Überschuss
  des Gewichts von Spin ½. Bei der glatten Regel sind beide null.
- **H313:** Trefferdichte bei Potenzen (18 von 64 im Fenster); kleine Zahlen treffen leicht.
- **H278:** Regel für Zahlentreffer, |Δβ| ≤ 10⁻⁶, und Kontrolle der Trefferdichte.
- Suche unter `notes/research/` und im Wiki nach dem Produkt beider Überschüsse: kein Vorbefund außer H314.

## Was vorab feststeht (nicht blind)
- **Keine Gleichheit:** c weicht um 0,94 % von r_Z ab; beide sind exakt bestimmte Zahlen. Der Treffer kann höchstens eine Näherung sein.
- **Bei der glatten Regel versagt die Beziehung:** dort ist c = 0, aber r = +0,478. Bei λ₀ ist r = 0, aber c ≠ 0. Eine Beziehung, die
  längs des ganzen Abzugs gilt, ist damit ausgeschlossen.
- **Von Hand überschlagen:** r ändert sich um λ = 1 mit der Steigung −0,609, c ändert sich kaum. Schon bei λ = 0,99 und 1,01 dürfte c
  weit neben r liegen. Beim Abschneiden nach Spins dürfte K = 20 noch passen (etwa 1,5 %) und K = 10 nicht (r = 0,0067).
  K1 ist deshalb im Ausgang **nicht blind**; blind sind die Schnittpunkte, die genauen Verhältnisse und die Zufallsquote in K2.

## Suchrichtung (rückwärts)
Damit der Treffer mehr als Zufall wäre, müsste c die Größe r in einer Umgebung der Casimir-Fläche begleiten, auf jedem Weg, der durch die
Casimir-Fläche führt. Notwendig ist also: Schnittpunkt von c und r nahe am Casimir-Punkt **und** ähnliche Steigung. Geprüft wird genau
das, auf drei Wegen. Es werden keine neuen Kandidaten gesucht.

## Rechnung (k539 Python mit hoher Genauigkeit, k539b Wolfram)
Wandformel wie in H314 (A = 1, Tiefe ½ ln 3), c(·) = (1/γ − ½)·(2^(1−γ) − ½) mit dem γ des jeweiligen Punktes.
- **Teil A: drei Wege durch die Casimir-Fläche.**
  - Weg 1 (Abzug): a_k(λ) = √(((k+1)² − λ)/(4 − λ)); Prüfpunkte λ = 0,99 und 1,01.
  - Weg 2 (gerade Verbindung): a_k(ν) = (1 − ν)(k+1)/2 + ν√(k(k+2)/3); Prüfpunkte ν = 0,99 und 1,01.
  - Weg 3 (Spins): Casimir bis k ≤ K, darüber glatt; Prüfpunkte K = 10 und K = 20.
  Je Punkt r, c und c/r. Dazu je Weg der Schnittpunkt von c und r (bei Weg 1 und 2) und die Steigungen von r und c am Casimir-Punkt.
- **Teil B: Zufallsquote.** Derselbe Katalog (114 Werte) und dieselbe Schwelle |Δβ| ≤ 10⁻⁶ wie in H314 gegen 2000 Ziele, die
  logarithmisch gleichmäßig zwischen r_Z/4 und 4·r_Z liegen (z_i = r_Z·4^(−1 + 2i/1999), i = 0 bis 1999). Quote p = Anteil der Ziele mit
  mindestens einem Treffer.
- **Teil C: Genauigkeit (nur Bericht).** c/r_Z auf 30 Stellen; die Faktoren, die r_Z verlangte (r_Z/(1/γ_L − ½) und r_Z/(p₁ − ½)).
  Sie werden berichtet und **nicht** gegen weitere Größen abgeglichen.

## Entscheidungskriterien (fest)
- **K1 (begleitet c die Gegenwelle?):** erfüllt, wenn |c/r − 1| ≤ 0,02 an **allen sechs** Prüfpunkten aus Teil A gilt (das Doppelte der
  Abweichung am Casimir-Punkt).
- **K2 (Zufall):** erfüllt, wenn p ≤ 0,01 ist. Dann wäre ein Treffer dieser Güte bei einem beliebigen Ziel selten.
- **Urteil:** *trägt*, wenn K1 und K2 erfüllt sind (der Treffer gälte als Kandidat für eine Herleitung; eine Herleitung wäre das noch
  nicht). *Trägt teilweise*, wenn genau eines erfüllt ist. *Widerlegt*, wenn keines erfüllt ist: Dann ist der Treffer ein Zufallstreffer
  an einem einzigen Punkt und wird nicht weitergeführt.
- **Was nicht zählt:** neue Formeln oder Zusatzfaktoren, die die 0,94 % schließen sollen; andere Schwellen; andere Wege oder Prüfpunkte
  als die genannten; Abgleich mit φ oder mit Messwerten.

## Erwartung (vor der Rechnung)
Widerlegt. Erwartet: K1 scheitert an fünf der sechs Punkte (nur K = 20 passt); p liegt zwischen 0,05 und 0,15.

## Folge
Unabhängig vom Ausgang: Register bleibt beim Zählpostulat, OP1 bleibt offen, keine Companion-Runde aus diesem Thread. Kurzfassung und Wiki
bekommen einen Absatz.
