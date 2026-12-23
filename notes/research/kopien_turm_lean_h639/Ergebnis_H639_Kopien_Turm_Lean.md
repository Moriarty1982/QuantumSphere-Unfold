---
test: H639
blind: partial
not_blind: [Satz und Beweis (seit H638 und Runde v5-r155), die 84 Zielaussagen (vor der Vorab-Notiz in Lean formuliert und typgeprüft und an kleinen Stufen ausgewertet), die erste Hälfte der Zielaussage okt_alternativ (vor der Vorab-Notiz als Probe bewiesen), die 16 fertigen Hilfssätze in Grund.lean, die 17 Zusatzaussagen (nach den Beweisen der 84 Aussagen und nach der Auswertung des ersten Gegenlesers formuliert), die Zahlen 3 15 255 65 535 und 3 9 81 6561 (H637 und H638), Erwartung zum Urteil („trägt“ stand in der Vorab-Notiz)]
---
# Ergebnis H639 (k914): Der Satz zur Zählung der Kopien, für alle Stufen in Lean geprüft

**Stand:** 23.12.2026. Vorab-Notiz `Vorab_H639_Kopien_Turm_Lean.md` mit dem Gerüst der 84 Zielaussagen (Commit adfb7a1,
05:21 UTC, vor den Beweisen, dem Gegenlesen und der Nachrechnung; zwei Einschränkungen dazu stehen unter „Mängel der
Vorab-Notiz“). Erstes Gegenlesen, Nachtrag `Nachtrag_Vorab_H639_Zusatzaussagen.md` mit dem Gerüst der 17 Zusatzaussagen und
Nachrechnung: Commit 18a2177 (05:59 UTC). Beweise aller 101 Aussagen unter `formal/QSFormal/Kopienturm/`, Einbindung in
`formal/QSFormal.lean`, Vergleichsskript, zweites Gegenlesen: Commit e1c7b0e (06:24 UTC). CI-Lauf `lean` zu e1c7b0e: Lauf
51265440267, Auszug in `lean_ci_out.txt`. Wahl des Autors vom 23.12.2026 auf der Karte nach H638: „Satz für alle Stufen in Lean
prüfen“. Bild: `k914_abdeckung.png` (Skript `k914_bild.py`).

## Urteil

**Trägt nach Wortlaut der Vorab-Regel** (a, b, c und d erfüllt; c erst über die Regel für gefundene Lücken, mit 17 nach der
Vorab-Notiz ergänzten Aussagen). Der Test war teilweise blind. Blind waren: ob die Beweise mit unverändertem Wortlaut
durchgehen, was die Gegenleser finden und ob der Bau in der CI läuft. Nicht blind sind die Mathematik, die Zielaussagen und
die 17 Zusatzaussagen.

- **a (Kern): erfüllt.** Die neun Kern-Aussagen (`dirMul_basis_alle`, `chi_dirMul`, `chiInv_chi`, `chi_chiInv`,
  `abschluss_komponenten`, `zulaessig_iff`, `mem_loesungen`, `loesungen_length`, `loesungen_nodup`) sind mit unverändertem
  Wortlaut bewiesen.
- **b (Pflicht): erfüllt.** Alle 84 Zielaussagen sind mit unverändertem Wortlaut bewiesen, keine musste geändert werden. Die
  Dateien liegen unter `formal/QSFormal/Kopienturm/` und sind eingebunden. Der CI-Lauf `lean` ist grün (9078 Bauschritte),
  ohne `sorry`, `admit` und `native_decide`. Die acht in der Vorab-Notiz genannten Hauptaussagen hängen laut Axiom-Prüfung
  der CI nur an `propext`, `Classical.choice` und `Quot.sound`, und dasselbe gilt für alle 101 Aussagen. `Grund.lean` ist
  byte-gleich zum Gerüst. Einschränkung zur Form: Die Vorab-Notiz erlaubt als Zusatz nur Hilfssätze mit `private`; dazu
  gekommen sind auch private Definitionen, eine private Struktur mit Instanzen, lokale Attribute und ein lokales Makro
  (einzeln unter „Abweichungen“). Nichts davon ist außerhalb seiner Datei sichtbar.
- **c (Gegenlesen): erfüllt, über die Regel für gefundene Lücken.** Der erste Leser fand vier sachliche Lücken: Aussagen,
  die der Satz ausdrücklich enthält und die in keiner der 84 Zielaussagen standen. Keine betrifft eine Kern-Aussage. Sie
  sind durch Zusatzaussagen geschlossen, die als „nach der Vorab-Notiz ergänzt“ geführt werden. Beide Bedingungen des
  Nachtrags sind erfüllt: (i) alle 17 Zusatzaussagen sind im selben CI-Bau ohne Platzhalter bewiesen und hängen nur an den
  drei Axiomen; (ii) ein zweiter unabhängiger Leser bestätigt, dass die vier Lücken geschlossen sind (0 offen, 0 neue).
