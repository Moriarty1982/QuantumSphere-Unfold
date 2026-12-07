# Vorab-Notiz H521: Zählregeln als Frames mit senkrechten Boosts. Hat der Bestand dafür einen Träger?

**07.12.2026, vor der Rechnung festgeschrieben.** Auftrag: Marc wählt auf der Karte nach H520 „Mehrere Raumrichtungen prüfen“ (07.12.2026, 01:32 UTC).
Nummern gegen `origin/main` und offene Zweige geprüft: H521 und k752 frei (H519/k750 parallel, H520/k751 gemergt in PR #833).
Hauptrechnung `k752_senkrechte_boosts.py` (Python), Ausgabe `k752_out.txt`; Gegenprobe `k752b_gegenprobe.wl` (Wolfram), Ausgabe `k752b_out.txt`.
Werkzeugwahl: Teil A ist exakte Feldalgebra (Wolfram symbolisch, Python numerisch an Feldtensoren); Teil B sind Nullstellen von Zustandssummen und ein
Abgleich von Verhältnissen (Python, Wolfram als Kontrolle der Katalogwerte). Qiskit ist nicht geeignet (keine Schaltung).

**Blindheit:** Teil A ist **nicht blind**: Beim Entwurf stand auf Papier, dass die Kugel der Feldzustände nur Lorentz-Invarianten und den Anteil der
strömenden Energie kennt. Teil B ist **teilweise nicht blind**: Aus H518 ist bekannt, dass kein Katalogpaar das Verhältnis cosh η_sym = 1,1968 hat; beim
Entwurf im Kopf überschlagen und gesehen wurde außerdem E2/S1 ≈ 1,3654 gegen √γ_L = 1,3655. Die übrigen Abgleiche sind blind.

## Hintergrund
H520 (PR #833): Sollen n Zählregeln n Frames sein und jedes Verhältnis γ_i/γ_j der Lorentz-Faktor der Relativbewegung (Aussage (L)), braucht es n − 1
Raumrichtungen mit paarweise senkrechten aufeinanderfolgenden Boosts; in 3 + 1 Dimensionen höchstens vier Regeln. Offen blieb, ob der Bestand dafür einen
Träger hat.

## Vorwissen geprüft
- r70 (`wiki/Forschungsstand.md`, „Die Kugel der Feldzustände“): b_S = (|E|² − |B|²)/(2u), b_C = E·B/u, b_3 = |E × B|/u, b_S² + b_C² + b_3² = 1. Ein Schub η
  quer zum Feld führt den Zustand E = B (R) auf b_C = sech 2η, b_3 = tanh 2η. Die Frames liegen auf diesem Meridian; „Frame = Höhe“.
- H285: Auf der Höhenlinie (t = 0, β, 1, 1/β für R, M, P, T) wirken Schub, Dualitätsdrehung und Dehnung als Möbius-Gruppen mit den Kommutatoren der
  Wandalgebra (eine Drehung, zwei Spiegel). Die Linie ist eindimensional.
- H296/H297: R reines Feld, M sieht |B|/|E| = β_sym, γ_L = u_M/u_R (Verhältnis der Energiedichten); R und M sind ein Zustand und zwei Beobachter; die Achse
  (b_S oder b_C) ist Konvention, keine Zahl ändert sich.
- H121: J_B ist ein Automorphismus der Lorentz-Algebra (hält L_x, K_x fest, tauscht quer dazu Drehungen und Boosts). Drei Boost-Erzeuger sind also da.
- H518: Katalog, Verhältnisse 1,055 bis 1,789; V2 (r = cosh η ab R) trifft nicht; Register von R zählt 1 je Spin (op1_entropy_count).
- `op1_i1_string_endpoints_2026_11_15/`: Kramers-Regel (halbzahlige Spins, Gewicht 2) γ = 0,189138.
- H520: Satz, Doppler- und Ruhesystem-Gesetz, Boost der Punktierung.
- Stichworte „senkrechte Boosts“, „Wigner-Drehung“, „zwei Boost-Richtungen“ kommen in den Notizen zu OP1 und zu H275–H297 nicht vor. Zurückgestellte
  Ideen I1–I6: kein Auslöser berührt.

## Aufbau
**Teil A (Träger, exakt).** Feld des Ruheframes R: E ∥ B entlang z mit |E| = |B| (b_C = 1). Beobachter mit beliebiger Geschwindigkeit, insbesondere
Boost a entlang x, Boost b entlang y, beide nacheinander, und Boost entlang z. Zu bestimmen: (b_S, b_C, b_3) und u/u_R.
Erwartung: (A1) b_S bleibt 0 für jeden Boost; die Bahn von R unter der ganzen Lorentz-Gruppe ist der eine Meridian. (A2) Die Höhe hängt nur vom
Lorentz-Faktor Γ der Bewegung quer zum Feld ab: u/u_R = 1/b_C = 2Γ² − 1 (= cosh 2η für einen Schub). Ein Boost längs des Feldes ändert nichts.
(A3) Zwei senkrechte Schübe a (x) und b (y) geben Γ = cosh a · cosh b, also wieder einen Punkt derselben Linie. (A4) Die Frames M_x (Schub η entlang x)
und M_y (Schub η entlang y) haben gegeneinander den Lorentz-Faktor cosh² η ≠ 1, liegen aber auf derselben Höhe und sind nach „Frame = Höhe“ derselbe
Frame. Dann kann (L) für dieses Paar nicht gelten (gleiche Zählung, Verhältnis 1).

**Teil B (Zahlen).** Katalog K von elf Zählregeln (unterscheidbare Durchstoßpunkte): die sieben aus H520 (ABCK, S1, S2, S3, E1, E2, E3) sowie mit
Gewicht 2 die halbzahligen Spins (Kramers) und die ganzzahligen Spins, je mit Fläche √(j(j+1)) und j + ½. Toleranz für Verhältnisse: relativ 8,5·10⁻⁴
(entspricht dem Fenster der W-Masse |Δβ| ≤ 3,5·10⁻⁴ über γ_L = cosh 2η).
- B1 (Stufen mit der Rapidität des Bestands): n senkrechte Schübe η_sym, n = 1, 2, 3, geben Γ_n = cosh^n η_sym. Zwei Gesetze: γ ∝ Γ (Stufen 1,19681; 1,43235;
  1,71423) und γ ∝ u = 2Γ² − 1 (Stufen 1,86470; 3,10326; 4,87728; die Lesart des Bestands, γ_L = u_M/u_R). Gesucht: eine Basisregel X₀ in K und mindestens
  **zwei** weitere Regeln in K auf verschiedenen Stufen desselben Gesetzes.
- B2 (gleiche senkrechte Schritte zwischen ABCK und DL): m = 2 oder 3 gleiche Schritte, Zwischenwerte γ_ABCK · γ_L^{i/m}. Gesucht: Regeln in K auf **allen**
  Zwischenwerten.
- B3 (nicht blind, nur Bericht): Paare in K mit Verhältnis √γ_L, ∛γ_L, cosh η_sym, cosh² η_sym; dazu die Zufallserwartung (Zahl der Paare × Zahl der Ziele ×
  Fensterbreite / Bereich der Logarithmen der Verhältnisse).

## Hypothese und Kriterien
**H521:** Der Bestand trägt mehrere senkrechte Boost-Richtungen so, dass mindestens drei Zählregeln als Frames mit (L) für alle Paare bestehen.
- **K1 (Träger):** erfüllt, wenn es im Bestand zwei Frames gibt, die durch senkrechte Schübe aus einem dritten entstehen und die der Bestand unterscheidet
  (verschiedene Punkte der Kugel). Nicht erfüllt, wenn A1 bis A4 gelten (Reste ≤ 10⁻¹² numerisch, symbolisch null).
- **K2 (Zahlen):** erfüllt, wenn B1 oder B2 eine vollständige Kette in K findet. Ein einzelnes Paar zählt nicht (H520, Punkt 1).
- **Kontrolle:** γ_ABCK, γ_DL, Kramers 0,189138 auf 10⁻⁶; b_S² + b_C² + b_3² = 1 auf 10⁻¹²; ein Schub η_sym gibt b_C = 1/γ_L.

**Urteil, vorab festgelegt:** **trägt** bei K1 und K2; **trägt teilweise** bei genau einem; **widerlegt** bei keinem. Was bei „widerlegt“ als hergeleiteter
Nebenbefund bleibt (A2, A3: der Frame-Punkt ist der Lorentz-Faktor gegen R, senkrechte Schübe multiplizieren ihn), wird als solcher genannt und nicht als
Stütze von (L) gezählt.

## Seed-Liste
Betroffen: Z1 und S2. Der Test kann **keinen Eintrag senken** (auch bei „trägt“ blieben die Zählregeln und ihre Zuordnung gesetzt). Erwartung: Zahl gleich
(6 Zahlen, 1 Bit, 8 Setzungen).

## Folge, vorab festgelegt
Kein Einfluss auf das Register v5.11.0; OP1 bleibt offen. Bei „widerlegt“ keine weitere Suche nach Katalog-Erweiterungen ohne neue Vorab-Notiz.
