# Zweites Gegenlesen H639 (Kriterium c): die 17 Zusatzaussagen

Gegenleser: Claude Opus 5.6, 23.12.2026. An Aussagen und Beweisen nicht beteiligt.

**Ergebnis:** Alle vier Lücken des ersten Berichts sind geschlossen (0 offen, 0 teilweise). Neue sachliche Lücken: 0.
Hinweise: 7, alle zu Kommentaren, zur Lesbarkeit und zur Buchführung. Keine der 17 Aussagen ist leer oder durch einen billigen
Zeugen erfüllbar. Die 17 Aussagen stimmen mit dem Gerüst überein, die Beweise enthalten keinen Platzhalter und kein eigenes
Axiom. Im Satz aus v5-r155 (Teile 1 bis 6) habe ich keinen Fehler gefunden. Der inhaltliche Teil von Kriterium c (Punkt ii des
Nachtrags) ist damit aus meiner Sicht erfüllt. Den CI-Bau (Punkt i) habe ich nicht geprüft.

## 1. Die vier Lücken

| Lücke | Status | Begründung |
|---|---|---|
| 1. K_n bilinear | **geschlossen** | `kern_add_links`, `kern_add_rechts`, `kern_smul_links`, `kern_smul_rechts`: Additivität und Homogenität in beiden Argumenten, für jedes k, jeden kommutativen Ring, ohne Voraussetzung an die Vektoren. `kern` ist die Rekursion des Satzes. |
| 2. p × q = ½(pq − qp) | **geschlossen** | `kreuz_im`: pq − qp = 2·Im(pq) für reO p = reO q = 0. Mit 2h = 1 folgt Im(pq) = h(pq − qp). In `L2.lean` (`A_teil1`) ist daraus die Strukturformel im Wortlaut des Satzes abgeleitet, mit h(pq − qp) und −⟨p, q⟩. |
| 3. Aufteilung nach r für Kopien | **geschlossen** | `kopien_nach_r`: Länge (R über r)·3^r, doppelfrei, und Mitglied ist genau, wer M(u,u) = u erfüllt und genau r Komponenten ≠ 0 von χ(u) hat. Das r ist hier an χ(u) gezählt, wie im Satz. Für r ≥ 1 liegen diese Vektoren in `loesungen` (`E_kopien`), und `kopien_bijektion` macht daraus Teilräume. |
| 4. „isomorph“ in einem Begriff | **geschlossen** | `iso_iff_gleiches_r` benutzt in beiden Richtungen dieselbe Bedingung an φ: additiv, homogen, multiplikativ, Bild in O_u′, injektiv, surjektiv auf O_u′. `einb_add` und `einb_smul` ergänzen `okt_kopie_iso` zum linearen Isomorphismus 𝕆 → O_u. |

Zu Lücke 4 bleibt ein Schritt für den Leser: r ist dort `anzahlNN t`, also am Zeichentupel gezählt. Dass das die Zahl der
Komponenten ≠ 0 von χ(u) ist, folgt aus `kopien_nach_r` allein (`B_nn`). Die Form des Satzes, „zwei Idempotente u, u′ ≠ 0 geben
isomorphe O_u genau bei gleicher Zahl von Komponenten ≠ 0 von χ“, ist in `L2.lean` als `D_iso` abgeleitet. Das ist bloßes
Zusammensetzen, nach dem Maßstab des ersten Berichts also keine Lücke.

## 2. Die 17 Aussagen einzeln

| Aussage | Sagt sie, was behauptet wird? |
|---|---|
| `kern_add_links`, `kern_add_rechts`, `kern_smul_links`, `kern_smul_rechts` | ja |
| `kreuz_im` | ja. Die Voraussetzungen werden gebraucht (ohne sie an 20 Zufallspaaren nicht durchweg richtig). In Charakteristik 2 legt die Aussage Im(pq) nicht fest; das sagt der Kommentar („wo 2 invertierbar ist“). |
| `el_add`, `el_smul` | ja, sogar ohne reO p = 0. Dass p + q und c·p imaginär bleiben, steht nicht dabei; `InO_add` und `InO_smul` decken den Abschluss ab. |
| `einb_add`, `einb_smul` | ja, für jedes u |
| `kopien_nach_r` | ja, siehe unten zu r = 0, r > R und `DecidableEq` |
| `iso_iff_gleiches_r` | ja, siehe unten zu φ |
| `teil3` | ja, mit „zulässig“ statt der vier Werte (Hinweis 1) |
| `eintrag_kopie` | ja |
| `kopien_bijektion` | ja: Gleichheit der Teilräume elementweise, genau ein Eintrag |
| `okt_teil` | ja |
| `stern_z3` | ja, eine Tafel mit 9 Fällen; der Vektorsatz folgt mit `produkt_tupel` (`G_z3`) |
| `hauptsatz_voll` | ja, Punkt für Punkt (Abschnitt 3) |

