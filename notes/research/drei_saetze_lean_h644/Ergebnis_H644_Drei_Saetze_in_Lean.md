---
test: H644
blind: partial
not_blind: [die drei Sätze und ihre geschriebenen Beweise (seit H640, H641, H642, Runden v5-r157 bis v5-r159), die 48 Zielaussagen (vor der Vorab-Notiz in Lean formuliert, typgeprüft, an kleinen Stufen ausgewertet und von zwei Modell-Instanzen gegen die Sätze gelesen), die Zahlen 1, 2, 7 und 6, 36, 216 (seit H640)]
---
# Ergebnis H644 (k919): Morenos Satz, der Automorphismen-Satz und der Sorten-Satz in Lean

**Stand:** 23.12.2026. Vorab-Notiz `Vorab_H644_Drei_Saetze_in_Lean.md` mit dem Gerüst der 48 Zielaussagen: Commit c3636f0, vor dem
ersten Beweisschritt. Beweise aller 48 Aussagen unter `formal/QSFormal/Turmsaetze/`, Einbindung in `formal/QSFormal.lean`,
Vergleichsskript und CI-Schritt: Commit adc5586. Stichproben und Vergleichsdatei: Commit 03f08ed.
CI-Lauf `lean`: siehe Abschnitt „CI“. Wahl des Autors vom 23.12.2026 auf der Karte nach H643: „Drei Sätze in Lean prüfen“.
Bild: `k919_abdeckung.png` (Skript `k919_bild.py`).

## Urteil

**Trägt nach Wortlaut der Vorab-Regel** (a, b, c, d und e erfüllt). Der Test war teilweise blind. Blind war, ob die Beweise in
Lean mit unverändertem Wortlaut durchgehen, ob dabei ein Fehler oder eine Lücke der geschriebenen Beweise sichtbar wird, ob die
Sätze über jedem formal reellen Körper gelten und ob der Bau in der CI läuft. Nicht blind sind die Mathematik und die
Zielaussagen. Die Erwartung der Vorab-Notiz („trägt teilweise“, offen bleiben am ehesten `moreno_hin`, `moreno_B`, `aut_u`,
`aut_zerlegung`) war falsch: alle vier sind bewiesen.

- **a (Block M): erfüllt.** `moreno_A` und `moreno_B` sind mit unverändertem Wortlaut bewiesen, ebenso die fünf übrigen
  Aussagen des Blocks (`adjungierte`, `flexibel`, `assoz_antisymm`, `moreno_hin`, `moreno_rueck`).
- **b (Block A): erfüllt.** Die zehn Hauptaussagen (`aut_zerlegung`, `aut_eindeutig`, `hebe_vertauscht`, `aut_produkt`,
  `aut_turm`, `aut_turm_eindeutig`, `aut_turm_umkehr`, `aut_turm_produkt`, `aut_bahnen`, `aut_sorten`) sind mit unverändertem
  Wortlaut bewiesen, ebenso die zwölf übrigen Aussagen des Blocks.
- **c (Block S): erfüllt.** Die neun Hauptaussagen (`auf_aut`, `auf_relationen`, `sorte_wirkung`, `tWirk_produkt`,
  `tWirk_treu`, `sorte_iff`, `sorte_treu`, `sorten_zahlen`, `sortenZahl_korrekt`) sind mit unverändertem Wortlaut bewiesen,
  ebenso die neun übrigen Aussagen des Blocks.
- **d (Sauberkeit): erfüllt.** Wortlaut 48 von 48 gleich dem Gerüst aus c3636f0 (`k919_aussagen_vergleich_out.txt`);
  `Basis.lean` (nur Definitionen) ist byte-gleich zum Gerüst; keine neue öffentliche Deklaration; kein `sorry`, kein `admit`,
  kein `native_decide`, kein neues Axiom. Jede der 48 Aussagen wird an neutraler Stelle aus dem Wortlaut des Gerüsts neu
  elaboriert und mit dem fertigen Satz belegt (48 `example`, ohne Fehler). `#print axioms` zeigt für alle 48 nur `propext`,
  `Classical.choice`, `Quot.sound` oder eine Teilmenge davon (`k919_axiome_out.txt`, `k919_axiome_pruefung_out.txt`). Der
  CI-Lauf `lean` prüft Wortlaut und Axiome in einem eigenen Schritt und ist grün (Abschnitt „CI“). Zur Form siehe
  „Abweichungen“.
- **e (Erfüllbarkeit): erfüllt.** `turmsaetze_erfuellbar` ist bewiesen, Zeuge ℚ(√3) mit h = ½ und w = √3. Die Voraussetzungen
  der Sätze sind also nicht leer.
