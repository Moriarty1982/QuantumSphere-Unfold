---
test: H621
blind: partial
not_blind: [Teil a stand analytisch fest (H288 und Handprüfung auf dem I9-Raum vor der Vorab-Notiz), Lauf mit Wortlänge 4 und Nachtrag k898c nachträglich ohne Vorab-Kriterium]
---
# Ergebnis H621: Der Schub um die halbe Wandtiefe erzeugt am Wandkontakt keine 60°; die Tiefe wirkt auf das Gewicht Kern gegen Schale, der Kopienschritt dreht das Paar

**22.12.2026. Vorab-Notiz `Vorab_H621_Wandtiefe_als_Winkel.md` (Commit ace167e, vor der Rechnung). Skript `k898_test_h621.py`,
Ausgabe `k898_out.txt`; Gegenprobe `k898b_gegenprobe.wl`, Ausgabe `k898b_out.txt`; nachträglich Wortlänge 4 (`k898c_out_len4.txt`) und
Winkelspektrum `k898c_nachtrag_winkelspektrum.py`, Ausgabe `k898c_out.txt`.
Status: H621a erfüllt (nicht blind), H621b1 nicht erfüllt, H621b2 nicht erfüllt, H621c nicht erfüllt.**

Urteil: widerlegt (nach Wortlaut der Vorab-Regel, Teil b1 nicht erfüllt).

## Kontrollen

- Python 6 PASS, 2 FAIL. Die zwei FAIL sind die Kriterien b1 und b2 (0 Treffer), keine Rundungsschwellen.
- Wolfram-Gegenprobe (`k898b_out.txt`): Teil a exakt bestätigt. Die unabhängige Zählung bis Wortlänge 2 (nicht 3) stimmt mit Python
  (`k898_out_len2.txt`) überein: 75 Alternativen ohne und 77 mit H, H′, je 0 Treffer bei 60° und 16 bei 45° (`vergleich.json`).
- Kontrollen c ∈ {√2, 2, √5, 3}: kein 60°-Treffer in irgendeinem Lauf.
- **Mangel der Vorab-Notiz (Positivkontrolle):** Die Zählung bei arctan c sollte zeigen, dass die Methode die Zahl des neuen Buchstabens
  findet. Sie trifft bei c = 2 (18) und c = 3 (10), aber die Winkel arctan 2 und arctan 3 gibt es schon unter den Bausteinen des
  Bestands ohne H (Nachtrag k898c). Die Positivkontrolle sagt deshalb nichts aus. Für √2, √3 und √5 gibt es 0 Treffer bei arctan c.
- Frame: nur der reelle H512-Modenraum, keine Übertragung nach M; eine Übertragung kommt nicht vor und kann das Urteil nicht ändern.
- Krypto-/Zufallscheck: nicht gelaufen (kein Zahlentreffer). Qiskit nicht eingesetzt (keine Schaltung).

## Ergebnis

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| a (nicht blind) | G = O·(3Z + Q)/2 mit O = −L(Z − Q) orthogonal; \|G\| = (√3/2)·exp(dJ), d = ½ ln 3; H = √3Z + Q erfüllt H² = 2\|G\| und H = 3^{1/4}·exp((d/2)J); tanh d = ½, sech d = √3/2; H bildet (e₀ + e₂)/√2 auf den Strahl mit Überlappungen √3/2 (Kern) und ½ (Schale) ab | alle Gleichungen exakt | erfüllt |
| b1 (blind) | 399 Alternativen bis Länge 3 (357 ohne H); 60°-Treffer: 0, davon mit Wand und H: 0; Kontrollen: 0 | mindestens ein 60°-Treffer mit Wand und H, keiner in den Kontrollen | **nicht erfüllt** |
| b2 (blind) | kein U-freies Wort mit H wirkt auf dem Paar als Drehung um 60° oder 120° (0 Treffer gegen das leere Wort) | mindestens ein Wort | nicht erfüllt |
| c (blind) | keine Bestandsstelle führt √\|G\| oder einen Schub um d/2 auf den Moden; nächste Stellen: H288 (½ ln 3 ist die Rapidität von g = ½ + J, „Spinor-Hälfte“ meint dort das Gewicht ½ von links), H296 C1 (das Spinorverhältnis sinh(ζ/2) einer Ladung im Nullfeld ist gleich der Tiefe, eine andere Rapidität ζ), H582 (Gudermann-Beziehung für die Rapidität 2ε der Frame-Kugel) | eine Fundstelle | nicht erfüllt |

