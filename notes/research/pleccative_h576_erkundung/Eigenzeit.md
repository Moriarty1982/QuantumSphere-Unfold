# Rückweg und Eigenzeit – 14.12.2026

Erkundung, Vorab b9e92c7c. H550, H563, H582, H590, Wandtakt.md und
Kernspeicher.md. Die flache Testuhr stammt aus
analysis/OP5_Flat_Reference_Clock_And_Signals.md, Abschnitt zur inertialen
Bewegung. Keine Zuordnung des Ringes zu einer physikalischen Weltlinie
im Bestand nachgewiesen. Die Rechnung ist bedingt.

## Berichtigung der Deutung des Nachtrags in Wandtakt.md

H550 hat s=s_K s_τ. Die Umkehr der Längskoordinate ändert beide Faktoren
und erhält s. Ein Rückweg in derselben Geometrie ist von einem Wechsel
der relativen Orientierung zu unterscheiden. Bei k=4 liefern die zwei
Zweige L₊=11.436085, L₋=13.696656 und β₊=0.549418, β₋=0.458739.
Die 392 Zellen in Wandtakt.md stimmen für 49 positive Längen jedes Zweigs.
Das war keine Umkehr auf demselben Ring. Ein wirklicher Rückweg auf dem
Plus-Ring hat dieselbe Länge wie der Hinweg. Der gerichtete Weg verschwindet
bereits bei einem Paar, ebenso die Holonomie beim exakten Rückverfolgen.
Die positive Bogenlänge von 49 Paaren beträgt 98 L₊. Kein Grund für 49.

## Geometrische und dynamische Phase

Bei gleicher positiver Zeit τ pro Weg und festem G ist die Evolution
exp(2τG) pro Paar. Bei aktiver Ersetzung des zweiten Generators durch
CGC=−G folgt die Identität. Eine reine Änderung der Basis ist keine
solche aktive Ersetzung. Für die Kodierung aus Kernspeicher.md gilt
C F_x = F_(Cx) diag(1,−1). Hin- und Rückrichtung der Bewegung legen
nicht fest, welchen Operator eine Uhr benutzt. Ein Integral einer
orientierten Verbindung kehrt beim Rückweg sein Vorzeichen um, ein
Integral einer skalaren Rate gegen positive Eigenzeit nicht.

## Bedingter Test einer flachen Uhr

In Einheiten mit Lichtgeschwindigkeit 1 setze L=L₊ als räumlichen Weg
in der Y-Testgeometrie und v=±tanh η mit η=2 artanh β. Das ist eine
Zusatzannahme zum R→M-Meridian in H582. Die Parameter der Dublettkugel
sind nicht automatisch räumliche Geschwindigkeiten. Kein Wechsel in den
Dual-Frame T. Gleicher Betrag auf beiden Strecken, keine Umkehrdauer.

    ΔY⁰=L/|v|,    Δτ=√((ΔY⁰)²−L²)=L/sinh η.

Bei β=β₊ ist L=2π/β, also Δτ=π(β⁻²−1). Als Kontrolle wurde auch die
einfache Rapidität artanh β geprüft. Die Gleichsetzung von G-Zeit und
Δτ ist eine gewählte Normierung.

| k=4, doppelte Rapidität | Ergebnis |
|---|---:|
| Δτ pro Umlauf | 7.26587048833 |
| gewünschte G-Zeit pro Kante Ω | 0.000403964120084 |
| p(B+) nach 98 Umläufen, Eingang 1 | 0.0575627550 |
| p(B+) bei 98Ω | 0.4802109281 |

Bei beiden β, beiden Rapiditäten und einem oder 98 Umläufen pro Tour
keine Gleichheit modulo 2π der G-Zeit. Die auf null Zusatzwindungen
rückwärts angepasste Rate bei k=4 und einem Umlauf pro Kante wäre
Ω/Δτ=0.00005559748426. Eine Umrechnung ist frei, solange die Uhr
nicht unabhängig kalibriert ist. Keine Widerlegung aller Eigenzeitmodelle.

## Nachtrag: nur die Differenz zur Isometrie

Mit b₀=ln(3)/2 und b=β₊ ist τ(b₀)−τ(b) bei fester Länge 0.00274676748
(6.79953 Ω). Bei mitgeführter Länge 2π/b ist sie 0.00422038602
(10.44743 Ω). Die zweite Rechnung variiert die Länge als formale
Kontrolle, nicht als weiterer erlaubter Ring. Die Abweichung ist bereits
linear: die Beträge der Zeitableitungen sind L(1+b⁻²)/2 bzw. 2π/b³,
während Ω'=2π exp(−b). Beide Zeitsteigungen übertreffen Ω' auf dem
ganzen Intervall [b₀,β₊] (L>11, b<0.55). Daher kann das bloße Abziehen
des Referenzwerts dort nur am isometrischen Nullpunkt exakt treffen.

Reproduktion: python propertime.py. SymPy exakt, mpmath 55 Stellen,
Wolfram Alpha bestätigt 7.26587048833. Keine neue Schaltung. Seed
unverändert (6 Zahlen, 1 Bit, 8 Setzungen), OP1 und Z2 offen.
Register unverändert. Kein neuer Parameter übernommen.
