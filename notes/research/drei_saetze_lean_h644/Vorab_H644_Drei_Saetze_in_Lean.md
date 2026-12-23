# Vorab-Notiz H644: Morenos Satz, der Automorphismen-Satz und der Sorten-Satz in Lean

**Stand:** 23.12.2026, vor dem ersten Beweisschritt in Lean festgelegt. Wahl des Autors vom 23.12.2026 auf der Karte nach H643:
„Drei Sätze in Lean prüfen“ (Sorten-Satz, Morenos Satz und Automorphismen-Satz in Lean, damit die Beweise nicht nur von Modellen
gelesen sind). Nummern: H644, k919 (gegen main und alle entfernten Zweige geprüft, keine offenen PRs), Runde voraussichtlich
v5-r161. Modell: Claude Fable 5.2 (Cloud-Thread) für Zielaussagen, Kriterien, Vorwissen und Urteil; die Beweise in Lean und die
Buchführung durch Subagenten (Sonnet, für schwere Beweise Opus); Gegenleser siehe unten.

**Blindheit (offen gesagt):** teilweise. Nicht blind ist die Mathematik: die drei Sätze und ihre geschriebenen Beweise stehen
seit H640, H641 und H642 (Runden v5-r157 bis v5-r159). Nicht blind sind auch die Zielaussagen: sie sind vor dieser Notiz in Lean
formuliert und typgeprüft (Ordner `geruest/`), an kleinen Stufen als Stichprobe ausgewertet (`proben_vor_vorab/`, `#eval` über
ℚ(√3), alle ohne Abweichung) und von zwei unabhängigen Lesern (Modell-Instanzen, Opus) gegen die Sätze gelesen worden
(`gegenlesen/leser_M_A.md`, `gegenlesen/leser_S.md`). Die Leser fanden keine falsche Aussage, aber Lücken gegenüber den Sätzen;
elf Aussagen sind daraufhin vor dieser Notiz ergänzt worden (siehe unten). Blind ist: ob die Beweise in Lean für die 48
Zielaussagen mit unverändertem Wortlaut durchgehen, ob dabei ein Fehler oder eine Lücke in den Beweisen von H640 bis H642 sichtbar
wird, ob die Sätze über jedem formal reellen Körper statt nur über ℝ gelten, und ob der Bau in der CI läuft.
**Erwartung:** „trägt teilweise“. Die Blöcke M und A sind lange Beweise (Spur-Argument, Phasen-Argument), die in Lean ohne Mathlib
viel Handarbeit brauchen; am ehesten bleiben `moreno_hin`, `moreno_B`, `aut_u` und `aut_zerlegung` offen.

**Angehaltener Strang:** keiner berührt (reine Algebra hinter der Zahl und den Sorten der Kopien, H138, H637 bis H643).

## Frage

Die Beweise des Sorten-Satzes (Theoremlet v5-r157.2, H640), von Morenos Satz (Theoremlet v5-r158.3, H641) und des
Automorphismen-Satzes (Theoremlet v5-r159.3, H642) sind bisher nur von Modell-Instanzen gelesen. Prüft Lean diese Sätze für alle
Stufen?

## Vorwissen geprüft

- **H639** (`notes/research/kopien_turm_lean_h639/`, Runde v5-r156): der Satz zur Zählung der Kopien steht für alle Stufen in
  Lean (zwölf Dateien `formal/QSFormal/Kopienturm/`, 101 Aussagen, nur Lean-Kern). Davon werden hier benutzt: der Turm `CD`, das
  Produkt, `χ`, die Tupel `CD T4 j`, die Lösungen `loesung`, die Einbettung `einb`, `InO`, `okt_alternativ` (F1).
  Lehre von dort: die Zielaussagen vor der Vorab-Notiz unabhängig gegen den Satz lesen lassen. Das ist hier geschehen.