- **d (Nachrechnung): erfüllt.** Python (k914) 69 von 69 Prüfungen ohne Abweichung, Wolfram (k914b) 68 von 68, Lean (`#eval`)
  ohne Abweichung; 60 von 60 Wertepaaren gleich (`vergleich.json`).

Die schwächste Stelle des Urteils ist c. Die 84 vorab festgeschriebenen Aussagen allein gaben den Satz nicht vollständig
wieder. Vollständig wird die Wiedergabe erst mit Aussagen, die formuliert wurden, als die Beweise der 84 schon vorlagen. Ob
die 101 Aussagen zusammen den Satz treffen, haben zwei Modell-Instanzen desselben Typs beurteilt, kein Mensch. Lean prüft die
Beweise, nicht die Übereinstimmung der Aussagen mit dem Satz.

Die Erwartung der Vorab-Notiz („trägt“) ist eingetreten. Keine der drei Aussagen, die am ehesten scheitern sollten
(`iso_nur_gleiches_r`, `zaehlung_nach_r`, `dirMul_basis_alle`), ist gescheitert. Nicht erwartet war, dass das Gegenlesen
Lücken findet.

**Keine Berichtigung zu H638.** Weder das Formalisieren noch die zwei Leser haben im Satz oder im Beweis aus Runde v5-r155
einen Fehler oder eine Lücke gefunden. Lean hat dabei nicht den geschriebenen Beweis Zeile für Zeile geprüft, sondern die
Aussagen der Teile 1 bis 6 neu bewiesen.

Der Satz sagt, wie viele Kopien es unter der Setzung „Kopie = O_v“ aus H138 gibt. Er sagt nicht, warum diese Setzung die
richtige ist, und er leitet die Zahl der Generationen nicht her. „Kopie = Generation“ bleibt gesetzt (P3).

## Zahlen

### Was jetzt in Lean steht

Stufe n = k + 3 = j + 4, R = 2^j, alle Aussagen für jedes j bzw. k. Statt ℝ steht ein beliebiger Körper F mit h = ½ und
w = √3 (als Voraussetzungen 2h = 1 und w² = 3), dazu 3 ≠ 0 und für Teil 5 Charakteristik 0. Die Zuordnung zu den Teilen ist
eine Lesehilfe dieser Notiz (die Vorab-Notiz ordnet die Aussagen nach Dateien); einige Aussagen dienen mehreren Teilen.

| Teil des Satzes | vorab festgeschrieben | nach der Vorab-Notiz ergänzt | gilt über |
|---|---|---|---|
| 1 Struktur | 10: `struktur_allgemein`, `re_mul_imag`, `dirMul_symm`, `dirMul_add`, `dirMul_smul`, `kern_diag`, `kern_polar`, `eins_mul`, `mul_add_links`, `mul_add_rechts` | 5: `kern_add_links`, `kern_add_rechts`, `kern_smul_links`, `kern_smul_rechts`, `kreuz_im` | jedem kommutativen Ring |
| 2 Richtungsalgebra | 17: `dirMul_basis_alle`, `bits_eq_popcount`, `ef_basis_alle`, `p1a_alle`, `p1c_alle`; `dirMul_eq_dagger`, `chi_add`, `chi_smul`, `chi_mcMul`, `chi_dagger`, `chi_dirMul`, `chiInv_chi`, `chi_chiInv`, `chi_norm`, `chi_stufe4`, `chi_stufe5`, `chi_stufe6` | 0 | ℤ (Vorzeichenformel auf der Basis), sonst jedem kommutativen Ring, die Umkehrung von χ mit ½ |
| 3 Abschluss | 8: `InO_eins`, `InO_add`, `InO_smul`, `produkt_form`, `abschluss_wirklich`, `abschluss_komponenten`, `zulaessig_iff`, `dirMul_selbst_null` | 1: `teil3` | Ring bzw. Körper mit ½ und √3 |
| 4 Zählung | 22: `zaehlsatz`, `kopien_genau`, `mem_loesungen`, `loesungen_length`, `loesungen_nodup`, `gerade_hat_idempotent`, `idempotent_eindeutig`, `loesung_inj`, `loesung_null_iff`, `wert_inj`, `chi_loesung`, `loesung_gleichung`, `InO_gerade`, `InO_skal`, `alle_length`, `alle_vollstaendig`, `alle_nodup`, `zaehlung_nach_r`, `anzahlNN_le`, `anzahlNN_null`, `zahlen`, `aufteilung_stufe6` | 3: `kopien_nach_r`, `eintrag_kopie`, `kopien_bijektion` | Körper mit ½, √3 und 3 ≠ 0 |
| 5 Typ | 23: `loesung_norm`, `okt_kopie`, `okt_kopie_iso`, `okt_kopie_alternativ`, `nicht_alternativ`, `alternativ_iff`, `iso_gleiches_r`, `iso_nur_gleiches_r`, `okt_alternativ`, `alternativ_okt`, `alternator`, `einb_mul`, `einb_bild`, `einb_inj`, `el_inj`, `oktonionische_length`, `oktonionische_nodup`, `mem_oktonionische`, `alleNN_length`, `alleNN_nodup`, `mem_alleNN`, `klassen_existenz`, `zahlen_okt` | 6: `iso_iff_gleiches_r`, `el_add`, `el_smul`, `einb_add`, `einb_smul`, `okt_teil` | Körper mit ½ und √3 (die Gesetze der Oktonionen über jedem kommutativen Ring); „genau für r = R“ und „nur bei gleichem r“ in Charakteristik 0 |
| 6 Produktregel | 2: `produktregel`, `produkt_tupel` | 1: `stern_z3` | Ring mit ½ bzw. Körper mit ½ und √3 |
| Rahmen | 2: `voraussetzungen_erfuellbar`, `hauptsatz` | 1: `hauptsatz_voll` | ein Körper der Charakteristik 0 mit ½ und √3 existiert (ℚ(√3), in der Datei gebaut) |
| 7 Einordnung über G₂ | nicht Teil des Tests | | geschriebener Beweis aus H638 |

