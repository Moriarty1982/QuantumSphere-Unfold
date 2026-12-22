---
test: H624
blind: partial
not_blind: [Teil a stand analytisch fest (Lehrbuch und Handrechnung vor der Vorab-Notiz), Katalogwerte B1 und B2 exakt bekannt und B3 aus dem Lehrbuch bekannt, B4 = 8/9 als exakter Wert und die Bemerkung zu B6 nachträglich]
---
# Ergebnis H624: Keine Horizontbilanz der Standardkosmologie zeichnet Ω_M = β² aus; Λ bleibt Integrationskonstante ohne Vorzeichen und Wert

**22.12.2026. Vorab-Notiz `Vorab_H624_Lambda_Horizontbilanz.md` (Commit b22fdb1, vor der Rechnung). Skript `k899_test_h624.py`,
Ausgabe `k899_out.txt` (erster Lauf mit falscher Katalogzahl in Teil d: `k899_out_lauf1_fehlerhaft.txt`); Gegenprobe
`k899b_gegenprobe.wl`, Ausgabe `k899b_out.txt`.
Status: H624a erfüllt (nicht blind), H624b nicht erfüllt, H624c nicht erfüllt, H624d ohne Fund.**

Urteil: widerlegt (nach Wortlaut der Vorab-Regel, Teil b nicht erfüllt).

## Kontrollen

- Python 7 PASS, 1 FAIL. Der FAIL ist das Kriterium b (0 Treffer), keine Rundungsschwelle.
- Wolfram-Gegenprobe: a1 bis a3 symbolisch bestätigt und die Katalogwerte B3–B5, B7–B10 (NIntegrate/FindRoot, WorkingPrecision 30) sowie die acht Größen aus Teil d in allen von Python ausgegebenen Stellen (12 bis 15) gleich, keine Abweichung; B6 ebenfalls leer (−1). B4 = 8/9 ist numerisch bestätigt und hat ein exaktes Argument von Hand, von dem Wolfram nur die Punktverdopplung geprüft hat (auf y² = t³ + 1 mit t = a_Λ/a ist 2·(2, 3) = (0, 1), daraus ∫_0^∞ = 2∫_2^∞) und numerisch: beide Integrale bei u = ½ stimmen auf 35 ausgegebene Stellen überein. Der Kernel meldete beim DSolve-Aufruf Warnungen ohne Meldungstext (`k899b_out.txt`), das Ergebnis dort stimmt.
- **Fehler im ersten Lauf (berichtigt vor dem Urteil):** In Teil d stand für γ_L irrtümlich 1/√(1 − β²) = 1,1968 statt des Bestandswerts
  γ_L = 1,8646998, den die Vorab-Notiz meint. Betroffen war nur die Katalogzahl 1/γ_L in Teil d (kein Treffer in beiden Läufen); Teil a
  und b sind in beiden Läufen zeichengleich. Der fehlerhafte Lauf bleibt als Datei erhalten.
- **Mangel der Vorab-Notiz (B6):** „Materieenergie innerhalb R_E maximal“ ist leer. Aus d(ρ_M R_E³)/dt = 0 folgt Ṙ_E = H R_E, mit
  Ṙ_E = H R_E − 1 also −1 = 0. Die Materie innerhalb des Ereignishorizonts nimmt zu jeder Zeit ab; der Abfluss „setzt“ nie ein, er
  läuft immer. Blind gezählt sind damit sechs Bedingungen (B4, B5, B7–B10), die Trefferwahrscheinlichkeit sinkt auf etwa 0,006.
- Zufallskontrolle: 27 von 5000 zufälligen Zielen in [0,2; 0,4] haben einen Katalogwert innerhalb 5·10⁻⁴ (Anteil 0,0054).
- Frame: mitbewegtes Ruhesystem der Standardkosmologie, Ω_M als Verhältnis im selben System, keine Übertragung zwischen Frames; β² nur
  als Zahl des Registers. Eine Übertragung nach M kommt nicht vor und kann das Urteil nicht ändern.
- Krypto-/Zufallscheck: nicht gelaufen (kein Zahlentreffer). Qiskit nicht eingesetzt (keine Schaltung).

## Ergebnis

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| a1 | E_M/(T_H S_H) = Ω_M exakt | Identität | erfüllt (nicht blind) |
| a2 | −dE = T dS ⇔ Ḣ = −4πG(ρ + p); H² = 8πGρ/3 + C mit freiem C | Identität | erfüllt (nicht blind) |
| a3 | Ereignishorizont endlich für C > 0, keiner für C = 0 (Staub), Umkehr für C < 0 | Identität | erfüllt (nicht blind) |
| b | nächster Katalogwert B3 = 0,262875, Abstand 0,0390 zu β² = 0,301847; 0 Treffer | Abstand ≤ 5·10⁻⁴ | nicht erfüllt |
| c | keine Bestandsstelle mit Horizont und Bilanz; der OP5-Lauf hat keinen Ereignishorizont | Fundstelle | nicht erfüllt |
| d | 0 von 8 Größen innerhalb 10⁻³ einer Katalogzahl; Kontrolle 7,9 % der zufälligen x haben einen Treffer | geht nicht ins Urteil | kein Fund |

**Katalogwerte x* = Ω_M an der ausgezeichneten Stelle:**

