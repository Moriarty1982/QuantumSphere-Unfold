# Ergebnis H293 (k510): Mit Strömen als Kommutatoren hängt das Vorzeichenbit nur noch an der Lage der Generationen (und an „einer Drehung“)

Stand 29.11.2026. Vorab-Notiz: `Vorab_H293_Lage_Generationen.md` (Commit 3b8ba3f, vor der Rechnung). Anlass: Weggabel 3 aus H291, vom
Autor gewählt („weiter mit 3.“). Bezug: OP4 (Setzung SÂ). Werkzeuge: Python (`k510_test_h293.py` → `k510_out.txt`), Wolfram exakt
(`k510b_gegenprobe.wl` → `k510b_out.txt`); beide stimmen überein.

**Urteil nach Vorab: trägt teilweise.** K1, K2 und K3 sind voll erfüllt. K4 ist nur zum Teil erfüllt: Die Nummerierung der Kopien dreht das
Vorzeichen nicht, aber die Wahl i := −2G statt +2G dreht es. Das ist die Setzung „eine Drehung“ aus H269; sie bleibt als Voraussetzung stehen.
T1 und das Vorzeichen in T2 waren **nicht blind** (Erwartung in der Vorab-Notiz notiert, sie ist eingetroffen). T3, T4, T5 und T7 waren blind.

## Befund
Aufbau wie vorab: Generationsfelder U_k = u(2πk/3 − δ, n_k); Kantenströme Y_ab = ½[U_a, U_b]; Wörterbuch j_ab ↔ σ·Y_ab; Prüfgleichung
[σY_e, σY_f] = λ·c·σ·(2G)Y_g mit gemeinsamem λ > 0.

1. **Lösbarkeit (T1, exakt, nicht blind).** Für beide Lagen ist Rest² = cos²(6δ) und σ·λ = ±2 sin(6δ) (Wolfram symbolisch). Die Prüfgleichung
   ist genau bei **δ = π/12 + n·π/6** lösbar, mit λ = 2. Das enthält die Baumphase π/12 des Im-Sektors (geladene Leptonen). Bei δ = 0 und bei
   δ = π/6 ist der Rest maximal (1).
2. **Vorzeichen (T2).** Bei δ = +π/12: Lage (N), drei Richtungen, die keine Gerade bilden, gibt **σ = +1**. Lage (G), Quaternion-Tripel,
   gibt **σ = −1**, und zwar für beide Händigkeiten τ = ±1. Exakt: σ·λ = +2 sin 6δ für (N), −2 sin 6δ für (G).
3. **Robustheit (T3, blind).** (N): σ = +1 in **allen 1344 Fällen** (28 Basis-Tripel, 6 Reihenfolgen, 8 Vorzeichenmuster). (G): σ = −1 in
   **allen 336 Fällen**. Kein Tripel hat gemischte Vorzeichen. Die freie Händigkeit, an der das Bit in H269 hing, fällt heraus: Die Ströme
   sind bilinear in den Feldern, also gegen n_k → −n_k unempfindlich, und die Händigkeit des Strom-Tripels folgt aus dem Produkt
   ((n₁n₂)(n₀n₂) = +n₀n₁ für (N), −n₀n₁ für (G); Moufang, in Python und Wolfram bestätigt).
4. **Zwischenlagen (T4, blind).** Für n₂ = cos χ·τ n₀n₁ + sin χ·e₄ ist der kleinste Rest über alle δ gleich |sin 2χ| (0,035 bei 1°, 0,5 bei
   15°, 1 bei 45°). Lösungen gibt es **nur an den Enden** χ = 0° (Gerade) und χ = 90° (keine Gerade). Dazwischen gibt es keine Darstellung.
