# Ergebnis H577 (k850): Das Wörterbuch auf Kern und Richtungen kennt drei Kern-Typen, jeder ist eine Wahl, welcher Bestandsoperator auf der Wand einfach ist

**11.12.2026. Vorab-Notiz `Vorab_H577_Woerterbuch_Kern_Richtungen.md` (Commit acd51bbf, vor der Rechnung, unverändert). Skript `k850_test_h577.py`, Ausgabe `k850_out.txt` (63 PASS, 0 FAIL, MemAvailable etwa 16 GB vor und nach dem Lauf). Stichprobe `k850c_stichprobe.py`, Ausgabe `k850c_out.txt`. Gegenprobe `k850b_gegenprobe.wl`, Ausgabe `k850b_out.txt` (Wolfram 15.0.1: H577a, 55 Zuordnungen des Rasters mit 0 Abweichungen, die 31 Klassenvertreter).** Zwei fehlerhafte Läufe bleiben liegen. `k850_out_lauf1_fehlerhaft.txt`: Abbruch, weil sympy unvereinfachte Gauß-Zahlen (etwa `-294912*I*(2+2*I)`) nicht in eine DomainMatrix umwandeln konnte; behoben durch `expand` vor der Umwandlung. `k850_out_lauf2_fehlerhaft.txt`: D(1) und D(e₈) wurden falsch gestapelt, und die Liste der W′-Strahlen enthielt Rauschen (75 statt 31 Klassen). Beides ist im Skript korrigiert, `k850_out.txt` ist der gültige Lauf.

**Urteil: nur umbenannt** (nach der Vorab-Regel: „mehrere Kern-Typen, auch reell; jeder Typ ist dadurch gekennzeichnet, welcher Bestandsoperator ein einfaches Gegenstück hat, und keine Bestandsaussage wählt“). H577a ist erfüllt (exakt, nicht blind, zwei Werkzeuge), H577b und H577c sind nicht erfüllt (blind), H577d ist ein Zusatz ohne Einfluss auf das Urteil. Die Erwartung der Vorab-Notiz traf zu.

## Aufbau (nach der Vorab-Notiz)
Sedenionen mit L8, R8, C = C16, J_B = L8·C, X = R8·C, J_L = L8⁻¹R8, G = −L8/2 − R8 (aus H570/k840). Wandalgebra: reelle 2×2-Matrizen mit i, j, k, komplexifiziert, e± = (1 ± j)/2, n± die zwei nilpotenten Matrixeinheiten, G_j = −L(j)/2 − R(j), κ die Konjugation. Ein Wörterbuch D ist eine ℂ-lineare Abbildung der komplexifizierten Sedenionen (16) in die komplexifizierte Wandalgebra (4), also 64 komplexe Unbekannte. Eine Zuordnung (ℓ, r, c) verlangt D·L8 = ℓ·D, D·R8 = r·D, D·C = c·D. Raster: ℓ = σ·L(S)·A, r = σ′·R(S′)·A′, c = A″ mit S, S′ ∈ {i, j, k}, σ, σ′ ∈ {1, −1, i_c, −i_c} und A, A′, A″ aus {1, Ad(i), Ad(j), Ad(k), κ, κ·Ad(i), κ·Ad(j), κ·Ad(k)}; das sind 96 · 96 · 8 = 73 728 Zuordnungen. Kern-Typ bei Kern-Rang 2 und D(1) invertierbar: Ŝ = D(e₈)·D(1)⁻¹, Spiegel bei Ŝ² = +1, Dreh bei Ŝ² = −1. Reell: es gibt ein D ≠ 0, das reelle Sedenionen in die reelle Wandalgebra abbildet. W′ wie in H575 (reeller Kern-Strahl v, reelles u ≠ 0 mit u² = 0 und u·D(v) = 0). Die Detailentscheidungen G1 bis G14 stehen am Ende von `k850_out.txt`.

## Befunde
**H577a erfüllt (exakt, nicht blind, zwei Werkzeuge: sympy und Wolfram).**
1. Die Klein-äquivarianten Wörterbücher {D : D·J_B = L(j)·D, D·X = R(j)·D} haben komplexe Dimension 16 = 1 + 1 + 7 + 7. Die vier Charakter-Sektoren (J_B, X) aus H570 gehen auf die vier Matrixeinheiten: (+,+) ↦ e₊, (−,−) ↦ e₋, (+,−) ↦ n₋, (−,+) ↦ n₊ (die Rechnung legt fest, welcher 7er-Sektor auf welches n geht). Auf dem Kern ist D(1) = α·e₊ + β·e₋, D(e₈) = α·e₊ − β·e₋ (Rang 2); bei gleichen Gewichten α = β ist das D1, mit W′ bei 45° und 135° (det m = c² − s²).
2. Mit D·C = A″·D ist die komplexe Dimension 8 für A″ = Ad(k) **und** für A″ = Ad(i); die Handrechnung der Vorab-Notiz nannte nur Ad(k) (Zusatz, j ↦ −j leisten beide). Für alle anderen A″ ist sie 0, 1 oder 7. Dann gelten von selbst D·L8 = L(j)·A″·D und D·R8 = R(j)·A″·D, und für den Erzeuger gilt D·G = +G_j·A″·D = −A″·G_j·D (da A″ und G_j antikommutieren); das „±“ der Vorab-Notiz wird damit zu einem festen Vorzeichen: D·G = +G_j·A″·D, nicht −G_j·A″·D. G erscheint auf der Wand als G_j mal Blattwechsel.
3. Blocksatz bestätigt: G, C, J_B, L8, R8, X erhalten Kern und Richtungen, und die Kern-Einschränkung jedes D der 8-dimensionalen Räume erfüllt die Bedingungen von H575. Mit den einfachen Gegenstücken aus H575 (G_w ∈ {±i_c·G_j, ±G_j}, C_w = κ linear, J_w ∈ {κ, Ad(i), Ad(k)} linear oder J1) bleibt auch auf 16 Dimensionen nur D = 0 (alle Dreierkombinationen Kern-Rang 0; J1 erzwingt S = 0 und damit D = 0). Zum Vergleich: G_w = ±i_c·G_j allein hat Dimension 16.