Die wichtigsten Aussagen in Worten:

- `dirMul_basis_alle`: M(f_a, f_b) = (−1)^(Zahl der Bits in a ODER b) · f_{a XOR b} für jede Stufe k und alle a, b < 2^k.
- `struktur_allgemein` mit `re_mul_imag` und `kreuz_im`: (p ⊗ v)(q ⊗ w) = −⟨p, q⟩ · 1 ⊗ K(v, w) + (p × q) ⊗ M(v, w) für
  imaginäre Oktonionen p, q und beliebige Richtungen v, w. Dabei ist p × q der Imaginärteil von pq, und es gilt
  pq − qp = 2 · Im(pq).
- `chi_dirMul`, `chiInv_chi`, `chi_chiInv`, `chi_norm`: χ(M(v, w)) = conj(χ(v) χ(w)) komponentenweise, χ ist umkehrbar, und
  Σ |χ_σ(v)|² = R |v|².
- `abschluss_wirklich`, `abschluss_komponenten`, `zulaessig_iff`: O_v ist unter dem wirklichen Produkt genau dann
  abgeschlossen, wenn M(v, v) = μ v für ein μ gilt, und das gilt genau dann, wenn jede Komponente von χ(v) in
  μ · {0, 1, ω, ω̄} liegt.
- `zaehlsatz`, `kopien_bijektion`: Die Liste der Idempotente hat 4^R − 1 paarweise verschiedene Einträge, und die
  abgeschlossenen Teilräume O_v (v ≠ 0) entsprechen eineindeutig den Einträgen.
- `kopien_nach_r`, `zaehlung_nach_r`: genau (R über r) · 3^r Idempotente haben r Komponenten ≠ 0.
- `loesung_norm`: R |u|² = r für das Idempotent u, also λ² = R/r in der Sprache des Satzes.
- `alternativ_iff`, `okt_kopie_iso` mit `einb_add`, `einb_smul`: O_u ist genau für r = R alternativ, und dann ist
  x ↦ Re(x) + Im(x) ⊗ u ein linearer, multiplikativer, injektiver Isomorphismus von 𝕆 auf O_u.
- `iso_iff_gleiches_r`: Zwei Kopien sind genau dann isomorph, wenn sie dasselbe r haben, mit demselben Begriff von
  Isomorphismus in beiden Richtungen. `klassen_existenz`: jedes r von 0 bis R kommt vor.
- `produkt_tupel`, `stern_z3`: M(u_s, u_t) = u_{s ⋆ t} mit s ⋆ t = conj(s t) komponentenweise; auf Stufe 4 ist das
  u_a ⋆ u_b = u_{−(a+b)}, die ℤ₃-Regel aus H241.

Das Bild `k914_abdeckung.png` zeigt links je Teil des Satzes, was vor und nach diesem Test in Lean geprüft ist, und rechts
die Zahl der Lean-Aussagen je Teil (vorab festgeschrieben und ergänzt). Der Stand vor dem Test folgt dem Abschnitt
„Vorwissen geprüft“ der Vorab-Notiz (Stufen 4 bis 6, dazu zwei Induktionsformeln für alle Stufen; Teil 5 nur mit Zeugen;
Teil 6 gar nicht).

### a und b, Lean

- **Dateien.** Zwölf Dateien unter `formal/QSFormal/Kopienturm/`, zusammen 3865 Zeilen: `Grund` (433; Definitionen, 16
  fertige Hilfssätze und acht einzeilige Regeln für Real- und Imaginärteil; byte-gleich zum Gerüst), `Struktur` (351), `Vorzeichen` (297), `Algebra` (380), `Chi` (369),
  `Komponenten` (221), `Tupel` (269), `Zaehlsatz` (299), `Typ` (480), `Koerper` (218), `Gesamt` (57), `Ergaenzung` (491). Nur
  Lean-Kern, kein Mathlib-Import. Die Basisdatei `formal/QSFormal/Kopienturm.lean` aus H638 (1109 Zeilen) ist unverändert.
