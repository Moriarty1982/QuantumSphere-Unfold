# H414 · Folgt „N̂ reell“ (S11) aus einer antilinearen Symmetrie des Bestands (CP-Bedingung mit G = 1)? Ergebnis

04.12.2026. Die Vorab-Notiz `Vorab_H414.md` (ea3aa24) wurde vor der Rechnung committet.

Dateien:
- Katalog: `k642_katalog.md`.
- Rechnung: `k642_test_h414.py` → `k642_out.txt` (zweiter, vollständiger Lauf nach zwei Korrekturen am Skript, siehe Grenzen).
- Wolfram-Gegenprobe: `k642b_gegenprobe.wl` → `k642b_out.txt`, über den Wolfram-Evaluator. Lauf 1 hatte einen fehlerhaften Fixpunkt-Aufruf; Lauf 2 korrigiert ihn, beide Läufe stehen in der Datei. Der Vergleich mit K₀ blieb unausgewertet (Matrizen ausgeschrieben, nicht null).

Python und Wolfram stimmen in allen verglichenen Größen überein. Wolfram bestätigt exakt:
- wie 1, C, CD_O, CD_O·C und K₀ mit G, R(e₈) und L(e₇) vertauschen;
- die Wirkung auf D_θ;
- die Fixpunkte für G = ±1;
- G′ in der ℤ₃-Basis;
- b² und die reellen Lösungen bei π/6 ± φ.

Nur Python rechnet:
- die Suche über 5376 Abbildungen;
- die Gruppe aus k262 auf dem Träger;
- das H8-Triplett;
- die Ladungsoperatoren (K4);
- die Lösungsmengen (K3, R1);
- die messneutralen Phasen.

Qiskit kam nicht zum Einsatz.

## Urteil: widerlegt

