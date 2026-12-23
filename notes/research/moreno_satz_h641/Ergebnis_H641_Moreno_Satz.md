---
test: H641
blind: partial
not_blind: [Satz A, Satz B, Folgerung C und der ganze Beweis (vor der Vorab-Notiz von Hand geführt, Kriterium a), die Proben b1 bis b5 (prüfen Aussagen, die der Beweis schon gibt), die Ansage A1 (16 auf den Oktonionen, vorab von Hand), die nach dem Gegenlesen eingearbeiteten Kleinigkeiten im Wortlaut]
---
# Ergebnis H641 (k916): Morenos Satz über alternative Elemente, selbst bewiesen

**Stand:** 23.12.2026. Vorab-Notiz `Vorab_H641_Moreno_Satz.md` (Commit f009075, vor jeder Rechnung). Satz und Beweis:
`beweis_v5_r158.tex` (Commit 3015f47, englisch; wörtlich als Abschnitt v5-r158.2 in den Rundentext übernommen). Wahl des Autors
vom 23.12.2026 auf der Karte nach H640: „Morenos Satz selbst beweisen“. Bild: `k916_rho.png` (Skript `k916_bild.py`).

## Urteil

**Trägt nach Wortlaut der Vorab-Regel** (a, b, c und d erfüllt). Der Test war überwiegend nicht blind: Der Beweis stand vor
der Vorab-Notiz von Hand. Blind waren nur die Zahlen der Ansage A2 (Stufen 4 und 5) und die Gegenprobe.

- **a (Beweis): erfüllt.** Der Text beweist Satz A und Satz B für alle n ≥ 3 nur mit der Verdopplungsformel, Lemma v5-r155.3
  und elementarer linearer Algebra. Zwei unabhängige Gegenleser (Modell-Instanzen) fanden keinen Fehler und keine Lücke. Der
  zweite hat den Beweis gezielt angegriffen (eigene Implementierung, 166 Proben, Suche nach Gegenbeispielen) und nichts
  gefunden. Beide nannten Kleinigkeiten im Wortlaut; sie sind eingearbeitet (unten einzeln), ohne dass sich eine Aussage oder
  ein Schluss ändert. Die geänderten Stellen hat eine dritte Instanz gegen die Berichte gelesen.
- **b (exakte Proben): erfüllt.** Python, ganze Zahlen, Saat 641, je Probe 200 Stichproben: b1 (Adjunktion, Flexibilität,
  linearisierte Form, k = 1 bis 6), b2 (Spur, n = 3 bis 6), b3 (Regeln für u und vier Assoziator-Formeln, n = 3 bis 6), b4
  (Formel für das Quadrat der Linksmultiplikation, n = 3 bis 5), b5 (Satz A direkt auf den Stufen 4, 5, 6, also n = 3, 4, 5,
  in allen drei Fällen). Zusammen 109 Teilproben, keine Abweichung.
- **c (Ansagen): erfüllt.** A1: Auf den Oktonionen ist Σ_k |(a, e_k, b)|² = 16 (|a|²|b|² − ⟨a, b⟩²) in 200 von 200 Paaren
  exakt. A2: Der Quotient ρ hat auf den Sedenionen (n = 4) das Minimum 16 und das Maximum 80, auf Stufe 5 das Minimum 8 und
  das Maximum 336 (je 200 Starts). Das Minimum liegt weit über der Schwelle 10⁻³, kein Wert unter 10⁻⁸.
- **d (zweites Werkzeug): erfüllt.** Wolfram mit eigener Verdopplung rechnet b2, b4, b5 und A1 exakt nach und findet für A2
  dieselben vier Werte auf 6 Stellen, an den übergebenen Stellen und in eigener Suche. 60 von 60 Wertepaaren gleich.

Die Erwartung der Vorab-Notiz („trägt“) ist eingetreten.

Die schwächste Stelle ist wie in H638 bis H640 Kriterium a: Den Beweis hat das Modell geschrieben, das auch die Kriterien
gesetzt hat; gelesen haben ihn weitere Modell-Instanzen. **Kein Mensch hat den Beweis geprüft.** Der Satz selbst ist bekannt
(Moreno 2004), neu ist hier nur, dass er im Bestand ohne Zitat steht und der Fall der Oktonionen mit abgedeckt ist.

## Was bewiesen ist

Turm A₀ = ℝ, A_{k+1} = A_k × A_k mit (a, b)(c, d) = (ac − d̄b, da + bc̄). Ein Element x heißt alternativ, wenn (xx)y = x(xy)
für alle y gilt. „Rein“ heißt Realteil null.

- **Satz A (Morenos Theorem 3.3).** Sei n ≥ 3 und seien a, b reine Elemente von A_n. Dann ist (a, b) genau dann ein
  alternatives Element von A_{n+1}, wenn a und b alternative Elemente von A_n und linear abhängig sind.
