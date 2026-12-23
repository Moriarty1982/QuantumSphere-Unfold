# Vorab-Notiz H639: Der Satz zur Zählung der Kopien für alle Stufen in Lean

**Stand:** 23.12.2026, vor dem ersten Beweisschritt in Lean, vor dem Gegenlesen und vor der Nachrechnung festgelegt. Wahl des
Autors vom 23.12.2026 auf der Karte nach H638: „Satz für alle Stufen in Lean prüfen“ (Vorzeichenformel und Zählung für alle
Stufen in Lean, bisher 4 bis 6; offen bleibt dann nur der Schritt über G₂, der als Standardtatsache eingeht).
Nummern: H639, k914 (gegen main e3e299e und alle entfernten Zweige geprüft, keine offenen PRs), Runde voraussichtlich v5-r156.
Modell: Claude Fable 5.2 (Cloud-Thread) für Zielaussagen, Kriterien, Vorwissen und Urteil; die Beweise in Lean, die
Nachrechnung und die Buchführung durch Subagenten (Sonnet); Gegenleser siehe Kriterium c.

**Blindheit (offen gesagt):** teilweise. Nicht blind ist die Mathematik: Der Satz und sein Beweis stehen seit H638 (Runde
v5-r155). Nicht blind sind auch die Zielaussagen selbst: Sie sind vor dieser Notiz in Lean formuliert und typgeprüft, und
ihre Aussagen sind in Lean an kleinen Stufen als Stichprobe ausgewertet worden (`#eval` über ℚ(√3) und `decide` über ℤ, alle
ohne Abweichung). Beim Formulieren sind Voraussetzungen nachgezogen worden (zum Beispiel 3 ≠ 0 und Charakteristik 0, wo der
Beweis sie braucht). Blind ist: ob die Beweise in Lean für alle 84 Zielaussagen mit unverändertem Wortlaut durchgehen, ob
dabei eine Lücke oder ein Fehler im Beweis von H638 sichtbar wird, was der Gegenleser findet und ob der Bau in der CI läuft.
Erwartung: „trägt“. Am ehesten scheitern können `iso_nur_gleiches_r`, `zaehlung_nach_r` und `dirMul_basis_alle`.

**Angehaltener Strang:** keiner berührt (reine Algebra hinter der Zahl der Kopien, H138, H637, H638).

## Frage

H638 hat die Zählung der Kopien im Turm als Satz mit geschriebenem Beweis geliefert; Lean prüfte nur die Stufen 4 bis 6 und zwei
Induktionsformeln. Prüft Lean die Teile 1 bis 6 des Satzes für alle Stufen n ≥ 4, sodass nur der Schritt über G₂ (Teil 7,
Standardtatsachen F2 und F3) außerhalb bleibt?

## Vorwissen geprüft

- **H638** (`notes/research/kopien_turm_satz_h638/`, Runde v5-r155): Satz mit sieben Teilen, Beweis im Rundentext, kein Mensch
  hat ihn geprüft. Dort als „Nicht in Lean“ geführt: die Vorzeichenformel aus Teil 2 für allgemeines n, die Bijektivität
  von χ, die Symmetrie von M_n und K_n(v, v) = |v|² f₀ für allgemeines v, die Bilinearität des Produkts, die Teile 5 und 7 im
  Allgemeinen und das Zusammensetzen der Teile. Folgetest 4 dort: „Den Rest des Satzes in Lean“.
- **`formal/QSFormal/Kopienturm.lean`** (1109 Zeilen, nur Lean-Kern): für alle Stufen bewiesen sind `struktur` (für imaginäre
  Oktonionen x, y mit xy = −yx = z), `quadrat`, `p1b` und `bindung_alle`. Alles Weitere gilt dort nur für n = 4, 5, 6:
  die Vorzeichenformel (`StrukturA` mit einer auf acht Stellen beschränkten Bit-Zählung, per Auswertung), χ als
  ausgeschriebene Linearformen (`a4`, `b4`, `a5`, `b5`, `a6`, `b6`), die Listen der Richtungen über ℤ[√3], die
  Vollständigkeit `p3_n4/5/6`, Zeugen der Nicht-Alternativität. Diese Datei bleibt unverändert.
- **H591** (`formal/QSFormal/Sedenion.lean`): anderes Thema (Sedenionen-Befunde), gleiche Verdopplungsformel.
- **H637** (Runde v5-r154): Herkunft der Zählung als Handrechnung, bis n = 7 nachgerechnet.
- **Kein Fund:** eine Lean-Formalisierung für allgemeines n im Repo (`formal/`, `qam/lean/`), eine Aussage über beliebige
  Körper statt ℝ, die Verknüpfung der Tupel (Teil 6) als ausgeschriebene Tafel.
