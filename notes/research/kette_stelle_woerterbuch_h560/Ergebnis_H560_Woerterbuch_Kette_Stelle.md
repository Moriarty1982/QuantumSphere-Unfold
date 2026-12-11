# Ergebnis H560 (k829): Das Wörterbuch Kette ↔ Stelle gibt keine zweite Gleichung für η

**11.12.2026. Vorab-Notiz `Vorab_H560_Woerterbuch_Kette_Stelle.md` (Commit 3e5fdbee, vor der Rechnung; Teil a nicht blind, Teile b
und c blind). Skript `k829_test_h560.py`, Ausgabe `k829_out.txt` (7 von 8 Prüfungen bestanden; die achte ist das Kriterium H560b und
ist nicht erfüllt). Gegenprobe `k829b_gegenprobe.wl`, Ausgabe `k829b_out.txt` (Wolfram, Teile a und b, stimmt überein).**

**Urteil: nur umbenannt** (H560a erfüllt, kein Treffer in Teil b; zählt für η als widerlegt). Die Gleichsetzung der Spiegelstärken
macht aus der freien Kopplung ε die „Wandeinheit in Einheiten von ω_T“. Eine zweite Gleichung für η entsteht daraus nicht.

## Befunde
**Teil a (exakt, nicht blind).** Die allgemeine Zwei-Moden-Stelle D = (S/2)·1 + (Δ/2)·j + ε_s·k + ε_a·i füllt die Wandalgebra aus:
j ist die Verstimmung, k die symmetrische Kopplung (k771, alle Energien positiv), i die antisymmetrische Kopplung (H74, T-Mode
negativ). u² = Δ²/4 + ε_s² − ε_a². Die Stelle aus k771 (ε_a = 0) hat u² > 0 und kann nie eine Wand sein; eine Wand braucht die
antisymmetrische Kopplung. Die Kräuselung Ad_d(θ) dreht (Δ/2, ε_s) wie einen Vektor und lässt ε_a fest; bei θ = π wird Δ zu −Δ,
M- und T-Mode tauschen die Plätze. Die Konjugation mit k kehrt zusätzlich ε_a um und ist davon verschieden. Die Stelle mit festem
ω_T = 1 ist unter der Drehung nicht abgeschlossen (beide Frequenzen ändern sich).

**Teil b (blind).** Mit der Umrechnung „Spiegelstärke der Wand = Δ/2 (zweite Ordnung, U2) bzw. Δ/(4ω_w) (erste Ordnung, U1)“ werden
die fünf Längen der Kette (Ganghöhe π, Meridian 2π, Tiefe ½ ln 3, Ring 2π/β, Blatt 4π/β) zu Zeiten der Stelle. Die Bedingung (T_U)
aus H543, ω·T ≡ τ₀ (mod 2π), wird damit für jede Wahl zu einer Gleichung in η allein. Von den 20 vorab festgelegten Gleichungen
(fünf Längen, zwei Umrechnungen, Frequenz γ_L oder ω_w) hat **keine** eine Lösung im m_W-Fenster. Die Zufallserwartung lag bei
zusammen 0,21 Treffern. Am Kettenpunkt β₄ sind die kleinsten Abstände 0,16 rad (Meridian, U1, ω_w), 0,20 rad (Ganghöhe, U2, ω_w)
und 0,22 rad (Meridian, U2, γ_L); die Fensterbreite entspricht dort 0,05 bzw. 0,005 und 0,007 rad.

**Teil c (blind).** An den Gitterpunkten der Kette (k = 3, 4, 5, beide Drehsinne) zeichnet keine der 20 Gleichungen den Punkt
k = 4, s = +1 aus. Ein einzelner Wert unter der Toleranz liegt an einem anderen Punkt (Tiefe, U1, ω_w bei k = 5, s = −1); bei
120 Vergleichen ist das als Zufall zu erwarten und kein Befund.

**Bericht.** Am Kettenpunkt β₄: γ_L = 1,864753, ε am Deckel = Δ/2 = 1,238652, ω_w = 1,496213; die Wandeinheit als Zeit ist
0,8985/ω_T (U2) bzw. 2,4159/ω_T (U1). Die von H543 verlangten Zeiten sind 2,1572; 5,5266; 8,8961; 12,2655/ω_T.

## Lesart
- **Hergeleitet (exakt, zwei Werkzeuge):** die Zuordnung Verstimmung ↔ j, symmetrische Kopplung ↔ k, antisymmetrische Kopplung ↔ i;
  die Wand-Bedingung der allgemeinen Stelle; Blattwechsel der Kette (Ad_d(π)) ≙ Tausch von M- und T-Mode.
- **Nur umbenannt:** „Die Kette legt mit dem Deckel η und ε fest.“ Die Kette gibt β₄ (mit ihren Restannahmen), der Deckel gibt dann
  ε = 1,2387 ω_T². Das ist eine Bestimmung von ε aus η, keine Prüfung. Eine Prüfung bräuchte eine zweite, unabhängige Verbindung
  von Wandeinheit und ω_T; die einzige im Bestand benannte Form dafür, (T_U) aus H543, ist mit den Längen der Kette nicht erfüllt.
- **Gesetzt bleibt:** die Gleichsetzung der Spiegelstärken selbst, das negative Energie-Vorzeichen der T-Mode, ε, und alle
  Restannahmen der Wandkette.
- **Nachträglich (kein Befund):** Die Stelle des Bestands (k771 ff., symmetrische Kopplung) liegt mit u² > 0 ganz auf der
  Spiegel-Seite der Wandalgebra. Das erklärt, warum k771–k775 kein ausgezeichnetes η fanden: In dieser Klasse gibt es keinen Rand.

## Bilanz
- **Seed-Liste:** Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen); `Seed_Liste.md` nicht geändert. Register v5.13.0 unverändert.
- **H543:** bleibt offen. (T_U) ist jetzt auch mit umgerechneten Wandlängen geprüft und nicht getroffen (20 Vergleiche).
- **Stand η nach H559 und H560:** Deckel und Wand sind ein Objekt (H559), die drei Erzeuger der Wandalgebra haben in der Stelle
  eine Bedeutung (H560). Es fehlt weiter genau eine Zahl: ε, gleichbedeutend mit dem Verhältnis von Wandeinheit und ω_T.
  Im Aufbau aus Kette und Stelle gibt es keinen weiteren ungeprüften Kandidaten dafür.
- OP1 bis OP5 offen. Nächste freie Nummern: H561, k830, Runde v5-r81 (H558, H559, H560 noch in keiner Runde), Punkt 132.

## Kontrollen und Grenzen
Frame und Versatz: Stelle in Einheiten ω_T = 1, Kette in Wandeinheiten, verbunden nur durch die gesetzte Gleichsetzung der
Spiegelstärken; das Fenster war Vergleich. Grenzen: nur die fünf Längen, zwei Umrechnungen und zwei Frequenzen der Vorab-Notiz,
nichts nachgeschoben; Fenster (0,54907; 0,54978) aus k793; F ist in allen 20 Fällen im Fenster monoton (geprüft), also ist das
Kriterium „ein Vielfaches von 2π zwischen den Randwerten“ vollständig. Die Wolfram-Gegenprobe deckt die Teile a und b ab.
