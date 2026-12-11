# Vorab H575 (k848): Lage der Kern-Achse. Legen G, die Zeitumkehr C und der Frame-Tausch J_B zusammen das Wörterbuch Kern → Wand fest (D1 gegen DW)?

**Stand:** 11.12.2026, vor jeder Rechnung festgeschrieben. Auftrag des Autors („b dann a“ auf die Karte nach H573: erst Runde
v5-r86, dann „Lage der Kern-Achse prüfen“). Hypothese, Kriterium und Vorwissen: Claude Fable 5.2. Rechnung und Gegenprobe folgen
(Sonnet-Subagent, Python exakt und Wolfram). Nummern H575, k848 (H574/k847 hat der Kompensator-Thread; geprüft gegen main und
offene PRs).

## Anlass
H479 (k709): An der Wand zu M ruht ein reeller Kern-Strahl genau bei 45°/135° (K = ⅔), aber nur in der Spiegel-Lesart D1
(e₈ ↦ j) bzw. D3 (e₈ ↦ k). Unter dem G-verträglichen Wörterbuch DW (1 ∓ i·e₈ ↦ 2e±, also e₈ ↦ i·j mit der komplexen Einheit i)
ruht kein reeller Strahl. D1 und DW unterscheiden sich um die Viertelphase am e₈-Anteil. H567 (k836) hat das an der gekräuselten
Wand bestätigt: „Viertelzelle“ heißt „Kern-Achse quer zur Spiegelrichtung“, also die Wahl des Wörterbuchs. H479 nennt als offene
Frage: Zeichnet der Bestand zwischen D1 und DW eines aus, etwa über die Zeitumkehr C? Diese Frage ist bisher nicht gerechnet.

## Aufbau (aus dem Bestand, wörtlich übernommen)
- Kern-Ebene, Basis (1, e₈): G_K = [[0, 3/2], [−3/2, 0]] (Eigenvektoren 1 ∓ i·e₈, Eigenwerte ∓(3/2)·i), C = diag(1, −1) (H380),
  J_B = L8·C = σ_x (H386, H389), L8 = [[0, −1], [1, 0]].
- Wandalgebra (k709, k836): i² = −1, j² = k² = +1, k = j·i; 2×2: i = [[0,1],[−1,0]], j = diag(1, −1), k = [[0,1],[1,0]].
  Seiten e± = (1 ± j)/2, n₊ = (i − k)/2, n₋ = (i + k)/2. G_j = −L(j)/2 − R(j) mit G_j e± = ∓(3/2) e±, G_j n± = ∓½ n± (H278).
  Konjugation κ der Wandalgebra: e± ↦ e∓, n± ↦ −n± (H480; auf dem Kern ist κ = C).
- Wörterbuch: ℂ-lineare Abbildung D von der komplexifizierten Kern-Ebene in die komplexifizierte Wandalgebra (2 → 4, acht komplexe
  Zahlen). Die Bestands-Wörterbücher haben D(1) = 1: D1 (e₈ ↦ j), D2 (e₈ ↦ i), D3 (e₈ ↦ k), D(χ) (e₈ ↦ cos χ·j + sin χ·k),
  DW (e₈ ↦ i_c·j, i_c die komplexe Einheit).
- W′ („der Kern ruht“): Es gibt einen reellen Strahl v_κ = cos κ·1 + sin κ·e₈ und ein Null-Element u ≠ 0 der reellen Wandalgebra
  (u² = 0) mit u·D(v_κ) = 0.

## Bedingungen (jede hat eine Bestandsstelle; Gegenstücke auf der Wand vorab aufgezählt)
- **E_G (H278, H479 Punkt 3):** D∘G_K = λ·G_j∘D mit λ ∈ {i_c, −i_c} (Kern-Ladung ∓3/2 wird Seiten-Wert ∓3/2, der Faktor i ist t = it
  aus H317). Zur Kontrolle auch λ ∈ {1, −1}.
- **E_C (H380, H480):** D∘C = C_w∘D. Bestands-Gegenstück: C_w = κ (H480). Zur Kontrolle alle Kandidaten der Liste W unten, jeweils
  linear und antilinear (C mit komplexer Konjugation auf beiden Seiten; H414 nennt C linear unter S6).
- **E_J (H488 K1 gegen H277):** D∘J_B = J_w∘D. Zwei Bestands-Gegenstücke: (J1) J_w = L(S), Multiplikation mit dem Bild S = D(e₈)
  der Kern-Einheit (H488 K1: „L(S) = R(S) = Tausch auf der Kern-Ebene (1, S)“); (J2) J_w = Seitentausch e₊ ↔ e₋ (H277:
  Frame-Gleichberechtigung als Tausch der Seiten), realisiert durch κ, Ad(i) oder Ad(k).
- Liste W der Wand-Kandidaten für C_w und J_w: L(x), R(x) für x ∈ {i, j, k}, Ad(i), Ad(j), Ad(k), κ, Transposition.

## Kriterien
- **H575a (exakt, im Kern nicht blind):** Lösungsräume einzeln. Erwartung: E_G mit λ = ±i_c hat genau die Lösungen
  D(1 ∓ i e₈) = α e±, β e∓ (zwei komplexe Zahlen je Zuordnung; DW ist α = β = 2); E_C mit κ linear erfüllt jedes D mit D(1) im
  1-Anteil und D(e₈) ohne 1-Anteil, trennt also D1 und DW nicht; E_J mit J1 verlangt S² = 1 (D1, D3, D(χ), nicht D2, nicht DW).
  Erfüllt, wenn die Rechnung diese drei Aussagen bestätigt oder widerlegt und die Dimensionen aller Lösungsräume angibt (zwei
  Werkzeuge).