- **Wortlaut.** `k914_aussagen_vergleich.py` (Ausgabe `k914_aussagen_vergleich_out.txt`): 84 von 84 Zielaussagen und 17 von
  17 Zusatzaussagen stehen vom Wort `theorem` bis zum `:=` zeichengleich (bis auf Leerraum) in den fertigen Dateien; keine
  öffentliche Aussage ohne Gerüst; keine öffentliche Deklaration sonst; keines der verbotenen Wörter; Importe unverändert;
  `Grund.lean` byte-gleich (sha256 afca8088…d1ed9).
- **Wortlaut, zweite Prüfung in Lean.** Das Skript erzeugt aus den Gerüsten die Datei `k914_aussagen_pruefung.lean` mit 101
  Zeilen der Form `example : <Aussage des Gerüsts> := @<Name>`. Lean elaboriert dabei jede Aussage neu, im Kontext des
  Gerüsts und ohne die lokalen Zusätze der fertigen Dateien, und nimmt den bewiesenen Satz nur an, wenn er dieselbe Aussage
  beweist. Die Datei läuft lokal und in der CI ohne Fehler.
- **CI.** Lauf `lean` zu e1c7b0e (Auszug `lean_ci_out.txt`): Bau erfolgreich (9078 Schritte, „Built QSFormal.Kopienturm
  (90s)“, die zwölf neuen Module je unter 7 Sekunden). Der Schritt „Axioms of the main statements“ führt 47 Aussagen des
  Kopienturms (35 aus H638, 12 neu, darunter die acht aus Kriterium b), alle nur mit `propext`, `Classical.choice`,
  `Quot.sound`. Der neue Schritt „H639, wording and axioms of the pre-registered statements“ wiederholt den Wortlautvergleich
  und die Lean-Prüfdatei und wertet die Axiome aller 101 Aussagen aus: 86 hängen an den drei Axiomen, 9 an `propext` und
  `Quot.sound`, 2 nur an `propext`, 4 an keinem Axiom.
- **Lokal.** Frischer Bau aus dem Arbeitsbaum mit dem Lean-Kern (`lean_lokal_out.txt`): Basisdatei 93 s, die zwölf Dateien
  zusammen rund 20 s, alle ohne Fehler.
- **Zwei Warnungen** des Baus, beide zu einer Voraussetzung, die der Beweis nicht braucht: `ha` in `ef_basis_alle` und `h3`
  (3 ≠ 0) in `mem_loesungen`. Nachträglich geprüft: `ef_basis_alle` kompiliert auch ohne `ha`, und der Beweis von
  `mem_loesungen` benutzt `h3` an keiner Stelle. Beide Aussagen bleiben, wie sie vorab festgeschrieben sind; sie sind damit
  etwas schwächer formuliert als nötig.

### c, Gegenlesen

- **Erster Leser** (`gegenlesen/Gegenlesen_H639.md`, Claude Opus 5.6, an den Zielaussagen nicht beteiligt, Beweise nicht
  gesehen; eigene Lean-Dateien `T1.lean`, `T2.lean`, `Z1.lean`): keine Definition weicht vom Objekt des Satzes ab, keine
  Aussage ist leer oder in den Stichproben falsch, kein Fehler im Satz. 4 sachliche Lücken, 6 erklärte Entscheidungen der
  Formalisierung, 8 Hinweise.

| Nr. | Lücke (Teil des Satzes) | geschlossen durch |
|---|---|---|
| 1 | K_n ist bilinear (Teil 1) | `kern_add_links`, `kern_add_rechts`, `kern_smul_links`, `kern_smul_rechts` |
| 2 | Im(pq) = p × q = ½(pq − qp) für imaginäre Oktonionen (Teil 1) | `kreuz_im` |
| 3 | Aufteilung nach r für die Idempotente selbst, mit r gezählt an χ(u) (Teile 4 und 5) | `kopien_nach_r` |
| 4 | Die Isomorphismen sind linear, und „isomorph genau bei gleichem r“ benutzt in beiden Richtungen denselben Begriff (Teil 5) | `el_add`, `el_smul`, `einb_add`, `einb_smul`, `iso_iff_gleiches_r` |

- **Weitere Zusatzaussagen zu Hinweisen, keine Lücken:** `teil3` (Teil 3 in einem Stück mit μ ≠ 0), `eintrag_kopie` und
  `kopien_bijektion` (Kopien als Teilräume ↔ Einträge der Liste), `okt_teil` (die 3^R Lösungen mit r = R liegen in der Liste
  aller Lösungen), `stern_z3` (ℤ₃-Regel der Stufe 4), `hauptsatz_voll` (der Zählsatz in einem Stück).
- **Zweiter Leser** (`gegenlesen/Gegenlesen2_H639.md`, Claude Opus 5.6, an Aussagen und Beweisen nicht beteiligt; eigene
  Lean-Dateien `L1.lean` bis `L4.lean`): alle vier Lücken geschlossen, keine neue sachliche Lücke, keine der 17 Aussagen leer
  oder durch einen billigen Zeugen erfüllbar, kein Fehler im Satz. 7 Hinweise zu Kommentaren, Lesbarkeit und Buchführung.