- **H640** (`kopien_turm_sorten_h640/`, v5-r157): Sorten-Satz mit sechs Teilen, Beweis im Rundentext; „Nicht in Lean“.
- **H641** (`moreno_satz_h641/beweis_v5_r158.tex`): Morenos Satz, selbst bewiesen; „Nicht in Lean“.
- **H642** (`automorphismen_turm_h642/beweis_v5_r159.tex`): Automorphismen-Satz, selbst bewiesen; „Nicht in Lean“.
- **H643** (`wilmot_widerspruch_h643/`): der Widerspruch zu Wilmots Preprint ist benannt, Satz v5-r159.3 nicht berührt.
- `formal/QSFormal/`: keine Lean-Datei enthält bisher Brown's Abbildungen ε, ψ, den Begriff Automorphismus, den Assoziator für
  allgemeine Stufen oder eine Wirkung auf den Tupeln (Suche nach `eps`, `psi`, `Aut`, `assoz`, `Bahn`).
- Literatur: für keine der drei Aussagen ist uns eine Formalisierung in Lean oder einem anderen Beweisprüfer bekannt
  (nicht systematisch gesucht; kein Kriterium).

## Was geprüft wird

Fünf Dateien unter `geruest/` (später `formal/QSFormal/Turmsaetze/`), 48 Zielaussagen mit `sorry`:

| Datei | Zahl | Inhalt |
|---|---|---|
| `Basis.lean` | 0 | nur Definitionen: `Rein`, `assoz`, `AltEl`, `LinAbh`, `Formalreell`, `IstAut`, `eps`, `psi`, `hebe`, `S3D`, `s3Mul`, `s3Wirk`, `epsAuf`, `psiAuf`, `hebeAuf`, `SigD`, `sigWirk`, `alleSig`, die Wirkung auf den Tupeln `tEps`, `tPsi`, `tWirk`, `inBahn`, `vertreter`, `sortenZahl` |
| `Moreno.lean` (Block M) | 7 | Lemma 158.4 (a) `adjungierte`, 158.5 (a), (b) `flexibel`, `assoz_antisymm`; Satz (A) `moreno_hin`, `moreno_rueck`, `moreno_A`; Satz (B) `moreno_B` |
| `Automorphismen.lean` (Block A) | 22 | Lemma 157.4: `eps_aut`, `psi_aut`, `eps_psi_relationen`, `eps_psi_ordnung`, `psi_eins`, `hebe_aut`; Lemma 159.4: `aut_isometrie`, `aut_alternativ`, `istAut_gruppe`; Lemma 159.6: `aut_u`; Satz (A): `aut_zerlegung`, `aut_eindeutig`, `hebe_vertauscht`, `aut_produkt`, `s3_gruppe`; Satz (B): `aut_turm`, `aut_turm_eindeutig`, `aut_turm_umkehr`, `aut_turm_produkt`, `sig_produkt`; Satz (C): `aut_bahnen`, `aut_sorten` |
| `Sorten.lean` (Block S) | 18 | Teil (1): `auf_aut`, `auf_relationen`, `auf_vertauschen`, `auf_konj`, `auf_ordnung`; Teil (2): `sorte_eps`, `sorte_psi`, `sorte_wirkung`, `tWirk_produkt`, `tWirk_treu`, `alleSig_zahl`, `sorte_iff`, `sorte_treu`, `inBahn_iff`, `inBahn_aequivalenz`; Teil (3), erste Hälfte: `tWirk_r`; Teil (4), Zahlen: `sorten_zahlen` (1, 2, 7 für die Stufen 4, 5, 6), `sortenZahl_korrekt` |
| `Erfuellbar.lean` | 1 | `turmsaetze_erfuellbar`: ℚ(√3) erfüllt alle Voraussetzungen |

**Hauptaussagen** (an ihnen hängt das Urteil):
- Block M: `moreno_A`, `moreno_B`.
- Block A: `aut_zerlegung`, `aut_eindeutig`, `hebe_vertauscht`, `aut_produkt`, `aut_turm`, `aut_turm_eindeutig`,
  `aut_turm_umkehr`, `aut_turm_produkt`, `aut_bahnen`, `aut_sorten`.
- Block S: `auf_aut`, `auf_relationen`, `sorte_wirkung`, `tWirk_produkt`, `tWirk_treu`, `sorte_iff`, `sorte_treu`,
  `sorten_zahlen`, `sortenZahl_korrekt`.
