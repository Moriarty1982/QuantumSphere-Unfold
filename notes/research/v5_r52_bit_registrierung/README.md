# v5-r52: Registrierung des Bits (Punkt 106, H540)

Runde mit einer Rechnung (k788, exakt in sympy + simuliert in qiskit 2.6.2, **nicht blind** —
Vorab-Kriterien P1–P4 im Skriptkopf, alle Prognosen vor dem Lauf fixiert). Eine Vorhersage mit
Vorab-Commit (**H540**, offen), am 09.12.2026, **auf Nutzer-Entscheidung registriert** (die erste
Registeränderung der Erkundungsspur; die Topologie-Spur trug bis r51 bewusst keine H-Nummer).
Register v5.9.0, v5.10.0, v5.11.0 und v5.12.0 (v5-r43) unverändert (eingefroren; H540 ist eine
Erkundungs-H-Nummer wie H539, kein Eintrag des Zenodo-Registers). Seed-Liste:
**6 Zahlen, 1 Bit, 8 strukturelle Setzungen** (gleich — das registrierte Bit ist die
Klebungs-Orientierung der Wandkette, k787 P5, kein neues Seed-Bit).

Ordner: `notes/research/op1_topologie_pruefung_2026_12_09/` (k788 mit `run/`-Ausgabe;
Wolfram-Nachhol-Liste: `notes/research/op_stelle_aufbau_2026_12_09/NACHHOL_WOLFRAM.md`).

| Teil | Punkt | Inhalt | Urteil |
|---|---|---|---|
| r52.1 | 106 (k788) | Die Registrierung scharf gestellt: **P1 (exakt)** — das End-Gate des vollen Durchgangs ist in **beiden** Familien derselbe Operator X (nicht nur bis auf globale Phase; bestätigt k785 Q2), also ist **JEDES Einzeldurchgangs-Protokoll bit-blind — auch mit π/2-Referenz-Shunt** (exakt für die V1–V6-Verteilungen aller Eingänge B+/B−/CC, mit und ohne Shunt; qiskit V7). **P2 (exakt)** — der Träger des Bits ist die **B−-Phasengeschichte** φ₋(f) = s·π·f (minimales Pfadmodell U_s(f) = \|B+⟩⟨B+\| + e^{i·s·π·f}\|B−⟩⟨B−\|, das beide Dokumentationen exakt erfüllt: U(1) = X, k778 P8; Drehsinn linear, k777); für f < 1 unterscheiden sich die Familien **ALS OPERATOREN** (B−-Phase ±i, nicht durch globale Phase ineinander überführbar). **P3** — Messvorschrift **V8** (Teildurchgang f = ½, Eingang B−, π/2-Phasenreferenz auf dem wandfreien Arm): P(wandfrei) = **(1+s)/2** — 0/1-Entscheidung (exakt hergeleitet); **ohne Referenz betragsblind** (½ beidseits, exakt — die Phasenreferenz ist notwendig und ehrlich Teil der Vorschrift); Nullmodell V9 unterscheidbar; qiskit bestätigt V7/V8/V9 exakt | Registrierung (exakt + simuliert) |
| — | **H540** | **Der Drehsinn (Klebungs-Orientierung) der Wand — das Bit der Wandkette:** die Blatt-Phase läuft **gleichsinnig** zum Umlauf (s = +1; Schließung K·L = 2π·4 + τ₀, τ₀ = −2·arctan(3/√2), β = 0,549417509080936…); die konjugierte Familie (entgegengesetzte Sektorfolge, τ₀⁻ = −τ₀, β⁻ = 0,458738627850603…, Gegensinn) ist nicht verwirklicht | **offen** (vorläufig entschieden durch das m_W-Fenster — k787 P3: β⁺ im Fenster, β⁻ für kein k; operativ durch **V8**: positionsaufgelöste Interferometrie mit Phasenreferenz, k788 P3; vorab e6f506b8 = Commit k787 mit beiden exakten Familien + der k788-Commit mit Pfadmodell, Messvorschrift und Prognosen vor jedem physikalischen Test; die Realisierbarkeit des Teildurchgangs ist Teil des experimentellen Programms — die Simulation ersetzt den physikalischen Test nicht) |

Kern:
- **Hergeleitet (exakt):** die Bit-Blindheit **jedes** Einzeldurchgangs-Protokolls (U_s(1) = X als
  Operator in beiden Familien; V1–V6 samt Shunt-Varianten identisch — P1/P1b/V7), die
  B−-Phasengeschichte als Träger des Bits mit Operator-Unterscheidung der Familien für f < 1 (P2),
  die lesende Vorschrift V8 samt der Notwendigkeit der Phasenreferenz (P3, exakt + simuliert).
- **Vorhersage (H540, offen):** der Drehsinn — zahlmäßig leer (nur das Vorzeichen s), kann nicht
  durch Einzeldurchgangs-Interferometrie gefallen werden (P1), nur durch positionsaufgelöste
  Phasenmessung mit Referenz (V8); vorläufig durch das m_W-Fenster entschieden (Bestand, k787 P3).
- **Nicht bewiesen:** die Realisierbarkeit des Teildurchgangs (Experimentprogramm); das Bit selbst
  (die Fenster-Entscheidung ist vorläufig); die Wolfram-Gegenproben zu k771–k787 und k788 stehen
  aus (Engine nicht aktiviert; Zweitimplementierungen: k775b/k776/k778/k780/k784b/k787b).

Guards unverändert; OP1–OP5, C5, C6/T2 offen. Register v5.12.0 unverändert, Seed-Liste gleich.
Keine Veröffentlichung, kein Zenodo-Schritt.
Nächste Runde: v5-r53; nächste freie Nummern ab H541, k789, Punkt 107 (gegen main und offene
Zweige prüfen).
