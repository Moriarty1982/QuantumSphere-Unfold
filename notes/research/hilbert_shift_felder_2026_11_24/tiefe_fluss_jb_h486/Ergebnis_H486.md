# Ergebnis H486 · Der Schub von J_B ist der Schub R → M des Bestands, nicht die Streckung D; mit Abklingraten gezählt kommt ½ ln 3 heraus, aber „Summe = 1“ und „β = Tiefe“ bleiben gesetzt

Datum 06.12.2026. Vorab `Vorab_H486.md` (Commit ce79ea3, vor der Rechnung, unverändert). Rechnung `k717_tiefe_fluss_jb_h486.py` →
`k717_out.txt` (Python, sympy exakt, numpy, mpmath, 11 s), Gegenprobe `k717b_gegenprobe.wl` → `k717b_out.txt` (Wolfram, exakt: K1, K3 alle 24
Kombinationen, K5; alle gemeinsamen Zahlen auf 13 Stellen gleich; K2 nur in Python). Fundstellen zu K4 in `k717_k4_fundstellen.md`. Hypothese,
Kriterium, Vorwissen und Urteil: Fable. Rechnung, Gegenprobe und Fundstellen: Sonnet-Subagent.

## Urteil: trägt teilweise
K1 und K2 sind erfüllt, K3 nach dem vorab festgelegten Maß auch (nicht blind), K4 nur in Teil (a). Die Frage der Karte ist beantwortet: Die
Tiefe der Spiegel-Lesart steht im Bestand, aber als Schub des Beobachters von R nach M (Rapidität), nicht als Streckung D aus H371. Die
Zählung mit den Abklingraten gibt exakt ½ ln 3; die zwei Schritte dorthin („Summe der Intensitäten = 1“ und „β ist die Tiefe selbst“) sind
gesetzt.

## Befunde
| Teil | Befund | Status |
|---|---|---|
| K1a | e^{sS} mit S = Matrix von J_B wirkt auf der Höhenlinie exakt als t ↦ (t + tanh s)/(1 + t·tanh s). R (t = 0) kommt bei s = artanh β_sym = 0,617530 nach M. Fest sind t = ±1 (P). T (t = 1/β) ist mit reellem s nicht erreichbar, nur mit s − iπ/2. | erfüllt (nicht blind) |
| K1b | D = E + w ist auf Sym^k gleich (k + w)·1 und vertauscht mit dem Schub; ∂_e senkt, K_e hebt den Grad. Keine Kombination a·D + b·∂_e + c·K_e wirkt wie der Schub (26 Gleichungen, keine Lösung, auch mit freiem w). | erfüllt (nicht blind) |
| K2 | Im Turm (n = 4, k ≤ 5; n = 8, k ≤ 3) gibt es zu jedem Punkt der Höhenlinie genau einen Frame-Zustand in W_k. Der Fluss von J_B führt den von R bei s = artanh β_sym in cosh^k(s) mal den von M über (Rest ≤ 3·10⁻¹⁴; gegen den falschen Frame 0,84 bis 1,0). Die P-Zustände werden mit e^{±ks} skaliert (Rest ≤ 4·10⁻¹³). | erfüllt (blind) |
| K3 | Hauptvariante: zwei Zustände je Spin, Intensität e^{−2kη}, Summe über k ≥ 1 gleich 1 ⇒ e^{−2η} = 1/3, η = ½ ln 3 = 0,5493061 (im m_W-Fenster mit der Lesart β = η; tanh η = ½ liegt außerhalb). Von den übrigen 23 Kombinationen (N = 1, Amplitude, Exponenten k + 1, √(k(k + 2)), j, j + ½, Casimir) liegt keine im Fenster, in keiner der zwei Lesarten. | erfüllt nach Vorab-Maß (Hauptvariante nicht blind) |
| K4a | Der Schub R → M mit der Rapidität steht im Bestand (r70.1(b), r70.2(d), r82.4/H285, H275, H296, H319; H438: J_B = Dualität ∘ Schub(2η_M)). Neu ist nur, dass sein Erzeuger auf der Leiter J_B ist. | belegt |
| K4b | Die einzige Summe über Moden mit „= 1“ ist die Zählregel selbst (r67.P/H47: Σ_j 2·exp(−2πγ·a(j)) = 1), übernommen aus der Literatur und als Postulat geführt (S2). Eine Begründung aus Normierung oder Unitarität steht nicht im Bestand. | nicht erfüllt |
| K4c | β = Tiefe ist die Null-Fluss-Lesart aus H276 (gesetzt, u² = 0); H275 liest β als tanh der Tiefe. ½ ln 3 ist seit H271 bekannt (−0,68 σ, nachträglich). | nicht erfüllt |
| K5 | N = 2 mit Casimir: 0,5494056; ½ ln 3 = artanh ½. β_sym − ½ ln 3 = 9,95·10⁻⁵. | Kontrolle bestanden |

