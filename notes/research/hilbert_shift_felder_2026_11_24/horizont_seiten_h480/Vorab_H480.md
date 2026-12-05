# Vorab H480 · Lesen die zwei Zählungen von OP1 die Innen- und die Außenseite eines Horizonts?

Datum 05.12.2026, vor der Rechnung festgeschrieben. Rechnung k710 (Python, sympy/mpmath), Gegenprobe k710b (Wolfram, exakt). Erkundung k711
(Teil E, ohne Kriterium). Ordner `horizont_seiten_h480/`. Modell: Fable für Hypothese, Kriterium, Vorwissen und Urteil; Rechnung durch ein
kleineres Modell.
Anlass, Autor 05.12.2026, 20:54 MEZ: „was wäre, wenn die eine zählung die außenseiten des ereignishorizontes ließt und die andere auslesung
die innenseite?“ und 20:58 MEZ: „außerdem haben wir so einen mechanismus schon benutzt, das wäre die gravitationskoppunglung... das würde aber
heißen, dass gravitation quasi als tachyon aus dem schwarzen loch raus kommen könnte... würde mit meiner sehr frühen idee über eine art
4. schalenbrennen übereinstimmen, dabei müsste dann nur ein extrem ultraleichtes und gleichzeitig überlichtschnelles teilchen bei raus kommen
[...] könnte das wie zwei objekt extrem nahe dem ereignishorizont sein“.

**Blindheit: teilweise nicht blind.** K1 steht mit H471/H472 auf Papier fest. Beim Entwurf im Kopf überschlagen und deshalb nicht blind:
die einseitigen Zählungen mit ganzzahligem Versatz in K2 (grob β ≈ 0,48 für „nur innen“ und ≈ 0,63 für „nur außen“ bei w = 0), dass die
Algebra-Inversion auf der Wand die Konjugation ist (K3a), und dass sie G auf dem Kern umkehrt, auf den Richtungen aber erhält (K3b, auf Papier
aus L(e) ↔ −R(e)). Blind sind: die genauen Zahlen und das vollständige Gitter in K2, die Nullstellen w* in K2c, die Modenräume in K3c und die
Wand-Algebra in K4.

## Vorwissen geprüft
- **H47, r64** (`v4_10_0_r63_r64/llm/`): β_sym ist das Verhältnis zweier Zählungen am selben Horizont (T nur j = ½, M alle Spins mit
  Gewicht 2), γ_L = γ_M/γ_T = cosh 2η. Beide benutzen dieselbe Fläche; „Gravitation ist frame-unabhängig, γ ist der Wechselkurs“. Das ist die
  Stelle, an der der Bestand „zwei Auslesungen an einem Horizont“ schon benutzt.
- **`thm:core`, `thm:hawking-triolic`** (Companion, Lesart; T11 im Gesamtbild): Außen- und Innensicht des Horizonts sind CPT-dual, P vertauscht
  β ↔ −β; ein Kernanteil tunnelt als Tachyon durch den Horizont. Statusvermerk r64/r65: die Frame-Zuordnung dort ist vertauscht, die
  Zähl-Lesart stützt den Satz nicht.
- **H471** (`ko_kontra_versatz_h471/`): Exponentenpaar einer Kern-Mode mit Gewicht w: innen k + w, außen −(k + 2 − w) (Kelvin-Partner);
  Fläche² = (j+½)² − ((1−w)/2)²; Casimir ⇔ w ∈ {0, 2}, glatt ⇔ w = 1, Feld selbst w = 3/2. Handtausch = L(e₈) ↔ R(e₈).
- **H472** (`zwei_gewichte_h472/`): Tiefen-Spiegelung D ↦ −D ⇔ w ↦ 2 − w, die Fläche hängt nur an |1 − w|; realisiert durch die Viertelphase i,
  nicht durch J_B. M und T lesen bei jedem w dieselbe Fläche.
- **H474–H476**: Gewicht 2 = die zwei harmonischen Kern-Moden w₀^k, conj(w₀)^k; J_B paart sie (J_B w₀^k = i^k conj(w₀)^k), paart aber jede
  Ladungsstufe; „M zählt nur den Kern“ (C1, Seite (1 + J)/2) bleibt gesetzt.
- **H372, H373**: (k+1)² und u² = 0 sind zwei Werte einer Konstanten c; kein einzelnes c gibt β im Korridor.
- **H276–H278, H479**: Wand zu M mit u² = 0 ist eine Einbahn mit genau zwei ruhenden Seiten e± (unter der Spiegel-Lesart D1 die Koide-Strahlen);
  die Wahl der Seite ist gesetzt. Offene Frage aus H479: zeichnet die Zeitumkehr C (e₈ ↦ −e₈), die die Seiten tauscht, eine Lesart aus?
