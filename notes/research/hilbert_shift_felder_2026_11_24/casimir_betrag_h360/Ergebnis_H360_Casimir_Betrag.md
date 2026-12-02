# Ergebnis H360 (k588): Warum zählt M mit der Casimir-Fläche statt mit der glatten?

Datum: 2026-12-02. Vorab-Notiz `Vorab_H360_Casimir_Betrag.md` (Commit e043d6bc, vor der Rechnung).
Auftrag des Autors: „dann kläre die nächste frage, wenn es geht“. Der Strang „Grund für K = 2“ (H284 bis H358) ist
abgeschlossen; H360 beginnt die Frage nach der Fläche im Zählpostulat (C2).

## Urteil: trägt teilweise

Die Casimir-Fläche ist exakt der invariante Betrag von g in der Ebene aus H288; die glatte Fläche ist eine Komponente
davon. Dass M den Betrag zählt, bleibt gesetzt: Die vorab festgelegte Kontrolle wird nicht getroffen. Teil A nicht blind,
Teile B (außer B3) und C (Einträge iii bis vi) blind.

## Ergebnis nach Teilen

**A (nicht blind, exakt; sympy, Wolfram, Matrixprobe).**
- j(j+1) = (j+½)² − (½)². Mit g_j = ½ + (j+½)·J (J² = 1) ist g_j = √(j(j+1))·J·exp(η_j J), tanh η_j = 1/(2j+1).
  Der Betrag (J-Anteil² − 1-Anteil²) ist unter allen Schüben exp(pJ) invariant und gleich j(j+1).
- Die Casimir-Fläche ist also der Betrag von g_j; die glatte Fläche j + ½ ist der J-Anteil in dem Rahmen, in dem der
  1-Anteil die Spinor-Hälfte ½ ist. Im Rahmen ohne 1-Anteil (η = 0) ist der J-Anteil die Casimir-Fläche.
- Bei Spin ½ ist g_j das g der Feldgleichung (H288): Betrag √3/2, das ist die Casimir-Fläche des Spins ½, und η = ½ ln 3,
  das ist die Wandtiefe. tanh η_k = 1/(k+1) ist der Kehrwert der Dimension der Spin-Darstellung; η_k = ½ ln((k+2)/k).

**B (blind außer B3): Wege von der glatten zur M-Fläche bei höheren Spins.**

| Weg | Fläche (c₁ = 1) | γ | β | Fenster |
|---|---|---|---|---|
| B1 eine Wand fester Tiefe ½ ln 3 für alle Spins | (2k+1)/3 | 1,816141 | 0,538338 | außerhalb |
| B2 Summe über k Qubits | k | 1,584963 | 0,475704 | außerhalb |
| B3 invarianter Betrag (Register, nicht blind) | √(k(k+2)/3) | 1,864700 | 0,549406 | im Fenster |
| B4 Spinor-Hälfte je Qubit | √((2k+1)/3) | 2,630842 | 0,670197 | außerhalb |
| B5 Rapidität additiv je Qubit | fällt gegen 0 | keine Lösung | – | – |
| Vergleich: glatt | (k+1)/2 | 2 | 0,577350 | außerhalb |

Die eine Wand des Bestands (Tiefe ½ ln 3) macht aus der glatten Fläche nur beim Spin ½ die Casimir-Fläche. Für alle Spins
zugleich braucht es den Betrag, also je Spin eine eigene Rapidität η_k.

**C (Kontrolle, vorab festgelegt): nicht getroffen.** Die Rapidität von M, ε = artanh β_sym = 0,617530, folgt aus den η_k
nicht. Blinde Einträge: arcosh(⟨A⟩/⟨F⟩) = 0,3983; arcosh(⟨A/F⟩) = 0,4541; Σ p_k k η_k = 0,6359 (+3,0 %); η₁ + ⟨η⟩ = 0,9807.
Nicht blind: ⟨η⟩ = 0,4314, artanh⟨tanh η⟩ = 0,4240. Schwelle war 10⁻³. Auch p₀ und artanh(1/γ_L) werden nicht getroffen.

