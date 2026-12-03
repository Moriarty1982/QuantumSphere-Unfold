# H402 · Ist W auf „Kern ⊕ drei Generationen“ (H400) dasselbe wie W auf „Sondenpaar + Kerndublett“ (H394–H396)? Ergebnis

03.12.2026. Vorab-Notiz `Vorab_H402.md` (6ea6efa), vor der Rechnung committet.

Dateien:
- Katalog: `k630_katalog.md` (17 Zeilen).
- Rechnung: `k630_test_h402.py` → `k630_out.txt`, Tabelle D am Ende.
- Wolfram-Gegenprobe: `k630b_gegenprobe.wl` → `k630b_out.txt`. Sie deckt B und die J_B-Brücke ab. Rückgabewert Null, Warnungen nur `Symbol::undefined2` und `General::messages`.

Python und Wolfram stimmen überein. Qiskit kam nicht zum Einsatz.

## Urteil: widerlegt

Die beiden Lesarten sind **unverträglich**, und kein Bestandsoperator überbrückt sie.

- **(II) G-Lesart, M = L(e₈) · G:** Der ganze Kern span{e₀, e₈} ist 3/2-Eigenraum. Auch (e₀ − e₈)/√2 hat Eigenwert 3/2.
- **(I) Vier-Moden-Lesart:** Hier liegt (e₀ − e₈)/√2 im −1-Raum.
- **Folge für Teilräume:** Jeder M-invariante reelle 4-dim Teilraum V hat das Spektrum (3/2)^a (−1/2)^(4−a), mit a = dim(V ∩ Kern).
  - Der W-Typ verlangt a = 1, also genau eine Kernrichtung.
  - e₀ und e₈ zugleich ergibt a = 2 und damit (3, 3, −1, −1).
  - G-invariante Teilräume haben a ∈ {0, 2}.
- **Identifikation:** Der Katalog findet im Bestand keine Identifikation der OP5-Sonden mit Generations- oder Kopienrichtungen. `native-operator-link.tex:181–188` verneint sie ausdrücklich (Sondenkanäle ≠ Generationskoordinaten), ebenso `HC_Triadic_Gauge_Factorization.md:14` und `Coupling_Scale_Candidate.py`.

Damit gibt es **zwei verschiedene W**, und eine Wahl zwischen ihnen ist nötig:
- **(I):** Ψ_⊥ = Kern, mit Sonden.
- **(II):** Kern = 3-Mode, mit Generationen, ohne Sonden.

## A · Katalog
- Keine Identifikation Sonde ↔ Generations- oder Kopienrichtung. Sonde ⊗ Generation tritt nur als gewählter Zeuge auf, „not a native embedding“.
- C ↔ S (H384, H393) ist gesetzt. Sonde ↔ Kernachse gilt nur bedingt.
- 𝓜₁₆ auf im ℂ ist skalar (`12_structural_core.tex:575–614`), es gibt dort keine Matrix.

## B · Unverträglichkeit (nicht blind, exakt bestätigt)
- **Spektrum:** M|S hat das Spektrum (3/2, 3/2, −½ × 6).
- **Stichprobe a = 1:** In 4000 Teilräumen u(φ) + drei Richtungen ist jeder M-invariant und hat den Typ (3, −1, −1, −1)/2. Keiner enthält e₀ und e₈ zugleich.
- **Stichprobe mit Kern:** In 2000 Teilräumen span{e₀, e₈, x, y} hat jeder invariante den Typ (3, 3, −1, −1)/2.
- **Basiswechsel:** Über die Hadamard-Matrix wird diag(3, −1, −1, −1) zu J₄ − 1. Dann hat jede Mode das Kerngewicht ¼. Die „e₀, e₈“ der Lesart (I) wären in (II) also Mischungen und nicht die Kernvektoren von 𝕊.

## C · Brücken M + κK
| K | bestes Residuum | Entartung | G-invariant |
|---|---|---|---|
| J_B, C, X_T (nur Kern) | 2,0 | κ = ±2, Verhältnis −7 | nein |
| J_B, C, X_T (auf S) | 1,33 | κ = ±1, Verhältnis 5 | nein |
| L8 | 3,33 | Spektrum komplex | ja |
| J_L | 0,67 bzw. 2,0 | nur trivial entartet | ja |