- **Was auch mit 101 Aussagen nicht wörtlich in Lean steht** (Tabelle des zweiten Lesers): ℝ und ω = e^{2πi/3}
  (Entscheidung 1); „genau 4^R − 1“ als Mächtigkeit statt als doppelfreie Liste (Entscheidung 2); die Normalform mit λ
  (Entscheidung 3); „R Isomorphieklassen“ in einer Aussage (folgt aus `klassen_existenz` und `iso_iff_gleiches_r`); die
  Vorzeichenformel über F statt über ℤ (Entscheidung 4); die Grundformeln von `mcMul`, `dagger` und `chi` (vom ersten Leser
  nachgerechnet, keine Lean-Aussagen). Teil 3 mit den vier Werten in einem Stück, Teil 5 mit r gezählt an χ(u) und die
  ℤ₃-Regel für Vektoren folgen durch bloßes Zusammensetzen; der zweite Leser hat das in `gegenlesen/L2.lean` ausgeführt
  (`F_teil3`, `D_iso`, `G_z3`).
- **`hauptsatz` und `hauptsatz_voll`** sind Existenzaussagen über einen Körper („es gibt einen Körper der Charakteristik 0
  und h, w darin, sodass …“). `hauptsatz` nennt dabei 2h = 1 und w² = 3 nicht (Hinweis 2 des ersten Lesers); `hauptsatz_voll`
  nennt beides. Die Aussagen für jeden zulässigen Körper sind die Einzelaussagen, vor allem `zaehlsatz`, `kopien_bijektion`,
  `kopien_nach_r`, `alternativ_iff` und `iso_iff_gleiches_r`. `hauptsatz_voll` ersetzt sie nicht: Teil 3 als Kriterium,
  λ² = R/r und „jedes r kommt vor“ stehen dort nicht.
- Mit den Zusatzaussagen steht mehr in Lean, als die Entscheidungen 3 und 5 der Vorab-Notiz ankündigten: die Isomorphismen
  sind als lineare Abbildungen gefasst, nicht nur als gleiche Multiplikationstafel.

### d, Nachrechnung

Python (k914, eigene Umsetzung, exakt über ℚ(√3)) 69 Prüfungen, Wolfram (k914b, eigene Umsetzung) 31 + 31 + 6 Prüfungen in
drei Aufrufen, Lean (`k914_lean_eval.lean`, `#eval` der Definitionen aus `Grund.lean`) 70 Zeilen. Keine Abweichung;
`vergleich.json` führt 60 Wertepaare (40 Python gegen Wolfram, 20 Python gegen Lean).

| Größe | j = 0 (HS(4)) | j = 1 (HS(5)) | j = 2 (HS(6)) | j = 3 (HS(7)) |
|---|---|---|---|---|
| verschiedene Lösungen u ≠ 0 von M(u, u) = u | 3 | 15 | 255 | 65 535 |
| davon alle Komponenten ≠ 0 | 3 | 9 | 81 | 6561 |
| Aufteilung nach r | 3 | 6, 9 | 12, 54, 108, 81 | 24, 252, 1512, 5670, 13 608, 20 412, 17 496, 6561 |
| Lösungen, die M(u, u) = u verletzen | 0 | 0 | 0 | 0 |
| Abweichungen von R \|u\|² = r | 0 | 0 | 0 | 0 |
| Prüfsumme F2 | 15/2 | 90 | 4896 | 4 595 712 |
| Prüfsumme F3 | −33/4 | 231/2 | −7116 | 7 214 592 |
| Produktregel, geprüfte Paare (Abweichungen) | 16 (0) | 256 (0) | 2000 (0) | 2000 (0) |

- Je Stufe 60 Zufallsvektoren: Gram-Identität, χ(M(v, w)) = conj(χ(v) χ(w)), χ⁻¹χ und χχ⁻¹ ohne Abweichung.
- Vorzeichenformel gegen das wirkliche Produkt der Verdopplung: keine Abweichung für k ≤ 6 (Python, Wolfram) und k ≤ 5 (Lean
  `#eval`). Strukturformel an Zufallsvektoren für k = 1 bis 4 (20, 10, 5, 3 Fälle): keine Abweichung.
- Liste aus k913 (n = 7, Newton-Suche): 1956 Zeilen, davon eine die Nulllösung. Alle 1955 anderen sind Lösungen der Formel
  `loesung` aus `Grund.lean` (in Python nachgebildet), 1955 verschiedene, bei keiner weicht r ab.
- Die Lean-Auswertung ist nach dem Einbinden gegen den fertigen Bau wiederholt worden; die Ausgabe ist byte-gleich zur
  abgelegten (`k914_lean_out.txt`).

### Abweichungen, einzeln

1. **17 Zusatzaussagen** (Datei `Ergaenzung.lean`), nach der Vorab-Notiz ergänzt und nicht blind. Elf schließen die vier
   Lücken, sechs gehören zu Hinweisen des ersten Lesers. Der Nachtrag hat ihren Wortlaut festgeschrieben, bevor sie bewiesen
   waren (vier Folgerungen waren beim Festschreiben schon bewiesen).
