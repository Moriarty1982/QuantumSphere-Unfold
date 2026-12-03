# H409 · Folgt die Ladungsachse e₈ (CT-003) aus der Zeitentwicklung (S6) und der Erhaltung der Ladung? Ergebnis

03.12.2026. Die Vorab-Notiz `Vorab_H409.md` (bda5674) wurde vor der Rechnung committet.

Dateien:
- Katalog: `k637_katalog.md`.
- Rechnung: `k637_test_h409.py` → `k637_out.txt`.
- Wolfram-Gegenprobe: `k637b_gegenprobe.wl` → `k637b_out.txt`. Der Text ist aus den Print-Ausgaben von fünf Läufen des zustandslosen Evaluators zusammengesetzt; ersetzte Fehlversuche sind im Kopf vermerkt. Rückgabewert und Warnungen stehen getrennt.

Python und Wolfram stimmen in allen gemeinsamen Größen überein. Qiskit kam nicht zum Einsatz.

## Urteil: trägt teilweise

Der Inhalt von CT-003, „Achse e₈ statt e₇“, ist hergeleitet. Es bleibt ein Bit, das die Rechnung nicht als Konvention ausweist: das Vorzeichen der Achse relativ zur Uhr. CT-003 wird damit auf dieses Bit verkleinert, entfällt aber nicht.

**Was trägt:**
- **(i) ψ liegt im Fluss von G (nicht blind, exakt):** exp((2π/3)G) = −ψ. Aus [Q, G] = 0 folgt [Q, ψ] = 0. Die Voraussetzung der Rückwärtssuche aus r13.1 ist damit eine Folge der Ladungserhaltung unter S6.
- **(ii) Volle Rückwärtssuche (blind, exakt):**
  - Der Kommutant von {G, su(3)_c} auf ℂ⊗𝕊 hat Dimension 8: acht Gewichtsräume der Dimension 1, 1, 1, 1, 3, 3, 3, 3, jeweils mit Multiplizität 1. Jede Ladung mit Q̄ = 1 − Q darin ist ½ + iA mit einem reellen antisymmetrischen A aus einer abelschen Algebra der Dimension 4. Dasselbe gilt mit KGK.
  - Die Lösungsmenge (hermitesch, Q̄ = 1 − Q, Spektrum 0 (2), ⅓ (6), ⅔ (6), 1 (2)) ist **endlich: 16 Lösungen, keine Familie.**
  - **Auf dem neutralen Block H_n ist jede der 16 Lösungen gleich einer der vier Ladungen Q^L_{±e₈}, Q^R_{±e₈}** (Abstand ≤ 10⁻¹⁵). Eine andere Achse kommt nicht vor; die kopientreuen Ladungen Q^L_{e₇}, Q^L_{e₁₅}, Q^R_{e₇} liegen nicht in der Menge. Zusammen mit H408 heißt das: Unter Ladungserhaltung ist die Achse e₈ erzwungen und Q|_𝕆 = Q₈ ausgeschlossen. Der Guard GUARD-CT003-Q8-AUFGEGEBEN ist damit erklärt und keine Wahl mehr.
  - Auf dem farbigen Block gibt es vier Muster: 3 → ⅔, 3̄ → ⅓ (N3) in 4 Lösungen; umgekehrt in 4; und 8 Lösungen, in denen die Ladung am Vorzeichen von G statt an der Farbe hängt. N3 ist die Zuordnung zum Teilcheninhalt einer Generation (u im Triplett mit ⅔, d̄ im Antitriplett mit ⅓, r65, op3_sedenion_charge N3). Sie gehört zur Definition der Ladung, nicht zur Achse. Mit N3 bleiben genau die vier Ladungen Q^L_{±e₈}, Q^R_{±e₈} (Abstand 0).
- **Nachträglich, blind:** Dieselben 16 Lösungen ergeben sich schon mit [Q, ψ] = 0 statt [Q, G] = 0 (Kommutant von {ψ, su(3)_c} hat Dimension 10, die Spektralbedingung schneidet ihn auf dieselbe Menge). Die Vorab-Erwartung einer größeren Menge unter ψ traf nicht ein.