- **Zwei Zusatzwerte:** Erst mit κ = ±1 und einer zusätzlichen Verschiebung λ = −1 wird J_B auf S zum Typ (3/2, −½, −½, −½). Das sind zwei gesetzte Zusatzwerte.
  - Der 3-Vektor ist dann der Kern-45°-Zustand mit Sondengewicht 0, also nicht gleich verteilt.
  - Die G-Invarianz ist gebrochen, denn J_B G J_B = −G.
- **Operatorsuche:** 45 Operatoren wurden geprüft: G, G², G³, die Einzeloperatoren, J_L und alle 36 Produkte. Alle sind blockdiagonal bezüglich Kern ⊕ Richtungen, mit Mischblock 0.
  - Keiner koppelt Kern und Sonden, obwohl g(J₄ − 1) dort vier gleiche Einträge braucht.
  - Der kleinste relative Abstand zur W-Form beträgt 0,8165.

## Hergeleitet / gesetzt / nachträglich
- **Hergeleitet:**
  - (I) und (II) schließen sich aus, wenn e₀ und e₈ die Kernvektoren von 𝕊 sind und M = L(e₈)G gilt.
  - Jeder G-verträgliche Operator des Bestands ist blockdiagonal bezüglich Kern ⊕ Richtungen und koppelt Kern und andere Moden nicht.
  - Der Bestand identifiziert Sonden nicht mit Generationen und verneint das ausdrücklich.
- **Gesetzt (wenn man W behalten will):** Man muss eine der beiden Lesarten wählen.
  - **(I)** braucht D4 → S₄, Ψ_⊥ = Kern und J_B. Den Abzug des Eigenanteils liefert sie nicht.
  - **(II)** liefert den Abzug über G, aber nur mit L statt R, also gegen die Uhr von G (H401). Sie hat keine Sonden und koppelt den Kern nicht an die anderen Moden. Das W-Spektrum entsteht dort als Spektrum, nicht als Kopplung.
- **Nachträglich:**
  - Die Gewinne aus H395 (Richtung 45° aus J_B) und H400 (Abzug über G) gehören zu verschiedenen Lesarten und lassen sich nicht zusammenlegen.
  - Die Kopplungsform g(J₄ − 1), also Austausch zwischen Moden, braucht einen Operator, der Kern und Nicht-Kern mischt. Den hat der Bestand nicht: G und alles daraus Gebaute sind blockdiagonal.

## Seed-Liste
Die Zahl bleibt gleich (7 Zahlen, 2 Bits, 11 Setzungen). Kein Eintrag fällt weg. Die W-Setzungen stehen außerhalb der Zählung. Neu ist, dass W eine Wahl zwischen zwei Lesarten verlangt.

## Bilanz (Strang W, H393–H402)
| Urteil | Tests |
|---|---|
| widerlegt | H393, H398, H399, H402 |
| trägt teilweise | H394–H397, H400, H401 |
| trägt | keiner |

Die offene Wahl ist gewandert:

ε → χ/g → v → C ↔ S → dim Ψ_⊥ = 2 → (Ψ_⊥ = Kern, J_B, Beträge) → (N = 4, Eigenanteil) → D4 → S₄ → L statt R → **Lesart (I) oder (II)**

Jede Lesart trägt einen Teil von W, keine trägt alles. Das Ziel (3g, −g) ist aus H379/H380 übernommen.

## Grenzen
- Nur Lage N.
- Nur reelle 4-dim Teilräume.
- Die Brücken wurden nur mit den genannten Kernoperatoren und einem Raster für κ geprüft.
- Wolfram deckt die Operatorsuche nicht ab.

## Weggabel (für den Autor)
(a) **Strang W anhalten** und H393–H402 mit Bilanz als Runde v5-r11 einbauen. Das ist die Empfehlung: zehn Tests, zwei unverträgliche Teillesarten, kein „trägt“.
(b) Nur Lesart (II) weiterführen (W als Spektrum von G ohne Sonden). Dann ist die Frage, ob die Sondenkopplung aus OP5 überhaupt nötig ist. Weniger empfohlen, denn auch hier bleibt die Spannung zur Uhr von G (H401).