- dazu `turmsaetze_erfuellbar`.
Die übrigen Aussagen sind Zwischenaussagen (Lemmata der Beweise). Bleibt eine Zwischenaussage offen, die Hauptaussagen ihres
Blocks aber sind bewiesen, wird das berichtet und ändert das Urteil nicht.

**Vor dieser Notiz nach dem Gegenlesen ergänzt (elf Aussagen, nicht blind gegenüber den Lesern):** `psi_eins`, `istAut_gruppe`,
`aut_alternativ`, `aut_turm_produkt`, `aut_sorten`, `auf_konj`, `auf_ordnung`, `inBahn_aequivalenz`, `sortenZahl_korrekt`,
`sorte_iff`, `sorte_treu`. Dazu drei Kommentare berichtigt („Teil (2)“ statt „Teile (1) und (2)“ bei `sorte_eps`, `sorte_psi`;
„Daten von Σ“ bei `alleSig_zahl`; Nulltupel bei `tWirk_r` gestrichen).

**Von vornherein nicht in Lean (auch bei „trägt“):**
- Sorten-Satz: die Formel für p ⊗ v mit beliebigem v aus Teil (1) (nur für die Idempotente, über `sorte_eps`, `sorte_psi`);
  die Gruppe Γ_k der Abbildungen γ(s, τ, A) und Σ_n ≅ Γ_k aus Teil (2) (in Lean steht die Wirkung über Erzeuger und Listen);
  das Kriterium aus Teil (3) in der Sprache von Träger und affinen Funktionen; die allgemeine Zählformel aus Teil (4) und die
  Zahl 111 für Stufe 7; Teil (5). Teil (6) ist durch `aut_bahnen` und `aut_sorten` ersetzt.
- Das Vertauschen der Hebungen mit G₂ nur in der Form `aut_turm_umkehr` (jeder Automorphismus der Oktonionen über F).
- ℝ selbst: Lean ohne Mathlib hat keine reellen Zahlen. Dass ℝ die Voraussetzungen erfüllt (Charakteristik 0, Summen von
  Quadraten, ½, √3), ist klar, steht aber nicht in Lean.
- Σ_n als „erzeugte Gruppe“: in Lean ist Σ_n die Menge der Produkte `sigWirk l`; dass sie unter Produkt und Inversen
  abgeschlossen ist, steht in `sig_produkt` und `s3_gruppe`.
- Die Folgerung v5-r158.9 (Kopien aus alternativen Elementen) und die zweiten Beweise v5-r159.9, v5-r159.10.

## Entscheidungen der Formalisierung (vorab offen gelegt)

1. **Körper statt ℝ.** Alle Aussagen stehen über einem Körper F (`Lean.Grind.Field`) mit den Voraussetzungen Charakteristik 0
   (`hc`), `Formalreell F` (eine Summe von Quadraten ist nur für den Nullvektor null, auf jeder Stufe; Ersatz für die Anordnung),
   `h` mit 2h = 1 und `w` mit w² = 3, wo ψ vorkommt. Das ist stärker als der Satz über ℝ. Die geschriebenen Beweise benutzen an
   einigen Stellen Wurzeln, Normierung auf Länge 1 und „negatives reelles Vielfaches“; in Lean müssen diese Schritte ohne Wurzeln
   geführt werden. Stellt sich eine Aussage über F als falsch heraus, ist das ein Befund und wird nicht durch Umformulieren
   geheilt.
2. **Automorphismus** ist eine Abbildung mit fünf Eigenschaften (additiv, homogen, multiplikativ, injektiv, surjektiv), `IstAut`.
3. **Linear abhängig** heißt: es gibt c, d, nicht beide null, mit c·a + d·b = 0.
4. **Alternatives Element** wie im Rundentext: (aa)y = a(ay) für alle y. **Rein**: x̄ = −x.
5. **S₃ und Σ als Daten.** Ein Element von S₃ ist ein Paar (e, c) für ε^e ψ^c, ein Element von Σ_{k+3} eine Liste solcher Paare
   der Länge k; der Eintrag i gehört zur Stufe t = i + 4. Gleichheit von Abbildungen wird punktweise ausgesagt.
