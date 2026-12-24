---
test: H651
blind: partial
not_blind: [die drei in der Vorab-Notiz genannten Handwerte zu b, die Erwartung zu c, die Kontrollen K0 und die drei Kontrollen in d, die Erwartung des Urteils, die Formeln q_E und q_K auf der Kern-Ebene; nicht als nicht blind genannt, aber vorher bekannt: tanh(½ ln 3) = ½ (H589)]
---
# Ergebnis H651 (k926): Eine relationale Zählung mit Übergangsgewichten der Frame-Zustände gibt den Rest zwischen Zählwert und ½ ln 3 nicht

**Stand:** 24.12.2026. Vorab-Notiz `Vorab_H651_Rest_aus_Ablesung.md` (Commit 0f15a03, vor jeder Rechnung, unverändert).
Rechnung `k926_rest_ablesung.py` → `k926_out.txt`, `k926_daten.json`; Gegenprobe `k926b_gegenprobe.wl` → `k926b_out.txt`
(Wolfram über den Evaluator, FindRoot mit 30 Stellen); Wertevergleich `vergleich.json`; Bild `k926_bild.png`. Wahl des
Autors vom 24.12.2026 (Karte „OP1: Rest aus der Ablesung“). Hypothese, Kriterien und Urteil: Claude Fable 5.2; Rechnung,
Gegenprobe und Bestandssuche: kleinere Modelle (Sonnet, Haiku). Kein Mensch hat geprüft.

## Urteil: widerlegt (nach Wortlaut der Vorab-Regel)
a ist nicht erfüllt, b, c und d haben keinen Treffer, der zählt, und e ist nicht erfüllt. Der Rest
β_sym − ½ ln 3 = 9,949664·10⁻⁵ (relativ 1,81099·10⁻⁴) folgt aus keiner der vorab festgelegten relationalen Ablesungen.
OP1 bleibt offen, der Zählwert bleibt Zählpostulat, ½ ln 3 bleibt Alternativlesart.

## Befunde
Kontrolle K0 bestanden: γ_L = 1,864699764609, β_sym = 0,549405640975, ½ ln 3 = 0,549306144334.

| Teil | Befund | Status |
|---|---|---|
| a | Auf der Kern-Ebene Sym^k(x₀, x_e) gilt q_E^k exakt (15 von 15). Im Turm gilt die Potenzform nur für k = 1 (6 von 24 Zeilen). Ab k = 2 weichen die Übergangsgewichte der Frame-Zustände in W_k ab und hängen von n ab, zum Beispiel (R, M) bei k = 2: 0,6259 (n = 4), 0,6015 (n = 8) gegen 0,5900; (M, T) bei k = 3, n = 4: 0,0275 gegen 0,3616. Größter Rest 0,409. | nicht erfüllt (blind) |
| a, Form K | Die Handformel q_K der Vorab-Notiz war falsch herum: Die dort definierte Größe ist mit der Metrik diag(1, −1) gleich (1 − t₁t₂)²/((1 − t₁²)(1 − t₂²)) = cosh²(s₁ − s₂), nicht sech². M und T sind auf der Kern-Ebene K-orthogonal (q = 0), P ist K-null (Gewicht nicht definiert). Im Turm ist (M, T) für gerades k nicht null (1/9 bei n = 4, k = 2; 1/49 bei n = 8, k = 2). | Fehler der Vorab-Notiz |
| b | 140 von 200 Kombinationen haben eine Lösung in (0, 1). Im Fenster A liegen zwei, beide exakt auf ½ ln 3: Q10 mit N = 1, p = ½, e = k und Q10 mit N = 2, p = ½, e = k + 1. Beide heißen q* = ¼, also tanh β = ½, und das ist die bekannte Identität artanh ½ = ½ ln 3 (H589, H486 K3). Kein Wert liegt streng bei β_sym. Die nächsten echten Werte: 0,555747 (Q6, N = 2, p = ½, e = c_k; +0,0063), 0,558867 (Q4, N = 2, p = 1, e = c_k), 0,538535 (Q2, N = 2, p = ½, e = √(k(k + 2))). Zufall: 21 Werte in [0,50; 0,60], μ = 0,0168 für einen strengen Treffer, Poisson-p = 0,0167 > 0,01. | nicht erfüllt |
| c | ρ₁* = 0,999743768690 (ln = −2,5626·10⁻⁴), ρ₂* = 1,000199013081 (ln = +1,9899·10⁻⁴). In je 80 Vergleichen kein Treffer; der kleinste relative Abstand ist 157 bzw. 203 (Schwelle 0,05). Das kleinste |ln Qi^(±p)| ist 0,0406 (die Handabschätzung „größer als 0,2“ war zu grob, am Befund ändert das nichts). | nicht erfüllt |
| d | (Z): 0,475704 (r = −∞, Kontrolle), 0,521158 (−1), 0,549406 (0, Kontrolle), 0,577350 (1), 0,597528 (2), 0,625503 (+∞). (T): 0,549306 (−∞, Kontrolle), 0,403357 (−1), 0,373116 (0), 0,346574 (1), 0,327129 (2), 0,264024 (+∞). Unter den neun übrigen kein strenger Treffer; am nächsten (Z, −1), 0,028 unter beiden Zielen. | nicht erfüllt |
| e | e1: Der Bestand hat einen Überlapp als Gewicht einer Zählung schon geprüft: r67.3 (H165 K-b), Σ_j 2·|⟨j;K₁|j;S⟩|² = 2β²/(1 − β²) = γ_L − 1, „Summe = 1“ nur bei β² = ⅓, am Zählwert 0,8647, dort widerlegt. Das ist Q8 mit N = 2, p = 1, e = k dieser Liste. Eine tragende Stelle gibt es nicht. e2: Die Zählregel steht überall als Postulat (r67.P, r09.2); keine Stelle bezieht „Summe = 1“ auf zwei Ablesungen. | nicht erfüllt |

