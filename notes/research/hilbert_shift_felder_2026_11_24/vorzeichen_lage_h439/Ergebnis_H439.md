# Ergebnis H439 · Legt der Bestand das Vorzeichen des J_B-Austauschs fest?

Datum 04.12.2026. Vorab: `Vorab_H439.md` (Commit 4254934b, vor der Rechnung). Rechnung `k669_vorzeichen_h439.py` → `k669_out.txt`, Gegenprobe
`k669b_gegenprobe.wl` → `k669b_out.txt` (Wolfram über MCP), Commit 29adad6c. Python und Wolfram stimmen in allen Punkten überein. Hinweis: `k669b_out.txt`
ist im Format bereinigt (Präfix „During evaluation of In[1]:=“ entfernt, Brüche in Zeilenform), der Inhalt ist unverändert; das steht im Dateikopf.

## Urteil: trägt teilweise (K1 nur mit einer neuen Lesart, K2 verfehlt)

Das Vorzeichen lässt sich genau an einer Stelle anbinden: sign(S_A·ê) = σ·sign(c)·r_A, also an die Zeitrichtung S6 zusammen mit der Rolle der Sonde im J_B-Paar
(r_A = +1 für M, −1 für T). Das Vorzeichen σ legt der Bestand nicht fest; es ist eine neue Lesart („der Fluss von M zeigt in Zeitrichtung auf T“ oder umgekehrt).
Die Hand von G kann es nicht festlegen. Und selbst mit festem σ gibt es keine mittlere Kraft: Wegen J_B² = 1 heben sich Sprung und Rücksprung exakt auf.

## Antwort auf die Frage des Autors
1. **Legt die Hand von G fest, ob der Austausch anzieht oder abstößt?** Nein. S·ê ist unter Spiegelung gerade, die Hand ungerade; jede Regel mit der Hand hat die
   falsche Parität (dieselbe Falle wie H424).
2. **Legt die Zeitrichtung es fest?** Nur zusammen mit einem neuen Vorzeichen. S·ê ist unter Zeitumkehr und unter J_B ungerade. Von allen Produkten aus Hand,
   sign(c) und Rolle passt nur sign(c)·r_A. Ob σ = +1 oder −1, folgt aus keiner Symmetrie. Unter D bleibt dazu eine offene Bedingung: dort ist r_A ungerade und
   S·ê gerade; die Regel hält nur, wenn auch sign(c) unter D ungerade ist, und das legt der Bestand nicht fest.
3. **Gibt der Fluss aus H319 die Richtung?** Nein. Er läuft auf der Höhenlinie von T nach M (M stabil, Steigung −0,6354; T instabil) und kehrt sich mit der
   Flusszeit um, ist also eine Zeitrichtung zwischen den Frames. Er lebt aber auf einer Zahl t, nicht im Raum, und gibt keine Richtung, gegen die man S messen könnte.
4. **Gibt es eine mittlere Kraft?** Nein. Nach n Sprüngen liegt der Impuls von A bei 0 (n gerade) oder −b_3·u·cos ϑ (n ungerade). Bei zufälligen Sprüngen mit
   Rate Γ: Mittel −(c/2)(1 − e^(−2ΓT)), Varianz (c²/4)(1 − e^(−4ΓT)) mit c = b_3·u·cos ϑ. Beides bleibt beschränkt, das Zeitmittel der Kraft geht wie 1/T gegen 0.
   Der Austausch ist ein beschränktes Zittern, keine Kraft.

## Befunde in Zahlen
- **T1 Paritäten (P, Θ, C, J_B, D):** S_A·ê (+, −, +, −, +); E_A·B_A (−, −, +, +, −); r_A (+, +, +, −, −); Hand h (−, +, +, +; wie P); sign(c) angesetzt (+, −, +, +).
  Zulässige Regel nur σ·sign(c)·r_A. J_B kehrt r_A und S_A·ê gemeinsam um; ihr Produkt ist invariant.
- **T2:** J_B² = 1 (symbolisch, numerisch). Je Sprung ΔS_A·ê = ∓b_3·u·cos ϑ, ΔS_B = −ΔS_A. Monte-Carlo (Seed 20261204, 20 × 10⁴ Sprünge) bestätigt Mittel und
  Varianz (etwa Var 0,04447 gegen Formel 0,04453 bei T = 100); bei 10⁴ + 1 Sprüngen Zeitmittel −4,23·10⁻⁵ gegen −c/T = −4,21·10⁻⁵ (ϑ = 60°).
- **T3:** F = (t − β)(t − 1/β)/2 (a = 1, c = −1/v); feste Punkte β und 1/β; dt/dτ < 0 zwischen ihnen; J_* F = −F; unter (a, c) ↦ (−a, −c) tauschen Quelle und Senke.
  b_3 bleibt auf (β, 1/β) positiv; der Fluss ändert das Vorzeichen des Flusses n·S nicht.

## Kriterien
| | Ergebnis |
|---|---|
| K1 Vorzeichen | **nur mit Lesart:** sign(S_A·ê) = σ·sign(c)·r_A, σ neu; Hand von G scheidet aus; Bedingung unter D offen |
| K2 Kraft | **verfehlt:** Zyklusmittel exakt null (J_B² = 1), nur beschränkte Schwankung |

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet** (exakt, zwei Werkzeuge): Paritäten; einzige zulässige Regel sign(c)·r_A; Hand von G ausgeschlossen; mittlere Kraft null; Mittel und Varianz bei
  zufälligen Sprüngen; der Fluss aus H319 ist eine Zeitrichtung zwischen den Frames ohne Ortsrichtung.
- **Gesetzt:** Paritäten von sign(c) unter P, C, J_B (als Annahme angesetzt, in der Ausgabe so vermerkt); σ wäre neu.
- **Nachträglich:** Die offene Bedingung unter D (r_A ungerade, S·ê gerade) stand nicht in der Vorab-Notiz.
- **Nicht blind:** Paritäten von S·ê und der Ausschluss der Hand (Vorab genannt); J_B² = 1 ⇒ Nettoimpuls null (aus H438). Blind waren die Liste der zulässigen
  Regeln, die Formeln für Mittel und Varianz und T3.

## Bilanz H436, H438, H439 (Strang „Leck M ↔ T“)
H436 widerlegt, H438 widerlegt, H439 trägt teilweise. Gesetzt kam nichts dazu; ein Austausch mit Vorzeichen bräuchte σ (ein Bit), eine Rate Γ und eine Länge.
Hergeleitet: Das stetige Leck ist die unsichtbare Dualitätsdrehung, der Sprung J_B ist D plus Umkehr der Bewegung von M und tauscht Impuls b_3·u zwischen M und T;
sein Vorzeichen kann nur an Zeitrichtung und Rolle hängen, und im Mittel verschwindet er. Die offene Wahl ist gewandert: von „gibt es eine Kopplung“ über „welche Rate
und Lage“ zu „welches σ“, und auch mit σ bleibt keine mittlere Kraft. Eine Kraft im Mittel könnte erst in zweiter Ordnung aus korrelierten Schwankungen zweier Paare
entstehen (wie eine van-der-Waals-Kraft); das ist nicht gerechnet. Das Ziel (Skala für Λ) ist eine gesetzte Eingabe des OP5-Negativ-Schlusses (r56).

## Seed-Liste
Zahl gleich (7 Zahlen, 2 Bits, 9 Setzungen). Kein Eintrag fällt weg. σ wird nicht übernommen.