5. **Was dreht das Vorzeichen (T5, blind; je alle 1344 und 336 Fälle).**
   - (a) Kopien im Gegensinn nummeriert: dreht **nicht**.
   - (b) δ → −δ: dreht. Das ist die bekannte Bindung s·sign(δ_e) aus H268.
   - (c) i := −2G statt +2G: dreht.
   - (d) Gegenalgebra mit unverändertem G: dreht **nicht**.
   - (e) Gegenalgebra mit L und R in G vertauscht: dreht. Auf Papier: Die Konjugation bildet die Gegenalgebra auf 𝕊 ab und dabei dieses G
     auf −G; (e) ist also dieselbe Wahl wie (c).
   Zusammen: **σ · sign(δ) · ε · ℓ = +1** mit ε = ±1 aus i = ε·2G und ℓ = +1 für (N), −1 für (G).
6. **Gesamtmodell (T6, nicht blind).** s = +1: sin²θ₁₂ 0,30405, sin²θ₂₃ 0,49449, sin²θ₁₃ 0,02180, δ_CP +101,5°, im Fenster. s = −1: θ₁₃ bei
   −22σ, nicht im Fenster. Unverändert gegenüber H268/H272.
7. **Gemessene Phase (T7, blind).** Bei δ_e = π/12 − φ ist der Rest **sin 6φ = 0,2352** und λ = 2 cos 6φ = 1,9439; das Vorzeichen bleibt
   eindeutig (+1 für (N), −1 für (G)). Die Darstellung ist also nur am Baum exakt; der Versatz φ erscheint als 6φ.

## Lesart
- Das Bit war in H264 „j_ab ↔ +[u_a, u_b] oder −[u_a, u_b]“ und hing in H269 an einer freien Händigkeit. Jetzt sind Händigkeit, Reihenfolge,
  Vorzeichen der Richtungen, Nummerierung der Kopien und die Multiplikationsrichtung (bei festem G) ohne Einfluss. Übrig sind genau zwei
  Angaben: die **Lage** (Gerade oder nicht) und das **ε** aus „eine Drehung“.
- Mit der Setzung aus H269 (i := +2G; dieselbe Drehung erzeugt die Phase e^{iδ} und das Flavor-i) gilt: **SÂ (s = +1) ⇔ die Generationen
  stehen nicht auf einer Geraden.** Die bisherige stillschweigende Wahl (Quaternion-Tripel) gibt das verworfene Vorzeichen, unabhängig von
  ihrer Händigkeit.
- ε ist keine freie Vorzeichenwahl neben δ: Wer G durchgehend durch −G ersetzt, also auch den Drehsinn, der sign(δ) definiert, ändert (b) und
  (c) zugleich, und σ bleibt. Eine eigene Wahl ist ε nur, wenn Phase und Flavor-i von **verschiedenen** Drehungen kommen.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt):** Rest² = cos² 6δ; σ·λ = ±2 sin 6δ; Lösbarkeit genau bei δ = π/12 + nπ/6; σ unabhängig von Händigkeit, Reihenfolge,
  Vorzeichen, Nummerierung der Kopien und Gegenalgebra bei festem G; Gegensatz der Lagen; keine Lösung in Zwischenlagen; (e) = (c).
- **Gesetzt:** Ströme sind die Kommutatoren der Generationsfelder (H264, dort hergeleitet für die Kopien; hier auf die Generationsfelder
  angewandt); i := +2G („eine Drehung“, H269); Phasen 2πk/3 − δ mit „Kopie = Generation“ (H265); die Prüfgleichung als Lie-Homomorphismus mit
  gemeinsamem λ > 0; s = σ (wie H268/H269); orthonormale Richtungen. **Die Lage (N) ist nicht hergeleitet.** Sie ist die neue Setzung, die an
  die Stelle von SÂ treten könnte.
- **Nicht blind:** T1, Vorzeichen in T2, T6.
- **Nachträglich (nur beobachtet):** (i) Die Ströme tragen die Phase δ′ = −2δ. Felder am Baum π/12 des Im-Sektors haben Ströme bei |δ′| = π/6,
  der Baumphase des Re-Sektors aus H173 und der Darstellungsbedingung aus H269. Die beiden Baumphasen verhalten sich wie Feld zu Strom. Das ist
  eine Beobachtung, keine Herleitung des Paars (π/12, π/6) (vgl. H273: gemeinsamer Versatz bleibt Setzung). (ii) Der Rest bei der gemessenen
  Phase ist exakt sin 6φ. (iii) Der Zwischenlagen-Rest ist |sin 2χ|.

