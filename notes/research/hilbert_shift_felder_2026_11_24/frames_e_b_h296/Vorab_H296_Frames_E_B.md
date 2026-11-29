# Vorab-Notiz H296 (k513): β_sym als Verhältnis |B|/|E| der Frames. Legt eine Feldinvariante oder die Dualitätsdrehung es fest?

Stand 29.11.2026, vor der Rechnung. Anlass: Frage und Idee des Autors (29.11.2026, 21:33 und 21:34 MEZ): „Die Frage davon ist doch, wieso
ein Zustand in einem Frame anders gelesen werden sollte als in einem anderen, oder?“ und „Naja, die Frames sind ja erstmal elektrisch bzw.
magnetisch dominant.“ Bezug: OP1; Kernkarte K2.1, v4.8.0-r07, v4.10.0-r70, H271, H275 bis H288. Nummern H296 und k513 gegen `main` und den
offenen Zweig `claude/project-thread-4kxema` (H283) geprüft: frei.

**Überwiegend nicht blind.** Das Wörterbuch (Teil A) und die meisten Zahlen standen vor der Rechnung auf Papier oder sind aus H271 bis H288
bekannt. Blind sind nur die in Teil B als „blind“ markierten Kandidaten. Das Ziel ½ ln 3 ist seit H271 nachträglich.

## Frage
1. Ist „R elektrisch, T magnetisch, P bei |E| = |B|“ mit r70 verträglich, und ist dann β_sym das Verhältnis |B|/|E|, das M sieht?
2. Legt eine Feldinvariante (E² − B², E·B) dieses Verhältnis fest?
3. Ist u² = 0 an der Wand zu M (Setzung seit H276) dasselbe wie „Nullfeld“, und folgt daraus ein Wert ohne neue Setzung?

## Vorwissen geprüft
- **Kernkarte K2.1** (`notes/research/v4_10_0_base/llm/Kernkarte_Quantum_Sphaera_v1.md`): s = Σ z_k² mit z = E + iB, also
  s = E² − B² + 2i E·B. s > 0 „elektrisch dominiert“, s < 0 „magnetisch dominiert“, s = 0 Nullsektor. Die Dualitätsdrehung z ↦ iz tauscht
  die beiden. „Elektrisch ↔ Materie, magnetisch ↔ Tachyon“ ist dort eine **offene Modellentscheidung**.
- **r70.1/r70.2:** b_S = (E² − B²)/2u, b_C = E·B/u, b_3 = |E × B|/u. Die Frames liegen dort auf der Achse b_C des Kompensators
  (R bei E = B parallel, M bei b_C = 1/γ_L, P bei b_3 = 1, T bei −1/γ_L), alle mit |E| = |B|. Die Sektorregel aus r07 benutzt die andere
  Achse b_S. Beide Achsen hängen über eine Dualitätsdrehung um 45° zusammen; welche Achse Konvention F meint, ist in r70 **offen**.
  Die Idee des Autors ist die Lesart mit der Achse b_S.
- **r70.1(b):** Ein Schub quer zum Feld führt vom Pol längs des Meridians; P wird erst für η → ∞ erreicht. M liegt bei η = ε = artanh β_sym.
- **H271, H275:** ½ ln 3 = artanh ½ im 1σ-Fenster (nachträglich). Familie N: kein weiteres Lorentz-Bild von ½ trifft.
- **H276, H277:** Wandalgebra mit Spiegel j, k und Verdrehung i; u² = 0 ⇒ Verhältnis = Tiefe; u² = −AB; kein Grund im Bestand.
  Selbstdualer Punkt √2 − 1 außerhalb (G4).
- **H282:** zwei Auslesen (von P, von der Seite), keine zwei Normierungen.
- **H285:** Auf der Höhenlinie (t = tan(θ/2); R 0, M β_sym, P 1, T 1/β_sym) wirken Schub und Dualitätsdrehung als Möbius-Gruppen mit den
  Kommutatoren der Wandalgebra. t′ = A + B t² mit A = a + b, B = a − b (a Drehung, b Schub). Null-Fluss = gleiche Gewichte. Gewichtsliste
  D4: nur 1 : 1 im Fenster.
- **H286:** Wandalgebra = ebene volumentreue Geschwindigkeitsgradienten, Drehung = Wirbel, Schub/Spiegel = Verzerrung, Q = −u².
- **H288:** Eingabe ½ = Gewicht des Spin-Lifts; p₀ = ½ ln 3 = Rapidität von G in der Ebene (1, J). Gesetzt bleibt, dass die Wand zu M sie trägt.
- Im Bestand nicht gefunden: der Feldtensor als Erzeuger der Wandalgebra (E als Schub, B als Drehung); die Frame-Lagen auf der Achse b_S
  mit |B|/|E|; ein Erzeuger, der selbst der Feldzustand eines Frames ist.