2. **Kommentare.** Der Wortlaut keiner Aussage ist geändert. Geändert sind Doc-Kommentare, die mehr behaupteten als die
   Aussage oder auf die Zusatzaussagen verweisen sollten. Vor dem zweiten Gegenlesen: (1) `hauptsatz`, (2) Kopfkommentar von
   `Gesamt.lean`, (3) `zaehlsatz`, (4) `iso_gleiches_r`, (5) `okt_kopie_iso`, (6) `struktur_allgemein`, (7) `kreuz_im`. Nach
   dem zweiten Gegenlesen, auf dessen Hinweise 1 bis 3: (8) `teil3`, (9) zweiter Absatz von `hauptsatz`, (10)
   `hauptsatz_voll`. Der Nachtrag hatte nur drei Kommentare angekündigt (`hauptsatz`, `zaehlsatz`, `iso_gleiches_r`). Die
   Fassungen (8) bis (10) hat kein Leser gesehen. Der Wortlautvergleich zählt acht Aussagen mit geändertem Kommentar.
3. **Zusätze außerhalb von Beweisen,** über „Hilfssätze mit `private`“ hinaus: 153 private Hilfssätze; fünf private
   Definitionen (`woerter`, `gew` in `Tupel`; `Q3.norm`, `Q3.npow`, `Q3.zpow` in `Koerper`); eine private Struktur `Q3` (der
   Körper ℚ(√3)) mit 14 privaten Instanzen; `attribute [local instance] gesetzeR_von_ring` in vier Dateien;
   `attribute [local reducible] CD` (mit `set_option allowUnsafeReducibility true in`) in Abschnitten von vier Dateien; ein
   lokales Makro `cx_tupel` in `Chi`. Der Auftrag an die Beweis-Agenten (`beweis_auftrag/AGENT_REGELN.md`) erlaubte private
   Definitionen und lokale Makros ausdrücklich und ging damit über den Wortlaut der Vorab-Notiz hinaus. Das lokale
   `reducible` ändert nur, wie weit Lean beim Elaborieren `CD` auffaltet; der Kern prüft jeden Beweis unabhängig davon, und
   dieselbe Zeile steht schon in der Basisdatei aus H638 und im vorab festgeschriebenen `Grund.lean`. Dass die lokalen
   Zusätze keine Aussage verändern, zeigt die Lean-Prüfdatei (oben).
4. **Zwei ungenutzte Voraussetzungen** (`ha`, `h3`), siehe oben. Aussagen unverändert.
5. **Vergleichsskript.** `k914_aussagen_vergleich.py` war in der Vorab-Notiz beschrieben, aber noch nicht geschrieben; es ist
   mit den Beweisen entstanden und im selben Commit abgelegt. Es prüft mehr als angekündigt (verbotene Wörter, Importe,
   öffentliche Deklarationen, Lean-Prüfdatei, Axiome) und nur die zwölf Dateien dieses Tests.
6. **Zweites Gegenlesen** und **CI-Schritt für H639** waren in der Vorab-Notiz nicht vorgesehen. Das zweite Gegenlesen
   verlangt der Nachtrag; der CI-Schritt wiederholt die Prüfungen bei jedem Bau.
7. **Entstehung der Beweise.** Je Datei ein Agent in einem eigenen Arbeitsordner, gegen eine Kopie des Gerüsts, nach
   Beweisskizzen des Modells, das die Aussagen geschrieben hat (`beweis_auftrag/hinweise/`). Maßgeblich ist der gemeinsame
   Bau des Repo-Stands in der CI.
8. **Nachrechnung.** Der Vergleich mit der Liste aus k913 lief in Wolfram nur auf einer Stichprobe von 40 Zeilen (jede
   49.), weil das Werkzeug die Datei nicht lesen kann; Python prüft alle 1956. Die großen Fälle laufen in Wolfram über exakte
   Paare p + q√3, symbolisch mit `Sqrt[3]` nur j = 0 bis 2. `k914b_out.txt` ist aus den Antworten des Werkzeugs übertragen;
   die Datei `k914b_gegenprobe.wl` ist nicht als Ganzes gelaufen. Die Prüfsumme F1 ist überall 0 und sagt nichts.

### Nachträglich (kein Befund der Vorab-Regel)

- Der erste Leser merkt an, dass 3 ≠ 0 wirklich gebraucht wird (in Charakteristik 3 fallen 1, ω, ω̄ zusammen) und dass
  „alternativ genau für r = R“ Charakteristik 0 braucht. Über ℝ ist beides von selbst erfüllt.
- Der zweite Leser hat λ² · r = R ohne Wurzel als eigene Aussage hergeleitet (`H_norm` in `gegenlesen/L2.lean`). Sie gehört
  nicht zu den 101 Aussagen.
