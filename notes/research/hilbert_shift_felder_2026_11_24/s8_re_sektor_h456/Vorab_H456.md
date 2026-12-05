# Vorab H456 · Legt der Bestand die S8-Lesart und die Kopien-Zählung im Re-Sektor fest (und damit t, Bit B4)?

Datum 05.12.2026, vor der Rechnung festgeschrieben. Rechnung k686 (Python), Gegenprobe k686b (Wolfram). Ordner `s8_re_sektor_h456/`.
Auftrag des Autors (Karte nach H455: „S8 im Re-Sektor prüfen (H456)“).

## Frage
H455: Kein Sektor-Transport legt t fest; jeder zulässige erhält t. t hängt an zwei Lesarten im Re-Sektor:
(i) S8-Vorzeichen als fester Wert (wie im Im-Sektor, −1) oder als eigene Ablesung der Re-Kopie 0 (H325/H427-Regel im Re-Sektor);
(ii) Generation auf F′ nach Kopien-Index oder nach Massenrang (leichteste Re-Generation).
Tabelle H455: (Index, S8-Im) t = 0; (Index, S8-R) t = 2; (Rang, S8-R) t ∈ {0, 2}; (Rang, S8-Im) keine Klasse.
**Hypothese:** Der Bestand entscheidet beide Lesarten ohne neue Wahl:
- (i) S8 ist das ℂ-lineare Wörterbuch (H295, H342): ein einziges i für beide Sektoren, mit S6 i = sign(c)·R(e₈). Das S8-Vorzeichen ist dann eine Aussage über i, nicht über den Sektor; geprüft wird, welche der beiden Lesarten aus „ein i, Ablesung nach H325 relativ zu I = sign(c)·R(e₈)“ im Re-Sektor folgt.
- (ii) Die Zählung folgt aus H174/H300 (Elektron = T-Eigenwert-1-Richtung) und H357 (Ordnung der Neutrinomassen hergeleitet): geprüft wird, ob H174 im Im-Sektor nach Index oder nach Rang liest und ob dieselbe Regel im Re-Sektor (mit der Ordnung aus H357) gilt.

## Teile
- A: S8-Vorzeichen im Re-Sektor aus der H325-Ablesung mit dem einen i (S8 + S6), für alle t und beide Reihenfolgen; Vergleich mit den Lesarten S8-Im und S8-R aus H453/H455 (welche ist die Folge, welche eine Zusatzwahl?).
- B: Zählregel: Lesart von H174/H300 im Im-Sektor (Index oder Rang, exakt an der Kette prüfen); Übertragung auf den Re-Sektor mit der Massenordnung aus H357.
- C: Zulässige t unter A + B, **ohne** Z01, ohne Datenfenster und ohne s_b (s_b = +1 kommt aus der B2-Herleitung, die an t = 0 hängt; Zirkel vermeiden). Bleiben mehrere t, prüfen, ob Prüfgleichung (H449/H452), Bahn (H430) oder S3 eines ausschließt.
- D: Kontrolle: H455-Tabelle reproduzieren.

## Kriterien
- K1: Die S8-Lesart im Re-Sektor folgt aus S8 + S6 + H325-Regel ohne zusätzliche Wahl (genau eine Lesart ist Folge).
- K2: Die Zählregel (Index oder Rang) folgt aus H174/H300 + H357 ohne zusätzliche Wahl.
- K3: Unter K1 + K2 ist t eindeutig (ohne Z01, Daten, s_b).
- K4: Das eindeutige t ist t = 0.

## Urteilsregel
- trägt: K1–K4 erfüllt ⇒ Vorschlag, B4 zu streichen (Seed-Liste 6 Zahlen, 0 Bits, 9 Setzungen); Entscheidung beim Autor.
- trägt teilweise: K1 und K2 erfüllt, K3 nicht (t-Menge verkleinert, aber nicht eindeutig) ⇒ B4 bleibt, Zahl der Möglichkeiten vermerken.
- widerlegt: K1 oder K2 nicht erfüllt ⇒ B4 bleibt.
- Sonderfall: K1–K3 erfüllt, aber t ≠ 0 ⇒ Spannung zwischen Bestand und gemessener Lage (Z01); als Befund an den Autor, nicht nachjustieren.
Seed-Eintrag, den der Test senken könnte: B4.

## Vorwissen geprüft
H455 (`t_null_sektor_transport_h455/`, Tabelle Lesarten), H453 (`klasse_j_ohne_z5_h453/`, Variante Ca, S8-Im/S8-R), H454 (`z5_zuordnung_h454/`), H430 (`versatz_woerterbuch_h430/`: S8-Vorzeichen aus Ablesung der Kopie 0 bei −15°, H325/H427), H325 (Lesart (a)), H427 (Ankunft), H426 (Vorzeichen bezüglich I = sign(c)·R(e₈)), H295/H342 (S8 ℂ-linear), H407 (keine Bestandsladung bindet i an G), H174/H300 (Elektron auf der g-festen Richtung), H357 (Ordnung der Neutrinomassen).

## Blindheit
Teilweise nicht blind: Die H455-Tabelle ist bekannt. Neu ist, ob „ein i“ (S8 + S6) eine der S8-Lesarten erzwingt und ob H174 nach Index oder Rang liest.