## Warum es scheitert

Der Schub längs J = Z − Q ändert nur das Gewicht zwischen Kern (e₀, e₈) und Schale. Das sind Zeilen des Bildes W E₀. Der Kopienschritt
dreht dagegen das Paar (f, l), also die Spalten. Zwei Alternativen, die sich um eine Drehung des Paars unterscheiden, haben dasselbe
Zeilengewicht, und die Zahl c des Schubs kürzt sich aus dem Drehwinkel heraus.

Der Nachtrag k898c zeigt das direkt (nachträglich, numerisch bis Wortlänge 4, nicht bewiesen): die Menge aller Drehwinkel zwischen
Alternativen ist für c = √3, √2, 2, √5 und 3 dieselbe wie ohne H, nämlich |tan θ| ∈ {1/7, 2/13, 9/28, 1/3, 1/2, 17/24, 11/15, 3/4, 1,
4/3, 15/11, 2, 3, 28/9, 13/2, 7} und 90°. Nur die Anzahl der Paare wächst (zum Beispiel bei tan θ = 1 von 712 auf 776). Kein Winkel
hängt von c ab.

## Lesart

- **Hergeleitet (exakt):** Teil a. Der Betrag des Uhr-Erzeugers ist auf dem I9-Raum ein Schub um die Tiefe ½ ln 3 längs J = Z − Q
  (wie H288 für G auf den Sedenionen), und seine Wurzel H ist der Schub um die halbe Tiefe. H trägt √3.
- **Befund der Suche (blind):** H bringt √3 nicht in den Winkel zwischen zwei Messalternativen des Paars, weder am Wandkontakt noch
  sonst. Bis Wortlänge 3 (nachträglich 4: 2377 Alternativen, 0 Treffer) gibt es keine 60°.
- **Nachträglich (k898c, kein Befund der Vorab-Regel):** Die Winkel zwischen Alternativen hängen von c gar nicht ab. Die Tiefe und der
  Kopienschritt wirken in zwei verschiedenen Richtungen (Gewicht Kern gegen Schale, Drehung im Paar).
- **Gesetzt bleibt:** die Lesart „Tiefe als Winkel“ (cos θ = tanh d). Sie braucht eine Abbildung, die ein Gewichtsverhältnis in einen
  Drehwinkel des Paars verwandelt. Unter den 16 Bausteinen und H gibt es sie bis Wortlänge 4 nicht. Gesetzt sind auch der Buchstabe H,
  das Paar (f, l) und der Suchrahmen aus k894.
- **Nur umbenannt:** nichts.
- **Seed-Liste:** gleich geblieben (6 Zahlen, 1 Bit, 8 Setzungen). Register v5.16.0 unverändert. OP1 bis OP5 offen. Die Restannahme
  „Tiefe ½ ln 3“ der Wandkette ist nicht berührt.
- **Mögliche nächste Fragen (nicht gerechnet):** (i) Die Zählregel bei j = ½ (Casimir-Fläche √3/2) als Quelle der 60° (V2 aus k894).
  (ii) Der Flussabschnitt 2π/3 an der Wand (V3 aus k894). (iii) Gibt es im Bestand einen Baustein, der Kern-Gewicht in Paar-Drehung
  verwandelt (der Wandkontakt A± bildet in den Kern ab; die Rückabbildung in das Paar ist in N±, X±∓ schon enthalten und leistet es nicht)?

## Grenzen

- Wortlänge ≤ 3 im Urteil, 4 nachträglich. Ein Buchstabenpaar H, H′, ein Paar (f, l). Kein exakter Ausschluss für alle Längen.
- Die Unabhängigkeit der Winkel von c ist numerisch gefunden (Toleranz 10⁻⁹, fünf Werte von c), nicht bewiesen.
- Die Positivkontrolle der Vorab-Notiz war untauglich (siehe oben). Künftig einen Kontrollwinkel wählen, den es ohne den neuen
  Buchstaben nachweislich nicht gibt.

## Dateien

`Vorab_H621_Wandtiefe_als_Winkel.md`, `k898_test_h621.py`, `k898_out.txt`, `k898b_gegenprobe.wl`, `k898b_out.txt`,
`k898c_out_len4.txt`, `k898c_nachtrag_winkelspektrum.py`, `k898c_out.txt`, `vergleich.json`, `qam/`.