## Kontrollen
- Schnelles Produkt (Strukturtensor) gegen das rekursive Wandprodukt an 20 Zufallspaaren geprüft (im Skript). Ein erster Lauf mit vertauschter
  Reihenfolge im schnellen Produkt gab überall das umgekehrte Vorzeichen; das ist genau Variante (e) und wurde vor der Auswertung behoben.
- Y_ab = u(2πc/3 + 2δ, n_a n_b) auf 10⁻¹⁵ bestätigt (H264).
- Wolfram exakt: Komponenten von L − λR bei δ = π/12 alle 0; Nullstellen des Rests genau die zwölf Phasen π/12 + nπ/6.
- Wolfram-Warnung `Symbol::undefined2` betrifft nur lokale Namen. Symbolische Nullreste und Rückgabewerte stehen in `k510b_out.txt`.

## Grenzen
- Die Prüfgleichung ist ein Kriterium aus H269, kein Teil der Feldgleichung. Dass die Natur diese Darstellung verlangt, ist gesetzt.
- Gerechnet sind Basis-Tripel und eine Ein-Parameter-Schar von Zwischenlagen. Wegen G₂ (Argument auf Papier, nicht gerechnet) sind
  orthonormale Tripel bis auf den Wert von ⟨n₀n₁, n₂⟩ gleichwertig; die Schar deckt diesen Wert ab.
- **Spannung mit H242:** Die alte Kern-Definition (e₃ := e₁e₂) ist eine Gerade. H242 hat offen gelassen, ob die drei Kerne Generationen sind.
  In Lage (N) bilden nicht die Generationen, sondern ihre **Ströme** das Quaternion-Tripel (die Komplement-Gerade). Ob das zur Kern-Definition
  passt, ist nicht geprüft.
- Die zweite Folge von (N), die Sechser-Summe 6δ im Kern (H291), ist hier nicht mit Daten verglichen.
- Qiskit und HDL-Vergleich nicht einschlägig. QAM-Lese-Server nicht erreichbar; keine MMA-Belege abgerufen.

## Wo das Bit jetzt steht (kurze Bilanz H264 bis H293)
| Runde | Wo die Wahl saß |
|---|---|
| H264 | j_ab ↔ ±[u_a, u_b] |
| H266/H267 | L/R, Händigkeit von G: legt das Bit nicht fest |
| H268 | s·sign(δ_e) = +1 als Datenforderung |
| H269 | i := 2G gesetzt; Bit = Händigkeit τ des Kopien-Tripels; naheliegende Wahl falsch |
| H272 | Setzung SÂ im Register |
| H293 | Händigkeit fällt heraus; Bit = Lage der Generationen (Gerade oder nicht), bei i := 2G |
Anders als in den früheren Schritten ist die verbleibende Angabe keine Vorzeichenwahl mehr, sondern eine geometrische Aussage mit zweiter
prüfbarer Folge. Hergeleitet ist sie nicht.

## Folge
Register unverändert; SÂ bleibt als Setzung geführt. OP4 bleibt offen. Keine Companion-Runde ohne Entscheidung des Autors.

## Weggabel für den Autor
1. **Lage (N) als Setzung statt SÂ führen** (in einer Companion-Runde, zusammen mit der Produktformel H290 und dem Messbarkeits-Satz H291).
   Das Register ändert seine Zahlen nicht, nur die Begründungsspalte.
2. **Lage prüfen:** Ob die Kern-Definition (H242) und „Kopie = Generation“ (H265) mit (N) verträglich sind, und ob die Sechser-Summe eine
   messbare Folge hat. Das wäre der Test, der (N) von (G) unabhängig vom Bit unterscheidet.
3. **Ruhen lassen.**
Empfehlung: 2, weil erst dieser Test zeigt, ob (N) mehr ist als eine Umbenennung des Bits.

## Nummern
Vergeben: H293, k510. Nächste frei (nach H294/k511 im Nachbar-Thread): H295, k512, Companion-Runde r82; vor Vergabe gegen `main` und offene
Zweige prüfen.
