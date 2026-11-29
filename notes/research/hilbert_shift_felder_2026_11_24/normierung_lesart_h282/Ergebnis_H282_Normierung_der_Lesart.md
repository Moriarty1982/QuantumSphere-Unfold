# Ergebnis H282 (k499): Mit jeder zulässigen Auslese liegt Zuordnung 2 beim gemessenen φ außerhalb des 2σ-Fensters der W-Masse

Stand 29.11.2026. Vorab-Notiz: `Vorab_H282_Normierung_der_Lesart.md` (Commit 3ba0ede, vor der Rechnung). Überwiegend **nicht blind**: Die
Beziehung der beiden Lesarten und die Größenordnung der Zahlen standen vor der Rechnung auf Papier. Blind waren die automatische
Zulässigkeitsprüfung, die Zahlen auf sechs Stellen und die Fenster für φ.

## Urteil
**Widerlegt** (K1 und K2 erfüllt; alle drei zulässigen Auslesen liegen bei φ = x außerhalb des Korridors).

„N1“ und „N2“ aus H281 sind keine zwei Normierungen derselben Größe. Es sind zwei verschiedene Auslesen: H276 liest vom Lichtpunkt P aus, H277
von einer Seite aus. Beide sind je für sich mit dem Anschluss 1 geeicht. Legt man die Auslese fest, ohne auf φ zu schauen, so bleibt für die
Einbettung E2 nur: von P aus β = 0,548959 (−2,58σ), von der Seite aus β = 0,537511 (−66σ). Die Lesart „N2“, die im Fenster lag, gibt es nur mit
Seiten, die sich mit φ mitdrehen.

## Befund
**1. Zwei Auslesen, nicht zwei Normierungen (Teil A, exakt).** Für einen Erzeuger u = t i + m k (Verdrehung t, Spiegel m, u² = m² − t²) und
T = tanh(q s)/q:
- von P aus (Start ψ₀ = 1, k-Anteil zum 1-Anteil; H276): m·T;
- von der Seite e₊ aus (H277): A·T mit A = t − m; von e₋ aus: B·T mit B = t + m.
- Also ist die Lesart von P aus die halbe Differenz von Rückweg- und Hinweg-Lesart, m = (B − A)/2. Beim reinen Spiegel stimmen alle überein.
  Bei u² = 0 ist die Lesart von P aus halb so groß wie die von der Seite. Eicht man beide mit dem Anschluss 1 (H275), so unterscheidet sich die
  Tiefeneinheit um den Faktor 2 und q² um den Faktor 4. Daher kamen die zwei Zahlen in H281.

**2. Sieben feste Auslesen an E2 (Teil B).** ψ_φ = −e^{−2iφ}(i + j) = −sin 2φ (1 + k) − cos 2φ (i + j).

| Auslese | Steigung bei φ = 0 | bei φ = 0 gleich der Tiefe (Z2) | β bei φ = x | z | zulässig |
|---|---|---|---|---|---|
| von P: i-Anteil / 1 | −1 | ja | 0,548959 | −2,58 | **ja** |
| von P: j-Anteil / 1 | −1 | ja | 0,548959 | −2,58 | **ja** |
| von P: k-Anteil / 1 | 0 | nicht prüfbar | 0,5 | −275 | nein |
| von Seite e₊ (Einheit j) | −1 | nein, d/(1 + d) | 0,3439 | – | nein |
| von Seite e₋ (Einheit j) | −1 | nein, d/(1 − d) | 1,1174 | – | nein |
| von Seite f₊ (Einheit k) | −2 | ja | 0,537511 | −65,7 | **ja** |
| von Seite f₋ (Einheit k) | 0 | nicht prüfbar | – | – | nein |

- Von P aus: β = tanh(p tan 2φ)/tan 2φ, also q² = tan² 2φ = 0,006292. Das ist fast die Zahl „N1“ aus H281 (dort sin² 2φ). m_W = 80,3421 GeV.
- Von der Seite f₊ aus: Der Hinweg −cos 2φ (i + j) ist rein, der Rest −sin 2φ (1 + k) ist ein Vielfaches des Seitenprojektors. Die Lesart ist
  p (1 − e^{−y})/y mit y = p tan 2φ. Die Abweichung ist **erster** Ordnung in φ (−2,1 %).
- Die Seiten der Einheit j scheiden aus: Dort hat schon ψ₀ einen Diagonalanteil, und die Lesart ist bei φ = 0 nicht linear.

**3. Die Vergleichswerte (Teil C, außerhalb der Wertung).**