- **Seed-Liste:** Die Zahl der Kopien ist kein Eintrag. P3 (Kopie = Generation, ungezählt) und B4 werden nicht berührt.
  **Kein Eintrag kann durch diesen Test fallen.**

## Was geprüft wird

Im Ordner `geruest/QSFormal/Kopienturm/` liegen elf Lean-Dateien. `Grund.lean` enthält die Definitionen und fertig bewiesene
Hilfssätze ohne eigenen Inhalt (Rechenregeln der komplexen Zahlen, Koordinaten, eine Taktik). Die übrigen zehn Dateien
enthalten **84 Zielaussagen**, jede mit `sorry` an Stelle des Beweises. Das Gerüst ist typgeprüft (Lean 4.35.0). Der Wortlaut
der Zielaussagen ist damit festgeschrieben; die Beweise entstehen danach.

Zuordnung zu den Teilen des Satzes aus H638 (Stufe n = k + 3 = j + 4, R = 2^j):

| Teil | Datei | Zielaussagen |
|---|---|---|
| 1 Struktur | `Struktur` (10) | `eins_mul`, `mul_add_links`, `mul_add_rechts`, `dirMul_symm`, `dirMul_add`, `dirMul_smul`, `kern_diag`, `kern_polar`, `re_mul_imag`, `struktur_allgemein` |
| 1 und 2, Basis | `Vorzeichen` (5) | `dirMul_basis_alle`, `bits_eq_popcount`, `ef_basis_alle`, `p1a_alle`, `p1c_alle` |
| 2 Richtungsalgebra | `Chi` (12) | `dirMul_eq_dagger`, `chi_add`, `chi_smul`, `chi_mcMul`, `chi_dagger`, `chi_dirMul`, `chiInv_chi`, `chi_chiInv`, `chi_norm`, `chi_stufe4`, `chi_stufe5`, `chi_stufe6` |
| 3 Abschluss, 5 Typ (Algebra von O_v) | `Algebra` (14) | `InO_eins`, `InO_add`, `InO_smul`, `InO_gerade`, `InO_skal`, `produkt_form`, `abschluss_wirklich`, `okt_alternativ`, `einb_mul`, `einb_bild`, `alternativ_okt`, `alternator`, `el_inj`, `einb_inj` |
| 3 Abschluss, 6 Produktregel | `Komponenten` (8) | `abschluss_komponenten`, `zulaessig_iff`, `wert_inj`, `chi_loesung`, `loesung_gleichung`, `dirMul_selbst_null`, `produktregel`, `produkt_tupel` |
| 4 Zählung (Tupel) | `Tupel` (13) | `alle_length`, `alle_vollstaendig`, `alle_nodup`, `alleNN_length`, `alleNN_nodup`, `mem_alleNN`, `anzahlNN_le`, `anzahlNN_null`, `klassen_existenz`, `zaehlung_nach_r`, `zahlen`, `zahlen_okt`, `aufteilung_stufe6` |
| 4 Zählung (Kopien) | `Zaehlsatz` (13) | `loesung_null_iff`, `loesung_inj`, `loesungen_length`, `loesungen_nodup`, `mem_loesungen`, `gerade_hat_idempotent`, `idempotent_eindeutig`, `kopien_genau`, `loesung_norm`, `oktonionische_length`, `oktonionische_nodup`, `mem_oktonionische`, `zaehlsatz` |
| 5 Typ | `Typ` (7) | `okt_kopie`, `okt_kopie_iso`, `okt_kopie_alternativ`, `nicht_alternativ`, `alternativ_iff`, `iso_gleiches_r`, `iso_nur_gleiches_r` |
| Erfüllbarkeit | `Koerper` (1), `Gesamt` (1) | `voraussetzungen_erfuellbar`, `hauptsatz` |

**Kern** (das, was der Autor gewählt hat: Vorzeichenformel und Zählung für alle Stufen), neun Aussagen:
`dirMul_basis_alle` (Vorzeichenformel), `chi_dirMul`, `chiInv_chi`, `chi_chiInv` (Schlüsselidentität, χ bijektiv),
`abschluss_komponenten`, `zulaessig_iff` (Vollständigkeit), `mem_loesungen`, `loesungen_length`, `loesungen_nodup`
(Zählung 4^R − 1).