## Was das heißt
1. **Die Tiefe der Spiegel-Lesart ist die Rapidität des Beobachters.** Der Fluss, der in H485 die Rolle der Uhr übernahm, ist der Schub, der
   R in M überführt. Das steht seit r70 im Bestand; H485 hatte nur nach „Fluss längs J_B“ gesucht und ihn deshalb nicht gefunden. Die
   Streckung D („Tiefe = ln r“) ist ein anderer Erzeuger: Sie unterscheidet die Stufen eines Spins nicht.
2. **P ist der feste Punkt dieses Flusses.** Der Schub läuft von R über M auf P zu und erreicht T nicht. Die zwei P-Zustände sind seine
   Eigenzustände; in der Tiefe η hat der abklingende die Amplitude e^{−kη}.
3. **Die Zählregel in dieser Sprache.** Die Zählregel des Bestands hat schon die Form Σ 2·exp(−2πγ·Fläche) = 1. Setzt man für den
   Exponenten die Abklingrate k·η des Frame-Zustands ein (eine Seite, H480: einseitig j statt Casimir), wird sie eine geometrische Reihe mit
   der Lösung e^{−2η} = 1/3. Das ist die bekannte Zahl ½ ln 3 aus H271, jetzt mit einer Herkunft: zwei abklingende Zustände je Spin, Intensität
   statt Amplitude. Im Fenster liegt sie nur, wenn β die Tiefe selbst ist (H276) und nicht ihr Tangens hyperbolicus (H275).
4. **Was gesetzt bleibt.** „Summe = 1“, „Intensität“, „eine Seite (Rate k statt Casimir)“ und „β = η“. Das Register benutzt weiter das
   Zählpostulat mit der Casimir-Fläche (0,5494056, +0,13 σ); ½ ln 3 liegt bei −0,68 σ. Beide sind mit den Daten verträglich, und der Abstand
   1,0·10⁻⁴ ist kleiner als das Fenster.

## Hergeleitet / gesetzt / nur umbenannt / nachträglich
- Hergeleitet (exakt bzw. im Turm numerisch): e^{sJ_B} = Schub R → M auf der Leiter; D, ∂_e, K_e sind es nicht; Faktor cosh^k(s) und
  Skalierung e^{±ks}; geometrische Reihe mit q = 1/3.
- Gesetzt: die Zählung selbst („Summe = 1“, wie in S2), Intensität, einseitige Rate, Lesart β = η (u² = 0, H276).
- Nur umbenannt: ½ ln 3 (H271, H288, H316) als „zwei abklingende Zustände je Spin“.
- Nachträglich: der Faktor cosh^k(s); dass T nur mit s − iπ/2 erreicht wird (das ist die Viertelphase aus H480 Teil E).

## Zufallscheck
24 Kombinationen vorab festgelegt, 48 Vergleiche (zwei Lesarten), 1 Treffer. Fensterbreite 7,1·10⁻⁴ bei Werten zwischen 0,2 und 2,2: Ein
Zufallstreffer in 48 Versuchen hätte grob 2 % Wahrscheinlichkeit. Der Treffer war aber vor der Rechnung bekannt (nicht blind), die Zahl
½ ln 3 ist alt, und nach H316 besteht ihre Nähe zum Zählpostulat nur bei Gewicht 2 und allen Spins. Als unabhängige Bestätigung zählt das nicht.

## Seed-Liste
Zahl der Einträge **gleich** (6 Zahlen, 1 Bit, 8 Setzungen). Kein Eintrag folgt aus den übrigen. Vermerk bei Z1/S2: In der Spiegel-Lesart
lautet die Alternativlesart ½ ln 3 „zwei abklingende Frame-Zustände je Spin, Summe der Intensitäten e^{−2kη} gleich 1, β = η“; sie ersetzte
C2 (Casimir) durch die einseitige Rate und braucht u² = 0 (β = Tiefe). Ob das Register sie je führt, entscheidet der Autor; hier nicht
vorgeschlagen.

## Grenzen
K2 nur numerisch in Python (n = 4, k ≤ 5; n = 8, k ≤ 3); W_k ist über V_C definiert. In beiden Werkzeugen war im ersten Lauf die
geschlossene Form für die Exponenten k + 1 falsch notiert (die Zahlen waren richtig); berichtigt. Die berichtigte `.wl`-Datei wurde nicht
noch einmal als Ganzes ausgeführt; `k717b_out.txt` enthält die in Stücken erzeugten Ausgaben, in Zeilen übertragen. Wolfram-Hinweise
`Symbol::undefined2` ohne Folgen. K4 ist eine Textprüfung an den genannten Stellen.

## Mögliche nächste Frage (nicht gerechnet)
Warum ist die Summe gleich 1? Zu prüfen wäre, ob die Summe der Intensitäten der abklingenden Zustände über alle Spins eine Normierung des
Bestands ist (etwa die Erhaltung des Stroms beim Spalten, S10, oder die Portgewichte 1 : x), oder ob sie aus dem Schub selbst folgt (Pol der
erzeugenden Funktion Σ q^k).