| Lesart | β | z | im Korridor | Grund für den Ausschluss |
|---|---|---|---|---|
| N1 (Betrag des Spiegelanteils, von P) | 0,548961 | −2,57 | nein | Betrag statt Koeffizient (Z4); praktisch gleich der zulässigen Lesart von P |
| N3 (euklidischer Betrag aller Anteile, von P) | 0,549133 | −1,63 | ja | kein Amplitudenverhältnis (Z4) |
| N2 (Hinweg-Rate 1) | 0,549220 | −1,15 | ja | Seiten senkrecht zum Spiegelanteil von ψ_φ, also um 2φ = 4,54° mitgedreht (Z3) |

Die Rechnung bestätigt, dass N2 genau die Seitenlesart mit mitgedrehten Seiten ist (0,5492195306 in beiden Rechnungen). Von der Gegenseite
derselben mitgedrehten Wahl aus wäre die Lesart 0,0396.

**4. Fenster für φ (Teil D, blind).** Von P aus lässt der Korridor |φ| ≤ 0,03237; x = 0,03958 liegt 22 % darüber. Von der Seite f₊ aus lässt
er nur −0,0016 ≤ φ ≤ +0,0008. Die Kontroll-Einbettungen E1 und E2′ haben keine zulässige Auslese.

## Was das für Zuordnung 2 heißt
- Die Struktur aus H281 bleibt: „Im = i · Re bei gleicher Stärke“ ist dieselbe Aussage wie „Spiegel und Verdrehung gleich stark“, und bei φ = 0
  ist u² = 0.
- Mit dem gemessenen φ passt die Lesart ½ ln 3 dann nicht mehr in den 2σ-Korridor. In der günstigsten zulässigen Auslese (von P aus, wie in
  H276 und H280) fehlen 0,6σ bis zur Korridorgrenze; ein Ausschluss bei 3σ ist das nicht. In der Auslese von einer Seite aus ist der Abstand groß.
- Die Richtung steht fest: φ senkt β in jeder zulässigen Auslese und führt vom Zählpostulat weg.
- Wer Zuordnung 2 annimmt, muss also entweder die Lesart ½ ln 3 für die Wand zu M aufgeben oder eine φ-abhängige Wahl der Seiten begründen.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt, Python und Wolfram in verschiedenen Darstellungen):** Beziehung der Auslesen; Steigungen; Linearität bei φ = 0; die
  geschlossenen Formen tanh(p tan 2φ)/tan 2φ und p (1 − e^{−y})/y; N2 als Auslese mit mitgedrehten Seiten; Fenster für φ.
- **Gesetzt:** Einbettung E2 und die Lesart von ψ als Erzeuger (aus H281); Anschluss 1 (H275); Tiefe ½ ln 3; die Zulässigkeitsbedingungen
  Z1 bis Z4, insbesondere „die Auslese hängt nicht von φ ab“ und „Verhältnis zweier Amplituden“; die Liste der sieben Auslesen.
- **Nachträglich:** nichts.
- **Berichtigung:** Der erste Python-Lauf brach in Teil B ab, weil die Lesart von der Seite e₋ bei φ = 0 und Tiefe 1 divergiert (Nenner null).
  Der Fall wird jetzt als unendliche Abweichung gezählt. Abgelegt ist nur der vollständige Lauf.

## Look-elsewhere
Sieben Auslesen einer festen Liste, drei zulässig, keine im Korridor. Die beiden Lesarten im Korridor (N2, N3) verletzen je eine vorab
festgelegte Bedingung. Die Bedingungen wurden in Kenntnis der Größenordnung der Zahlen formuliert (nicht blind); sie sind aber unabhängig von
den Daten begründet (keine Wahl nach φ; Amplitudenverhältnis wie b/a in r70.5).

## Folge (wie vorab festgelegt)
- Register bleibt beim Zählpostulat. φ bleibt Messzahl. OP1 und OP3 bleiben offen. Keine Companion-Runde aus diesem Thread.
- Kurztext: Ergänzung H282 in `../null_fluss_h276/Kurzfassung_fuer_Artikel.md`; sie ersetzt für die Artikel den Halbsatz „je nach Normierung
  knapp innerhalb oder außerhalb“ aus der Ergänzung H281. H281 selbst bleibt stehen.
- Offen bleibt aus H281: Was unterdrückt in E2 das Rechtsgewicht von G für die Sektoren?

## Werkzeuge und Grenzen
Python (mpmath mit 40 Stellen, numpy, sympy; `k499_test_h282.py`). Wolfram Language exakt und symbolisch in eigener Darstellung
(`k499b_gegenprobe.wl`). Alle gemeinsamen Zahlen stimmen auf die gezeigten Stellen überein. Qiskit und HDL-Vergleich nicht einschlägig.
Grenzen: Zwei-Wand-Algebra; sieben Auslesen einer Bauart (Start 1 oder ein Seitenprojektor, Verhältnis zweier Koeffizienten); Messwerte der
W-Masse wie k358/k488.

Vergeben: H282, k499. Nächste frei: H283, k500 (vor Vergabe gegen `main` und offene Zweige prüfen).
