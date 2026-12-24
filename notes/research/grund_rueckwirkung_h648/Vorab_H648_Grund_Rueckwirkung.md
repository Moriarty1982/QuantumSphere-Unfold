# Vorab-Notiz H648: Folgt die Rückwirkung a³ = λJ/t (oder eine fallende Kopplung) aus der deklarierten Wirkung des OP5-Sonden-Laufs?

**24.12.2026, vor der Rechnung festgeschrieben.** Auftrag: Marc, Karte „Grund für die Rückwirkung suchen“ (24.12.2026, 08:40 UTC). Nummern: H648, k923, Runde v5-r165
(gegen `origin/main` eb7927e geprüft, frei). Skript `k923_grund_rueckwirkung.py`, Gegenprobe `k923b_gegenprobe.wl`. Modell der Hypothese und des Urteils: Claude Fable 5.2;
Rechnung und Buchführung: kleineres Modell und Wolfram.

## Frage
H645 bis H647 haben drei Sätze über die Gleichung i u′ = [M₀ + C·f(t)/(λJ)] u bewiesen. Die Rückwirkung selbst (die Ablesung a³ = λJ/t wird in die Kopplung C/a³
eingesetzt, Punkt 84 der Erkundung vom 08.12.2026) ist gesetzt. Gibt es dafür einen Grund im Bestand? Bestand ist hier die deklarierte Wirkung aus
`analysis/OP5_Vector_Torsion_Field_Equation.md` und `analysis/OP5_Triadic_Sonde_Field_Equation.md` (Einstein–Cartan mit unabhängigem e, ω, minimal symmetrisierte
Dirac-Kinetik, Multiplikator für e^a = DX^a), dazu der Heisenberg-Kompensator (H387).

## Reduzierte Wirkung (aus dem Bestand übernommen, flacher homogener Zweig)
Je mitbewegtem Volumen, mit e⁰ = N dt, e^i = a dx^i, ω^i₀ = b₀ dx^i, Multiplikatordichte (q, r, r, r), Sonden nur im oberen γ⁰-Eigenraum:

L = −(3/κ)(a² ḃ₀ + N a b₀²) − N a³ ρ_vac + q (N − Ẋ⁰) + 3 r (a − b₀ X⁰) + a³ [ (i/2) tr(Ψ†Ψ̇ − Ψ̇†Ψ) − N tr(Ψ†MΨ) ],  X⁰ = tr(Ψ†CΨ).

Mit u = a^{3/2} Ψ ist der Sondenteil (i/2) tr(u†u̇ − u̇†u) − N tr(u†Mu) und X⁰ = J/a³, J = tr(u†Cu). Variiert wird nach N, a, b₀, q, r und Ψ.

## Teile und Kriterien

**Teil a (exakt, nicht blind).** Die Euler-Lagrange-Gleichungen von L werden hergeleitet, ohne vorher N = 1 und X⁰ = t einzusetzen. Kriterium a ist erfüllt, wenn in zwei
Werkzeugen (SymPy, Wolfram) mit Rest null folgt:
i u̇ = N [M + g C] u mit g = ρ_vac/X⁰ + 1/(κ X⁰³), Ẋ⁰ = N, b₀ = a/X⁰, a³ = J/X⁰,
und für N = 1 die Werte q, r, b₀ und f der Bestandsnotiz herauskommen. Ist a nicht erfüllt, gibt es kein Urteil, sondern Fehlersuche.

**Teil b (exakt, nicht blind).** Die Rückwirkung verlangt g = t/(λJ) (ρ_vac = 0). Kriterium b ist erfüllt, wenn es eine Lösung der Gleichung aus Teil a gibt, auf der
g = 1/(κ t³) und g = t/(λJ) auf einem offenen Zeitintervall übereinstimmen (für irgendein λ > 0). Dazu gehört ein ausgeschriebener Beweis in `Beweis_H648.md`.
Zusatzmessung ohne Schwelle: auf Saat 648 die Abweichung von J(t)/J(t₀) gegen (t/t₀)⁴ bei t = 0,6; 1; 2 im linearen Lauf.