- Zurückgestellte Ideen I1 bis I7: kein Auslöser berührt.

## Bilanz der Setzungen vor dieser Runde (Regel in AGENTS.md)
H284 bis H288 urteilten alle „trägt teilweise“ zur selben offenen Voraussetzung. Stand aus H287 und H288:
- Gesetzt: u² = 0 an der Wand zu M (umbenannt in: kleinste Verdrehung, gleiche Gewichte, Haftung, Leck); die Wand zu M trägt die Rapidität
  von G (früher „Eingabe ½“).
- Hergeleitet: die Algebra dazu, die Herkunft der ½, die Möbius-Wirkung auf der Höhenlinie.
- Das Ziel ½ ln 3 ist selbst gesetzt (nachträglich, H271). Die Frage entsteht zum Teil in einer gewählten Zerlegung (Wand mit zwei Stärken).
- Empfehlung stand zweimal auf „Strang anhalten“. H296 läuft auf ausdrücklichen Wunsch des Autors („mach mal“) und mit neuer Zutat:
  Die Frames selbst werden als Feldzustände gelesen. **Eine weitere Umbenennung von u² = 0 zählt in H296 nicht als Treffer** und wird als
  Umbenennung gekennzeichnet.

## Suchrichtung (rückwärts)
Ziel: β im 2σ-Fenster der W-Masse [0,549074; 0,549784]. Notwendig für „folgt aus einer Invarianten“: Die Größe muss sich zwischen R und M
unterscheiden. Auf Papier steht vorab: R und M sind in der Lesart des Autors derselbe Zustand mit demselben s, gesehen von zwei
Beobachtern; |B|/|E| ist die Geschwindigkeit zwischen ihnen. Eine Funktion von s allein kann β also nicht liefern. Kandidaten müssen deshalb
eine zweite, nicht invariante Angabe enthalten: eine Tiefe und einen Erzeuger.

## Aufbau
Skript `k513_test_h296.py` (Python: numpy, scipy, mpmath, sympy), Ausgabe `k513_out.txt`. Gegenprobe `k513b_gegenprobe.wl` (Wolfram
Language, exakt und symbolisch, eigene Darstellung), Ausgabe `k513b_out.txt`. Qiskit und HDL-Vergleich nicht einschlägig (keine Schaltung,
kein endlicher Such- oder Guard-Ablauf). Konstanten: β_sym = 0,5494056410, γ_L = 1,8646997646, x = β_sym², p₀ = ½ ln 3, Fenster wie oben
(k488).

### Teil A: Wörterbuch (nicht blind)
- **A1 Feld als Erzeuger.** Der Feldtensor ist ein Erzeuger der Lorentz-Gruppe: E erzeugt Schübe, B Drehungen. In der Spinorform
  f = ½(E + iB)·σ gilt f² = ¼ s. Mit B längs z und E in der Ebene entsteht die Wandalgebra: i ↔ B, (j, k) ↔ E, u² ∝ E² − B²,
  Q = −u² ∝ B² − E². Typen: elektrisch dominiert = Spiegel (hyperbolisch), Nullfeld = Null-Einheit (parabolisch), magnetisch dominiert =
  Verdrehung (elliptisch). Prüfung: Kommutatoren gegen die 4×4-Erzeuger J_z, K_x, K_y; Quadrat symbolisch.
- **A2 Feldregel = Lorentz-Kraft.** dU/dτ = F U für die Vierergeschwindigkeit ist in Spinorform ψ′ = f ψ. Prüfung: exp(Fτ) gegen die
  Spinorlösung für je ein elektrisches, magnetisches und Nullfeld. Für das Nullfeld: Spinor exakt linear, U quadratisch, Quergeschwindigkeit
  γv_⊥ linear in τ.
- **A3 Frames auf der Achse b_S.** Die Dualitätsdrehung um 45° führt die Lagen aus r70.1(c) über in: R reines E-Feld (b_S = 1), M mit
  E ⊥ B und |B|/|E| = β_sym (Energieanteile E² : B² = 1 : x, also die Portgewichte), P Nullfeld, T mit |E|/|B| = β_sym, Gegenpol reines
  B-Feld. Dazu γ_L = u_M/u_R bei festem s (gleichwertig: Energiedichte durch Betrag der Lagrange-Dichte) und b_3 = 2β/(1 + β²).
- **A4 Invarianten.** Ein Schub lässt s fest und führt R nach M (Geschwindigkeit β_sym), aber nie bis P. T hat s < 0 und ist von R aus mit
  keiner Lorentz-Transformation erreichbar, nur mit der Dualitätsdrehung, die s dreht.