| Nr. | Bedingung | x* | x* − β² |
|---|---|---|---|
| B1 | q = 0 (Hubble-Radius läuft mit c, dS_H/dt maximal) | 2/3 | +0,3648 |
| B2 | ρ_M = ρ_Λ | 1/2 | +0,1982 |
| B3 | H·t = 1 | 0,262875350332 | −0,0390 |
| B4 | R_P = R_E | 0,888888888889 (= 8/9, u = ½) | +0,5870 |
| B5 | dS_E/dt maximal | 0,997467988238 | +0,6956 |
| B6 | E_M(R_E) maximal | keine Lösung (leer, siehe oben) | – |
| B7 | x H² R_E² = 1 (Gibbons–Hawking-Bilanz am Ereignishorizont) | 0,556083923220 | +0,2542 |
| B8 | x H² R_P² = 1 | 0,002793311597 | −0,2991 |
| B9 | t = R_E | 0,194635313588 | −0,1072 |
| B10 | R_E² = ½ | 0,883939893295 | +0,5821 |

**Teil d, Größen bei x = β²:** H·t = 0,962446; H·R_E = 1,141761; H·R_P = 3,296851; R_P/R_E = 2,887514; t/R_E = 0,842949;
x H² R_E² = 0,393493; x H² R_P² = 3,280839; R_E² = 0,910125. Der kleinste relative Abstand zu einer Katalogzahl ist 2,7 % (t/R_E gegen √3/2).

## Was das heißt

- **Vorzeichen.** Der erste Hauptsatz am scheinbaren Horizont ist die Friedmann-Gleichung; Λ erscheint als Integrationskonstante C ohne
  Vorzeichen und ohne Wert. Λ > 0 ist gleichbedeutend mit „es gibt einen Ereignishorizont“. Das ist eine Forderung, keine Folge der Bilanz.
- **Epoche.** Die Bilanz auf der Hubble-Kugel ist Ω_M selbst (a1). „E_M = β² T S“ ist P6 in anderer Schreibweise. Von den Bedingungen, die
  einen Zeitpunkt auszeichnen, liegt keine bei β²; die nächste (Alter = Hubble-Zeit) liegt 0,039 daneben, das ist das 78-fache der
  Toleranz und etwa das Fünffache der Messunsicherheit von Ω_m.
- **Bestand.** Im Modell gibt es keinen Träger für eine solche Bilanz. Der OP5-Lauf hat einen de-Sitter-Augenblick (Punkt 48), aber
  keine Expansion bis t → ∞ und damit keinen Ereignishorizont; die Rückwirkung aus H538 hält J nur mit gesetztem Ansatz. H519, H523 und
  H525 führen Horizonte nur als Vergleich.

## Hergeleitet, gesetzt, nachträglich

- **Hergeleitet (exakt, Lehrbuch, nicht blind):** a1 bis a3. **Hergeleitet (numerisch, 30 Stellen):** die Katalogwerte.
- **Gesetzt:** flache Kosmologie mit Staub und Λ, die Auswahl der zehn Bedingungen, die Toleranz, β² als Zielzahl (P6), die Forderung
  „Ereignishorizont“ für Λ > 0.
- **Nachträglich (kein Befund der Vorab-Regel):** B4 liegt bei x = 8/9, also u = ½: vergangene und verbleibende konforme Zeit sind
  gleich, wenn a³ ein Achtel des Werts beim Gleichstand ρ_M = ρ_Λ ist. Eine reine Eigenschaft der Standardlösung ohne Bezug zum Bestand. (Wolfram bestätigt)
- **Rückwärts bestimmt:** nichts.

## Seed-Liste

Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen). P6 („Ω_M = β², Epoche heute“) bleibt gesetzte Identifikation; kein Eintrag betroffen.

## Grenzen

Nur Staub und Λ, flach, ohne Strahlung; nur Bilanzen der Standardthermodynamik an Hubble-, Ereignis- und Teilchenhorizont; zehn
Bedingungen, kein Beweis, dass keine andere Bilanz β² trifft. Eine Bilanz mit eigener Dynamik des Modells (Fluss über einen Rand im
QSC-Modell selbst) ist nicht geprüft, weil der Bestand keinen solchen Rand führt. OP5 bleibt offen (Negativ-Schluss r56).

## Mögliche Folgetests (nicht begonnen)

- Ein Rand im Modell selbst: Hat die Wand u² = 0 (lichtartig, H482) eine Flächenbilanz mit Temperatur, die sich als Horizont lesen lässt?
- T-c der Bestandsaufnahme: gleiches relatives Defizit bei δ_e und δ_ν.

## Nachtrag vom 22.12.2026: Frame-Übertragung (k899c)

Auf Frage des Autors nachgerechnet, mit eigener Vorab-Notiz (`Vorab_H624_Nachtrag_Frames.md`, Commit 4e36c15): siehe
`Nachtrag_H624_Frames.md`. Ein gemeinsamer Faktor fällt aus allen Bedingungen heraus; überträgt man den Zielwert β² mit cosh² η oder
γ_L in einen anderen Frame oder vergleicht die zwei Seiten einer Bedingung über Frames hinweg (cosh η, γ_L, e^η und Kehrwerte), gibt es
0 Treffer in 72 Vergleichen (nächster: B9 mit 1/cosh η, x* = 0,30796, Abstand 0,0061). Der Bestand ordnet das mitbewegte System keinem
Frame zu. Das Urteil oben bleibt. Der Satz im Kopf „kann das Urteil nicht ändern“ war ohne Rechnung behauptet und ist durch den
Nachtrag ersetzt.
