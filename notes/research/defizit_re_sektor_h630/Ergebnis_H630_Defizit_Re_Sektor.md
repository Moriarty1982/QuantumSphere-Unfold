---
test: H630
blind: partial
not_blind: ["Teil a ganz (x_A, x_C, x_nu, 1,78 und 1,00 sigma aus H628; R(x_A) im Register; V_S aus H496, V_Z aus H213)", "Kern von Teil e (Register rechnet mit x_A, Z3 an der ungestoerten Form definiert)", "Erwartung widerlegt stand in der Vorab-Notiz"]
---

# Ergebnis H630 (k905): Weder Bestand noch Daten legen den Versatz im Re-Sektor fest

**Stand:** 22.12.2026. Vorab-Notiz: `Vorab_H630_Defizit_Re_Sektor.md` (Commit 9385b47, vor der Rechnung, unverändert). Rechnung
`k905_test_h630.py` (Ausgabe `k905_out.txt`: a PASS, b FAIL, c FAIL), Bestandssuche `k905_bestand.txt`, Gegenprobe
`k905b_gegenprobe.wl` (Ausgabe `k905b_out.txt`), Commit 20dff0d.
Modell: Hypothese, Kriterien und Urteil Claude Fable 5.2 (Cloud-Thread); Bestandssuche, Rechnung und Gegenprobe Subagenten
(Claude Sonnet 5.6) und Wolfram (MCP).

**Urteil: widerlegt nach Wortlaut der Vorab-Regel** (a erfüllt, b, c und e nicht erfüllt). Die Wahl x_ν = x_A im Register bleibt Teil
der Setzung S3. Alle vier Varianten sind mit den Daten verträglich (höchstens 2,0σ). Seed-Liste: Zahl gleich (6 Zahlen, 1 Bit,
8 Setzungen).

## Was gerechnet wurde

Varianten für den Versatz im Re-Sektor, δ_ν = π/6 − x, K = ⅔, Normalordnung. Daten D1: R = 0,030016 ± 0,000457
(x_ν = 0,04336 ± 0,00213); D2 ohne SK in Klammern. Der Abstand z_R ist wie in k903 im x-Raum mit Monte Carlo bestimmt.

| Variante | x | R | z_R D1 (D2) | Σm (meV) | m_β (meV) |
|---|---|---|---|---|---|
| V_A (Register, Phase der Massen) | 0,0395773407 | 0,0308388 | 1,775 (1,997) | 59,2982 | 8,8677 |
| V_C (Phase von C im vollen Modell) | 0,0412295620 | 0,0304769 | 1,000 (1,236) | 59,2410 | 8,8520 |
| V_S (Selbstkonsistenz, H496) | 0,0413848167 | 0,0304431 | 0,927 (1,165) | 59,2356 | 8,8506 |
| V_Z (laufende Massen bei M_Z) | 0,0407617279 | 0,0305790 | 1,219 (1,451) | 59,2572 | 8,8565 |

## Kriterien

- **a erfüllt (nicht blind).** V_A 1,775σ und V_C 1,000σ wie in H628. Keine Variante liegt über 3σ.
- **b nicht erfüllt (blind).** Mischung des vollen Modells, b1 nur N̂ mit neuem x_ν, b2 x überall ersetzt. Zugwerte gegen
  sin²θ₁₂ = 0,3036(64), sin²θ₁₃ = 0,02248(56), sin²θ₂₃ = 0,470(17):

  | Variante/Fassung | z_R | z₁₂ | z₁₃ | z₂₃ | χ² |
  |---|---|---|---|---|---|
  | V_A (b1 = b2) | 1,78 | 0,07 | −1,22 | 1,44 | 6,72 |
  | V_C/b1 | 1,00 | 0,00 | −0,06 | 1,44 | 3,06 |
  | V_C/b2 | 1,00 | −0,13 | 0,64 | 1,42 | 3,44 |
  | V_S/b1 | 0,93 | −0,01 | 0,05 | 1,44 | 2,92 |
  | V_S/b2 | 0,93 | −0,15 | 0,82 | 1,42 | 3,56 |
  | V_Z/b1 | 1,22 | 0,02 | −0,38 | 1,44 | 3,70 |
  | V_Z/b2 | 1,22 | −0,07 | 0,11 | 1,43 | 3,54 |

  Alle Zugwerte sind höchstens 2. Das kleinste χ² (V_S/b1, 2,92) liegt 3,80 unter V_A, aber nur 0,14 bis 0,78 unter V_C und V_Z. Die
  Schwelle 4 gegen jede andere Variante wird nicht erreicht. Kontrolle: V_A/b1 gibt die Register-Werte 0,30405 / 0,49449 / 0,02180 /
  101,5°.
- **c nicht erfüllt (blind).** Eigene Störung im Re-Sektor mit κ_ν = 0,0646253: mit ρ = 1 R = 0,0306673 (z = 1,41), mit ρ aus κ
  R = 0,0307207 (z = 1,52). Kein Treffer mit |z_R| ≤ 1. Die Zufallskontrolle erreicht |z_R| ≤ 1 in 20 % der Fälle (26,6 % bei ρ = 1,
  11,9 % bei ρ aus κ), also weit über 0,05: ein Treffer wäre durch Wahl der Stärke erreichbar gewesen.
