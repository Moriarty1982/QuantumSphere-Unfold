test: k895 (Erkundung, keine H-Nummer)
blind: partial
not_blind: [Schub um die Wandtiefe (vorab analytisch), Läufe mit Kombinationen mehrerer Zahlkörper (Nachtrag nach Stufe A)]

# Ergebnis k895: Suchlauf mit mehr Bausteinen (Erkundung)

Stand 21.12.2026. Festschreibung vor dem Lauf: `Festschreibung_k895_Suchlauf.md` (Commit 7584fe3). Anschluss an k894.
Erkundung ohne Urteil. Frame: reeller 16-dimensionaler Modenraum der I9-Sonden (H512-Basis), keine Übertragung.

## Kurz

Auch mit mehr Bausteinen findet die Suche **keine** Schließung. Kein Operator, der aus höchstens zwei Bausteinen des
Bestands gebildet ist, trägt die Zahl √3 in seinem Spektrum. Es kommen nur √2, √6, √14, √15 und √105 vor. Mit den
Spektralprojektoren dieser Operatoren als neuen Buchstaben gibt es bis Wortlänge 3 keinen Treffer bei 60° oder 120°,
auch nicht, wenn √2 und √6 zusammen im Spiel sind. Die Methode selbst findet Winkel, wenn ihre Zahl vorhanden ist:
die Kontrollwinkel arccos ⅓ (braucht √2) und arccos ¼ (braucht √15) treten genau dort auf, wo √2 bzw. √15 dabei ist.

## Stufe A: Zahlkörper-Sieb (`k895a_out.txt`)

114 verschiedene Kandidaten (symmetrischer Teil X + Xᵀ und Quadrat des antisymmetrischen Teils (X − Xᵀ)² aller Wörter
der Länge 1 und 2 über 18 Matrizen). Charakteristische Polynome über ℚ: 214 lineare, 44 quadratische, 4 quartische
Faktoren.

| Körper ℚ(√m) | Kandidaten | Beispiel |
|---|---|---|
| m = 3 (gesucht) | 0 | – |
| m = 2 | 19 | B·T: x² − 8; P·C₊: x² − 2x − 1 |
| m = 6 | 4 | C·T: x⁴ − 16x² + 40 |
| m = 14 | 7 | nur in Stufe A gezählt |
| m = 15 | 9 | D̃·T: x² − 15 |
| m = 105 | 7 | T·G: x² − 11x + 4 |
| m = 5, 7 | 0 | – |

Kontrolle mit ganzzahliger Zufallsmatrix statt T (Saaten 895–899): m = 2 bleibt (16, kommt aus den Projektoren ohne T),
m = 6, 15, 105 verschwinden, dafür erscheinen zufällige Körper (m = 5, 13, 17, 33, …) und Faktoren vom Grad 7 bis 16.
√6, √14, √15 und √105 gehören also zu T (15 = 3·5, 105 = 3·5·7), √3 allein liefert T nicht.

Präzisierung zur Festschreibung: beim antisymmetrischen Teil zählt für die Projektoren der Körper von μ², nicht von μ;
gerechnet ist μ² (Kandidat (X − Xᵀ)²). m = 14 stand nicht in der Kontroll-Liste und ist nur gezählt.

## Stufe B: Suche (`k895b_out_len2.txt`, `k895b_out_len3.txt`)

Nach Festschreibung: es gibt 0 Buchstaben zu m = 3, die festgeschriebene Suche ist leer. Kein Kandidat.

Kontrolle 2 und Nachtrag (Projektoren Π und Spiegelungen 2Π − 1 zu anderen m, höchstens 24 neue Buchstaben, bei
mehreren m zu gleichen Teilen), Wortlänge ≤ 3:

| neue Buchstaben | Alternativen | 60°/120° | 30° | 45° | arccos ⅓ | arccos ¼ | übrige |
|---|---|---|---|---|---|---|---|
| keine (wie k894) | 357 | 0 | 0 | 72 | 0 | 0 | 0 |
| m = 2 | 15 200 | 0 | 0 | 3276 | 12 | 0 | 0 |
| m = 6 | 12 782 | 0 | 0 | 396 | 0 | 0 | 0 |
| m = 15 | 28 004 | 0 | 0 | 1346 | 0 | 420 | 0 |
| m = 105 | 8 790 | 0 | 0 | 372 | 0 | 0 | 0 |
| m = 2 und 6 (Nachtrag) | 19 615 | 0 | 0 | 726 | 8 | 0 | 0 |
| m = 2 und 15 | 16 287 | 0 | 0 | 664 | 8 | 12 | 0 |
| m = 2 und 105 | 15 394 | 0 | 0 | 824 | 8 | 0 | 0 |
| m = 6 und 15 | 24 348 | 0 | 0 | 896 | 0 | 74 | 0 |
| m = 6 und 105 | 19 033 | 0 | 0 | 502 | 0 | 0 | 0 |
| m = 15 und 105 | 16 077 | 0 | 0 | 474 | 0 | 8 | 0 |
| m = 2, 6 und 15 | 17 671 | 0 | 0 | 648 | 0 | 12 | 0 |

Die Kontrollen 3 (andere Paare) und 4 (Abbau) waren nur für Treffer vorgesehen und entfallen.

**Nachtrag (nach Blick auf Stufe A, nicht festgeschrieben):** √2·√6 = 2√3, im gemeinsamen Körper von √2 und √6 liegt
√3 also. Der Lauf „m = 2 und 6“ prüft das: kein Treffer bei 60° bis Länge 3 mit je 12 Buchstaben. Das ist kein
Ausschluss für alle Längen (anders als in k894 gibt es hier keinen exakten Grund), nur ein leerer Suchlauf.

## Vorab analytisch (nicht blind)

- Schub um die Wandtiefe ½ ln 3 längs einer rationalen Involution S: exp(dS) = (2 + S)/√3, rational bis auf einen
  Faktor, kann nach k894 nie 60° geben. Als Schub schließt Vermutung V1 nicht.
- Die Tiefe als Winkel gelesen (sin θ = tanh d = ½), die Drehung mit sin θ = √3/2 (Casimir-Fläche bei j = ½) und
  Flussabschnitte exp(tG) mit t ∈ (π/3)ℤ schließen nach Definition; das wäre eine Setzung, keine Fundstelle. Diese
  drei Lesarten bleiben die einzigen bekannten Wege zu √3 (V1 bis V3 aus k894), alle gesetzt.

## Einordnung

Hergeleitet (exakt, sympy): die Liste der Zahlkörper der 114 Kandidaten; kein √3. Gesetzt: die Auswahl der Kandidaten
(Wörter bis Länge 2, symmetrischer und antisymmetrischer Teil), Projektoren als Buchstaben, Grenze 24, Paar (f, l).
Nachträglich: die Kombinationsläufe. Rückwärts gelesen: der Kopienschritt kommt im I9-Modenraum weder aus den
Bausteinen (k894) noch aus ihren Spektren (k895); die Zahl √3 steht dort nur in U = exp(2πG/3) selbst.

## Grenzen

- Kandidaten nur aus Wörtern bis Länge 2; längere Wörter können weitere Körper bringen. Quartische Faktoren wurden nur
  gegen m ∈ {3, 2, 5, 6, 7, 15, 105} geprüft. Körper höheren Grads (dritte Wurzeln usw.) sind nicht untersucht.
- Höchstens 24 neue Buchstaben je Lauf (bei m = 2 von 48, bei m = 15 von 36), Wortlänge ≤ 3.
- Keine Wolfram-Gegenprobe (kein Kandidat); Stufe A ist exakt in sympy, Stufe B numerisch (numpy, Toleranz 10⁻⁹).
- Qiskit nicht eingesetzt (keine Schaltung).

## Seed-Liste

Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen). Register v5.16.0 unverändert. OP1 bis OP5 offen.

## Dateien

`k895a_zahlkoerper_sieb.py`, `k895a_out.txt`, `k895a_kandidaten.json`, `k895b_suche.py`, `k895b_out_len2.txt`,
`k895b_out_len3.txt`.
