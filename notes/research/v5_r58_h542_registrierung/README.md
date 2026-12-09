# v5-r58: Registrierung des zweiten Bits (Punkt 112, H542)

Runde mit einer Rechnung (k794, exakt in sympy + simuliert in qiskit 2.6.2, **nicht blind** —
Vorab-Kriterien P0–P5 im Skriptkopf, alle Prognosen vor dem Lauf fixiert). Ein Vorschlag mit
Vorab-Commit (**H542**, offen), am 10.12.2026, **auf Nutzer-Entscheidung registriert** (die
zweite Registeränderung der Erkundungsspur nach H540/v5-r52; das Geschwister-Bit der
Meridian-Windung). Register v5.9.0, v5.10.0, v5.11.0 und v5.12.0 (v5-r43) unverändert
(eingefroren; H542 ist eine Erkundungs-H-Nummer wie H540, kein Eintrag des Zenodo-Registers).
Seed-Liste: **6 Zahlen, 1 Bit, 8 strukturelle Setzungen** (gleich — das registrierte Bit ist
die Crimp-Windungszahl der Wandkette, k794 P4, kein neues Seed-Bit).

Ordner: `notes/research/op1_topologie_pruefung_2026_12_09/` (k794 mit `run/`-Ausgabe;
Wolfram-Nachhol-Liste: `notes/research/op_stelle_aufbau_2026_12_09/NACHHOL_WOLFRAM.md`).

| Teil | Punkt | Inhalt | Urteil |
|---|---|---|---|
| r58.1 | 112 (k794) | Die Registrierung scharf gestellt: **P1 (exakt)** — alle 6 dokumentierten Wandrelationen (k785 Θ = K_perp·2πr + π; k581/K·L; k784/k793 β; k782 Blatt-Gitter; k781 Lichtlinien-Bilanz; k778/k788 B±-Monodromie) enthalten K_perp nur als K_perp·2πr ≡ 0 (mod 2π) — Kernidentität e^{2πiz} = 1; Konsistenz U_z(1) = diag(1, −1) für ALLE z (die Monodromie, k778 P8), in der CC/AA-Basis = X — die Windung ist in **jedem** Voll-Loop-Observable unsichtbar. **P2 (exakt)** — der Träger ist die **B−-Phasengeschichte des Halb-Meridians** (minimales Pfadmodell U_z(f) = \|B+⟩⟨B+\| + e^{i(π + 2πz)f}\|B−⟩⟨B−\|, das beide Dokumentationen exakt erfüllt: U(1) = diag(1, −1), k778 P8; kontinuierliche Crimp-Akkumulation mit der Rate K_perp = z bei r = 1); für f = ½ unterscheiden sich die Richtungen **ALS OPERATOREN** (U_1(½) = diag(1, −i) vs. U_2(½) = diag(1, +i); Globalphasen-Test: λ = 1 aus der ersten Komponente, −i ≠ +i). **P3** — Messvorschrift **V10** (die Meridian-V8: Teildurchgang f = ½, Eingang B−, π/2-Phasenreferenz auf dem wandfreien Arm): P(konstruktiver Port) = **(1 + (−1)^z)/2** — 0/1-Entscheidung (K_perp = 1 → P = 0; K_perp = 2 → P = 1; exakt hergeleitet); **ohne Referenz betragsblind** (½ beidseits, exakt — die Phasenreferenz ist notwendig und ehrlich Teil der Vorschrift); Kreuzcheck V8 (Ring, k788): P = (1+s)/2 reproduziert; qiskit bestätigt (exakte Zustandsvektoren; Simulations-Fallstricke dokumentiert: globale Phase beim control() skalaren Gates verworfen → Referenz als Pfad-p-Gate; Bitstrings little-endian q1q0). **P4** — H540 (s) und z sind **Geschwister**: beide zahlenmäßig leer in Voll-Loops (sπ ≡ π; 2πz ≡ 0), beide Träger = B−-Phasengeschichten der Teildurchgänge, beide positionsaufgelöste Interferometrie mit Phasenreferenz (V8/V10 — dieselbe Messklasse) | Registrierung (exakt + simuliert) |
| — | **H542** | **Die Meridian-Windung (Crimp-Windungszahl) — das zweite Bit der Wandkette:** die ganzzahlige Windung des Crimp um die Meridian-Achse, z = K_perp ∈ {1, 2} (Rate K = 2 nach k793, Gittertiefe r = 1 nach k785/k790 → z = K_perp; z-Minimalität, k793 P3); zahlmäßig leer in allen Voll-Loops (2πz ≡ 0), im Halb-Meridian-Teildurchgang als Operatordifferenz sichtbar (diag(1, −i) vs. diag(1, +i), nicht globalphasen-äquivalent) | **offen** (die Richtung z = 1 vs. z = 2 ist nicht entschieden; operativ durch **V10**: positionsaufgelöste Interferometrie mit Phasenreferenz, k794 P3; vorab 91467c1f = Commit k794 mit Pfadmodell, Messvorschrift, Prognosen vor dem Lauf und qiskit-Simulation; die Realisierbarkeit des Halb-Meridian-Teildurchgangs ist Teil des experimentellen Programms — die Simulation ersetzt den physikalischen Test nicht; Wolfram-Gegenprobe steht aus) |

Kern:
- **Hergeleitet (exakt):** die Voll-Loop-Blindheit aller dokumentierten Relationen (P1), das
  Halb-Meridian-Pfadmodell mit Operator-Unterscheidung der Richtungen für f = ½ (P2), die
  lesende Vorschrift V10 samt der Notwendigkeit der Phasenreferenz (P3, exakt + simuliert),
  die Geschwister-Struktur mit H540 (P4).
- **Vorhersage (H542, offen):** die Meridian-Windung — zahlmäßig leer (2πz ≡ 0 mod 2π), kann
  nicht durch Voll-Loop-Observablen gefallen werden (P1), nur durch positionsaufgelöste
  Phasenmessung mit Referenz (V10); die Richtung (z = 1 oder 2) ist offen.
- **Nicht bewiesen:** die Realisierbarkeit des Halb-Meridian-Teildurchgangs (Experiment-
  programm); das Pfadmodell ist der minimale Ansatz (wie k788 P2); die Wolfram-Gegenproben
  zu k771–k794 stehen aus (Engine nicht aktiviert).

Guards unverändert; OP1–OP5, C5, C6/T2 offen. Register v5.12.0 unverändert, Seed-Liste gleich.
Keine Veröffentlichung, kein Zenodo-Schritt.
Nächste Runde: v5-r59; nächste freie Nummern ab H543, k795, Punkt 113 (gegen main und offene
Zweige prüfen).
