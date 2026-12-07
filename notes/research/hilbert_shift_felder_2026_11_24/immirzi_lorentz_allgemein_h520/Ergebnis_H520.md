# Ergebnis H520: Allgemein lässt sich nicht zeigen, dass das Verhältnis zweier Barbero–Immirzi-Werte ein Lorentz-Faktor ist; auf der Frame-Linie geht es nur für ein einziges Paar

**07.12.2026.** Vorab-Notiz `Vorab_H520.md` (Commit 1cc2bdec, vor der Rechnung). Hauptrechnung `k751_immirzi_lorentz.py` (Python, mpmath/scipy),
Ausgabe `k751_out.txt`; Gegenprobe `k751b_gegenprobe.wl` (Wolfram), Ausgabe `k751b_out.txt`. Beide stimmen überein (Katalog auf 9 Stellen,
Signaturen, Determinanten, ein Punkt von Teil c auf 7 Stellen). Teil a und b nicht blind, Teil c blind in den Zahlen.

## Urteil
**Widerlegt** nach der Vorab-Regel: K1 erfüllt (und zählt gegen die Fassung „für jede Zählregel“), K2 und K3 nicht erfüllt.
Seed-Liste: **Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen).** Register v5.11.0 unverändert, OP1 offen.

## Kontrollen
γ_ABCK = ln 2/(π√3) = 0,127384023 und γ_DL = 0,237532958 getroffen, γ_L = 1,8646998. Besetzungen summieren auf 1 (Abweichung ≤ 5·10⁻¹⁵),
Abschneiden j ≤ k + 60 gegen k + 120 ≤ 10⁻¹⁵, bei η = 0 ist q₁ = q₂ = 1. Warnungen der Gegenprobe (NSum-Abbruch weit jenseits der Genauigkeit) ohne
Einfluss, siehe `k751b_out.txt`.

## Ergebnis
| Teil | Befund | Kriterium | Entscheidung |
|---|---|---|---|
| a (Satz) | det M = (−1)^{n−1} Π(a_k² − 1), symbolisch exakt für n = 2…6, allgemein durch eine Zeilenumformung (unten); Signatur (1, n − 1) für den Katalog bis n = 7 | K1 | erfüllt; zählt gegen „für jede Zählregel“ |
| b1 (Doppler) | β = 0,55328 (κ = 1, Abstand η), 0,30185, 0,15453 | Fenster ±3,5·10⁻⁴ um 0,5494056 | außerhalb (nächster 3,9·10⁻³ daneben, elf halbe Fensterbreiten) |
| b2 (Ruhesystem, T bei η + iπ/2) | β = 1/γ_L = 0,53628 | Fenster | außerhalb |
| c1 (Zählung der geboosteten Punktierung) | q₁ weicht von cosh η um bis zu 4,6 % (k = ½), 15 % (k = 1), 22 % (k = 3/2) ab; von cosh 2η um 78 bis 82 % | ≤ 10⁻³ für alle k und η | nicht erfüllt |
| c2 (Mittelwert der Fläche) | q₂ weicht von cosh η um bis zu 13 % (k = ½), 6 % (k = 1), 15 % (k = 3/2) ab | ≤ 10⁻³ | nicht erfüllt |

Beide Varianten von ρ (γ(k + 1) und γk) geben bis auf die dritte Stelle dasselbe. Die Kehrwerte liegen noch weiter weg (≥ 77 %).

## Was sich allgemein zeigen lässt
1. **Die nackte Aussage ist leer.** Jede Zahl ≥ 1 ist der cosh einer Rapidität. Für ein einzelnes Paar von Zählregeln gibt es also immer einen
   „Lorentz-Faktor“. Das ist Umbenennung und trägt nichts.