- **H412** (Graviton über Licht ausgeschlossen, GW170817), **H344** (Tachyon-Sonde wird zur Masse hin abgelenkt), **H76** (Vakuumzerfall),
  **H436, H442** (Leck M ↔ T, Masse als Sprungamplitude: widerlegt), **H95, I3, I4** (Λ aus dem T-Zweig gescheitert; Tachyon-Moden an der Schwelle).
- **Nicht gefunden:** „Schalenbrennen“ (auch englisch) kommt im Repo nicht vor. Eine Prüfung, ob eine Inversion an der Wand Casimir und glatt
  vertauscht oder ob einseitige Zählungen ein β im Fenster geben, gibt es nicht. `Ergebnis_H75_Gravitationskopplung` behandelt zwei Sektoren
  an einem Potential, keine zwei Seiten.
- Gesamtbild: berührt T6 (β_sym, OP1) und T11 (Hawking-Lesart). Zurückgestellte Ideen: I1 Auslöser 3 und 4 (β_sym als Verhältnis; Träger
  zwischen getrennten Sektoren) und I4 Auslöser 2 sind berührt; sie werden in der Ergebnis-Notiz genannt, nicht still umgesetzt.

## Hypothese
(a) Die zwei Flächen von OP1 (Casimir √(j(j+1)) im Register, glatt j + ½) oder die zwei Zählungen (M, T) lesen die zwei Seiten einer Wand
(innen: bei r = 0 reguläre Lösung; außen: abfallender Kelvin-Partner), und die Inversion an der Wand verbindet sie. Folgt daraus, welche Seite
M liest, wären C2 (Casimir) oder C1 (nur Kern, Gewicht 2) in S2 hergeleitet.
(b) Lesart des Autors: Durch den Horizont kommt etwas als Tachyon nach außen (Teil E, Erkundung).

## Aufbau
Flacher ℝ⁴ bzw. Zylinder τ = ln r, Wand r = 1. Kern-Mode vom Grad k = 2j mit Gewicht w: Innen-Exponent a_in = k + w, Außen-Exponent
a_out = k + 2 − w (Betrag). Zählung wie k701: Σ_{k≥1} 2·x^(f_M(k)/f_T(1)) = 1, γ_L = −log₂ x, β = √((γ_L−1)/(γ_L+1)); m_W-Fenster
[0,549074; 0,549784] (wie k701). Sedenion-Turm mit allen Wänden −1, n = 4, 8, 16, äußere Einheit e, G = −½L(e) − R(e), C = diag(1, −1) auf
den Hälften, J_B = L(e)·C, volle Konjugation κ = diag(1, −1, …, −1), Algebra-Inversion ι(x) = x⁻¹ = κx/|x|². Moden = harmonische Polynome,
lineares A wirkt als f ↦ f∘A⁻¹ (wie k704). Wand-Algebra wie k709 (Muster (+1, −1), Seiten e± = (1 ± j)/2, n± null).

- **K1 (Inversion gegen Fläche, nicht blind):** Für jede Inversion mit Gewichtsfaktor, f(x) ↦ r^(−s) f(x/r²), s reell, das Bild des
  Exponentenpaars vom Gewicht w und die Fläche des Bildes. Erwartet: w ↦ 2 − w − s; die Inversionen des Bestands (reine Spiegelung s = 0,
  Kelvin der harmonischen Funktion s = 2 auf w = 0) lassen die Fläche fest; Casimir ↔ glatt verlangt s = ±1. **Erfüllt im Sinn der Idee**
  nur, wenn eine Inversion mit einem Gewicht des Bestands (s ∈ {0, 2, 3}; 3 = Spinor) Casimir auf glatt abbildet.
- **K2 (einseitige Zählungen, blind in den Zahlen):**
  - K2a: Flächenfunktionen L_c(k) = k + c für c ∈ {0, ½, 1, 3/2, 2} (einseitig innen oder außen bei den Bestandsgewichten w ∈ {0, 1, 3/2, 2};
    L₁ = glatt), G₀ = √(k(k+2)) (Casimir, geometrisches Mittel beider Seiten bei w = 0), G_{3/2} = √((k+½)(k+3/2)). Gitter: M liest f_M,
    T liest f_T(1), alle 7 × 7 = 49 Paare; β je Paar, Lage zum Fenster.
  - K2b: die sechs echt zweiseitigen Zuordnungen „M eine Seite, T die andere, gleiches Gewicht“ (w ∈ {0, 3/2, 2}, beide Richtungen) einzeln.
  - K2c: stetig in w ∈ [0, 2]: β(w) für (M innen, T außen) und (M außen, T innen); alle w* mit β im Fenster; Abstand von w* zu den
    Bestandsgewichten.
  **Erfüllt** nur, wenn eine Zuordnung aus K2b im Fenster liegt oder ein w* aus K2c auf ein Bestandsgewicht fällt (|w* − w| < 10⁻³).
  Treffer im 49er-Gitter außerhalb von K2b zählen nicht als Befund (Look-elsewhere; werden nur berichtet). Das Paar (G₀, G₀) ist das Register.