Wolfram: 156 von 156 Wertepaaren gleich (140 Werte aus b, 12 aus d, β_sym, Kette, ρ₁*, ρ₂*), größte relative Abweichung
3·10⁻²². Teil a ist nur in Python gerechnet.

## Was das heißt
1. **Der Rest ist kein relationaler Faktor.** Um den Zählwert auf ½ ln 3 zu bringen, bräuchte man je Spin einen Faktor
   0,99974; umgekehrt 1,00020. Die Übergangsgewichte zwischen den Frame-Zuständen von R, M, P und T liegen alle weit von 1
   (das nächste bei 0,96). Kein Paar von Ablesungen aus dieser Liste erzeugt eine so kleine Korrektur.
2. **Der Rest ist auch nicht „eine Seite gegen beide Seiten“.** Die Familie der Potenzmittel zwischen einseitigem und
   zweiseitigem Exponenten verbindet die zwei Zahlen nicht: In der Abbildung (Z) läuft β von 0,476 bis 0,626, in (T) von
   0,549 bis 0,264. Die zwei Zahlen sind die zwei Kontrollen an verschiedenen Enden verschiedener Abbildungen.
3. **Die relationale Zählung gibt keine Zahl bei β_sym.** Die zwei Treffer bei ½ ln 3 sind die Gleichung tanh β = ½ in
   der Lesart β = Tiefe. Neu ist daran nur die Schreibweise als Zählung („ein Zustand je Spin, Amplitude tanh^k β,
   Summe = 1“); der Inhalt steht in H589.
4. **Im Turm sind die Frame-Zustände keine Tensorpotenzen.** Die Potenzform der Übergangsgewichte gilt nur für Spin ½.
   Ab k = 2 tragen die Frame-Zustände in W_k Anteile außerhalb der Kern-Ebene, und die Gewichte hängen von der Stufe ab.
   Eine relationale Zählung im Turm wäre also eine andere Rechnung als die der Kern-Ebene; sie ist hier nicht gemacht.

## Mängel der Vorab-Notiz
- Die Formel für q_K war der Kehrwert der definierten Größe. Q7 bis Q10 wurden wie ausgeschrieben gerechnet; als
  Übergangsgewichte der Form K sind Q7 und Q9 damit nicht gedeckt (ihr Kehrwert wäre größer als 1 und gäbe keine Lösung).
- Die zwei Kombinationen mit tanh β = ½ hätten als nicht blind genannt werden müssen.
- Bei der Vorwissen-Prüfung übersehen: r67.3 (H165 K-b) hat den Überlapp als Zählgewicht schon geprüft und widerlegt.
- Die Zufallsschwelle zählt doppelte Werte mit (109 verschiedene unter 140); das Urteil hängt nicht daran.

## Hergeleitet / gesetzt / nur umbenannt / nachträglich
- Hergeleitet (exakt bzw. auf 30 Stellen, zwei Werkzeuge): die 140 Lösungen, ρ₁*, ρ₂*, die zwölf Werte der
  Potenzmittel-Familie; auf der Kern-Ebene q_E^k; M ⟂ T und P null in der Form K.
- Gesetzt: die Liste der Relationen, N, p, e(k), die Lesart β = Tiefe bei Q9 und Q10, „Summe = 1“.
- Nur umbenannt: tanh β = ½ als Zählung mit einem Zustand je Spin.
- Nachträglich, kein Befund: die Abweichung von der Potenzform im Turm (Werte in `k926_out.txt`); in der Form K ist
  (M, T) im Turm für gerades k ein reiner Bruch (1/9, 1/49). Nicht weiter geprüft.

## Grenzen
Endliche Liste von 200 Kombinationen auf der Kern-Ebene; Turm nur für Teil a und nur in Python; keine Zählung mit den
tatsächlichen Turm-Gewichten; Bestandssuche mit kleinem Modell, die Fundstelle r67.3 von mir nachgelesen.

## Seed-Liste
Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen). Kein Eintrag berührt. Register v5.16.0 unverändert, OP1–OP5 offen.

## Nachtrag vom 24.12.2026 (nach dem Gegenlesen der Buchführung, Urteil unverändert)
- **Zur Urteilsregel.** Die Vorab-Regel deckt den eingetretenen Fall nicht wörtlich: In b gibt es zwei strenge Treffer
  nach der Abstandsdefinition, aber das Kriterium b ist nicht erfüllt (Poisson-p 0,0167 > 0,01), und a ist nicht erfüllt.
  „Trägt teilweise“ und „nur umbenannt“ setzen a voraus. „Widerlegt“ gilt hier in der Lesung „kein erfülltes Kriterium
  unter b, c, d und keine Bestandsstelle“. Das ist ein Mangel der Vorab-Notiz (Fall „a nicht erfüllt, Treffer nur in
  einer bekannten Identität“ nicht vorgesehen). In der Sache ist der einzige Treffer eine Umbenennung von H589.
- **Zu „das nächste bei 0,96“.** 0,960 ist die Amplitude Q5^(1/2) am Zählwert (|ln| = 0,0406). Das Übergangsgewicht Q5
  selbst ist 0,922.
- **Zur Form K.** Die Gleichheit mit cosh²(s₁ − s₂) gilt nur für |t| < 1. Für T (t = 1/β) gibt es kein reelles s; dort
  gilt nur die rationale Form.
