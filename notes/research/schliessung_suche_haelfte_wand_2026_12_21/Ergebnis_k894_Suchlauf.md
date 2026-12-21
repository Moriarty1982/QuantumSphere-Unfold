test: k894 (Erkundung, keine H-Nummer)
blind: partial
not_blind: [Winkelspektrum k894c, Rationalitäts-Grund k894d, Deutungen V1 bis V3]

# Ergebnis k894: Suchlauf nach einer Schließung „Hälfte an der Wand“ (Erkundung)

Stand 21.12.2026. Festschreibung vor dem Lauf: `Festschreibung_k894_Suchlauf.md` (Commit 76cd4e1).
Erkundung ohne Urteil. Frame: reeller 16-dimensionaler Modenraum der I9-Sonden (H512-Basis), keine Übertragung.

## Kurz

Das Suchprogramm findet **keine** Schließung. Aus den 16 festgeschriebenen Bausteinen ohne U gibt es bis Wortlänge 4
kein Paar von Alternativen, das sich auf dem Paar (f, l) um einen Kopienschritt (60° oder 120°) unterscheidet, auch
nicht für die 49 anderen Paare. Der Grund ist exakt und gilt für jede Wortlänge: alle Bausteine sind bis auf einen
Faktor rationale Matrizen, deshalb hat jeder erreichbare Drehwinkel einen rationalen Tangens, und tan 60° = √3 ist
irrational. Die fehlende Zutat ist also genau die Zahl √3.

## Was festgeschrieben war und was herauskam

| Lauf | Alternativen | 60°/120° (Ziel S) | 30°/150° | 45°/135° | übrige falsche Winkel |
|---|---|---|---|---|---|
| Bestand, Länge ≤ 2 | 75 | 0 | 0 | 16 | 0 |
| Bestand, Länge ≤ 3 | 357 | 0 | 0 | 72 | 0 |
| Bestand, Länge ≤ 4 | 1927 | 0 | 0 | 400 | 0 |
| T̂ durch Haar-Matrix ersetzt, Länge ≤ 4 (5 Saaten) | 3271 | 0 | 0 | 368 | 0 |
| 49 andere Paare, Länge ≤ 4 | je Paar | 0 von 49 | 0 | kommt vor | nicht gezählt |

Abbau (Länge ≤ 4): ohne T̂, ohne Wand, ohne Projektoren, nur orthogonal, nur T̂ + Projektoren, nur T̂ + Wand: überall
0 Treffer für Ziel S. Ausgaben: `k894_out_len2.txt`, `k894_out_len3.txt`, `k894_out_len4.txt`.

Ziel W (schwach, |r₁₂| = ½): 426, 1480 und 6807 Paare bei Länge ≤ 2, 3, 4. Das Ziel trennt nicht: ½ entsteht schon
aus den Projektoren bei 45° (cos² 45° = ½) und kommt häufiger vor als jeder falsche Wert (nächste: 1/√2 mit 1623,
1/5 mit 2208 bei Länge ≤ 4). Ziel W war zu schwach gewählt; es sagt nichts über den Kopienschritt.

Nach der Festschreibung gilt: kein Kandidat, nichts auffällig.

## Rückwärts gelesen: warum nicht (nachträglich, nicht blind)

**Winkelspektrum (k894c).** Für alle Paare, deren Bilder in derselben Ebene liegen, wurde der Drehwinkel bestimmt.
Bei Länge ≤ 4 kommen 17 Winkel vor, bei Länge ≤ 5 (9860 Alternativen) 100. Ohne T̂ oder ohne Wand, und mit einer
Haar-Matrix statt T̂, bleiben nur 45° und 90°. Die übrigen Winkel entstehen nur aus T̂ zusammen mit den
Wand-Buchstaben, zum Beispiel arctan ½ = 26,565° (N₋ gegen T̂·X₋₊), arctan 2 = 63,435° (N₊ gegen T̂·N₊),
arctan ⅓, arctan 3, arctan ¾, arctan 4/3. Die nächsten Winkel an 60° bei Länge ≤ 5 sind 59,859° (tan = 31/18) und
59,036° (tan = 5/3). Mit wachsender Länge werden die Winkel dichter; Nähe zu 60° ist deshalb kein Befund.

