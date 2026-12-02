# Ergebnis H340 (k567): Ein steriles Teilchen ohne Ladungen hat im Bestand keinen Platz

**Datum:** 2026-12-02. **Vorab:** `Vorab_H340_Steriles_Teilchen.md` (Commit 868be21, vor der Rechnung). Anlass: Autor „dann prüfe so ein
Teilchen“ (das sterile Singulett, das nach H339 als einzige Variante übrig blieb). Bezug: OP4.

**Urteil nach Vorab: widerlegt** (K1 nicht erfüllt). In ℂ⊗𝕊 gibt es keinen Zustand, der für alle drei Kopien die Ladung 0 hat. Der
einzige farblose Zustand außerhalb der drei Kopien ist e₈. Er hat in jeder Kopie die mittlere Ladung ½ und ist kein Ladungszustand.
Ein steriles Neutrino bräuchte also ein **neues Feld außerhalb des Bestands** (eine Setzung). Dazu kommt das Seesaw-Rang-Argument: Ein
einziges Singulett könnte die drei Neutrinomassen aus H227 nicht erzeugen.
**Teilweise nicht blind:** Dass e₈ der einzige kopienfremde farblose Rest ist und der Seesaw-Rang standen vorab auf Papier. **Blind**
waren der gemeinsame Kern der Q_k, die Ladung von e₈ und alle Matrixelemente.

## Werkzeuge und Prüfungen
- `k567_test_h340.py` → `k567_out.txt` (Python, numpy; Produkt, su(3) und Q_k wie k323/k324). Ein Lauf, keine Warnungen.
- `k567b_gegenprobe.wl` → `k567b_out.txt` (Wolfram Language, exakt, eigenes Cayley-Dickson-Produkt). Warnung nur `Symbol::undefined2`
  (lokale Namen). Alle gemeinsamen Zahlen stimmen. Das su(3) selbst ist nur in Python gerechnet (wie k323, dort in Wolfram geprüft).
- Qiskit und HDL-Vergleich nicht einschlägig. Literaturwerte aus dem Gedächtnis (Liste in der Vorab-Notiz).

## Befund
1. **Farblose Zustände (T1a).** Die gemeinsamen Farbsinguletts in ℂ⊗𝕊 sind genau span{e₀, e₇, e₈, e₁₅} (Leptonblock, H328). Davon liegen
   drei Dimensionen im Spann der drei Kopien. **Der einzige farblose Zustand senkrecht dazu ist e₈.** ψ lässt e₈ fest: Er gehört zu keiner
   Generation.
2. **Kein gemeinsamer neutraler Zustand (T1b, K1).** ker Q₀ ∩ ker Q₁ ∩ ker Q₂ = {0}, im ganzen Raum und erst recht im Farbsingulett
   (Python und Wolfram exakt). Jedes Q_k hat auf dem Leptonblock die Werte 0, ⅓, ⅔, 1 und lässt ihn nicht los. Ladung 0 hat in Kopie k
   genau ihr Neutrino ν_k = (e₀ + i·u_k)/√2 (bis auf die Phase). Die drei ν_k sind verschieden, mit |⟨ν_a|ν_b⟩| = ¼.
3. **e₈ ist nicht neutral (T1d).** Für jedes k ist Q_k e₈ = ½ e₈ + (Anteil in e₇, e₁₅), also ⟨e₈|Q_k|e₈⟩ = ½ und kein Eigenvektor. Das ist
   dieselbe Mittelwert-Ladung ½ wie bei den Singuletts aus H141. e₈ steht senkrecht auf allen drei ν_k.