**Geprüfte Verdachtspunkte:**

- **Totale Abbildung φ.** φ ist auf ganz A_n erklärt, aber nur auf O_u eingeschränkt. Außerhalb darf φ beliebig sein. Das
  schadet nicht: Jede Abbildung O_u → O_u′ lässt sich so fortsetzen, und jede solche φ gibt durch Einschränkung einen
  Isomorphismus. Die Bedingungen lassen keinen trivialen Zeugen zu: Für j = 1 sind die Kopien zu (1, 0) und (1, 1) nachweislich
  nicht isomorph, die zu (1, 0) und (0, ω) isomorph (`I_nichttrivial`).
- **Reihenfolge der Quantoren.** In `iso_iff_gleiches_r` steht ein φ vor allen x, y, c. In `kopien_bijektion` hängt u nur von v
  ab, und die Eindeutigkeit läuft über alle Einträge. In `teil3` gilt ein μ für alle Komponenten. Alles richtig.
- **`[DecidableEq F]`.** Dient nur der Fallunterscheidung `if z = 0`. Zwei Instanzen sind immer gleich, und eine gibt es
  klassisch für jeden Typ (`K_inst`, `K_punkt3`). Punkt 3 von `hauptsatz_voll` (`∀ [DecidableEq F]`) ist darum nicht leer.
- **`binom` für r > R** ist 0 (`J_binom`, für alle R und r bewiesen); die Liste ist dann leer. Das passt zu r ≤ R.
- **r = 0:** Anzahl 1, der Nullvektor. Er ist keine Kopie. Der Kommentar von `kopien_nach_r` sagt das.
- **`-(a + b)` in `Fin 3`** ist die Negation modulo 3; alle 9 Werte gleich (6 − a − b) mod 3.
- **μ = 1** heißt Idempotent. Dass jede Kopie ein solches u hat, liefert `kopien_genau`; es geht nichts verloren.
- **Voraussetzungen an F.** 2h = 1, w² = 3, 3 ≠ 0 und Charakteristik 0 sind zugleich erfüllbar (`voraussetzungen_erfuellbar`,
  Zeuge ℚ(√3), Beweisschluss gelesen, Axiome geprüft). `iso_iff_gleiches_r` und `alternativ_iff` verlangen Charakteristik 0, der Satz spricht über ℝ. Für „gleiches r ⇒
  isomorph“ wird sie nicht gebraucht; das ist unschädlich.
- **Existenzform von `hauptsatz_voll`.** Die Aussage spricht über *einen* Körper. Für jeden zulässigen Körper gelten die
  Einzelaussagen. Der Zeuge macht die Aussage nicht trivial, weil 2h = 1, w² = 3 und Charakteristik 0 mit aufgeführt sind.

## 3. Was `hauptsatz_voll` abdeckt und was fehlt

| Teil | In `hauptsatz_voll` | Nur in anderen Aussagen |
|---|---|---|
| 3 | Nicht als Kriterium. Punkt 2 enthält nur die Folge „abgeschlossen ⇒ O_v = O_u“ und die Gegenrichtung für Einträge. | `abschluss_wirklich`, `teil3`; zusammen `F_teil3` |
| 4 | Zahl 4^R − 1, doppelfrei, Kopien als Teilräume ↔ Einträge, Aufteilung nach r | χ als Bijektion auf {0, 1, ω, ω̄}^R ohne Null: `chi_loesung`, `loesung_inj`, `mem_loesungen` |
| 5 | alternativ ⇔ r = R; r = R ⇒ linear isomorph zu 𝕆; isomorph ⇔ gleiches r; 3^R über Punkt 3 mit r = R | R·\|u\|² = r (`loesung_norm`), Produktformel (`produkt_form`), jedes r kommt vor (`klassen_existenz`) |
| 6 | M(u_s, u_t) = u_{s⋆t}, damit auch der Abschluss mit 0 | χ-Formel (`chi_dirMul`), ℤ₃-Regel (`stern_z3`) |