**H577b nicht erfüllt.** Von 73 728 Zuordnungen haben 3072 eine Lösung ≠ 0 (Dimensionen 1: 1344, 2: 48, 7: 1344, 8: 288, 14: 48; saubere Trennung der Eigenwerte, größter Null-Eigenwert 8,9·10⁻¹⁵, kleinster Nicht-Null-Eigenwert 0,58). 336 haben Rang 4, 288 davon auch Kern-Rang 2; alle 288 haben Dimension 8, Rang 2 auf den 14 Richtungs-Dimensionen und eine eindimensionale Kern-Einschränkung. Die Kern-Typen unter diesen 288: Spiegel 96, Dreh 96 und „D(1) singulär“ 96 (Rang D(1) = 1 und Rang D(e₈) = 1, Ŝ nicht definiert). **Offen gesagt:** der dritte Eintrag war in der Vorab-Notiz nicht vorgesehen; auch ohne ihn bleiben zwei Typen, das Kriterium ist also in beiden Lesarten nicht erfüllt. Die 288 Zuordnungen fallen in 31 Klassen (gleiche Kenndaten); die Zahl der Zuordnungen ist wegen der Symmetrien des Rasters nicht die Zahl unabhängiger Wörterbücher (etwa K01 mit 16 Zuordnungen und 16 Lösungsräumen, K03 mit 16 und 8).

**H577c nicht erfüllt.** Ohne i_c-Faktor (σ, σ′ = ±1; reelle Lösungen gibt es nur dort, denn mit i_c folgte D·L8 = i_c·M·D mit reellem M und damit D = 0) haben 96 Zuordnungen eine Reell-Lösung mit Rang 4 und Kern-Rang 2:
- **Spiegel 48** (K25 bis K27): W′ bei 45° und 135° (exakt in sympy), also Z2.
- **Dreh 16** (K23, K24): e₈ ↦ i, kein W′.
- **singulär 32** (K28 bis K31): W′ für jeden Strahl (D(1) hat Rang 1, die Bedingung ist von jedem Strahl aus erfüllbar); kein 45°-Merkmal.
Das sind drei Typen, nicht einer. Mit i_c (ohne Reell-Lösung) kommen Dreh 80, Spiegel 48, singulär 64 hinzu.

**H577d (Zusatz, ohne Einfluss auf das Urteil).** Ein D mit D(1) = 1, das auf span{1, e_a, e₈, e_a·e₈} multiplikativ ist, gibt es nur im Dreh-Typ mit D(1) ∝ 1 (K04, K05, K06, K23, K24): für alle a = 1 bis 7 numerisch gefunden (Kosten höchstens 1,2·10⁻⁶⁹). In den übrigen 26 Klassen verletzt die Kerngerade die notwendige Bedingung (D(1) ∦ 1 oder D(e₈)² ≠ −1), das ist exakt. Das „ja“ ist numerisch, die Ausschlüsse sind exakt. D sieht in allen 288 Zuordnungen stets nur Rang 2 der 14 Richtungen.

## Kennzeichnung der Typen (Teil des Urteils)
- **Reeller Spiegel-Typ (K25 bis K27):** J_B und X sind einfach, L8, R8 und G sind zusammengesetzt (G ist G_j mal Blattwechsel). W′ bei 45° und 135°.
- **Reeller Dreh-Typ (K23, K24):** L8, R8 und G sind einfach, J_B und X sind zusammengesetzt (L(i)·Ad(j) und ähnlich). Kein W′.
- **Singulär (K28 bis K31):** einfach sind R8, J_B, J_L oder L8, X, J_L; D(1) hat Rang 1. W′ für jeden Strahl.
- Keine Klasse hat J_B und G zugleich einfach (0 von 31).
- In allen 288 Zuordnungen erscheint die Zeitumkehr C auf der Wand als Ad(x) mit x ∈ {i, j, k} (7 Klassen Ad(i), 12 Ad(j), 12 Ad(k)), nie als κ oder 1: als Konjugation in der Wandalgebra, für x = k der Blattwechsel aus k776. Das ist ein Befund der Rechnung in diesem Raster, keine Herleitung für die Seed-Liste.

