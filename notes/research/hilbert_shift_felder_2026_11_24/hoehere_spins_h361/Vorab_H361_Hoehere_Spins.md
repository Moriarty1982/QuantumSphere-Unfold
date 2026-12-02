# Vorab-Notiz H361: Trägt der Bestand die höheren Spins der Zählregel (Turm, Kopien)?

Datum: 2026-12-02. Nummern: H361, k589 (gegen `main`, offene PRs und Zweige geprüft; mit dem Thread zu δ_CP abgestimmt).
Auftrag des Autors nach H360: „erst den turm suchen“.

## Frage

Das Zählpostulat (r67.P, Seed-Liste S2) summiert über alle Spins j = ½, 1, 3/2, … mit Gewicht 2 und Casimir-Fläche. H360:
Das Spektrum von G hat nur |G| = ½ und 3/2; das „j“ aus H288 ist ein Etikett. Gibt es im Bestand (Wandalgebren des Turms,
Derivationen, Kopien) eine Drehgruppe so(3), unter der höhere Spins wirklich auftreten, und reicht ihr Spin-Inhalt für die
Zählregel?

## Seed-Liste

Betroffen: **S2** (Zählregel: Gewicht 2 je Spin, Casimir-Fläche) und über sie **Z1** (β_sym). Der Test könnte S2 nur dann
senken, wenn der Bestand die Spin-Leiter mit Casimir-Fläche selbst liefert und die Zählung im Fenster liegt (Urteil „trägt“).
Sonst bleibt die Zahl der Einträge gleich.

## Vorwissen geprüft

- k253 (Wiki Forschungsstand, „Erzeugungsregel für den Hilbert-Shift-Turm“): dim Der(A_n) = 0, 0, 3, 14, 14, 14;
  HS(2) = SU(2), HS(3) = g₂ mit Stabilisator su(3); ab HS(4) nichts Neues. k254: endlicher Teil S₃.
- H128 (Wiki): Der H₃(𝕊) = g₂ ⊕ su(3).
- H237, H241, H247 (Feldgleichungs-Bausteine): drei G₂-Kopien, ℤ₃, Spinor-Lift; G = −½L(e₈) − R(e₈).
- H288 (`eingabe_halb_h288/`, k505): Verflechtung [G, L(eᵢ)] = L(eᵢ′); Spektrum von G ±3/2 einfach, ±½ (n/2 − 1)-fach in
  allen nicht assoziativen Mustern; Wandprodukt `LR(gs)`.
- r67.3: Spin j als 2j symmetrisierte Qubits (Lesart C aus r66), nicht aus dem Turm hergeleitet.
- H356: Lesart „Spin = Zahl der Verdopplungen“ (gesetzt). H360: g_j für j > ½ gesetzt.
- Literatur (nicht blind): so(3) ⊂ g₂ hat vier Klassen mit Zerlegung der 7 in (7), (3,3,1), (3,2,2), (2,2,1,1,1); größter
  Spin 3 (Hauptklasse).
- Kein früherer Test sucht eine so(3) durch G oder zählt den Spin-Inhalt des Bestands gegen die Zählregel.

## Teile und Kriterien (vor der Rechnung festgelegt)

**Teil A (blind): so(3) durch G in der Multiplikationsalgebra.** Für die Sedenionen (Standardmuster) und die Muster aus
k505 in Dimension 8 und 16: Gibt es x, sodass {G, A, B} mit A aus span{L(x), R(x)} und B = [G, A] eine so(3) schließt
([A, B] ∝ G, [G, B] ∝ A; Rest ≤ 10⁻⁹)? Wenn ja: Spin-Inhalt aus dem Casimir. Vermutung vor der Rechnung (aus dem Spektrum
von G): ein Spin 3/2 und sonst Spin ½; ob die so(3) existiert, ist offen.

**Teil B (teils nicht blind): so(3) in den Derivationen.** Der(𝕆) = g₂ numerisch aufbauen; für die Hauptklasse und die
Klasse der Quaternion-Unteralgebra (so(4) ⊂ g₂) den Spin-Inhalt auf Im 𝕆 bestimmen; dim Der(𝕊) und größter Spin dort.
Erwartet (Literatur): größter Spin 3.

**Teil C (blind): Bit-Spin des Turms.** A_n hat die Basis e_b, b ∈ {0,1}ⁿ. Die Operatoren L(ℓ_i) der n Verdopplungs-
einheiten: Antikommutieren sie (Clifford) für n = 2 … 5? Spin-Inhalt der so(3) aus ½L(ℓ₁)L(ℓ₂), ½L(ℓ₂)L(ℓ₃), ½L(ℓ₃)L(ℓ₁)
(n ≥ 3). Liegt der symmetrische Bit-Spin J_x = ½ Σ X_i (X_i = Bit i kippen, ohne Vorzeichen) in span{L(x), R(x)} oder in
der von L, R erzeugten Lie-Algebra bis zur ersten Kommutatorstufe (Rest der Projektion)? Wenn ja, trägt A_n den Spin n/2.

**Teil D (blind): Zählung mit dem gefundenen Spin-Inhalt.** Zählregel (Gewicht 2, Casimir-Fläche, c₁ = 1) mit endlichem
Spin-Inhalt, β gegen das Fenster [0,549074; 0,549784]: (D1) {½, 3/2}; (D2) {½, 1}; (D3) {½, 1, 3/2, 2, 5/2, 3}; (D4) nur
ganze Spins bis 3 mit c normiert auf j = 1; (D5) alle Spins bis zum größten in A–C gefundenen. Überschlag vor der Rechnung
(offengelegt): D1 etwa 0,40; D3 knapp unter dem Register, vermutlich außerhalb.

## Kriterien und Urteil

- K1: Der Bestand enthält eine so(3) mit Spin > ½ (A, B oder C).
- K2: Ein Spin-Inhalt des Bestands gibt β im Fenster (D), ohne dass Spins von außen dazugenommen werden.
- trägt: K1 und K2. trägt teilweise: nur K1. widerlegt: weder noch.

Erwartung: trägt teilweise (höhere Spins bis 3 vorhanden, keine vollständige Leiter). Register bleibt Zählpostulat, OP1 offen.

## Werkzeugwahl

Python (numpy, scipy, mpmath) für die Algebren und Nullräume; Wolfram Language als Gegenprobe für Teil D und, soweit in
60 s machbar, für die so(3)-Relationen in Dimension 8/16 exakt. Qiskit nicht einschlägig (keine Schaltung).