- **A5 Erzeuger als Frame-Zustand.** Die Algebra aus H285 (Schub k auf Vertretern mit E ⊥ B, Dualitätsdrehung i auf Vertretern mit E ∥ B)
  wirkt auf t = |B|/|E|. Liest man den Erzeuger a·i + b·k nach A1 selbst als Feld (B = a, E = b), so hat er die eigene Höhe τ = a/b.
  Der Schub ist der Zustand von R (τ = 0), die Drehung der des Gegenpols (τ = ∞), der Null-Fluss der von P (τ = 1).
  **Das ist eine Umbenennung von u² = 0:** „Der Übergang von R nach M wird vom Feld des Lichtpunkts erzeugt.“

Kriterium **K1:** A1 bis A5 gelten exakt (symbolischer Rest 0 in Wolfram, numerischer Rest ≤ 10⁻¹⁰ in Python).

### Teil B: Kandidaten (feste Liste)
Der Erzeuger ist der Feldzustand eines Frames g mit Höhe τ_g: R (0), M (β), P (1), T (1/β), Gegenpol (∞). Fluss von R aus (H277, H285):
t(s) = A·tan(√(AB)·s)/√(AB), A = a + b, B = a − b, τ = a/b.
- Normierungen: **NA** a + b = 1 (Anschluss 1, H275); **NE** a² + b² = 1 (Energie, wie ρ = G/tr G); **NI** b = 1 (Schubanteil 1; beim
  Gegenpol a = 1).
- Tiefen: **p₀** = ½ ln 3 (H288) und **1**.
- Für g = M und g = T ist die Gleichung t(s; τ(β)) = β selbstbezüglich; gesucht sind alle Lösungen β in (0, 1).
- Das sind 5 × 3 × 2 = 30 Zahlen.

Vorab bekannt oder überschlagen (**nicht blind**): R gibt tanh p₀ = ½ und tanh 1; Gegenpol tan p₀ = 0,612 und tan 1; P mit NA bei p₀ gibt
0,549306 (im Fenster; Umbenennung, zählt nicht), bei 1 gibt 1; P mit NE √2·s, mit NI 2s; M mit NA bei p₀ etwa 0,533; T mit NA bei p₀ etwa
0,565. **Blind:** M und T mit NE und NI bei beiden Tiefen, M und T mit NA bei Tiefe 1 (zehn Gleichungen).

Kriterium **K2:** Ein Kandidat mit g ≠ P liegt im 2σ-Fenster, und die Trefferwahrscheinlichkeit ist kleiner als 0,05. Als Zufallsbasis gilt
λ = n·(Fensterbreite/0,1) mit n = Zahl der Kandidaten mit g ∈ {M, T} in [0,5; 0,6], p = 1 − e^(−λ).

### Teil C: Kontrollen (nicht blind)
- **C1 Nullfeld und Ladung.** Lesarten der Tiefe p₀ für eine Ladung im Nullfeld (A2): Geschwindigkeit, Querkomponente, γv_⊥,
  Spinorverhältnis, je mit Vektor- und Spinorparameter. Erwartung: nur das Spinorverhältnis ist gleich der Tiefe; die Geschwindigkeiten
  liegen außerhalb.
- **C2 Gleiche Abstände.** Verlangt man, dass R, M, P, T in gleichen Tiefenschritten liegen, so folgt auf Papier β = √2 − 1 mit reiner
  Drehung (bekannt aus H277 G4, außerhalb).
- **C3 Zählpostulat in dieser Sprache.** Welche Höhe τ des Erzeugers (NA, Tiefe p₀) gibt β_sym? Nur Umrechnung von B/A = +0,0018.

## Urteil, vorab festgelegt
- **trägt:** K1 und K2 erfüllt.
- **trägt teilweise:** K1 erfüllt, K2 nicht. (Erwartung.)
- **widerlegt:** K1 nicht erfüllt, also die Lesart „Frames elektrisch bzw. magnetisch dominant“ ist mit r70 oder den Portgewichten nicht
  verträglich.

## Folge, vorab festgelegt
- Bei „trägt“: dem Autor vorlegen; das Register ändert sich nicht ohne seine Entscheidung.
- Bei „trägt teilweise“ oder „widerlegt“: Register bleibt beim Zählpostulat, OP1 bleibt offen, keine Companion-Runde aus diesem Thread.
  Kurztext: ein Satz in `../null_fluss_h276/Kurzfassung_fuer_Artikel.md`.
- Die Frage, welche Achse Konvention F meint (r70, offen), wird hier nicht entschieden; festgehalten wird nur, ob beide Lesarten dieselben
  Zahlen geben.