**Was nicht trägt (iii):** Von den vier Ladungen mit N3 bleiben zwei Wahlen.
- **Typ L oder R:** Er legt fest, auf welcher Seite die Familien-su(2) liegt (R_x bei Typ L, L_x bei Typ R; r13.4, r14.4, r65.4(c)), und die Gestalt von N. Nach r65.4(b) trennt kein Kriterium die Typen, nach H405 bildet die Spiegelung K den ganzen Bestand mit ab, nach H406 benutzt kein Ergebnis den Typ. Das ist eine Konvention.
- **Vorzeichen der Achse relativ zur Uhr:** Es legt fest, ob ψ auf dem neutralen Qubit N = ker Q als diag(1, ω) oder diag(1, ω̄) wirkt, also ob ν (q = 0) im ψ-Sektor ω oder ω̄ liegt (r13.1, r13.3; gilt wörtlich für (L, +e₈) und (R, −e₈), vertauscht für die anderen beiden). Die Zählung der Teilchen (2 ν, 2 e⁺, 6 u, 6 d̄) hängt nicht daran.
  - Die Konjugation des äußeren i bildet (L, +e₈, N3) auf (L, −e₈) mit umgekehrter Farbzuordnung ab; mit der Umbenennung 3 ↔ 3̄ wäre das Bit eine Konvention.
  - Nach H404 ist das äußere i aber auf dem Ein-Teilchen-Raum durch S6 an die Uhr gebunden (i = sign(c)·R(e₈)). Ob die Konjugation des äußeren i bei fester Uhr noch frei ist, hat diese Rechnung nicht geprüft.
  - Das Bit wird benutzt (Sektortabelle r13.3, S-N „ψ = diag(1, ω)“). Ob es eine Konvention ist, bleibt offen.

Nach dem Vorab-Kriterium ist das „trägt teilweise“: Eine der übrigen Wahlen wird von einem Ergebnis benutzt, und die Rechnung zeigt nicht, dass sie eine Konvention ist.

## Hergeleitet / gesetzt / nachträglich
- **Hergeleitet** (unter S6 und der Abgrenzung „Ladungserhaltung ist Grundsatz“):
  - [Q, ψ] = 0 aus [Q, G] = 0.
  - Die Ladungsachse auf dem neutralen Block ist ±e₈; Kopientreue ist ausgeschlossen (mit H408).
  - Die Lösungsmenge ist endlich; mit N3 sind es genau Q^L_{±e₈}, Q^R_{±e₈}.
- **Gesetzt (bleibt, CT-003 verkleinert):** das Vorzeichen der Ladungsachse relativ zur Uhr, gleichwertig ω oder ω̄ für den ν-Zustand auf N. Der Typ L/R ist Konvention (H405, H406).
- **Eingabe, kein Teil von CT-003:** N3 (3 → ⅔), die Zuordnung zum Teilcheninhalt.
- **Nicht berührt:** GUARD-CT003-ZWEI-GENERATIONEN und GUARD-CT003-EPSILON-C. Sie hängen an Weg A und an ε, nicht an der Achse; sie bleiben bei den abhängigen Aussagen S-GEN und S-2T stehen.

## Seed-Liste
**Gleich: 7 Zahlen, 2 Bits, 9 strukturelle Setzungen.** CT-003 ist ein Gegenterm, kein Eintrag der Liste. Im Gegenterm-Register wird CT-003 nicht gestrichen, sondern auf das Vorzeichenbit verkleinert. Die Änderung des Registers selbst (QAM-Speicher, `register_ct003_2026_11_14.py`) ist hier nicht ausgeführt; sie gehört in die Runde.

## Grenzen
- Das Urteil hängt an der vorab festgelegten Abgrenzung „Erhaltung der elektrischen Ladung unter der Zeitentwicklung ist ein Grundsatz, kein Eintrag“. Wer sie als Setzung zählt, bekommt nur eine Umbenennung von CT-003 in „Ladung ist unter dem Fluss von c·G erhalten“.
- su(3)_c ist als Stabilisator von e₇ in g₂ gebaut, wie im Bestand. Q̄ ist eintragsweise Konjugation.
- Die Wirkung von S6 (i = sign(c)·R(e₈) auf dem Ein-Teilchen-Raum) auf das Vorzeichenbit ist nicht gerechnet.
- Katalogzeilen sind „gelesen“, soweit nicht „gerechnet“ vermerkt.

## Weggabel (für den Autor)
(a) **Vorzeichenbit prüfen (Empfehlung):** Ein kurzer Test, ob das Vorzeichen der Ladungsachse relativ zur Uhr unter S6 (Ein-Teilchen-Raum mit i = sign(c)·R(e₈), H404) festliegt oder eine Konvention ist. Danach entfällt CT-003 ganz oder bleibt als ein Bit.
(b) **Anhalten und Runde v5-r13 bauen:** H407, H408, H409 und die Berichtigung des H406-Vorzeichens, mit Aktualisierung von CT-003 im Gegenterm-Register.
(c) Nächster Seed-Eintrag nach dem Muster von H404 bis H406.