- **f (Befund zu den Beweisen):** In den geschriebenen Beweisen von H640, H641 und H642 ist beim Formalisieren **kein Fehler
  und keine Lücke** sichtbar geworden. Es braucht keine Berichtigung. Mehrere Schritte gelten wörtlich nur über ℝ und sind in
  Lean durch andere Argumente ersetzt (Abschnitt „Was in Lean anders bewiesen ist“).

Die schwächste Stelle des Urteils: Lean prüft die Beweise, nicht ob die 48 Aussagen die drei Sätze treffen. Das haben zwei
Modell-Instanzen beurteilt, kein Mensch. Und die Liste „von vornherein nicht in Lean“ der Vorab-Notiz gilt weiter (unten).

## Was jetzt in Lean steht

Alle Aussagen stehen über einem Körper F mit Charakteristik 0, der formal reell ist (eine Summe von Quadraten der Koordinaten
ist nur für den Nullvektor null), mit h (2h = 1) und, wo ψ vorkommt, w (w² = 3). Das ist allgemeiner als ℝ.

| Block | Inhalt | Aussagen | Zeilen | private Hilfssätze |
|---|---|---|---|---|
| M (`Moreno.lean`) | Theoremlet v5-r158.3: für n ≥ 3 und reine a, b ist (a, b) genau dann alternativ in A_{n+1}, wenn a, b alternativ und linear abhängig sind (A); aus (a, x, b) = 0 für alle x folgt lineare Abhängigkeit (B) | 7 | 1019 | 85 |
| A (`Automorphismen.lean`) | Theoremlet v5-r159.3: für n ≥ 3 ist jeder Automorphismus von A_{n+1} eindeutig ε^e ψ^c (g ⊕ g); im Turm: jeder Automorphismus von A_{k+3} ist eindeutig ein Element von Σ (Liste aus S₃^k) mal Hebung eines Automorphismus der Oktonionen, mit Produktregel und Umkehrung; Bahnen der Kopien unter allen Automorphismen = Bahnen unter Σ | 22 | 2370 | 167 |
| S (`Sorten.lean`) | Theoremlet v5-r157.2 Teile (1), (2) und erste Hälfte von (3): die Hebungen sind Automorphismen mit den S₃-Relationen, Σ wirkt auf den Tupeln wie angegeben, treu, als S₃^k; gleiche Sorte ⇔ Tupel in einer Bahn; Zahl der Sorten 1, 2, 7 für n = 4, 5, 6 | 18 | 1431 | 117 |
| E (`Erfuellbar.lean`) | die Voraussetzungen sind erfüllbar (ℚ(√3)) | 1 | 263 | 25 |
| `Basis.lean` | Definitionen | 0 | 197 | 0 |

Zusammen 48 Aussagen in 5280 Zeilen, nur Lean-Kern (kein Mathlib). Bauzeit lokal etwa 75 Sekunden, davon etwa 45 Sekunden für
`sorten_zahlen` (`decide +kernel`).

## Was in Lean anders bewiesen ist als im Text

Keiner dieser Punkte ist ein Fehler des Textes; über ℝ gelten die geschriebenen Schritte. Über F fehlen Wurzeln, Normierung und
Anordnung.

**Block M (H641, v5-r158).**
1. Lemma v5-r158.6 (Spur Σ |a e_x|² = 2ⁿ|a|², Vergleich 4 gegen 2ⁿ) ist ersetzt. Der Text benutzt eine Orthonormalbasis von
   H^⊥, die es über F nicht geben muss. In Lean: auf jeder Stufe m ≥ 2 gibt es zwei reine, orthogonale Einheiten e, f mit
   |ye|² = |yf|² = |y|²; aus „ax = 0 auf H^⊥“ folgt damit eine Gleichung |a|² + |r₁|² + |r₂|² = 0, und formale Reellheit gibt
   a = 0. Die Voraussetzung n ≥ 3 geht darüber ein, dass die Stufe n − 1 ≥ 2 zwei solche Einheiten braucht.
2. In (B) wird nicht normiert; N = |a|² bleibt ein Skalar ≠ 0.
3. Flexibilität (Lemma v5-r158.5 (a)) ist über jedem kommutativen Ring bewiesen, ohne ½.
4. In (A) „⇒“ braucht es 1 + λ² ≠ 0. Über ℝ ist das selbstverständlich und steht im Text nicht; in Lean kommt es aus der
   formalen Reellheit.