**Grund (k894d, exakt in sympy).** Jeder der 16 Buchstaben ist eine rationale Matrix mal einem Faktor (1, ½, ⅛ oder
1/√15 bei T̂), und (f, l) ist eine rationale Matrix durch √2. Also ist jedes Bild W·(f, l) eine Zahl mal eine rationale
Matrix, jede Verbindung M zwischen zwei Alternativen eine Zahl mal eine rationale 2×2-Matrix, und für M = c·R(θ) ist
tan θ rational. tan 60° = √3 und tan 30° = 1/√3 sind irrational. Ziel S und das Geschwister 30° sind damit für jede
Wortlänge unerreichbar. Probe: alle 100 Winkel bei Länge ≤ 5 haben tan = p/q mit Nenner ≤ 242.

Hergeleitet (exakt): die Unerreichbarkeit von 60° aus den 16 Bausteinen. Gesetzt: die Wahl der Bausteine, des Paars
(f, l) und der Zielbedingung. Nachträglich: das Winkelspektrum und der Rationalitäts-Grund (beide nicht festgeschrieben).

## Wo √3 im Bestand vorkommt: drei Vermutungen für einen H-Test (nachträglich, ungeprüft)

Eine Schließung braucht einen Baustein, der √3 mitbringt. Im Bestand tragen diese Stellen die Zahl:

- **V1, Wandtiefe.** cos 60° = ½ = tanh(½ ln 3) und sin 60° = √3/2 = sech(½ ln 3) (exakt, k894d). Der Kopienschritt
  auf dem Paar wäre die Tiefe ½ ln 3 der Wand (H288, H589), als Winkel gelesen (Gudermann-Abbildung, wie die
  Identitäten cos 2α = sech 2ε in H582). Vermutung: ein Durchgang durch die Wandtiefe wirkt auf dem Paar als U.
  Vorsicht: ½ ln 3 ist die Alternativlesart, nicht der Registerwert β_sym; und tanh d = ½ ist dieselbe Gleichung wie
  in H589, also möglicherweise nur umbenannt.
- **V2, Zählregel.** √3/2 = √(j(j+1)) bei j = ½, die Casimir-Fläche des kleinsten Spins im Zählpostulat.
  Vermutung: der Kopienschritt ist die Drehung mit sin θ = Casimir-Fläche von j = ½.
- **V3, Energieform.** H_S hat die Eigenwerte ½ und 3/2 (Verhältnis 3, H598/H609). Ein Zeitschritt unter H_S dreht
  die zwei Zweige gegeneinander; U³ = −1 passt zur Frequenzdifferenz 1. Vermutung: der Kopienschritt ist ein fester
  Zeitabschnitt 2π/3 des Bestandsflusses (das ist die Definition U = exp(2πG/3) selbst; offen ist nur, was an der
  Wand die Dauer 2π/3 setzt, und das ist die Frage aus H620).

Alle drei sind nach Blick auf die Zahl gebildet. Bei drei Lesarten für eine Zahl ist ein Zufallstreffer leicht;
ein Test braucht ein Kriterium, das über die Gleichheit einer Zahl hinausgeht (zum Beispiel: wirkt der Baustein
nur in einer Wandrichtung A₊ oder A₋, und folgt die Tiefe aus der Wandkette statt aus dem Zielwinkel).

## Grenzen

- Vollständig mit allen Kontrollen nur bis Länge 4; Länge 5 nur im Winkelspektrum. Der Rationalitäts-Grund deckt
  jede Länge ab, aber nur diese 16 Bausteine und Produkte davon. Summen von Wörtern mit rationalen Gewichten sind
  mit abgedeckt (bleiben rational), Summen mit irrationalen Gewichten nicht.
- exp(G·t), der Fluss von H_S und Größen mit der Tiefe ½ ln 3 waren absichtlich keine Bausteine.
- Keine Wolfram-Gegenprobe: es gibt keinen Kandidaten zum Nachrechnen; der exakte Teil ist sympy (k894d).
- Qiskit nicht eingesetzt (keine Schaltung).

## Seed-Liste

Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen). Register v5.16.0 unverändert. OP1 bis OP5 offen.

## Dateien

`k894_suchlauf.py` (Suche und Kontrollen), `k894c_winkelspektrum.py` und `k894d_rationalitaet.py` (nachträglich),
Ausgaben `k894_out_len2/3/4.txt`, `k894c_out_len4/5.txt`, `k894d_out.txt`.