- **K3 (Algebra-Inversion an der Wand):**
  - K3a (nicht blind): ι auf |x| = 1 ist κ; auf dem Kern span{1, e} ist das C. Pullback mit Kelvin-Faktor: r⁻² w₀^k(x⁻¹) ist der Kelvin-Partner
    von conj(w₀)^k (k = 1…4, n = 4, 8).
  - K3b (auf Papier erwartet): κ G κ⁻¹ auf Kern und Richtungen getrennt, n = 4, 8, 16. Erwartet −G auf dem Kern, +G auf den Richtungen;
    zum Vergleich C und J_B (−G überall).
  - K3c (blind): Für n = 4 (k ≤ 4) und n = 8 (k ≤ 2) der Raum U_k der harmonischen Polynome vom Grad k, auf denen κ und J_B bis auf eine
    Phase gleich wirken (gemeinsame Eigenräume von (J_B)⁻¹κ auf dem Modenraum), und der Raum V_k der Moden, deren G-Ladung κ umkehrt.
    **Erfüllt**, wenn U_k oder V_k für alle geprüften k ≥ 1 genau span{w₀^k, conj(w₀)^k} ist (dann wählt „Innen-außen-Tausch = Frame-Tausch“
    bzw. „Innen-außen-Tausch kehrt die Zeit um“ genau die Kern-Moden von C1).
- **K4 (Seiten der Wand, blind):** In der Wand-Algebra aus k709: die Konjugation vertauscht e₊ und e₋; Bild der Einbahn-Erzeuger n±; aus
  „L_{n₊} e₋ = 0“ wird welche Aussage. Unter D1 (e₈ ↦ j) ist das der Tausch der Koide-Strahlen 45° ↔ 135°. **Erfüllt**, wenn die Konjugation
  (= ι auf der Wand) genau die zwei ruhenden Seiten tauscht und Einbahnen auf Einbahnen abbildet.
- **K5 (Zahlen, Kontrolle):** Register β = 0,5494056 aus (G₀, G₀) und 1/√3 aus (L₁, L₁) reproduziert (|Δ| < 10⁻⁶).
- **Teil E (Erkundung, kein Kriterium, k711):** (i) Radiale raumartige Geodäten in Schwarzschild: ṙ² = ε² + 1 − 2M/r (ε = Killing-Energie je
  Tachyonmasse), Umkehrpunkt r_min = 2M/(1 + ε²), lokale Bedingung für eine Querung nach außen, Tabelle für ε → 0 (unendlich schnell,
  Energie → 0) und ε → ∞ (lichtnah). (ii) Rindler: Querung des Horizonts als Verschiebung der Rapidität um iπ/2, Vergleich mit der
  Tachyon-Abbildung z ↦ iz des Bestands und der Viertelphase aus H472. (iii) Einordnung der Lesart „4. Schalenbrennen / induzierte Masse /
  zwei Objekte am Horizont“ gegen H412, H344, H76, H436, H442, `thm:core`. Standard-ART ist Vorwissen, hier nur nachgerechnet.

## Urteil, vorab festgelegt
Getrennt nach (a) Herleitung und (b) Darstellung (Wunsch des Autors vom 05.12.2026 zu H471).
- **trägt:** K1 im Sinn der Idee erfüllt, oder K2 erfüllt, oder K3c erfüllt und die verlangte Eigenschaft ist eine Folge von S1/S6 ohne neue
  Lesart. Dann ist ein Teil von S2 hergeleitet.
- **trägt teilweise:** kein Teil von S2 hergeleitet, aber K3a, K3b und K4 gelten exakt (die zwei Seiten der Wand aus H479, der Tausch
  innen/außen und die Konjugation sind eine Operation, und sie trennt Kern und Richtungen), oder K3c ist erfüllt, die Eigenschaft aber gesetzt.
- **widerlegt:** K1 und K2 nicht erfüllt und K3b oder K4 verletzt.

## Seed-Liste
Stand 6 Zahlen, 1 Bit, 8 Setzungen. Senken könnte der Test S2 nicht als Ganzes, aber Teile davon: C2 (Casimir-Fläche) über K1/K2, C1 (nur
Kern-Moden) über K3c. Fiele S2 ganz, hinge Z1 nur noch an S1 und der Wand. Bei „trägt teilweise“ bleibt die Zahl gleich, mit Vermerk bei S2.

## Grenzen, vorab
Kein Horizont einer gekrümmten Raumzeit in K1–K4: Die Wand ist die Sphäre r = 1 im flachen ℝ⁴ bzw. die Zwei-Wand-Algebra; „Horizont“ heißt
dort Einbahn (u² = 0, H277). Teil E rechnet nur Standard-Kinematik einer Testsonde nach und ist kein Test des Modells. Nur das Muster mit
allen Wänden −1; Moden symbolisch bis zu den genannten Graden.