Punkt 1 nennt die Einträge „Idempotente u ≠ 0“. Das steht dort nicht als Bedingung, folgt aber aus Punkt 3 und steht in
`mem_loesungen`.

**Was aus den Teilen 1 bis 6 in den 84 + 17 Aussagen nirgends wörtlich steht:**

| Punkt | Einstufung |
|---|---|
| ℝ selbst und ω = e^{2πi/3} (statt F, w² = 3, ω = −h + h·w·i) | erklärte Entscheidung 1 |
| „genau 4^R − 1“ als Mächtigkeit einer Menge | erklärte Entscheidung 2 |
| Normalform \|v\| = 1, M(v,v) = λv, λ² = R/r, λ > 0 nach Wahl des Vorzeichens, 𝔸_λ als eigene Algebra | erklärte Entscheidung 3 |
| „es gibt R Isomorphieklassen“ als eine Aussage | erklärte Entscheidung 3 (`klassen_existenz`, `anzahlNN_le`, `anzahlNN_null` und jetzt `iso_iff_gleiches_r`) |
| Vorzeichenformel über F statt über ℤ | erklärte Entscheidung 4 |
| Basisformeln i^a i^b, (i^a)†, χ_σ(i^a) = ∏ c_l | Hinweis: Lean definiert rekursiv, der erste Leser hat die Basisformeln nachgerechnet |
| M_n linear im zweiten Argument | Hinweis: folgt aus `dirMul_symm` (`A_M2`) |
| Teil 3 mit den vier Werten in einem Stück, Teil 5 mit r an χ(u), ℤ₃-Regel für Vektoren | Hinweis: folgt durch Zusammensetzen (`F_teil3`, `D_iso`, `G_z3`) |

Eine **sachliche Lücke** ist nicht darunter. Zur Normalform: λ²·r = R lässt sich ohne Quadratwurzel sagen. Aus v ≠ 0,
|v|² = 1 und M(v,v) = λv folgt λ ≠ 0, v ist die Lösung zu einem Tupel mit r Zeichen ≠ 0, und λ²·r = R. Das ist in `H_norm`
nur aus den Zielaussagen abgeleitet. Es könnte freiwillig übernommen werden und würde Entscheidung 3 verkleinern.

## 4. Kommentare

**Die fünf geänderten Kommentare:**

| Aussage | Befund |
|---|---|
| `zaehlsatz` | in Ordnung, der Schritt zu Teilräumen ist verwiesen |
| `iso_gleiches_r`, `okt_kopie_iso`, `struktur_allgemein` | in Ordnung, die Verweise treffen zu |
| `hauptsatz` | erster Absatz in Ordnung; im zweiten ist der Verweis ungenau (Hinweis 2) |

**Kommentare in `Ergaenzung.lean`:** Sie behaupten nicht mehr als die Aussagen, mit einer kleinen Ausnahme (`teil3`, Hinweis 1).

## 5. Beweise und Wortlaut

- **Wortlaut:** Die 17 Aussagen stehen in Gerüst und fertiger Datei in derselben Reihenfolge und zeichengleich bis auf
  Leerraum (`stmtcmp.py`). Zusätzlich habe ich Gerüst und fertige Dateien in Lean verglichen: Die Typen aller 84 + 17 Aussagen
  sind identisch (Ordner `ger/`). `Grund.lean` ist bytegleich. Auch die lokalen Attribute ändern also keine Aussage.
- **Platzhalter und Axiome:** kein `sorry`, `admit`, `native_decide`, keine `axiom`-Zeile. In allen Modulen unter `QSFormal`
  gibt es kein eigenes Axiom (`L3.lean`). `#print axioms`: 16 Aussagen hängen an `propext`, `Classical.choice`, `Quot.sound`,
  `stern_z3` nur an `propext`.
- **Lokale Schalter in `Ergaenzung.lean`:** `Semiring.natCast` als lokale Instanz (steht genauso im Gerüst) und zweimal
  `CD` lokal reduzierbar, davon einmal um `kreuz_im`. Keine lokale Notation, kein lokales Makro.
- **Private Hilfssätze:** neun in `Ergaenzung.lean`, keiner trägt einen öffentlichen Namen. In `Typ.lean` gibt es private
  `el_add` und `el_smul` mit denselben Kurznamen wie die neuen öffentlichen Aussagen. Sie sind dort eingeschlossen und
  verdecken nichts.