2. **Satz (Teil a).** Sollen n Zählregeln n Frames sein, so dass für *jedes* Paar γ_i/γ_j der Lorentz-Faktor der Relativbewegung ist, dann muss
   −u_i·u_j = M_ij = max(γ_i/γ_j, γ_j/γ_i) die Gram-Matrix von n Vierergeschwindigkeiten sein. Mit geordneten Werten und a_k = γ_{k+1}/γ_k > 1 gilt
   Zeile n minus a_{n−1} mal Zeile n − 1 = (0, …, 0, 1 − a_{n−1}²), also det M_n = (1 − a_{n−1}²) det M_{n−1} und det M_n = (−1)^{n−1} Π(a_k² − 1).
   Die führenden Hauptminoren wechseln das Vorzeichen, die Signatur ist (1, n − 1) und nicht ausgeartet. Folgen:
   - n Regeln brauchen **n − 1 Raumrichtungen**. Aufeinanderfolgende Boosts müssen senkrecht stehen: γ₁₃ = γ₁₂γ₂₃(1 − v⃗₁·v⃗₃), gleich γ₁₂γ₂₃ nur bei 90°.
   - Auf einer Linie gilt cosh(a + b) − cosh a · cosh b = sinh a · sinh b > 0. Dort ist die Aussage **nur für ein einziges Paar** möglich.
     Die Frames des Bestands (R, M, P, T) liegen auf einer Linie (r70, H297, H518). Eine dritte Zählregel hat dort keinen Platz.
   - In 3 + 1 Dimensionen wären höchstens vier Regeln möglich; der Katalog aus H518 samt ABCK (sieben Regeln) bräuchte sechs Raumrichtungen.
   Der Grund ist einfach: Verhältnisse multiplizieren sich (γ₁/γ₃ = γ₁/γ₂ · γ₂/γ₃), Lorentz-Faktoren entlang einer Richtung nicht.
3. **Was auf einer Linie verträglich wäre (Teil b).** Multiplikativ über alle Paare ist nur der Doppler-Faktor e^{κΔη}. Die andere Form ist
   γ = γ₀ cosh η gegen ein ausgezeichnetes Ruhesystem (γ wie eine Energie); dann ist das Verhältnis zweier bewegter Frames cosh η₁/cosh η₂ und nur
   gegen das Ruhesystem ein Lorentz-Faktor. Für DL/ABCK liegt keine der beiden Formen im Fenster der W-Masse.
4. **Kein bekannter Mechanismus ändert γ um einen cosh.** Lorentz-Transformationen lassen γ in der Holst-Wirkung fest; die Dualitätsdrehung dreht
   um einen Winkel (arctan γ′ = arctan γ + θ, r31), das ist keine Rapidität. Das Lorentz-kovariante Flächenspektrum enthält γ gar nicht
   (Alexandrov–Vassilevich). In der Unruh-Lesart fällt der Abstand heraus (r10). Neu und blind (Teil c): Boostet man die Punktierung selbst, wandert
   Gewicht in größere Spins; γ sinkt und die mittlere Fläche wächst, grob wie cosh η, aber abhängig vom Spin und ohne exaktes Gesetz.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt):** Determinantenformel, Signatur, Bedingung „senkrecht“, Funktionalgleichung (Doppler als einzige multiplikative Form).
- **Hergeleitet (numerisch, zwei Rechnungen):** die Zahlen aus b und c.
- **Gesetzt bleibt:** γ_DL/γ_ABCK = cosh 2η_sym für genau dieses eine Paar, samt der Zuordnung DL → M, ABCK → T (S2, Z1).
- **Nur umbenannt:** „jedes Verhältnis ≥ 1 ist ein Lorentz-Faktor“.
- **Nachträglich (zählt nicht):** Für k = ½ liegt q₁ auf dem ganzen Gitter innerhalb von 5 % bei cosh η (bei 2η_sym: 1,782 gegen 1,865). Für k = 1 und
  3/2 gilt das nicht. Die Richtung ist außerdem umgekehrt zur Setzung: Die geboostete Zählung hat das *kleinere* γ.

## Einordnung
Marcs Frage hat eine klare Antwort: Allgemein, also für jede Zählregel, ist die Aussage nicht nur unbewiesen, sondern auf der Frame-Linie des
Modells unmöglich. Sie kann dort nur für ein Paar gelten, und welches Paar das ist, sagt kein Satz. Damit ist die Gleichung γ_DL/γ_ABCK = γ_L eine
Auswahl unter Paaren (so schon r30.5 und H518), keine Folge einer Transformationsregel für γ. Offen und ungeprüft bleibt eine Lesart mit mehreren
Raumrichtungen (bis zu vier Regeln mit paarweise senkrechten Boosts); dafür gibt es im Bestand bisher keinen Träger.

## Quellen
- Alexandrov, Vassilevich, Area spectrum in Lorentz covariant loop gravity, [gr-qc/0103105](https://arxiv.org/abs/gr-qc/0103105).
- Charles, Livine, Ashtekar–Barbero holonomy on the hyperboloid: Immirzi parameter as a cut-off for quantum gravity, [1507.00851](https://arxiv.org/pdf/1507.00851).
- Rovelli, Speziale, gr-qc/0205108; weitere Quellen in `../../literatur_casimir_gewicht_2026_12_07/README.md`.
