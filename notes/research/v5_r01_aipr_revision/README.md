# v5-r01 – Arbeitsrevision nach AIPR-Triage

01.12.2026. Bezug ist die für die Community angenommene Version 1.4.0 von „One Object, Three Frames“ (10.5281/zenodo.24685199). Die Rückmeldung betrifft den Beweis zu Proposition 4.1, die Frame-Parametrisierung in §3.2, Dimensionsangaben und die Einbindung von Konstruktionen und Testbedingungen. Diese Runde dokumentiert eine Korrektur und einen Quellenabgleich. Das Register v5.8.0 bleibt eingefroren.

| Prüfpunkt | Ergebnis |
|---|---|
| Proposition 4.1 | Der bisherige Beweis über signierte Permutationen und A₄ gehört zur Albert-Algebra in §4.3. Schurs Lemma klassifiziert die vier Projektoren unter der gesetzten Farbdarstellung und Ladung. C hat Rang 4 auf ℂ⊗𝕆 und Rang 16 auf dem erweiterten Träger. |
| Spurkonvention | Die historischen Koeffizienten ±3/2 gehören zu Tr((Y/2)³). Für Tr(Y³) sind es ±12. Die schwache gemischte Anomalie für SU(2) mit Dynkin-Index 1/2 ist ∓1/2. Links- und Rechtsmultiplikation bleiben unterscheidbar. |
| Frames | H296/H297 trennen das veränderliche Feldverhältnis vom gesetzten x=β² und den einfachen Boost von der relativen Rapidität zweier entgegengesetzt bewegter Materie-Beobachter. Äußere Konjugation vertauscht die Chiralitätswahl. Elektromagnetische Dualität bleibt davon getrennt. |
| Dimensionen | Feld- und Zeitparameter, Flächenentropie, W1/W2, unkalibrierte Tiefeneinheit und OP5-Vergleichsoperator erhalten explizite Einheiten. Bei Hubble-Raten in s⁻¹ gilt Λ=3(1−β²)H_*²/c². |
| Testkriterien | H15, H96, die beiden δ-Zweige und H125 werden im Paper mit Datenfenster beziehungsweise Ausschlusskriterium erklärt. Die Kriterien stammen aus dem eingefrorenen Register. |

[Rundentext](../../../sources/research/parts/v5-research-layers.tex) · [Exakte Python-Rechnung](anomalies.py) · [Python-Ausgabe](anomalies_out.txt) · [Wolfram-Gegenprobe](anomalies_check.wl) · [Wolfram-Ausgabe](anomalies_check_out.txt)

Die Programme prüfen die Arithmetik im vollständigen endlichen Kandidatenraum. Der Beweis dafür, dass dieser Raum unter den expliziten Annahmen vollständig ist, steht im Rundentext. Die frühere Lean-Prüfung in <code>formal/QSFormal/Sektoren.lean</code> und <code>formal/QSFormal/Ladungen.lean</code> stützt die Sektortafel und die ganzzahlig skalierten Spuren. Wolframs <code>Null</code> ist der Rückgabewert von <code>Print</code>. H296/H297 wurden anhand der vorhandenen exakten Ausgaben k513b und k514b/c abgeglichen. Der Anomalieabgleich behandelt keine Quantenschaltung. Die freistehenden Veröffentlichungsdateien und ihre Metadaten bleiben beim veröffentlichten Stand.