- Fünf der 84 Aussagen sind nach dem ersten Leser fast Umformulierungen von Definitionen oder reine Arithmetik
  (`mem_oktonionische`, `chi_stufe4`, `zahlen`, `zahlen_okt`, `aufteilung_stufe6`). Sie zählen nicht als eigener Befund.

## Was das heißt

- Vor diesem Test ruhte die Zählung für allgemeines n auf einem geschriebenen Beweis, den kein Mensch geprüft hat; Lean
  deckte die Stufen 4 bis 6 ab. Jetzt sind die Teile 1 bis 6 des Satzes für alle Stufen ab den Sedenionen maschinell
  bewiesen: Strukturformel, Richtungsalgebra, Abschlusskriterium, Zählung 4^R − 1, Typ und Produktregel.
- Die offene Frage hat sich damit verschoben. Sie lautet nicht mehr „ist der Beweis lückenlos?“, sondern „sagen die
  Lean-Aussagen dasselbe wie der Satz?“. Dafür stehen zwei Gegenleser und die Nachrechnung in drei Werkzeugen, kein Mensch.
- Der Satz gilt allgemeiner als in H638 formuliert: über jedem Körper mit ½ und √3 und 3 ≠ 0, für Teil 5 in Charakteristik 0.
  Dass ℝ diese Voraussetzungen erfüllt, ist klar, steht aber nicht in Lean (kein Mathlib-Import).
- Außerhalb von Lean bleiben Teil 7 (die Einordnung über G₂ mit der Standardtatsache F2), die Setzung „Kopie = O_v“ und
  alles, was die Kopien mit Generationen verbindet. Die Zahl drei auf der Stufe der Sedenionen ist der Fall R = 1 von
  4^R − 1. Warum die Stufe 4 die richtige ist und warum eine Kopie eine Generation sein soll, sagt auch der geprüfte Satz
  nicht.

## Hergeleitet, gesetzt, nachträglich

- **Hergeleitet und maschinell geprüft:** die Teile 1 bis 6 des Satzes in der Fassung der 101 Lean-Aussagen, für alle
  Stufen n ≥ 4 und jeden Körper mit den genannten Voraussetzungen.
- **Hergeleitet, nicht in Lean:** Teil 7 (geschriebener Beweis aus H638 mit F2); die Normalform mit λ; „genau 4^R − 1“ als
  Mächtigkeit; dass ℝ die Voraussetzungen erfüllt.
- **Gesetzt:** „Kopie“ als abgeschlossenes O_v (H138), „Kopie = Generation“ (P3), die Verdopplungsformel des Turms, die sechs
  Entscheidungen der Formalisierung aus der Vorab-Notiz.
- **Nur umbenannt:** nichts.
- **Rückwärts bestimmt:** nichts. Es gehen keine Messwerte ein.
- **Nachträglich und nicht blind:** die 17 Zusatzaussagen; die Feststellung zu den zwei ungenutzten Voraussetzungen.

## Mängel der Vorab-Notiz

1. Die 84 Zielaussagen gaben den Satz nicht vollständig wieder (vier Lücken). Die Zielaussagen sind erst nach dem
   Festschreiben gegen den Satz gelesen worden. Lehre: Bei einem Formalisierungs-Test die Zielaussagen vor der Vorab-Notiz
   unabhängig gegen den Satz lesen lassen, damit Ergänzungen nicht nach den Beweisen entstehen.
2. „Vor dem ersten Beweisschritt in Lean“ stimmt nicht ganz. Vor der Vorab-Notiz waren die 16 Hilfssätze in `Grund.lean`
   fertig (das Gerüst sagt das), und das linke Alternativgesetz der Oktonionen über jedem kommutativen Ring war als Probe
   bewiesen. Das ist die erste Hälfte der Zielaussage `okt_alternativ`; die Vorab-Notiz nennt diese Probe nicht. Die Proben
   liegen in `beweis_auftrag/proben_vor_vorab/`.
3. Kriterium b nennt als erlaubte Zusätze nur Hilfssätze mit `private`. Für den Körper ℚ(√3) in `voraussetzungen_erfuellbar`
   war von Anfang an eine eigene Struktur nötig. Besser wäre gewesen: „alles Zusätzliche ist `private` oder `local`, und die
   Aussagen werden im Kontext des Gerüsts neu elaboriert“.
4. Zwei Zielaussagen tragen eine Voraussetzung, die nicht gebraucht wird (`ha`, `h3`).
5. Kommentare über fünf Zielaussagen (`hauptsatz`, `zaehlsatz`, `iso_gleiches_r`, `okt_kopie_iso`, `struktur_allgemein`)
   sagten mehr, als die Aussage trägt. Kommentare gehören nicht zum geprüften Wortlaut, standen aber im vorab
   festgeschriebenen Gerüst.
6. Kriterium c legte nicht fest, wer bestätigt, dass eine Lücke geschlossen ist. Das regelt erst der Nachtrag.
7. Die Vorab-Notiz nennt für die Beweise „Subagenten (Sonnet)“. Welche Modellversion die Beweis-Agenten hatten, ist in den
   abgelegten Unterlagen nicht dokumentiert.