**Pflicht:** alle 84 Zielaussagen.

## Entscheidungen der Formalisierung (vorab offen gelegt)

1. **Körper statt ℝ.** Die reellen Zahlen gibt es im Lean-Kern nicht. Die Aussagen gelten über jedem kommutativen Ring oder
   Körper F (Klassen aus `Lean.Grind`), wo nötig mit h = 1/2, w = √3, 3 ≠ 0 und Charakteristik 0 (geschrieben als: jede
   natürliche Zahl n > 0 ist in F ungleich 0). Dass ℝ diese Voraussetzungen erfüllt, bleibt Standardtatsache außerhalb von
   Lean. Dass die Voraussetzungen überhaupt erfüllbar sind, zeigt `voraussetzungen_erfuellbar` an ℚ(√3) (Paare rationaler
   Zahlen). „Reelles μ“ heißt in Lean „μ ∈ F“.
2. **Zählung als Liste.** „Genau 4^R − 1 Geraden“ heißt in Lean: Die ausgeschriebene Liste `loesungen` hat die Länge 4^R − 1
   und keine Doppelten; für v ≠ 0 ist O_v genau dann abgeschlossen, wenn v ein Vielfaches ≠ 0 eines Listeneintrags ist; zwei
   Einträge auf derselben Geraden sind gleich (`zaehlsatz`). Eine Mächtigkeit einer Menge wird nicht gebildet.
3. **Typ ohne Wurzel.** Die Normalform mit |v| = 1 und λ braucht eine Quadratwurzel, die in F nicht liegen muss. Lean
   benutzt das Idempotent u (M(u, u) = u): (a + p ⊗ u)(b + q ⊗ u) = (ab − N⟨p, q⟩) + (aq + bp + p × q) ⊗ u mit
   N = |u|² und R·N = r (`produkt_form`, `loesung_norm`). Die Normalform des Satzes (λ² = R/r) folgt durch Umskalieren von u
   und steht nicht in Lean. „Isomorph bei gleichem r“ heißt: dieselbe Multiplikationstafel in den Koordinaten (a, p)
   (`iso_gleiches_r`, mit `el_inj`). „Nur bei gleichem r“ gilt für jede Abbildung, die auf O_u additiv, homogen,
   multiplikativ und injektiv ist und das Bild O_u′ hat (`iso_nur_gleiches_r`). „R Isomorphieklassen“ ist
   `klassen_existenz` zusammen mit diesen beiden.
4. **χ als Ganzes.** `chi` liefert alle R Komponenten auf einmal, rekursiv über die Verdopplung (erste Hälfte i_neu ↦ +i,
   zweite Hälfte i_neu ↦ −i). Die multikomplexen Zahlen sind `mcMul` (ℂ_k = ℂ_(k−1)[i_k]) mit `dagger`. Der Anschluss an die
   ausgeschriebenen Linearformen aus H638 ist `chi_stufe4/5/6`. Die Vorzeichenformel steht über ℤ auf der Basis.
5. **Alternativ** heißt beide Gesetze, (xx)y = x(xy) und (yx)x = y(xx), für alle x, y aus O_u. „Isomorph zu 𝕆“ heißt: `einb`
   ist multiplikativ, injektiv und hat das Bild O_u.
6. **Nicht Teil des Tests:** Teil 7 des Satzes (G₂-stabile Teilräume, F2 und F3), G₂ selbst, ℝ, und die Setzung
   „Kopie = O_v“ aus H138. Die Normalform aus 3 und das Wort „Gerade“ (statt „Vielfache ≠ 0“) stehen nicht in Lean.

## Kriterien

- **a (Kern).** Die neun Kern-Aussagen sind mit unverändertem Wortlaut bewiesen.
- **b (Pflicht).** Alle 84 Zielaussagen sind mit unverändertem Wortlaut bewiesen. „Bewiesen“ heißt für a und b: Die Dateien
  liegen unter `formal/QSFormal/Kopienturm/`, sind über `formal/QSFormal.lean` eingebunden, der CI-Lauf `lean` ist grün, es
  gibt kein `sorry`, `admit` oder `native_decide`, und die Hauptaussagen (mindestens `dirMul_basis_alle`,
  `struktur_allgemein`, `chi_dirMul`, `zaehlsatz`, `alternativ_iff`, `iso_nur_gleiches_r`, `voraussetzungen_erfuellbar`,
  `hauptsatz`) hängen laut Axiom-Prüfung der CI nur an `propext`, `Classical.choice` und `Quot.sound`. „Unveränderter
  Wortlaut“ prüft ein Skript (`k914_aussagen_vergleich.py`): Jede Aussage des Gerüsts steht vom Wort `theorem` bis zum `:=`
  zeichengleich (bis auf Leerraum) in der fertigen Datei, und `Grund.lean` ist bytegleich. Hilfssätze dürfen dazukommen,
  aber nur als `private`.
