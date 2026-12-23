# Nachtrag zur Vorab-Notiz H639: Zusatzaussagen aus dem Gegenlesen

Stand 23.12.2026. Festgeschrieben, bevor die Zusatzaussagen bewiesen sind. Die Vorab-Notiz
`Vorab_H639_Kopien_Turm_Lean.md` und das Gerüst der 84 Zielaussagen (`geruest/`) bleiben unverändert.

## Anlass

Kriterium c der Vorab-Notiz verlangt, dass ein unabhängiger Leser die 84 Zielaussagen gegen den Satz
aus Runde v5-r155 liest. Der Bericht liegt in `gegenlesen/Gegenlesen_H639.md` (Claude Opus 5.6, an den
Zielaussagen nicht beteiligt, Beweise nicht gesehen; seine Prüfdateien `T1.lean`, `T2.lean`, `Z1.lean`
liegen daneben). Befund: keine Definition weicht vom Objekt des Satzes ab, keine Aussage ist leer oder
in den Stichproben falsch, kein Fehler im Satz aus H638. Aber vier Aussagen, die der Satz ausdrücklich
enthält, stehen in keiner Zielaussage. Keine davon betrifft eine der neun Kern-Aussagen.

Die Vorab-Notiz regelt diesen Fall: „Eine gefundene Lücke darf durch eine zusätzliche Aussage
geschlossen werden; die wird dann als „nach der Vorab-Notiz ergänzt“ geführt und muss ebenfalls
bewiesen sein.“

## Stand zu diesem Zeitpunkt

Die 84 Zielaussagen sind bewiesen und lokal zusammen gebaut (Wortlaut unverändert, kein Platzhalter,
Axiome nur `propext`, `Classical.choice`, `Quot.sound`). Die Zusatzaussagen sind also formuliert,
nachdem diese Beweise vorlagen und nachdem der Leser sie an kleinen Stufen über ℚ(√3) ausgewertet
hatte (`gegenlesen/T2.lean`). Sie sind damit **nicht blind**.

## Die vier Lücken und ihre Zusatzaussagen

Datei `ergaenzung_geruest/QSFormal/Kopienturm/Ergaenzung.lean` (typgeprüft gegen die bewiesenen
84 Aussagen; 13 Aussagen noch mit Platzhalter, vier Folgerungen schon bewiesen).

| Nr. | Lücke (Teil des Satzes) | Zusatzaussagen |
|---|---|---|
| 1 | K_n ist bilinear (Teil 1) | `kern_add_links`, `kern_add_rechts`, `kern_smul_links`, `kern_smul_rechts` |
| 2 | Im(p q) = p × q = ½(p q − q p) für imaginäre Oktonionen (Teil 1) | `kreuz_im` |
| 3 | Aufteilung nach r für die Idempotente selbst, mit r als Zahl der Komponenten ≠ 0 von χ(u) (Teile 4 und 5) | `kopien_nach_r` |
| 4 | Die Isomorphismen sind linear; „isomorph genau bei gleichem r“ mit einem Begriff in beiden Richtungen (Teil 5) | `el_add`, `el_smul`, `einb_add`, `einb_smul`, `iso_iff_gleiches_r` |

## Weitere Zusätze zu den Hinweisen des Berichts (keine Lücken)

- `teil3`: Teil 3 in der Form des Satzes (mit μ ≠ 0). Folgt aus `abschluss_komponenten` und
  `dirMul_selbst_null`; schon bewiesen.
- `eintrag_kopie`, `kopien_bijektion`: jede Kopie (abgeschlossener Teilraum O_v, v ≠ 0) ist als Teilraum
  gleich O_u für genau einen Eintrag der Liste, und jeder Eintrag gibt eine Kopie. Folgt aus
  `kopien_genau`, `InO_skal`, `InO_gerade`, `idempotent_eindeutig`, `mem_loesungen`; schon bewiesen.
- `okt_teil`: die 3^R Lösungen mit r = R liegen in der Liste aller Lösungen; schon bewiesen.
- `stern_z3`: die ℤ₃-Regel der Stufe 4 mit Indizes, u_a ⋆ u_b = u_{−(a+b)}.
- `hauptsatz_voll`: der Zählsatz in einem Stück über einem Körper der Charakteristik 0 mit 2h = 1 und
  w² = 3: Länge 4^R − 1 und paarweise verschieden; Kopien als Teilräume ↔ Einträge; Aufteilung nach r;
  alternativ genau für r = R; für r = R linearer Isomorphismus 𝕆 → O_u; isomorph genau bei gleichem r;
  Produktregel. Er ersetzt `hauptsatz` nicht, sondern steht daneben.

## Kommentare, die mehr sagen als die Aussage

Der Bericht nennt drei Kommentare über Zielaussagen, die mehr behaupten, als die Aussage selbst trägt
(`hauptsatz`, `zaehlsatz`, `iso_gleiches_r`). In den fertigen Dateien werden nur diese Kommentare
berichtigt (mit Verweis auf die Zusatzaussagen). Der Wortlaut der Aussagen bleibt, wie er im Gerüst
steht. Die Ergebnis-Notiz führt jede Änderung einzeln auf.

## Folgen für die Kriterien

- a und b beziehen sich auf die 84 Zielaussagen und bleiben, wie sie in der Vorab-Notiz stehen.
- c gilt erst als erfüllt, wenn (i) alle Zusatzaussagen dieser Datei ohne Platzhalter bewiesen sind,
  im selben CI-Bau wie die 84 Aussagen liegen und nur an den drei genannten Axiomen hängen, und
  (ii) ein zweites unabhängiges Gegenlesen bestätigt, dass die vier Lücken damit geschlossen sind und
  die Zusatzaussagen den Satz treffen. Bleibt eine der vier Lücken offen, ist c nicht erfüllt und das
  Urteil höchstens „trägt teilweise“.
- Am Wortlaut der Zusatzaussagen wird nach diesem Commit nichts mehr geändert, außer das zweite
  Gegenlesen findet einen Fehler; eine solche Änderung wird in der Ergebnis-Notiz genannt.
- Die Seed-Liste ist nicht berührt (6 Zahlen, 1 Bit, 8 Setzungen).