- **d (Zusatz).** Mit den JUNO-Zielen ist σ_R = 0,000108. Abstände in σ_R: V_A gegen V_C 3,34, V_A gegen V_S 3,66, V_A gegen V_Z
  2,40; V_C, V_S und V_Z liegen 0,31 bis 1,26 auseinander. Σm unterscheidet sich um höchstens 0,063 meV, m_β um höchstens 0,017 meV.
- **e nicht erfüllt.** „offset as common rotation“ im Register geht auf H221 (r73.4) zurück: eine gemeinsame Drehung in beiden
  Sektoren verschiebt beide Minima genau um φ. Das ist eine bedingte Herleitung an der Zirkulantenform ohne P. Dass es die gemeinsame
  Drehung gibt, ist gesetzt (H273: „eine Setzung, kein Gleichgewicht“). Keine Fundstelle sagt, ob bei vorhandenem P die Phase von C
  oder die der Eigenwerte von M gemeint ist; H496 hält fest, dass keine Quelle sagt, ob Z2 für C oder für M gelesen wird. Gerechnet:
  die Eigenwerte von M haben K = 0,6666645 und Phase 0,0395746 (gemessene Polmassen), C allein hat K = 0,6662004 und Phase 0,0412296.

## Hergeleitet, gesetzt, nachträglich

- **Hergeleitet (zwei Werkzeuge):** die Zahlen der vier Varianten und ihre Mischungswinkel; det(C + P) hängt nicht vom Winkel a der
  Störung ab (in Wolfram exakt), das Spektrum einer eigenen Störung im Re-Sektor hängt also nur an ihrer Stärke und an ρ.
- **Gesetzt bleibt:** der gemeinsame Versatz (S3) und, als Teil davon, die Wahl x_ν = x_A. Der Unterschied x_A gegen x_C ist die
  offene Lesart aus H496/H497 („K = ⅔ an der ungestörten Form oder an der vollen Matrix“) auf der Neutrino-Seite.
- **Nachträglich, kein Befund:** Mit x_ν = x_C (oder V_S) in N̂ geht der Zugwert von sin²θ₁₃ von −1,22 auf −0,06 (0,05), ohne dass
  λ (Z4) geändert wird; zusammen mit R sinkt χ² von 6,72 auf etwa 3. Das ist nach dem Blick auf die Zahlen bemerkt und unter der
  vorab gesetzten Schwelle. Mit dem anderen Oktanten-Wert sin²θ₂₃ = 0,561 läge z₂₃ für alle Varianten bei etwa −4,4.
- **Nicht entscheidbar heute, entscheidbar mit JUNO:** V_A gegen die Gruppe V_C, V_S, V_Z (3,3 bis 3,7σ bei den Zielgenauigkeiten);
  innerhalb der Gruppe nicht.

## Mängel der Vorab-Notiz

- Teil c: Die acht Varianten sind nur zwei Spektren, weil die Determinante nicht vom Winkel abhängt. Die Wahl von a₀′ und s war
  leer; das hätte vorab auffallen können.
- z_R war nicht ausdrücklich als Abstand im x-Raum festgelegt (so wie in k903 gerechnet); der R-Raum steht zusätzlich in der Ausgabe.
- Für die Zufallskontrolle war ρ nicht festgelegt (drei Fassungen gerechnet).
- „Maske im Bestandscode“: `k525_modell.py` hat keinen eigenen Maskenschritt; es wurde unverändert benutzt. Ob die Übertragung nach M
  (H45) darin steckt, ist nicht geprüft.
- V_S steht nicht in k903, sondern in H496; neu gerechnet.

## Werkzeuge und Prüfungen

Python (numpy, scipy, mpmath; Monte Carlo 10⁶, Saat 630) und Wolfram über MCP. 64 Vergleichswerte, größte relative Abweichung
3,2·10⁻¹¹. Nicht unabhängig: der z_R-Anteil von χ² in Wolfram benutzt die Monte-Carlo-Werte aus Python, und die Wolfram-Aufrufe 2 bis
5 übernehmen die x-Werte aus Aufruf 1. Die Wolfram-Ausgabe ist von Hand aus dem Werkzeug übertragen; ein erster Aufruf ließ die
linearen z_R unausgewertet und wurde wiederholt. Nicht geprüft: Messwerte, Fehler und JUNO-Ziele an den Originalquellen; der
asymmetrische Fehler von θ₂₃; Mischungsdaten zu D2; δ_CP zählt nicht in χ². Die Bestandssuche ist eine Textsuche.
Frame und Versatz: Rechen-Frame M; die Ablesung bei anderer Skala ist als V_Z gerechnet und ändert das Bild nicht.

## Folgen

- Register v5.16.0 unverändert (H227-Zeilen und H100-R mit x_A). Die Werte mit x_C, V_S und V_Z sind nur aufgezeichnet.
- Seed-Liste: Zahl gleich. S3 bleibt, mit dem Vermerk, dass S3 die Wahl „Phase der Massen“ einschließt. OP1–OP5 offen.

## Folgetests (Vorschläge, nichts vergeben)

- Vorab festschreiben, was JUNO für R sehen muss, damit V_A gegen V_C entschieden ist (datierte Vorhersage, kein neuer Befund).
- Herleitung prüfen: Folgt aus der Bauregel von P (gebaut mit x_A), dass N̂ mit derselben Zahl gebaut sein muss?
- Wand als Quelle des Reservoirs (r28.2(c)).