- **Satz B.** Sei n ≥ 3 und seien a, b rein mit (a, x, b) = 0 für alle x. Dann sind a und b linear abhängig.
- **Folgerung C.** Der letzte Satz von Teil 5 des Satzes aus H640 (die Sorte der Standard-Kopie sind genau die Kopien aus
  alternativen Elementen) hängt nicht mehr an einem zitierten Satz. Der Induktionsanfang (jedes Oktonion ist ein
  alternatives Element) benutzt weiter die Standardtatsache F1; das stand so schon in H640.

Der Weg in sieben Schritten:

1. Adjunktion ⟨xy, z⟩ = ⟨y, x̄z⟩ = ⟨x, zȳ⟩ auf jeder Stufe (Induktion).
2. Flexibilität (xy)x = x(yx) auf jeder Stufe (Induktion), daraus (x, y, z) = −(z, y, x).
3. Spur: Σ über die Basis von |a e_x|² ist 2ⁿ |a|².
4. Rechenregeln für u = (0, 1) und für Elemente senkrecht zu 1 und u.
5. Formel: Für reine a, b und X = (a, b) ist X(X(c, d)) = (𝒜c + S d̄, 𝒜d − S c̄) mit 𝒜 = L_a² + L_b² und S(x) = (a, x, b).
   Also ist X genau dann alternativ, wenn 𝒜 = −(|a|² + |b|²) und S = 0.
6. Satz B: Wäre S = 0 für unabhängige a, b, dann dürfte man a senkrecht zu u und beide normiert wählen. Es folgt
   b = −s·(au) + q·u und daraus a·x = 0 für alle x senkrecht zu 1, a, au, u. Dann hätte L_a die Spurgröße 4. Sie ist aber
   2ⁿ ≥ 8. Bei n = 2 wäre 4 = 4, und dort ist Satz B auch falsch (Quaternionen sind assoziativ).
7. Satz A aus 5 und 6.

## Zahlen

### b und c, Python (`k916_moreno_satz.py`, Ausgabe `k916_out.txt`)

| Teil | Teilproben | Abweichungen |
|---|---|---|
| v0 (Zusatz: Basistafel gegen die Rekursion) | 6 | 0 |
| b1 | 18 | 0 |
| b2 | 8 | 0 |
| b3 | 48 | 0 |
| b4 | 6 | 0 |
| b5 | 17 | 0 |
| c (A1, A2) | 5 | 0 |
| Zusatz (Schranke für int64) | 1 | 0 |

`PASS = 109, FAIL = 0`, Laufzeit 239 s. In b5 (i) waren von je 200 Fällen 120 mit λ ≠ 0, 40 mit λ = 0 und 40 mit a = 0; in
b5 (iii) 134 mit λ ≠ 0 und 66 mit b = 0.

A2, der Quotient ρ(a, b) = Σ_k |(a, e_k, b)|² / (|a|²|b|² − ⟨a, b⟩²):

| n | Algebra | Minimum | Maximum | Werte auf Paaren von Basiselementen (Wert: Anzahl) |
|---|---|---|---|---|
| 3 | Oktonionen | 16 (exakt, A1) | 16 (exakt, A1) | 16 überall |
| 4 | Sedenionen | 16,0000000000 (200 von 200 Starts) | 80,0000000000 (200 von 200) | 16: 42, 48: 63 |
| 5 | A₅ | 8,0000000000 (160 von 200; 40 enden bei 16) | 336,0000000000 (200 von 200) | 16: 126, 48: 84, 80: 84, 112: 171 |

### d, Wolfram (`k916b_gegenprobe.wl`, Ausgabe `k916b_out.txt`)

Verglichen sind 12 Summen zu b2, 9 Normquadrate und die Zahl der Abweichungen zu b4, 24 Werte zu b5 (null und nicht null), 5
Werte und die Zahl der Abweichungen zu A1 und 8 Werte zu A2 (vier an den übergebenen Stellen, vier aus eigener Suche).
`paare = 60, ungleich = 0` (`k916d_out.txt`). Eigene Suche in Wolfram auf Stufe 5: Minimum 8 in 7 und 16 in 5 von 12 Starts,
Maximum 336 in 11 von 12 Starts (einmal ein Nebenmaximum 334,9659).

## Kleinigkeiten aus dem Gegenlesen (eingearbeitet)

Keine ändert eine Aussage oder einen Schluss:

- „What is used“ sagt jetzt, dass die Beschränkung der Hilfsmittel für A und B gilt und Folgerung C weiter F1 benutzt.
- Die Überschrift sagt, dass Morenos Theorem 3.3 Teil A ist (B ist ein Schritt seines Beweises).
- Lemma 5 (b) schreibt die drei benutzten Gleichungen aus.
- Im Beweis von B: genauer Verweis auf Lemma 5 (a), (b); ein Halbsatz, warum b′ in D liegt; Verweis bei (ax)u = −u(ax);
  ⟨a(ax), ax⟩ = 0 steht ausdrücklich da.
- Schreibweise c̄·a statt eines Strichs, der als Konjugation des Produkts gelesen werden kann.