**Teil c (Rückwärtssuche in einer festen Familie abgewandelter Wirkungen).** Familie:
- **W(w), w reell, w ≠ 0:** der Selektor trägt ein zusätzliches Dichtegewicht des Raumvolumens, X⁰ = a^{−3w} J bei unverändertem kanonischem u (w = 1 ist der Bestand).
  Gleichwertig: Ψ_w = a^{−3w/2} u, Sondenteil a^{3w}[…], X⁰ = tr(Ψ_w†CΨ_w), Variation nach a bei festem Ψ_w.
- **Z:** nur der zeitliche Zwang (r ≡ 0, der Term 3r(a − b₀X⁰) entfällt), w = 1.
- **R:** nur der räumliche Zwang (q ≡ 0), w = 1.
- **K:** Bestand plus Kompensator-Quartik als Mittelfeld, zusätzlicher Term −N a³ λ_H (tr Ψ†QΨ)² mit Q ∈ {C, 1} (H387 in der einfachsten Form).

Für jedes Mitglied wird g als Funktion von (X⁰, J, J′, J″) exakt hergeleitet (zwei Werkzeuge).
- **c1 (exakt):** erfüllt, wenn ein Mitglied g = const·X⁰/J gibt (die Rückwirkung des Bestands-Ansatzes), für W(w) mit irgendeinem reellen w.
- **c2 (Satz und Rechnung):** erfüllt, wenn für mindestens ein Mitglied beides gilt: (i) J erreicht für jeden Start mit J(t₀) > 0 in endlicher Zeit nie null (Beweis),
  (ii) die zugehörige Ablesung a(t) ist für t → ∞ unbeschränkt (Beweis). Dazu Rechnung auf Saat 648: die im Beweis benutzte Identität und die Schranken an allen
  ausgewerteten Punkten ohne Verletzung (Toleranz relativ 10⁻⁶). Läufe mit Zeitgrenze 300 s je Lauf; nicht fertige Läufe werden als „nicht fertig“ gezählt und gehen
  mit den erreichten Punkten ein.
- **c3 (Messung, keine Schwelle für das Urteil):** für W(2), W(½), W(1) und Z auf Saat 648 der Anteil der Läufe, in denen J bis t = 32 unter 10⁻⁸ fällt, und
  a(32)/a(t₀) in der jeweiligen Ablesung. Vorhersage: W(1) alle (bekannt), W(½) ≥ 90 %, W(2) ≥ 50 %, Z offen.

**Teil d (Bestand).** Erfüllt, wenn eine Bestandsstelle (Companion, `analysis/OP5_*`, Notizen) ein Mitglied mit erfülltem c1 oder c2 statt des Bestands w = 1 trägt,
also das Dichtegewicht oder die Zwangsauswahl dort so festgelegt ist. Textsuche mit Fundstellen.

## Urteil (Regel)
- **trägt:** a erfüllt und (b erfüllt oder (c1 oder c2 erfüllt und d erfüllt)). Dann hat die Rückwirkung einen Grund im Bestand.
- **trägt teilweise:** a erfüllt, b nicht, c1 oder c2 erfüllt, d nicht. Dann gibt es eine abgewandelte Wirkung mit Rückwirkung, aber sie ist eine neue Setzung.
- **widerlegt:** a erfüllt, b, c1 und c2 nicht erfüllt.

## Nicht blind / Erwartung
Vor dieser Notiz von Hand gerechnet (Fable, ohne Werkzeug):
- Teil a: die a-Variation gibt nach Einsetzen von r und b₀ den Rest −3Na²/(κX⁰²) − 3Na²ρ_vac + 3a² L_Ψ = 0 und auf der Lösung L_Ψ = −f X⁰, also
  f = −N(ρ_vac/X⁰ + 1/(κX⁰³)). Die Kopplung hängt nur an X⁰ (Eigenzeit), nicht an a. Die deklarierte Wirkung enthält ihre Rückwirkung schon vollständig, und die
  Sondengleichung bleibt linear. Erwartung: a erfüllt.