**Block A (H642, v5-r159).**
1. Lemma v5-r159.4 kennzeichnet rein imaginäre Elemente über „x² ist ein negatives Vielfaches der Eins“. In Lean ohne
   Anordnung: für reines x ist φ(x) = ξ·1 + y mit 2ξy = 0; ξ ≠ 0 widerspricht der Injektivität.
2. Die Normierung |z₀| = 1 in Lemma v5-r159.7 und v5-r159.8 ist ersetzt durch Skalare (a, b) ≠ 0 mit
   b·φ(p, 0)₁ = a·φ(p, 0)₂; daraus a ≠ 0, t = b/a und t(3 − t²) = 0, also t ∈ {0, w, −w}.
3. Das Dimensionsargument in Lemma v5-r159.8 entfällt; die Bijektivität von g folgt am Ende aus φ′ = g ⊕ g.
4. „Spannt Im A_n auf“ (Lemma v5-r159.5 (c)) ist ein Induktionsprinzip: was additiv abgeschlossen ist und für alle reinen
   alternativen Elemente gilt, gilt für alle reinen Elemente.
5. Der Satz von Moreno wird nur für Paare reiner Elemente gebraucht, Teil (B) gar nicht. Lemma v5-r159.9 und v5-r159.10
   (zweiter Beweis für n = 3) sind nicht formalisiert und nicht gebraucht.

**Block S (H640, v5-r157).**
1. Das Vertauschen von Hebungen verschiedener Stufen ist direkt auf A_n bewiesen (im Text über die Injektivität von g ↦ Λ_g).
2. Die Wirkung auf den Richtungen läuft über rekursive Abbildungen und χ statt über die multikomplexen Abbildungen κ_b, μ_b.
3. Treue: ein Element, das trivial wirkt, ist die Identität (Induktion, oberster Listeneintrag an konstanten Tupeln geprüft),
   statt über die Normalform γ(s, τ, A).

## Voraussetzungen, die stärker sind als nötig

Kein Punkt macht eine Aussage falsch; die Aussagen bleiben, wie sie festgeschrieben sind.

- `hc` (Charakteristik 0) wird in den Blöcken M und A nur für 2 ≠ 0 gebraucht und folgt aus der formalen Reellheit.
- `moreno_rueck` („⇐“ in (A)) braucht weder n ≥ 3 noch formale Reellheit.
- `aut_eindeutig` braucht nur n ≥ 1 statt n ≥ 3.
- `aut_isometrie`, `hebe_aut`, `hebe_vertauscht`, `aut_produkt`, `aut_turm_umkehr`, `aut_turm_produkt` brauchen die formale
  Reellheit nicht.
- Block S braucht weder Charakteristik 0 noch formale Reellheit, nur 2h = 1, w² = 3 und an drei Stellen 3 ≠ 0.
- `auf_ordnung` sagt nur ψ ≠ 1; mit ψ³ = 1 aus `auf_relationen` ist das Ordnung 3.

Nachträglich gesehen, als Folge: die drei Sätze gelten über jedem formal reellen Körper der Charakteristik 0 mit √3 (Morenos
Satz ohne √3), nicht nur über ℝ. Das war in der Vorab-Notiz offen und ist ein Nebenergebnis, kein eigenes Kriterium.

## Abweichungen und Mängel

- **Form des Zusätzlichen (zu d).** Die Vorab-Notiz erlaubt Zusätze als `private` oder `local`. Dazu gekommen sind 394 private
  Hilfssätze, private Definitionen, in `Erfuellbar.lean` eine private Struktur ℚ(√3) mit Instanzen (Nachbau aus
  `Kopienturm/Koerper.lean`, dort privat), lokale Makros und lokale Syntax (in `Moreno.lean` und `Sorten.lean`),
  Abschnitte mit `variable` für die Hilfssätze und in `Sorten.lean` zweimal `set_option linter.unusedSectionVars false` (nur
  eine Warnung des Linters, keine Wirkung auf Beweise). Die Abschnitte und die Linter-Option sind weder `private` noch `local`;
  sie führen keine Deklaration ein und ändern keine Zielaussage (die Neu-Elaboration der 48 Aussagen belegt das). Ich werte d
  als erfüllt und nenne die Abweichung hier.
- **Zusammenfügen.** Die drei Kernaussagen `aut_u`, `aut_zerlegung`, `aut_eindeutig` sind in einer eigenen Arbeitsdatei bewiesen
  und danach vor `aut_u` in `Automorphismen.lean` eingefügt worden (Hilfssätze mit Vorsilbe `ak_`). Benutzt werden dort nur
  Aussagen, die in der Datei vorher stehen; ein Zirkel ist durch die Reihenfolge der Datei ausgeschlossen, Lean prüft das.