- **H575b (blind):** Gemeinsame Lösungen. Für jede Kombination aus λ, C_w (linear/antilinear) und J_w die Dimension des Raums der D,
  die E_G, E_C und E_J zugleich erfüllen, den größten Rang von D darin und ob W′ für ein D vom Rang 2 gilt. **Erfüllt („der Bestand
  zeichnet aus“)**, wenn mit den Bestands-Gegenstücken (λ = ±i_c; C_w = κ; J_w = J1 **und** J2) entweder (i) alle zugleich ein
  D vom Rang 2 zulassen, das bis auf Normierung eindeutig ist, oder (ii) genau eines von J1, J2 mit E_G und E_C verträglich ist
  (Rang 2), das andere nicht, sodass E_G und E_C die Wahl treffen. Nicht erfüllt, wenn J1 und J2 beide verträglich sind oder die
  Verträglichkeit nur von der Wahl linear/antilinear bzw. vom Vorzeichen von λ abhängt.
- **H575c (blind):** W′ unter E_G. Gibt es ein D vom Rang 2, das E_G erfüllt (λ = ±i_c oder ±1) und W′? Und umgekehrt: Erfüllt ein
  D mit W′ (Rang 2, D(1) = 1) die Bedingung E_G für irgendeinen Wand-Operator der Form a·L(x) + b·R(x), x ∈ {i, j, k}, a, b reell
  (allgemeiner „Spin-Lift an der Wand“ statt G_j)? **Erfüllt**, wenn es einen solchen Operator gibt, dessen Gewichte (a, b) im
  Bestand stehen (−½, −1 aus H288 oder Vielfache davon mit demselben Verhältnis). Dann wären „G-verträglich“ und „Kern ruht“ doch
  vereinbar.
- **Antilineare Zeitumkehr (Zusatz, nicht blind in der Erwartung):** Mit C antilinear verlangt E_C ein reelles D(e₈); das schlösse
  DW aus, ist aber nach H414 nicht die Lesart des Bestands. Wird gerechnet und getrennt ausgewiesen, zählt nicht für das Urteil.

## Urteil nach Vorab-Regel
- **trägt:** H575b (i) oder (ii) erfüllt, oder H575c erfüllt: Der Bestand legt D1 oder DW fest. Dann wäre zu prüfen, ob Z2 oder die
  Spiegel-Lesart als Setzung fällt (eigene Entscheidung des Autors).
- **trägt teilweise:** Die Bestands-Bedingungen schränken das Wörterbuch auf eine Familie ein, die weder D1 noch DW ist, oder
  H575c gilt nur mit Gewichten, die nicht im Bestand stehen.
- **nur umbenannt:** Die Wahl D1 gegen DW ist genau die Wahl zwischen zwei Bestands-Gegenstücken (J1 gegen J2, oder „G auf der
  Wand“ gegen „J_B auf der Wand“); C trennt nicht. Das ist meine Erwartung (H479 Punkt 4, H488 K5/K6 deuten darauf).
- **widerlegt:** Die Bestands-Bedingungen sind mit D1 und mit DW gleichermaßen verträglich (keine Einschränkung) oder mit keinem.

## Vorwissen geprüft
- H479 (k709): D1/D3 ruht bei 45°/135°, DW und D2 nie; „W′ gehört zu D1, |A| = |B| (H277) zu DW, beide zugleich gehen nicht“.
- H567 (k836): Ruhe bei θ ≡ χ ± π/2; keine Bestandsgleichung für χ gefunden.
- H277 (Seitentausch, |A| = |B|), H278 (G_j unterscheidet die Seiten), H317 (t = it; J_B ist nicht der Achsentausch), H380 (Kern
  fair unter C nicht erzwungen), H414 (C linear unter S6), H480 (κ = C auf dem Kern, tauscht die Seiten), H484 (Viertelphase V ist
  keine Symmetrie, V = D1 ↔ DW), H488 (an der Einbahn wirkt der Kanal als J_B, nur unter D1; unter DW „i·L(e)“), H546/H557 (Ad(j),
  Ad(k), Transposition), H551 (Monodromie Ad_d(π)), H570/H571/H574 (Kompensator; dortige D1–D3 sind andere Setzungen).
- Ein Test, der D1 gegen DW über gemeinsame Verträglichkeit mit G, C und J_B entscheidet, wurde nicht gefunden (Suche nach „D1“,
  „DW“, „Spiegel-Lesart“, „Viertelphase“ in den Notizen ab H479).

## Seed-Liste
Berührt Z2 (Kern bei 45°, K = ⅔) und die gesetzte Spiegel-Lesart der Wand (H276, kein eigener Eintrag). Ein „trägt“ zugunsten D1
würde Z2 an u² = 0 koppeln (W′), aber keinen Eintrag für sich streichen. Erwartung: Zahl bleibt gleich (6 Zahlen, 1 Bit, 8
Setzungen).

## Frame und Versatz
Rahmenfreie Algebra: Kern-Ebene der Sedenionen und Wandalgebra der Wand zu M (H276–H278), exakte lineare Algebra, invariant gegen
die Frame-Wahl. J_B ist der Frame-Tausch M ↔ T auf dem Kern; verglichen werden nur Operatoren über ein erklärtes Wörterbuch D.
Tachyon-Abbildung (t = it, Faktor i_c in E_G) und Zeitumkehr (C) werden getrennt geführt. Kein Messwert, kein Fenster.

## Werkzeuge
Python/sympy exakt (`k848_test_h575.py`, `k848_out.txt`): lineare Gleichungssysteme für D (acht komplexe Unbekannte), Nullräume,
Rang, W′ als Polynomsystem. Wolfram (`k848b_gegenprobe.wl`) als unabhängige Gegenprobe der Nullraum-Dimensionen und von H575c.
Qiskit passt nicht.
