# v5-r13: Ladungsachse aus der Uhr, CT-003 auf ein Bit verkleinert (H407–H411)

Runde ohne eigene Rechnung. Festgehalten werden fünf Einträge vom 03.12.2026: H407, H409, H410, H411 mit Vorab-Notizen (H407 2808d0c, H409 bda5674, H410 6123dca, H411 a85a9a7) und die Erkundung H408 (nicht blind, keine Vorab-Notiz).
Register v5.9.0 unverändert. Seed-Liste unverändert: **7 Zahlen, 2 Bits, 9 strukturelle Setzungen**. CT-003 ist ein Gegenterm, kein Seed-Eintrag, und im Gegenterm-Register neu gefasst. Rundentext: `rounds/v5_r13_round.tex` (Label `sec:v5-r13-charge-axis-clock`).

| Teile | Tests | Inhalt | Urteil | Seed-Liste |
|---|---|---|---|---|
| r13.1 | H407 (k635) | Brücke Q − ½ ∝ i·G nur auf 𝕆; auf 𝕊 bindet keine Bestandsladung die Uhr auf den Feld-Sektoren q = ⅓, ⅔; S8 bleibt. **Berichtigung** zu H406/v5-r12.4: richtig Q(e₇) = ½ + (i/3)·G₈ (nicht „−“) | widerlegt | 9 |
| r13.2 | H408 (k636) | Satz: kein Operator auf ℂ⊗𝕊 ist einer Kopie 𝕆_k treu und vertauscht mit G (auch KGK); Rest 2/√13; Grund: Aufspaltung 3 : 1 von G | Erkundung, nicht blind | 9 |
| r13.3 | H409 (k637) | Ladungserhaltung [Q, G] = 0 (unter S6) erzwingt die Achse ±e₈; 16 Lösungen, mit N3 genau Q^{L/R}_{±e₈}; Q₈ ausgeschlossen; übrig Typ L/R und ein Vorzeichenbit | trägt teilweise | 9 |
| r13.4 | H410 (k638) | Typ L folgt aus S6 (Ein-Teilchen-Raum E₊); das Vorzeichenbit wird physikalisch: geladenes Lepton im Kern (\|G\| = 3/2) oder Neutrino? **Berichtigung** „Typ offen/Konvention“ (H406/H409) | trägt teilweise | 9 |
| r13.5 | H411 (k639) | weder Massenwand noch Koide-/Sektorablesung noch Ruhe-Rate wählen das Bit; **Berichtigung** der H410-Nachbemerkung zur Massenordnung | widerlegt | 9 |
| r13.6 | CT-003 neu gefasst | „das geladene Lepton e⁺ (q = 1) liegt im Kern span{1, e₈}, \|G\| = 3/2“, gleichwertig Q^L_{+e₈} bei c > 0; Guard Q8-AUFGEGEBEN erklärt (H408/H409); ZWEI-GENERATIONEN und EPSILON-C unberührt; Bilanz H409–H411 | Neufassung, Bilanz | 9 |

Hergeleitet / gesetzt / nachträglich: siehe Tabelle im Rundentext. Gesetzt bleibt genau ein Bit (CT-003, nur durch die Lesart in H247 gestützt); S8 bleibt gesetzt. Urteil H409 hängt an der vorab festgelegten Abgrenzung „Ladungserhaltung unter der Zeitentwicklung ist Grundsatz, kein Eintrag“.
Register-Skript: `notes/research/counterterms/register_ct003_2026_12_03.py` (Lebenszyklus `partially_constrained`; Bericht `register_ct003_2026_12_03_report.json`).
Guards unverändert; OP1–OP5, C5, C6/T2 offen. Keine Veröffentlichung, kein Zenodo-Schritt. Nächste Runde: v5-r14.