6. **Kopien als Mengen** über `InO`; „φ bildet O_u auf O_v ab“ heißt: z ∈ O_v genau dann, wenn z = φ(x) mit x ∈ O_u.
7. **Zahl der Sorten** über eine berechenbare Funktion `sortenZahl`; `sortenZahl_korrekt` sagt, dass sie die Bahnen zählt.
8. Hebungen mit falschem Stufenverhältnis (t > n) sind als Identität erklärt und kommen in keiner Aussage vor.

## Kriterien

- **a (Block M):** `moreno_A` und `moreno_B` sind in Lean mit unverändertem Wortlaut bewiesen.
- **b (Block A):** die zehn Hauptaussagen des Blocks A sind mit unverändertem Wortlaut bewiesen.
- **c (Block S):** die neun Hauptaussagen des Blocks S sind mit unverändertem Wortlaut bewiesen.
- **d (Sauberkeit):** der Wortlaut jeder bewiesenen Zielaussage (von `theorem` bis `:= by`) ist der des Gerüsts aus diesem Commit;
  alles Zusätzliche ist `private` oder `local` oder steht in eigenen Hilfsdateien, die keine Zielaussage ändern; kein `sorry`,
  kein `native_decide`, kein neues Axiom; `#print axioms` zeigt für jede bewiesene Zielaussage nur `propext`,
  `Classical.choice`, `Quot.sound`; der CI-Lauf `lean` ist grün und prüft Wortlaut und Axiome.
- **e (Erfüllbarkeit):** `turmsaetze_erfuellbar` ist bewiesen.
- **f (Befund zu den Beweisen):** jeder Fehler und jede Lücke in den geschriebenen Beweisen von H640 bis H642, die beim
  Formalisieren sichtbar wird, ist in der Ergebnis-Notiz benannt; braucht es eine Berichtigung, steht sie in der neuen Runde.

## Urteilsregel

- **trägt:** a, b, c, d und e erfüllt. Auch dann gilt die Liste „von vornherein nicht in Lean“.
- **trägt teilweise:** d erfüllt und mindestens einer der Blöcke M, A, S vollständig (a, b oder c), aber nicht alle drei, oder
  e fehlt.
- **widerlegt:** kein Block vollständig, oder eine Hauptaussage ist nachweislich falsch (Gegenbeispiel) und der zugehörige
  geschriebene Satz damit über ℝ falsch.
- Ist eine Hauptaussage über F falsch, über ℝ aber richtig (die Verallgemeinerung auf formal reelle Körper trägt nicht), zählt
  ihr Block als nicht vollständig; das wird als Befund zur Formalisierung berichtet, nicht als Fehler des Satzes.
- Offene Aussagen bleiben mit `sorry` nicht im Hauptzweig: was nicht bewiesen ist, steht nur im Gerüst dieses Ordners und wird
  in der Ergebnis-Notiz als offen geführt.

**Seed-Liste:** kein Eintrag kann fallen (Absicherung von Mathematik, keine neue Physik). Erwartet: gleich (6 Zahlen, 1 Bit,
8 Setzungen).

## Werkzeuge, Frame, Grenzen

- Werkzeug: Lean 4.35.0, nur Kern (kein Mathlib), weil die Aufgabe ein Beweis für alle Stufen ist; Wolfram und Qiskit sind dafür
  nicht geeignet. Python und Wolfram haben die Sätze in H640 bis H642 an Stichproben nachgerechnet; hier keine neue Nachrechnung.
  Vergleichsdatei für die QAM-Akte: Stichproben aus `proben_vor_vorab/` gegen die dort schon belegten Werte (1, 2, 7 Sorten).
- Frame: keiner (reine Algebra des Turms, Konvention F nicht berührt). Frame-Werkzeug-Matrix: nicht anwendbar.
- Grenzen: Lean prüft die Beweise, nicht ob die Zielaussagen die Sätze treffen; dafür stehen die zwei Leser, die
  Modell-Instanzen sind. Kein Mensch hat Aussagen oder Beweise geprüft. Die Sätze sind bekannt (Moreno 2004, Brown 1967,
  Eakin und Sathaye 1990); der Test ist Absicherung, keine neue Physik.