4. **Was e₈ im Bestand ist (T2).** G dreht den Kern: G e₈ = (3/2) e₀, G e₀ = −(3/2) e₈ (H247: −3i/2 auf dem Kern). e₈ ist also der Partner
   von e₀ im Kern span{1, e₈} und die Einheit von L(e₈), R(e₈) und der Zeit I = R(e₈) (H290, H325). Über G und L(e₈) koppelt e₈ an alle drei
   Kopien-Neutrinos **gleich stark**: |⟨ν_k|G|e₈⟩| = 3/(2√2), |⟨ν_k|L(e₈)|e₈⟩| = 1/√2 (exakt). Das Muster wäre „demokratisch“, aber der
   Zustand ist kein Teilchen mit Ladung 0, sondern ein Baustein des Kerns.
5. **Seesaw (T3).** Ein Singulett gibt eine leichte Massenmatrix vom Rang 1 (1000 von 1000 Zufallsfällen; Wolfram symbolisch Det = 0),
   also zwei leichte Massen exakt null. H227 hat drei Massen ungleich null (m₁ = 0,379 meV). Nötig wären mindestens drei Singuletts; auch
   zwei geben Det = 0. Der Bestand hat nur eine kopienfremde farblose Richtung.
6. **Daten (T4, Bericht).** Für ein von außen gesetztes steriles Neutrino gilt: voll thermalisiert und leicht ausgeschlossen (N_eff 6,2σ);
   Kurzbasis-Bereich (≈ 1 eV) in Spannung mit Kosmologie und Verschwinden-Messungen; keV-Dunkle Materie über Dodelson-Widrow ausgeschlossen;
   7,1 keV (3,5-keV-Linie) umstritten; schwer und schwach gemischt frei. Der Bestand gibt dafür weder Masse noch Mischung (K3 nicht erfüllt).

## Lesart
- Die Antwort auf „so ein Teilchen“: Im Bestand ist kein Platz dafür. Alles Farblose ist entweder ein Teil einer Kopie (Neutrino, Positron
  je Generation) oder e₈, und e₈ ist kein Ladungszustand, sondern die Einheit, mit der der Kern und die Zeit gebaut sind.
- Mit H339 zusammen: Eine vierte Generation scheitert an der Struktur, und das sterile Singulett, das die Daten noch erlauben würden, ist im
  Bestand nicht vorhanden. Es müsste neu gesetzt werden, und dann gäbe es keine Zahl dafür.
- Nachträglich bemerkt: Die drei ν_k haben paarweise Überlapp ¼, sind also nicht senkrecht. Das ist H140c (keine gemeinsame Ladung) aus
  Sicht der Neutrinos.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt):** Farbsinguletts = Leptonblock; kopienfremder Rest = e₈; gemeinsamer Kern der Q_k = {0}; ⟨e₈|Q_k|e₈⟩ = ½;
  G e₈ = (3/2)e₀; Kopplungen 3/(2√2) und 1/√2; Seesaw-Rang.
- **Gesetzt (wie im Bestand):** Ladung Q_k je Kopie (k323), Farbe = Stabilisator von e₇ in G₂, Generation = Kopie.
- **Nicht blind:** Lage von e₈ als einziger Rest, Seesaw-Rang.
- **Nachträglich:** Überlapp ¼ der ν_k; demokratische Kopplung von e₈.

## Grenzen
- „Neutral“ ist hier je Kopie geprüft, weil es keine gemeinsame Ladung gibt (H140c). Eine andere, gemeinsame Ladung könnte einen anderen
  Kandidaten auszeichnen; im Bestand gibt es sie nicht.
- Die schwache su(2) ist nicht gerechnet (sie wirkt in H140 auf einen anderen Tensorfaktor, Setzung). Ein Zustand, der su(2)-Singulett
  ist, aber Q ≠ 0 hat, wäre ohnehin nicht steril.
- Nur ℂ⊗𝕊 (HS(4)). Auf HS(5) gibt es mehr Kopien (H138); dort nicht geprüft.

## Folge
OP4 bleibt offen. Register v5.8.0 und H227 unverändert. Keine Companion-Runde ohne Entscheidung des Autors.

## Nummern
Vergeben: H340, k567. Nächste frei: H341, k568 (vor Vergabe gegen `main` und offene Zweige prüfen).