**D (Einordnung).** Der Kern hat zwei reelle Dimensionen und kann keinen so(3)-Spin 1 tragen; C = (1 + J)/2 aus H288 ist
ein Projektor, „j = 0, 1“ dort ein Etikett. Die höheren Spins der Zählregel stehen nicht im Spektrum von G (dort nur ½ und
3/2). Der Bestand enthält kein Objekt g_j für j > ½; g_j ist hier gesetzt.

## Hergeleitet, gesetzt, nachträglich

- Hergeleitet (exakt): Casimir-Fläche = invarianter Betrag von ½ + (j+½)J; glatte Fläche = J-Anteil; bei Spin ½ ist das
  das g der Feldgleichung mit der Wandtiefe als Rapidität. Eine Wand fester Tiefe für alle Spins gibt β = 0,5383.
- Gesetzt: die Fortsetzung g_j auf höhere Spins (eine Spinor-Hälfte ½ je Durchstoßpunkt, J-Anteil j + ½) und dass M den
  Betrag zählt. Unverändert gesetzt: Zählpostulat C1 bis C3.
- Nachträglich: keine neuen Zahlentreffer.

## Einordnung mit H359 (nach der Vorab-Notiz eingegangen, nicht Teil des Tests)

H359 (Thread zu δ_CP, PR #603): Die Erhaltungssätze der Feldgleichung geben den fairen HC, also nach H356 die glatte
Zählung; die stromerhaltenden Gewichte (1 ± mz)/2 geben die schiefe Kette. H360 passt dazu: Die glatte Fläche gehört zum
Rahmen der Feldgleichung (mit Spinor-Hälfte), die Casimir-Fläche zum Betrag. Das ist eine Lesart beider Befunde, keine
Herleitung, und sie erklärt nicht, warum M den Betrag nimmt.

## Bilanz der Setzungen (H355, H356, H360 „trägt teilweise“; H358 widerlegt)

| Test | hergeleitet | gesetzt | wohin die offene Wahl gewandert ist |
|---|---|---|---|
| H355 | Hopf-Wert verlangt Gewicht 2 | glatte Fläche, Hopf-Wert | „warum glatt oder Casimir“ |
| H356 | glatte Regel = faire HC-Kette | Lesart Spin = Verdopplungen | dieselbe Stelle |
| H360 | Casimir = Betrag, glatt = Komponente | g_j für j > ½; M zählt den Betrag | von „warum Casimir“ zu „warum der Betrag, und woher g_j für höhere Spins“ |

Ist das Ziel selbst gesetzt? Ja: C2 ist Postulat, und β_sym im Fenster ist der Grund, es zu halten. Entsteht die Frage nur
in einer gewählten Zerlegung? Zum Teil: Die Ebene (1, J) gibt G selbst vor (H288), die Fortsetzung auf j > ½ ist gewählt.
Die stillschweigend gewählte Weggabelung liegt in D: Der Bestand hat keine höheren Spins; die Zählregel bringt sie von außen mit.

## Weggabel für den Autor

1. Höhere Spins im Bestand suchen (Empfehlung, wenn es weitergehen soll): Gibt es im Turm oder in den Kopien ein Objekt,
   das g_j = ½ + (j+½)J für j > ½ trägt (zum Beispiel k symmetrisierte Kopien wie in r67.3)? Erst dann ist „Betrag oder
   Komponente“ eine Frage an den Bestand.
2. „M zählt den Betrag“ als Postulat benennen (es ersetzt C2 durch eine Aussage über g) und die Frage ruhen lassen.
3. Anhalten.

## Grenzen

Register unverändert (Zählpostulat, β_sym), OP1 offen. Kein Vergleich mit Messwerten außer dem festen Fenster; kein φ.
Python (sympy, mpmath, numpy) und Wolfram Language stimmen überein; Wolfram ohne Warnungen. Im ersten Python-Lauf stand bei
B5 die obere Suchgrenze γ = 40 als Zahl; berichtigt zu „keine Lösung“ (siehe `k588b_out.txt`). Qiskit nicht einschlägig.

H360, k588, k588b. Nächste freie Nummern vor Vergabe gegen `main` und offene Zweige prüfen (parallel vergibt der Thread zu δ_CP).