- **Bau:** Ich habe die zwölf Dateien (Grund, zehn Zieldateien, Ergaenzung) neu übersetzt. Alle Ergebnisse sind bytegleich mit
  `build/`. Es gab nur zwei Warnungen zu unbenutzten Namen (`ha` in `Vorzeichen.lean`, `h3` in `Zaehlsatz.lean`).

## 6. Hinweise und Sonstiges

1. **`teil3`:** Der Kommentar sagt „liegt in μ·{0, 1, ω, ω̄}“, die Aussage sagt `Zulaessig`. Beides ist erst mit
   `zulaessig_iff` (braucht w² = 3) dasselbe. Ein Verweis genügt.
2. **`hauptsatz`:** „Das steht in … `hauptsatz_voll`“ liest sich so, als spräche `hauptsatz_voll` über die Liste
   `oktonionische`. Diese Liste kommt dort nicht vor; Punkt 3 mit r = R sagt inhaltlich dasselbe über eine andere Liste.
3. **`hauptsatz_voll`:** Die Punkte 4 bis 6 benutzen r als Zeichenzahl des Tupels, Punkt 3 als Zahl der Komponenten ≠ 0 von
   χ(u). Der Kommentar unterscheidet das nicht. Die Gleichheit folgt aus Punkt 3; ein Halbsatz würde helfen.
4. **Nachtrag und Ausführung weichen ab:** Der Nachtrag sagt, es würden nur drei Kommentare berichtigt. Geändert sind fünf
   (zusätzlich `okt_kopie_iso` und `struktur_allgemein`), dazu der Dateikopf von `Gesamt.lean` und der Kommentar von `kreuz_im`.
   Die Änderungen sind sachlich richtig, die Ergebnis-Notiz muss sie aber alle aufführen.
5. **Entscheidungen 3 und 5 der Vorab-Notiz** beschreiben „isomorph“ noch in der schwächeren Form. Die Notiz bleibt
   unverändert; die Ergebnis-Notiz sollte sagen, dass die Zusatzaussagen jetzt mehr zeigen.
6. **Erster Bericht:** Sein Hinweis 7 nennt nur den Kommentar von `iso_gleiches_r`. Der alte Kommentar von `okt_kopie_iso`
   („O_u ≅ 𝕆“) sagte aus demselben Grund zu viel. Er ist inzwischen berichtigt. Einen Fehler in den Befunden des ersten
   Berichts habe ich nicht gefunden.
7. **`hauptsatz_voll` ist kein Ersatz für die Einzelaussagen:** Teil 3 als Kriterium, λ² = R/r und die Zahl der
   Isomorphieklassen fehlen darin. Wer nur diesen Satz zitiert, darf nicht „Teile 3 bis 6“ schreiben. Der Kommentar selbst
   behauptet das nicht.

**Satz aus v5-r155:** Beim Vergleich der Teile 1 bis 6 habe ich keinen Fehler gefunden.

## Grenzen dieses Gegenlesens

- Ich bin ein Modell, kein Mensch, und vom selben Modelltyp wie der erste Leser. Gemeinsame blinde Flecken sind möglich.
- **Gelesen:** Satz und Beweis der Teile 1 bis 6 mit Konventionen, Vorab-Notiz, Nachtrag, erster Bericht, `Grund.lean`,
  `Ergaenzung.lean`, die 84 Aussagen im Wortlaut, `Kopienturm.lean` Zeilen 1–135 und die Definition `Zulaessig`.
- **In Lean gerechnet:** Neubau der zwölf Dateien, Axiome (`L1.lean`), Ableitungen (`L2.lean`, ohne Platzhalter), Suche nach
  eigenen Axiomen (`L3.lean`), Typvergleich (`ger/`), dazu `T2.lean` des ersten Lesers erneut (gleiche Zahlen, keine Abweichung).
- **Nicht geprüft:** der CI-Bau und die Einbindung ins Repo; `formal/QSFormal/Kopienturm.lean` ist nicht neu übersetzt, sondern
  als fertiges Modul aus `build/` benutzt. Die Beweise der 84 Aussagen habe ich nicht Zeile für Zeile gelesen (Lean hat sie
  angenommen). Die Definitionen habe ich gegen den Satz gelesen, aber nur über `T2.lean` nachgerechnet. Teil 7, G₂, Literatur und
  die Nachrechnung in Python und Wolfram (Kriterium d) sind nicht geprüft.