- **c (Gegenlesen).** Eine Modell-Instanz (Claude Opus), die an den Zielaussagen nicht mitgeschrieben hat und die Beweise
  nicht kennt, bekommt die Definitionen, die 84 Aussagen und den Satz aus Runde v5-r155. Sie prüft jede Definition gegen das
  mathematische Objekt, jeden der Teile 1 bis 6 darauf, ob die Lean-Aussagen ihn vollständig wiedergeben, und ob eine Aussage
  leer oder trivial ist. Erfüllt, wenn keine sachliche Lücke zum Satz bleibt, die nicht oben unter „Entscheidungen der
  Formalisierung“ steht. Eine gefundene Lücke darf durch eine zusätzliche Aussage geschlossen werden; die wird dann als
  „nach der Vorab-Notiz ergänzt“ geführt und muss ebenfalls bewiesen sein.
- **d (Nachrechnung).** Eigene Umsetzung der Definitionen (`dirMul`, `chi`, `chiInv`, `loesung`, `bits`, das Produkt der
  Verdopplung) in Python (k914) und Wolfram (k914b), exakt über ℚ(√3): Listenlängen 3, 15, 255, 65 535 und 3, 9, 81, 6561;
  Aufteilung nach r für j = 2 und 3; jede Lösung erfüllt M(u, u) = u; Gram-Identität; Vergleich der Lösungen mit der Liste
  aus k913 (n = 7); dazu dieselben Zahlen aus Lean (`#eval`) als dritte Spalte. Erfüllt bei 0 Abweichungen. Das prüft, dass
  die Lean-Definitionen dasselbe Objekt beschreiben wie die Rechnung von H638.

## Urteilsregel

- **trägt:** a, b, c und d erfüllt.
- **trägt teilweise:** a erfüllt, aber b oder c nicht ganz (eine Pflicht-Aussage offen oder in der Sache geändert, oder eine
  Lücke aus c bleibt offen).
- **widerlegt:** a nicht erfüllt, oder eine Zielaussage erweist sich in der Sache als falsch, weil der Satz aus H638 falsch
  ist.

Abweichungen werden einzeln aufgeführt. Muss eine Zielaussage geändert werden, zählt sie nur dann als erfüllt, wenn die
Änderung ein Versehen der Formalisierung betrifft (zum Beispiel eine fehlende Voraussetzung, die der Satz selbst hat) und der
Gegenleser bestätigt, dass die geänderte Aussage den Teil des Satzes weiter wiedergibt. Jede Lücke oder jeder Fehler im Beweis
von H638, der beim Formalisieren auffällt, wird unabhängig vom Urteil als Berichtigung zu H638 berichtet. d allein entscheidet
nicht über „trägt teilweise“ oder „widerlegt“, eine Abweichung dort wird aber vor dem Urteil aufgeklärt.

## Werkzeuge, Frame, Grenzen

- **Werkzeuge:** Lean 4.35.0, nur Kern (kein Mathlib-Import), `grind` mit den Klassen aus `Lean.Grind`, `omega`,
  `decide +kernel` für endliche Aussagen. Python und Wolfram Language nur für d. Qiskit ist nicht geeignet (keine Schaltung,
  keine Messung). Lean ist hier das Hauptwerkzeug, weil es um die Prüfung eines Beweises geht, nicht um eine Rechnung.
- **Frame:** reine Algebra im festen Blockrahmen der Verdopplung, keine Frame-Abbildung, keine Messwerte, kein Werkzeug mit
  Frame-Bezug.
- **Grenzen, vorab:** Lean prüft die Beweise, nicht, ob die Aussagen den Satz treffen; dafür stehen c und d. Der Gegenleser
  ist ein Modell, kein Mensch. Die Zielaussagen stammen von dem Modell, das auch die Kriterien setzt. Die Datei definiert den
  Turm selbst und ist mit `Sedenion.lean` nicht durch einen Satz verbunden. Teil 7 und die Setzung „Kopie = O_v“ bleiben
  außerhalb. Mathlib kann lokal nicht gebaut werden; der vollständige Bau läuft nur in der CI.