- **Stufe 7.** Die Zahl 111 für n = 7 ist nicht in Lean ausgewertet. Ein Versuch mit `#eval sortenZahl 3` vor der Vorab-Notiz
  lief 25 Minuten ohne Ergebnis und wurde beendet. Die Vorab-Notiz verlangt die Zahl nicht.
- **Erwartung falsch.** Die Vorab-Notiz erwartete „trägt teilweise“.
- **Wer bewiesen hat.** Die Beweise haben fünf Modell-Instanzen geschrieben (Opus für M, A, S, Sonnet für E), nach den Regeln
  in `beweis_auftrag/REGELN.md`. Geprüft hat sie der Lean-Kern. Zusammenfügen, Bau der ganzen Kette, Wortlautvergleich und
  Axiom-Prüfung habe ich selbst ausgeführt.

## Von vornherein nicht in Lean (wie in der Vorab-Notiz)

Die Formel für p ⊗ v mit beliebigem v (Teil 1); die Gruppe Γ_k und Σ_n ≅ Γ_k; das Kriterium (3) mit Trägern und affinen
Funktionen (in Lean steht „gleiche Sorte ⇔ Tupel in einer Bahn“); die allgemeine Zählformel (4) und die 111 für Stufe 7;
Teil (5) (Sorte der Standard-Kopie = Kopien aus alternativen Elementen); ℝ selbst; Σ als „erzeugte Gruppe“ (in Lean Listen aus
S₃^k); Korollar v5-r158.9; Lemma v5-r159.9 und v5-r159.10.

## Nachrechnung und Vergleich

`k919_lean_eval.lean` wertet die Definitionen des Blocks S aus (`k919_lean_out.txt`): 1, 2, 7 Sorten und Gruppenordnung 6, 36,
216 für n = 4, 5, 6. Das sind die Werte aus H640 (k915, Python, direkt in der Algebra gerechnet; `k919b_out.txt`, gelesen mit
`k919b_referenz.py`). 6 von 6 Wertepaaren gleich (`vergleich.json`). Keine Wolfram-Gegenprobe in diesem Test: die Aufgabe ist
ein Beweis für alle Stufen, die Zahlen stehen seit H640 in Python und Wolfram.

## CI

CI-Lauf `lean` (Workflow `lean-build.yml`, Lauf 51460740090 zum Commit 03f08ed, PR #1055): grün. Alle Schritte bestanden,
darunter „No sorry, admit or native_decide in the sources“, `lake build` und der neue Schritt „H644, wording and axioms of the
pre-registered statements“ mit `ZIEL_AUSSAGEN_UNVERAENDERT = 48`, `ERGEBNIS = OK`, `AXIOME_AUSSAGEN = 48`,
`AXIOME_NICHT_ERLAUBT = 0`, `AXIOME_ERGEBNIS = OK`. Der Schritt zu H639 (84 und 101 Aussagen) bleibt grün. Der Lauf zum
letzten Commit dieses PR wird vor dem Merge erneut geprüft.

## Hergeleitet, gesetzt, nachträglich

- **Hergeleitet (in Lean bewiesen):** die 48 Aussagen, über jedem Körper mit den genannten Voraussetzungen.
- **Gesetzt:** die Übersetzung der Sätze in die Aussagen (Automorphismus als Abbildung mit fünf Eigenschaften, S₃ und Σ als
  Daten, Kopien als Mengen über `InO`, Zahl der Sorten über `sortenZahl`); die Setzung „Kopie = O_v“ aus H138 bleibt.
- **Nachträglich:** die Liste der zu starken Voraussetzungen und die Folge „gilt über jedem formal reellen Körper“.
- **Nicht berührt:** Physik. Die Sätze sind bekannt (Moreno 2004, Brown 1967, Eakin und Sathaye 1990). Der Test sichert die
  Mathematik hinter der Zahl und den Sorten der Kopien ab. Der Widerspruch zu Wilmots Preprint (H643) ist damit von unserer
  Seite durch einen maschinengeprüften Beweis gedeckt; Wilmots Text selbst ist hier nicht neu gelesen.

**Seed-Liste:** gleich (6 Zahlen, 1 Bit, 8 Setzungen). Kein Eintrag konnte fallen. Register v5.16.0 unverändert, OP1–OP5 offen.

**Grenzen:** Kein Mensch hat Aussagen oder Beweise geprüft. Lean prüft die Beweise, nicht die Übereinstimmung der Aussagen mit
den Sätzen; die beurteilten zwei Leser (Modell-Instanzen, `gegenlesen/`). Frame: keiner (reine Algebra des Turms).