- Teil b: Übereinstimmung auf einem Intervall hieße J = κt⁴/λ dort; J ist für t > 0 reell-analytisch und durch die Norm beschränkt. Erwartung: b nicht erfüllt.
- W(w): von Hand g = (1/w)(J/X⁰)^{(1−w)/w}(ρ_vac/X⁰ + 1/(κX⁰³)). Der Exponent von J ist 1/w − 1 und trifft −1 für kein endliches w. Erwartung: c1 nicht erfüllt.
  Für w < 0 ist der Exponent kleiner als −1 und a^{3|w|} = X⁰/J ≥ 2X⁰. Erwartung: c2 erfüllt für w < 0 (Beweis über m′ = −g J′ wie in H646).
- K: eine Quartik gibt einen Beitrag zu g proportional zu +J (Q = C) oder eine Konstante (Q = 1), keine Sperre. Erwartung: kein Beitrag zu c1 oder c2.
- Blind sind: die Formen von Z und R, die Vorzeichen und Vorfaktoren der W-Familie im Werkzeug, die Zahlen von c3, die Fundstellen von d.
- Erwartetes Urteil: trägt teilweise nach Wortlaut. In der Sache hieße das: die Rückwirkung a³ = λJ/t folgt nicht aus dem Bestand.

## Läufe (c2, c3)
Sonden-Raum wie H645 bis H647: u ∈ ℂ^{16×2}, M₀ = iS/√15, C = diag(−¼ ×7, 0 ×2, ¼ ×7), N² = 2, t₀ = ½, κ = 1, ρ_vac = 0, kein λ. Starts: Klasse B, e₈, Saat 648,
Startauswahl wie in k922 (H > 0 und ä > 0 bei t₀ in der Ablesung des Bestands), dieselben Starts für alle Mitglieder. Bausteine aus k922 und `k_rueckwirkung.py`.
Für c2 die Mitglieder W(−½) und W(−1), bis t = 32. Steife Läufe in der regularisierten Variablen (dσ = (1 + |g|) dt, ln J mitintegriert) wie in k922.
Wertepaare Python gegen Wolfram: relativ 10⁻⁵ oder absolut 10⁻⁸ (wie H647).

## Frame und Versatz
Gerechnet wird im Sonden-Raum des OP5-Vergleichslaufs (Frame des Laufs, Konvention F nicht berührt). Invariant: J, Norm, m = tr u†M₀u. Übersetzt wird nichts.
Die Laufzeit t ist die Eigenzeit X⁰ der deklarierten Wirkung, kein Frame-Zeitmaß. Werkzeuge: SymPy und Wolfram für die Variationen (exakt), Python für die Läufe,
Wolfram für Wertepaare. Qiskit nicht nötig (keine Schaltung).

## Vorwissen geprüft
- `analysis/OP5_Triadic_Sonde_Field_Equation.md`: i u̇ = (NM − fC)u mit f = (q̇ − 3rb₀)/a³; „f = −ρ_vac/t − 1/(κt³), nachdem N = 1 und X⁰ = t eingesetzt wurden“;
  a³ = tr(u†Cu)/t; „a³t = J durch die Norm beschränkt“. Dort wird nicht gesagt, ob f allgemein an X⁰ oder an a hängt.
- `analysis/OP5_Vector_Torsion_Field_Equation.md`: reduzierte Wirkungsdichte und L_s; Π_Sonden − ρ_vac = 1/(κt²).
- Erkundung 08.12.2026, Punkt 84 (`rueckwirkung_a3/README.md`): „t³ wird durch die Ablesung a³ = λJ/t ersetzt“, ausdrücklich gesetzt; Punkt 93 (`lambda_aus_lauf/`):
  der Lauf legt λ nicht fest. H516: a³ = J/t als Ablesung. H538, H645, H646, H647: Sätze unter der gesetzten Rückwirkung.
- H387 (Kompensator-Quartik), H601 (Mittelfeld): keine Stelle koppelt den Kompensator an den OP5-Lauf.
- Suche nach „Dichtegewicht“, „density weight“, „a^{3/2}“ in `analysis/` und der Erkundung: nur u = a^{3/2}Ψ (w = 1) im OP5-Zweig.
- Keine frühere Notiz leitet die Kopplung ohne das Einsetzen X⁰ = t her oder variiert das Dichtegewicht.

## Seed-Liste
Λ und der OP5-Lauf stehen nicht auf der Seed-Liste. Kein Eintrag kann fallen. Erwartet: Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen). OP5 bleibt offen.
