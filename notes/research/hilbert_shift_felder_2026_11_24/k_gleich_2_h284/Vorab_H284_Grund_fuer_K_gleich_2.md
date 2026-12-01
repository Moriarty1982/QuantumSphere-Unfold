# Vorab-Notiz H284 (k501): Bindet etwas die Drehrate der gekräuselten Wand an die Spiegelstärke (K = 2)?

**Stand:** 2026-11-29, vor der Rechnung festgelegt. **Überwiegend nicht blind** (Erkundung mit festem Urteilskriterium): Die Algebra der
Kandidaten A1, B, C1, D1, D2, E1 und die Vertauschbarkeit in E2 sind auf Papier überschlagen, siehe „Schon überschlagen“. Blind sind die
Zahlen in A, die Robustheit in C2, die endliche Tiefe in C3, drei Wände in B und D3 und die Zahl in E2. Anlass: Marc, 29.11.2026, 17:54 MEZ:
„weiter“ (nächster offener Punkt nach H283). Nummern H284, k501 gegen `origin/main` (e9b0786) und den offenen Zweig
`claude/project-thread-4kxema` (H283, PR #490) geprüft.

## Frage
H280: Dreht sich die Spiegelrichtung der Wand gleichmäßig mit der Rate K, so ist der Erzeuger im mitgeführten Rahmen u_eff = m j + (K/2) i
(Spiegelstärke m, in H280 m = 1), und u_eff² = m² − K²/4 verschwindet genau bei K = 2m. Dann ist das Verhältnis gleich der Tiefe
(Lesart β_sym = ½ ln 3 aus H271). Gibt es einen Grund, der K an m bindet? Geprüft werden fünf Kandidaten: Windungszahl, Stationarität, Rand
der Stabilität, Selbstkonsistenz mit G, Gleichgewichtung der zwei Routen aus r70.2(d).

## Vorwissen geprüft
- **H276/k493, H277/k494** (`../null_fluss_h276/`, `../einbahn_h277/`): u² = 0 ⇔ kein Rückweg (u = A n₊ + B n₋, u² = −AB). Schon
  ausgeschlossen: Stabilität allein (nur AB ≥ 0), Frame-Gleichberechtigung als Seitentausch und Intensitätserhaltung (beide |A| = |B|),
  Selbstdualität, Regel mit Projektor (nur als Annahme), Dephasierung. Nachträglich notiert und **nicht geprüft**: n₊ = ½(i − k) ist die
  Mischung aus Verdrehung und Schub zu gleichen Teilen; r70.2(d) unterscheidet diese beiden Routen nicht. Das ist Kandidat E.
- **H278/k495** (`../einbahn_g_h278/`): G_j hat die Einbahn-Richtungen als Eigenrichtungen, erhält u²; eine Auswahlregel „nur Eigenrichtungen
  von G“ und eine Flusstiefe sind als neue Setzungen eingestuft. Wird hier nicht wiederholt.
- **H280/k497** (`../kraeuselwand_h280/`): u_eff² = 1 − K²/4; Kandidaten K ∈ {½, 1, 3/2, 2, 3} aus den Raten von G bei m = 1: nur die Setzung
  K = 2 trifft. Kräuselung ohne Drehsinn schwächt nur. Wird nicht wiederholt.
- **H281/k498, H282/k499** (`../sektor_seite_h281/`, `../normierung_lesart_h282/`): Einbettung der Sektoren, K = 2 cos 2φ; mit φ-unabhängiger
  Auslese außerhalb des Fensters. Wird nicht wiederholt; φ kommt hier nicht vor.
- **H283/k500** (PR #490): Alle Lesarten hängen nur an K/m; die Ganghöhe ist keine eigene Länge. Folge für diesen Test: Gesucht ist eine
  dimensionslose Bindung K/m = 2.
- **k449, k452** (`../innen_aussen_k449/`, `../innen_aussen_turm_k452/`): Nur die Spiegelwand (j² = +1) hält die Trennung stabil; der
  Divisionsturm braucht die Verdrehung; woher sie kommt, ist offen.
- **r70** (`sources/research/parts/v4100-post-release-layers.tex`, r70.1, r70.2): Zustandskugel (b_S, b_C, b_3); zwei Routen von R zur Höhe
  von M (Schub mit ε = artanh β; Dualitätsdrehung um α = arctan β mit nicht-selektivem Schritt); der Kompensator unterscheidet sie nicht.
- Suche nach „Rand der Stabilität“, „Bandkante“, „parabolisch“, „Null-Drehung“, „Windungszahl“ zusammen mit „Wand“ in `notes/research/` und
  `wiki/`: kein Vorbefund außer H277 G1 und H280 M2.
- Zurückgestellte Ideen I1 bis I7: kein Auslöser trifft (I7 betrifft einen Attraktor für Ω_M, nicht für die Wand).

## Suchrichtung (rückwärts)
Ziel: u_eff² = 0, also ein parabolischer Erzeuger (weder Schub noch Drehung). Notwendig ist eine Bedingung, die (i) nur von K/m abhängt (H283),
(ii) K/m = 2 exakt auszeichnet und nicht nur ein Intervall, (iii) nicht die Aussage „Spiegel und Verdrehung gleich stark“ oder „kein Rückweg“
selbst ist. Aus (ii) folgt: Eine glatte Bedingung in q² = m² − K²/4 kann q² = 0 nur auszeichnen, wenn q² = 0 ein Rand oder ein
Verzweigungspunkt ist. Kandidaten für einen solchen Punkt: die Grenze zwischen beschränktem und exponentiellem Fluss (C), die Existenz eines
Zustands mit u ψ₀ = 0 (B), eine Quantisierung (A). Die Kandidaten D und E prüfen, ob der Bestand selbst (G, r70) die beiden Stärken gleich macht.

## Modell (gesetzt, wie H280)
Zwei-Wand-Algebra (j² = +1, i² = −1, k = ji, k² = +1), ψ′(s) = m (j cos Ks + k sin Ks) ψ, Lesart im mitgeführten Rahmen. Tiefe p₀ = ½ ln 3
bei m = 1. Fenster der W-Masse für K (H280): [1,99579; 2,00862].

## Kandidaten und Aufbau (Skript `k501_test_h284.py`, Gegenprobe `k501b_gegenprobe.wl`)
- **A Windung.**
  - A1: Die Spiegelrichtung dreht sich über die Tiefe p₀ um einen festen Winkel K p₀ ∈ {π/2, π, 2π} (π kehrt j um, wie der Schritt M → T der
    Frame-Leiter aus H276). Je Winkel: K, u_eff², Lesart, im Fenster ja/nein.
  - A2: Floquet-Klasse der Monodromie über eine Ganghöhe 2π/K, direkt im Laborsystem integriert: Wo liegen periodische und
    antiperiodische Lösungen?
- **B Stationarität.** Gibt es einen Zustand ψ₀ ≠ 0, der im mitgeführten Rahmen ruht (u_eff ψ₀ = 0), also die Schraubensymmetrie der Wand hat?
  Für welche K? Welcher Zustand ist es (Seite, Lichtpunkt)? Blind: dieselbe Frage in den vier Drei-Wand-Algebren mit äußerem Spiegel.
- **C Rand der Stabilität.**
  - C1: Kosten E(K) = a K² + b λ(K) mit dem Ljapunow-Exponenten λ des Flusses (aus der Monodromie im Laborsystem, nicht aus der Formel) und einer
    mit K wachsenden Kosten der Verdrehung. Wo liegt das Minimum, für welche b/(a m)? Ist es ein Knick?
  - C2 (blind): Robustheit. Elliptische Wendel (Spiegelstärken m_j ≠ m_k, Verhältnis 1,1 und 1,5) und Wendel mit Zusatzwelle
    (θ = K s + 0,3 sin K s): Liegt das Minimum wieder genau am Rand der Stabilität, und ist die Monodromie dort parabolisch?
  - C3 (blind): Endliche Tiefe. E_p(K) = a K² p + b ln ‖ψ(p)‖ bei p = p₀ und bei p = 10, 100 Ganghöhen-Einheiten: Wo liegt das Minimum als
    Funktion von b/a? Bleibt es für ein offenes Intervall von b/a im Fenster?
- **D Selbstkonsistenz mit G** (G_X = −½ L(X) − R(X)).
  - D1: X = a i + b j (beide Wandeinheiten): Wann ist der Fluss von P aus linear? Steigung?
  - D2: Selbstbezug: Für welche X ist X unter dem eigenen Fluss fest, G_X X = 0?
  - D3 (blind): Drei Wände mit äußerem Spiegel (vier Muster): Gilt D2 dort ebenso, und ist exp(t G_X)·1 für alle J-ungeraden Null-Elemente linear?
  - D4: Feldregel und G zusammen, ψ′ = (m L(j) + g G_i) ψ: u_eff² als Funktion von g/m; Wert bei den Raten des Bestands (m = 1, g = 1).
- **E Zwei Routen (r70.2(d)).**
  - E1: In der Wandalgebra: (a i + b k)² als Funktion von a, b.
  - E2: In der Darstellung von r70 selbst (Felddublett F = [E | B], Dualitätsdrehung und Schub quer zum Feld, numerisch an Feldvektoren):
    Kommutator der beiden Routen; Bahn von R unter beiden zugleich mit gleicher Rate s; b_C(s); gibt es einen linearen Fluss? Blind: die Tiefe
    s*, bei der b_C = 1/γ_L erreicht wird, gegen das Fenster für β_sym [0,549074; 0,549784].

## Schon überschlagen (nicht blind)
- A1: ln 3 ist kein rationales Vielfaches von π; K = π/p₀ = 5,72 liegt weit außerhalb. Erwartet: kein Treffer.
- B: L(u)² = u² (H276). Ein Kern von L(u) existiert genau bei u² = 0. In der Zwei-Wand-Algebra ist für u = m(j + i) der Kern das Linksideal
  von ½(1 − k). Erwartet: B ist exakt gleichwertig zu K = 2m, also eine Umformulierung.
- C1: λ = Re √(m² − K²/4). Für K < 2m fällt λ mit unendlicher Steigung auf null, für K > 2m ist λ = 0. Mit jeder wachsenden Kostenfunktion der
  Verdrehung ist K = 2m ein lokales Minimum mit Knick, für b > 4 a m das globale. Erwartet: Minimum exakt bei K = 2m für ein offenes
  Gebiet von b/a.
- D1, D2: G ist linear in X. Der Linksanteil von G_{a i + b j} ist −½(a i + b j), null genau für |a| = |b|. G_X X = −(3/2) X², also
  G_X X = 0 ⇔ X² = 0. Erwartet: gleichwertig, keine Bindung. D4: u_eff² = m² − g²/4, bei m = g = 1 gleich ¾ (das ist K = 1 aus H280).
- E1: i und k antikommutieren, (a i + b k)² = b² − a², null bei |a| = |b| (H277, nachträglich). E2: Die Dualitätsdrehung vertauscht mit jeder
  Lorentz-Transformation. Erwartet: Die beiden Routen aus r70 vertauschen, ihre Summe ist nicht parabolisch, b_C(s) = cos 2s / cosh 2s.

## Kriterien
- **Typfestlegung vorab.** Als *Grund* zählt ein Kandidat nur, wenn er K = 2m exakt gibt (nicht über das Fenster eingestellt) und alle seine
  Zutaten im Bestand stehen. Eine Bedingung, die mit u² = 0 gleichwertig ist (Umformulierung), zählt nicht als Grund. Ein neues Prinzip wird
  als gesetzt benannt.
- **K1 (Grund):** Mindestens ein Kandidat erfüllt die Typfestlegung.
- **K2 (Mechanismus):** Mindestens ein Kandidat führt K = 2m auf ein benanntes Prinzip zurück, das (i) nicht die Aussage „Spiegel und Verdrehung
  gleich stark“ oder „kein Rückweg“ selbst ist und (ii) K = 2m exakt für ein offenes Gebiet seiner eigenen Parameter gibt (keine
  Feinabstimmung).
- **K3 (Bestand):** Die zwei Routen aus r70.2(d) erzeugen in der Darstellung von r70 selbst ein Null-Element.
- **Urteil:** *trägt*: K1. *trägt teilweise*: K2, nicht K1. *widerlegt*: weder K1 noch K2 (alle Kandidaten scheitern oder sind Umformulierungen).
- **Erwartung:** *trägt teilweise* über C1 (nur für die unendlich lange Wendel); A scheitert; B und D sind Umformulierungen; E scheitert in der
  Darstellung von r70 (K3 nicht erfüllt).
- **Look-elsewhere:** Fünf Kandidaten, Liste fest. Das Fenster der W-Masse dient nur zum Einordnen von Zahlen; kein Parameter wird darauf
  eingestellt. Ein Treffer mit eingestelltem Parameter (etwa b/a in C3) heißt „einstellbar“.
- **Welcher Wert als Erfolg zählt:** wie H275 bis H283 (½ ln 3 nur bei *trägt*; Zählpostulat nur bei |Δβ| < 10⁻⁶ ohne Zählsumme).

## Werkzeugwahl
Python (numpy, scipy, mpmath) für Monodromien, Minimierung und die Drei-Wand-Algebren. Wolfram Language für die exakten Aussagen (B, C1, D1,
D2, D4, E1, E2 symbolisch) in eigener 2×2-Darstellung und für Stichproben zu C2. Qiskit und HDL-Vergleich nicht einschlägig (keine Schaltung,
kein RUN_TAPE, kein endlicher Suchablauf).

## Folge, vorab festgelegt
- *trägt*: Entscheidung über das Register beim Autor.
- *trägt teilweise* / *widerlegt*: Register bleibt beim Zählpostulat; Kurztext höchstens ein Satz
  (`../null_fluss_h276/Kurzfassung_fuer_Artikel.md`); OP1 offen; keine Companion-Runde aus diesem Thread.