Im Bestand gibt es keine antilineare Symmetrie, die auf dem neutralen Generationen-Träger als CP-Bedingung mit G = ±1 wirkt.
- **Unter S6:** Mit i = sign(c)·R(e₈) wirken die ungeraden Elemente der Trägergruppe als z ↦ A z̄. Dabei ist A eine Spiegelung mit det −1, nie ±1.
- **H8-Weg:** G = −1 ergibt sich nur mit der komplexen Struktur L(e₇) aus H8. Unter S6 ist dieselbe Cayley–Dickson-Involution linear, also keine CP-Abbildung.
- **Konkurrenz:** Eine andere verträgliche Abbildung des Bestands (R#23) ist in der ℤ₃-Basis G′ = 1. Sie gibt sin δ_CP = 0 und ein freies θ₂₃, also andere Messgrößen.

S11 bleibt. Nachträglich zeigt sich, dass S11 gleichwertig ist mit der Wahl des Trägers s aus k262 (Lesart B).

## Was die Rechnung zeigt

**A (nicht blind, exakt):**
- Die reelle Lösung von N̂ ist der Fixpunkt von m ↦ G m* Gᵀ für G = +1 und für G = −1. Beide geben denselben 4-dimensionalen Raum.
- Bei δ = π/6 − φ gilt sin²θ₁₃ = 0,014263, sin²θ₁₂ = 0,323687, sin²θ₂₃ = 0,5 und sin δ_CP = ±1; die Majorana-Invarianten sind 0.
- Das Vorzeichen von sin δ_CP (Vorzeichen von b) legt G = 1 nicht fest.
- Messneutral ist nur eine gemeinsame Phase G = e^{iα}·1 (Jacobi-Matrix und Gitter mit 24³ Punkten). Einzelphasen ändern θ₂₃ und die Majorana-Invarianten.

**K1, K2: Symmetrien der Feldgleichung (blind):**

| Abbildung | Symmetrie | c′/c | unter S6 | bezüglich fester R(e₈) | bezüglich L(e₇) |
|---|---|---|---|---|---|
| Spiegelung aller Koordinaten | ja | −1 | antilinear | linear | linear |
| C = Cayley–Dickson-Involution auf 𝕊 (ℓ = e₈; x₈ ↦ −x₈) | ja | −1 | linear | antilinear | linear |
| C mit x₀…x₇ gespiegelt | ja | +1 | antilinear | antilinear | linear |
| CD_O (Involution auf 𝕆, H8; Spiegelung x₄…x₇) | ja | +1 | linear | linear | antilinear |
| K₀, C·K₀ | nein (Restnorm 8) | – | – | – | – |

- Die Cayley–Dickson-Involution auf 𝕊 ist die Abbildung C aus H327, keine weitere Symmetrie.
- Die Involution aus H8 ist eine Symmetrie der Feldgleichung. Sie ist eine räumliche Spiegelung bei festem c und fester Einheit R(e₈).
- Antilinear ist CD_O nur bezüglich L(e₇), also in der komplexen Struktur von H8, nicht unter S6 (und nicht unter S8, das i an R(e₈) bindet).

**K3: Eindeutigkeit (blind):**
- **Feldebene:**
  - Alle 2688 Automorphismen von 𝕊 aus vorzeichenbehafteten Permutationen (1344 von 𝕆, jeweils mit und ohne C) sind Symmetrien.
  - Produkte mit K₀ sind keine Symmetrien.
  - Es gibt genau vier Klassen, wie in H327. Die Antilinearität hängt immer an C oder an c ↦ −c.
- **Träger:** Gemeint ist die Gruppe aus k262 mit 24 Elementen (R, M), auf z_k = s_k + i v_k.
  - Die 12 ungeraden Elemente wirken als z ↦ A z̄. Jedes A ist eine Spiegelung mit det −1. −1 kommt nicht vor, +1 nur bei der Identität.
  - Mit linearer A-Invarianz, Brannen-Wurzeln und gleicher Diagonale bei δ = π/6 − φ ergibt sich:
    - G = ±1 und G = A von N̂ (R#21) geben dieselbe Menge von 7 Messvektoren. Darin liegt die reelle Lösung, außerdem Zweige mit anderem Vorzeichenmuster der Eigenwerte (sin²θ₁₃ bis 0,15).
    - G = A von R#23 ist in der ℤ₃-Basis G′ = 1 und gibt sin δ_CP = 0 bei θ₂₃ zwischen 0,02 und 0,98.
    - Die übrigen ungeraden Elemente haben keine Lösung (Rest ≥ 0,61).
  - Θ = A z̄ und lineare A-Invarianz zusammen erzwingen ein reelles m. Auf dem Träger aus k262 gibt es aber nicht beides zugleich: A wirkt auf z antilinear und auf s linear. Reell wird die Form also genau dann, wenn das neutrale Feld auf s lebt.
- **K∘S₀ (k256)** ist linear, eine reelle Householder-Spiegelung um (2, −1, −1)/√6, und kein G = ±1.

**K4: Neutralität (blind):**
- C∘K (C mit Konjugation des äußeren i) vertauscht exakt mit Q = Q^L_{+e₈} und bildet q = 0 auf q = 0 ab. C allein und die Spiegelung aller Koordinaten mit K bilden q = 0 auf q = 1 ab. CD_O∘K vertauscht nicht mit Q.
- Ob eine Symmetrie als Z oder als Z∘K wirkt, legt die Feldgleichung nicht fest.
- Bei Flussrate c = 0 ist jeder Kandidat exakt. Bei c = 1 bleiben nur die Abbildungen mit c′ = c exakt: „C mit c fest“ und die CD_O-Spiegelung.

**R1 (blind):**
- Mit vorzeichenbehafteten Brannen-Wurzeln hat nur π/6 − φ reelle Lösungen, genau zwei (b = ±0,18714, sin δ_CP = ±1). Bei π/6 + φ gibt es keine (Rest 5,4·10⁻²).
- Mit Beträgen der Wurzeln (Singulärwerte) gibt es auch bei π/6 + φ reelle Lösungen, mit anderem Vorzeichenmuster.
- R1 folgt also aus R2 nur zusammen mit den Vorzeichen der Wurzeln. In der Takagi-Sprache sind diese Vorzeichen Phasen, also eine weitere Eingabe.

**Katalog (blind):**
- Antilineare Abbildungen im Bestand:
  - C und die Symmetrien aus H327: hergeleitete Symmetrien.
  - Cayley–Dickson-Involution aus H8: Struktur; als CP gelesen ist sie eine Lesart.
  - K∘S₀ (k256): Struktur.
  - J_B = i·z̄ (H385): Frame-Tausch.
  - Zeitumkehr unter S6 (H404).
  - Ladungskonjugation (H168, H169): Lesart.
- Der Träger des neutralen Felds (s oder z) ist im Bestand offen (k262, „ob die Algebra den Träger festlegt“).

## Abgleich mit dem Kriterium
- **Erfüllt sind diese Bedingungen für „widerlegt“:**
  - Unter S6 geben die vorhandenen antilinearen Abbildungen auf dem neutralen Träger G ≠ ±1 (Spiegelungen mit det −1).
  - Die Cayley–Dickson-Involution aus H8 ist zwar eine Symmetrie der Feldgleichung, aber unter S6 linear. Keine andere Abbildung tritt an ihre Stelle.
- **„Trägt teilweise“ trifft nicht zu:**
  - Die bestehende Lesart H8 (CP = Cayley–Dickson-Involution) braucht die komplexe Struktur L(e₇). Das widerspricht S6 und S8, die das i an R(e₈) binden.
  - Die Lesart „Träger s“ (k262) erzwingt die reelle Form, ist aber nur ein anderer Name für S11.
  - Dazu gibt R#23 andere Messgrößen. Die Wahl unter den verträglichen Abbildungen ist damit nicht nur ein Vorzeichen.

## Hergeleitet / gesetzt / nachträglich
- **Hergeleitet:**
  - Die Antilinearität aller Symmetrien der Feldgleichung hängt an C oder c ↦ −c (vier Klassen).
  - Unter S6 ist CD_O linear, und kein ungerades Element der Trägergruppe wirkt als G = ±1.
  - Messneutral ist nur eine gemeinsame Phase.
- **Gesetzt (bleibt):** S11.
- **Nachträglich:**
  - S11 hat drei gleichwertige Fassungen: „N̂ reell“; Träger s (k262, Lesart B); CP mit G = ±1 in der Platzbasis.
  - Die Zweig-Rolle R1 folgt aus der Form nur mit den Vorzeichen der Brannen-Wurzeln.
  - C∘K erhält die Neutralität ohne die Lesart c = 0 (K4). Die Feldgleichung wählt aber nicht zwischen Z und Z∘K.

## Berichtigungen
- **Vorab_H414, Ausgangslage und Vorab-Analyse:** Nicht jede Symmetrie aus H327 mit c ↦ −c ist unter S6 antilinear.
  - Antilinear sind „Spiegelung aller Koordinaten“ und „C mit c fest“.
  - „C mit x₈ ↦ −x₈ und c ↦ −c“ ist unter S6 linear; antilinear ist sie nur bezüglich einer festen Einheit R(e₈).
- **Vorab_H414, K4:** Die Vorab-Notiz setzt das c der Sektoren mit dem c der Feldgleichung gleich. Das sind zwei Größen.
  - Re-/Im-Sektor: c ist die Ladungsmischung, Familie 1 + c·e₇ (H168–H170).
  - Feldgleichung: c ist die Flussrate in D_θ + c·G (H327, H404).
  - Eine Gleichsetzung steht im gelesenen Bestand nicht. „Ungebrochen bei c = 0“ betrifft die Flussrate, nicht den Sektor.

## Seed-Liste
**Gleich: 7 Zahlen, 2 Bits, 9 strukturelle Setzungen.** S11 wird genauer gefasst. Gleichwertig sind „N̂ reell“, „Träger s des neutralen Felds (k262)“ und „CP mit G = ±1 in der Platzbasis“. Keine dieser Fassungen folgt aus S6 oder S8.

## Grenzen
- Als Träger diente der Albert-Träger aus k262 (z_k = s_k + i v_k, v_k längs ρᵏe₇). Auf 𝕊 allein spannen die drei Kopien-Richtungen nur eine Ebene auf. Die Zuordnung zum Triplett aus H8 steht nicht im Bestand; verglichen wurde nur über die Gruppe (T, A).
- Welches Element (R, refl) zu C gehört, ist nicht eindeutig. Alle vier sind gelistet.
- Das Kriterium für „antilinear unter S6“ ist operationalisiert (i′ = sign(c′)·R(e₈) gegen die mitgenommene Einheit).
- Die Tabelle in Teil D ist geschrieben, nicht eigens gerechnet. Die Antilinearität der Spiegelung aller Koordinaten kommt nur aus dem Label von S6.
- Lösungsmengen und Spannweiten sind numerisch (Optimierer mit Zufallsstarts). Das Skript wurde nach dem ersten Lauf zweimal korrigiert (Optimierer `trf`; Modus mit Vorzeichen der Wurzeln); gespeichert ist der zweite Lauf.
- Der Katalog ist gezielt (siehe „Nicht gelesen“ in `k642_katalog.md`).

## Bilanz S11 (H413, H414)
- **H413 (widerlegt):** S11 hat zwei Rollen, Zweig (⇔ σ_Re = σ_Im) und Form (⇔ G = 1). Keine folgt aus S3.
- **H414 (widerlegt):** Keine antilineare Symmetrie des Bestands liefert G = ±1 unter S6. S11 ⇔ Träger s.
- **Wohin die Wahl gewandert ist:** von „N̂ reell“ über „CP mit G = 1“ zur Frage aus k262, ob das neutrale Feld auf dem Realteil s lebt. Hergeleitet ist nichts. Jede Fassung ist eine Umbenennung.
- **Empfehlung:** Strang S11 anhalten. Ein Angriff wäre nur sinnvoll über einen Grund, warum das neutrale Feld keine Komponente längs der Ladungsrichtungen ρᵏe₇ hat (k262, „Majorana ist ungeladen“). Das ist eine eigene Frage.

## Weggabel (für den Autor)
(a) **Strang S11 anhalten und nächster Seed-Eintrag: S10 gegen S2 (Empfehlung).**
(b) **Träger s aus der Ladung:** Prüfen, ob „Majorana-Neutrino ungeladen“ mit der Ladungsachse e₈ aus H409/H410 den Träger s erzwingt (v_k längs ρᵏe₇ trägt Ladung?). Das ist der letzte Kandidat für S11.
(c) **Runde v5-r15 später:** H414 mit weiteren Tests zusammen einbauen.