Das ist die Wahl aus H575 („J_B auf der Wand“ gegen „G auf der Wand“) in neuer Form: der Spiegel-Typ ist D1 (J_B einfach), der Dreh-Typ ist der G-verträgliche Typ (G einfach). Beide tragen mit zusammengesetzten Gegenstücken alle Operatoren L8, R8, C, J_B, X, J_L, G; keine Bestandsaussage wählt zwischen ihnen, und die Forderung „reell“ trennt sie nicht (sie lässt drei Typen stehen).

**Berichtigung und Präzisierung zu H575:** das dortige „kein Wörterbuch trägt G, C und J_B zugleich“ gilt nur für einfache Gegenstücke; mit zusammengesetzten Gegenstücken tragen Spiegel- und Dreh-Typ alle Operatoren. Das Urteil von H575 (nur umbenannt) bleibt.

## Lesart: hergeleitet, gesetzt, nur umbenannt, nachträglich
- **Hergeleitet (exakt):** H577a (Dimension 16 = 1 + 1 + 7 + 7, die Zuordnung der Sektoren, Dimension 8 für Ad(i) und Ad(k), die Gleichungen für L8, R8, G, der Blocksatz) und die Klassifikation im Raster: das Raster selbst ist numerisch, die 31 Klassenvertreter sind in sympy exakt nachgerechnet (Dimension, Rang, Kern-Rang, Typ, W′-Strahlen) und in Wolfram bestätigt.
- **Gesetzt:** das Raster der Gegenstücke (S, S′ ∈ {i, j, k}, σ, σ′, A, A′, A″), ℂ-lineare D in eine einzige Kopie der Wandalgebra, „reell“, W′ als Existenz eines reellen Strahls und eines reellen Null-Elements, die Definition des Kern-Typs.
- **Nur umbenannt:** D1 gegen DW (und D2) = „J_B einfach“ gegen „G einfach“.
- **Nachträglich:** der Eintrag „D(1) singulär“ (in der Vorab-Notiz nicht vorgesehen) und die Beobachtung, dass C immer als Ad(x) erscheint.
- **Rückwärts bestimmt:** nichts.

## Kontrollen und Grenzen
Frame und Versatz wie in der Vorab-Notiz: Materie-Frame an der Wand zu M, Sedenionen ohne Frame-Abbildung, kein Messwert, kein Fenster; i_c ist weder die Tachyon-Abbildung noch die Zeitumkehr, C ist C16. Werkzeuge: Python (numpy für das Raster, sympy exakt für H577a und die Klassenvertreter) und Wolfram als unabhängige Gegenprobe; Qiskit passt nicht (keine Schaltung). Ein HDL-Vergleich entfällt (`RUN_TAPE` unberührt).
- **Nicht in Wolfram nachgerechnet:** die W′-Strahlen (nur Python/sympy), H577d (nur Python, numerisch) und die Einheitlichkeit des Kern-Typs über Zufallselemente (in Wolfram nur ein festes ganzzahliges Gauß-Element).
- Das Raster ist durch Symmetrien redundant: die Zahl der Zuordnungen ist nicht die Zahl unabhängiger Wörterbücher.
- Nur ℂ-lineare D in eine einzige Kopie der Wandalgebra, endliches Raster von Gegenstücken, S nur aus {i, j, k} (keine gedrehte Achse χ), antilineare Gegenstücke nicht im Raster. Ein anderes Gegenstück außerhalb des Rasters ist nicht ausgeschlossen.
- D1 bis D3 hier sind die Wörterbücher aus H479, nicht die Setzungen D1 bis D3 aus H570.

## Bilanz
- **Seed-Liste:** gleich geblieben (6 Zahlen, 1 Bit, 8 Setzungen). Der Test hätte Z2 senken können (ein „trägt“ zugunsten des Spiegel-Typs); er hat es nicht. `Seed_Liste.md` nicht geändert. Z2 und die Spiegel-Lesart bleiben gesetzt, Register v5.13.0 unverändert, Restannahmen der Wandkette unverändert, OP1 bis OP3 offen; kein OP ist geschlossen.
- **Mögliche Folgetests (nur als Möglichkeit):** (i) Steht „reell“ zusammen mit „G auf der Wand ist G_j“ irgendwo im Bestand als Forderung? Dann bliebe der Dreh-Typ ohne W′. (ii) C als Blattwechsel gegen H546 und H551 lesen (Drehsinn H540).
- H575 und H577 stehen in keiner Runde (v5-r87 = H576 vom Kompensator-Thread); eine Runde wäre v5-r88.
- Nächste freie Nummern voraussichtlich H578, k851 (vor Vergabe gegen main und offene PRs prüfen).
- **Rollen:** Hypothese, Kriterium, Vorwissen und Urteil: Claude Fable 5.2; Rechnung, Gegenprobe und Notizen: Claude Sonnet (Subagent); Cloud-Container, Denktiefe nicht dokumentiert.