Berichte: `gegenlesen/Gegenlesen_1_Beweis.md`, `gegenlesen/Gegenlesen_2_Angriff.md` (mit `gegenlesen_2_pruefung.py` und
`gegenlesen_2_out.txt`), `gegenlesen/Gegenlesen_3_Aenderungen.md`.

## Was das heißt

- Die Aussage aus H640 „die Sorte der Standard-Kopie sind genau die Kopien aus alternativen Elementen“ steht jetzt auf einem
  Beweis im Bestand. Die Lücke in Morenos Beweis für die Oktonionen (L3 aus H640) fällt weg, weil Satz B den Fall n = 3
  ohne Sonderweg enthält.
- Für das Modell ändert sich nichts: Auf der Stufe der Sedenionen gibt es weiter eine Sorte, keine Kopie ist ausgezeichnet,
  B4 und P3 bleiben gesetzt.
- Der Test ist Absicherung, keine neue Physik.

## Hergeleitet, gesetzt, nachträglich

- **Hergeleitet:** Satz A, Satz B, die Lemmata v5-r158.4 bis 8 (darunter Flexibilität und Adjunktion für alle Stufen, die im
  Bestand bisher nicht bewiesen waren), Folgerung C.
- **Weiter benutzt, nicht bewiesen:** F1 (Oktonionen alternativ) für den Induktionsanfang in H640 Teil 5. Der erste Gegenleser
  merkt an, dass auch das aus der Verdopplung folgen würde; das ist hier nicht ausgeführt.
- **Zitiert:** nichts mehr für Teil 5. Der Satz über die volle Automorphismengruppe (H640 Teil 6) bleibt zitiert.
- **Gesetzt:** nichts Neues.
- **Nur umbenannt:** nichts.
- **Nachträglich bemerkt, kein Befund der Vorab-Regel, nicht bewiesen:** Die Extremwerte von ρ sind runde Zahlen (16 und 80
  auf Stufe 4; 8 und 336 auf Stufe 5) und werden nicht auf Paaren von Basiselementen angenommen; auf Stufe 5 liegt das Minimum
  8 unter dem kleinsten Basiswert 16. An den Extremstellen sind die Anteile längs u praktisch null. Der zweite Gegenleser gibt
  für die Familie b = −s·ã + q·u die exakte Formel ‖S‖² = 4 (q²|a|²(2ⁿ − 4) + s² Σ über H^⊥ von |a(ax)|²) an. Ob das Minimum mit
  wachsender Stufe weiter fällt, ist offen; der Satz sagt nur, dass es nie null ist.
- **Rückwärts bestimmt:** nichts; es gehen keine Messwerte ein.

## Mängel der Vorab-Notiz

- Fast alles stand vor der Rechnung fest. Die Kriterien b und d prüfen Aussagen, die der Beweis schon gibt; sie sichern gegen
  Rechenfehler im Beweis, sind aber kein blinder Test.
- A2 verlangte nur „Minimum über 10⁻³“. Eine angesagte Zahl für die Stufen 4 und 5 wäre schärfer gewesen.
- Kriterium a verlangt Gegenleser, legt aber nicht fest, dass einer ein Mensch sein muss. Das bleibt die Grenze.

## Prüfungen und Grenzen

- Werkzeuge: Python (exakt in ganzen Zahlen; nur A2 in Gleitkomma mit scipy), Wolfram Language über das MCP-Werkzeug (eigene
  Verdopplung als Vorzeichentabelle). Qiskit nicht eingesetzt (kein Schaltkreis). Kein Lean: Der Beweis ist nicht formal
  geprüft.
- Die Wolfram-Ausgabe in `k916b_out.txt` ist von Hand aus dem MCP-Werkzeug übertragen; der erste Aufruf der eigenen Suche lief
  in die Zeitgrenze von 60 s und wurde je Stufe mit weniger Starts wiederholt (steht im Kopf der Datei).
- Die Proben b5 (iii) nehmen zufällige nicht alternative a; besondere Fälle hat der zweite Gegenleser gezielt gesucht (552 und
  323 abhängige, nicht alternative Paare auf n = 4 und 5).
- Nachgerechnet ist bis n = 5 (b4, b5, A2) bzw. n = 6 (b1 bis b3). Für größere n trägt nur der Beweis.
- Morenos Arbeit ist für H640 gelesen; ob der Beweis hier neu ist, ist nicht geprüft und wird nicht behauptet. Der Schritt B
  für reine Elemente steht bei Moreno als Folge seines Theorems 2.3 (ab Dimension 16).
- Frames: Der Test ist reine Algebra ohne Frame-Abbildung (Frame-Werkzeug-Matrix: kein Werkzeug mit Frame-Bezug benutzt).

## Seed-Liste

Gleich (6 Zahlen, 1 Bit, 8 Setzungen). Kein Eintrag konnte fallen; P3 und B4 sind nicht berührt. Register v5.16.0 unverändert,
OP1 bis OP5 offen.

## Nächste Nummern

H642, k917, v5-r159 (vor Vergabe gegen main und offene Zweige prüfen).