## Prüfungen und Grenzen

- **Eigene Prüfung** (Modell, das die Aussagen und das Urteil schreibt): Wortlautvergleich, Axiomlisten und das CI-Protokoll
  selbst ausgewertet (alle 188 Axiomzeilen des Laufs: 87 im Schritt der Hauptaussagen aller Dateien, 101 im Schritt für
  H639; keine mit einem anderen Axiom); die zwei Warnungen aufgeklärt; Bau aus dem Repo-Baum lokal wiederholt; die
  Lean-Auswertung gegen den fertigen Bau wiederholt; die Zusatzaussagen gegen die Lücken des ersten Berichts formuliert und
  typgeprüft.
- **Unabhängige Gegenleser:** zwei Modell-Instanzen (Claude Opus 5.6), die zweite mit dem Auftrag, die Zusatzaussagen gegen
  die Lücken und gegen den Satz zu prüfen; beide mit eigenen Lean-Dateien.
- **Maschinell:** Lean-Kern (jeder Beweis), CI wie oben, Nachrechnung in Python, Wolfram und Lean.
- **Grenzen.** Kein Mensch hat Aussagen, Beweise oder Berichte geprüft. Lean prüft die Beweise, nicht, ob die Aussagen den
  Satz treffen. Beide Leser sind derselbe Modelltyp; gemeinsame blinde Flecken sind möglich. Der erste Leser hat die Beweise
  nicht gesehen, der zweite hat die Beweise der 84 Aussagen nicht Zeile für Zeile gelesen; beide haben Teil 7, G₂ und die
  Literatur nicht geprüft. Die Zielaussagen und die Beweisskizzen stammen von dem Modell, das auch die Kriterien gesetzt hat.
  Die Dateien definieren den Turm selbst (Verdopplung aus der Basisdatei von H638) und sind weder mit `Sedenion.lean` (H591)
  noch mit Strukturen aus Mathlib durch eine Aussage verbunden. Mathlib ist lokal nicht gebaut; der vollständige Bau lief
  nur in der CI. Der CI-Schritt für H639 überspringt sich mit einer Warnung, wenn das Skript fehlt, etwa nach einem
  Verschieben des Ordners.
- **Frame:** reine Algebra im festen Blockrahmen der Verdopplung, keine Frame-Abbildung, keine Messwerte.
- **Werkzeuge:** Lean 4.35.0 (nur Kern; `grind`, `omega`, `decide +kernel`) als Hauptwerkzeug, weil ein Beweis zu prüfen war.
  Python 3.13 (k914) und Wolfram Language über MCP (k914b) nur für d. Qiskit ist nicht geeignet (keine Schaltung, keine
  Messung). QAM-Akte und MMA-Quittung liegen unter `qam/`. Die Akte führt die Vorab-Notiz als vor allen Skripten und
  Ausgaben des Ordners festgeschrieben. Den Nachtrag erfasst sie nicht (das Werkzeug nimmt von den Notizen nur die Vorab-
  und die Ergebnis-Notiz auf); die Reihenfolge von Nachtrag und Beweisen zeigen die Commits 18a2177 und e1c7b0e.
- **Modelle:** Claude Fable 5.2 (Cloud-Thread) für Zielaussagen, Vorab-Notiz, Nachtrag, Beweisskizzen, Urteil und diese
  Notiz. Lean-Beweise je Datei, Vergleichsskript und Nachrechnung durch Subagenten (laut Vorab-Notiz Sonnet, Version nicht
  dokumentiert). Bild und Buchführung (Runde, Wiki, Übergabe) Claude Sonnet 5.6 (Subagenten). Gegenleser Claude Opus 5.6.

## Seed-Liste

Unverändert: 6 Zahlen, 1 Bit, 8 Setzungen. Kein Eintrag konnte durch diesen Test fallen, und keiner ist gefallen oder
dazugekommen. P3 („Kopie = Generation“) bleibt gesetzt, B4 ist nicht berührt. Register v5.16.0 unverändert. OP1 bis OP5, C5
und C6/T2 bleiben offen.

## Mögliche Folgetests

1. **Bahnen der Kopien für alle Stufen als Satz.** k913c zeigt auf Stufe 6 sieben Bahnen und nur 27 von 81 oktonionischen
   Kopien in der Bahn der Standard-Kopie. Eine Aussage für allgemeines n fehlt.
2. **Rest in Lean:** die Normalform (λ² · r = R, `H_norm`), die Vorzeichenformel über F, „R Isomorphieklassen“ in einer
   Aussage, der Anschluss an `Sedenion.lean`. Teil 7 bräuchte G₂ und damit Mathlib.
3. **Drei Kopien nur mit Farbe statt G₂.** Für n = 4 schon beantwortet (H130); offen ist, was auf höheren Stufen an die
   Stelle von G₂ tritt.
4. **Klasse 0 und Generation (B4).** Nach der Handrechnung aus H637 voraussichtlich nur eine Umbenennung.
