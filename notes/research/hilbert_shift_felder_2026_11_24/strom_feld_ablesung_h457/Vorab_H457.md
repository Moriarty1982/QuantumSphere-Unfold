# Vorab H457 · Liest S8 im Re-Sektor den Strom oder das Feld (und legt das t, Bit B4, fest)?

Datum 05.12.2026, vor der Rechnung festgeschrieben. Rechnung k687 (Python), Gegenprobe k687b (Wolfram). Ordner `strom_feld_ablesung_h457/`.
Auftrag des Autors (Karte nach H456: „Strom oder Feld ablesen (H457)“).

## Frage
H456: Mit einem i (S8 + S6) und der H325-Ablesung gilt im Re-Sektor die Beziehung „Vorzeichen von x = Vorzeichen der Ablesung von Kopie 0
bezüglich I“; der Bestand zählt nach Massenrang. Offen: welches Objekt abgelesen wird und welcher Zweig gilt.
- Strom + Zweig +: t ∈ {0, 2}; Strom, alle Zweige: t ∈ {0, 1, 2}.
- Feld + Zweig +: t = 2 eindeutig (Lage +88,87°, gegen Z01); Feld, alle Zweige: t ∈ {0, 1, 2}.
**Hypothese:** Beide Lücken schließt der Bestand ohne neue Wahl:
- Objekt: H452 hat die Ebenen-Zuordnung C1 hergeleitet (Im-Sektor Feldebene, Re-Sektor Stromebene; aus Prüfgleichung, S3 und H264). Liest jeder Sektor die Ebene, die ihm C1 zuordnet, dann liest der Im-Sektor das Feld (wie H325/H430: Kopie 0 bei −15°) und der Re-Sektor den Strom.
- Zweig: Zweig + ist der einheitliche Brannen-Versatz (H456: 18/18). S3 („Bäume π/6 und π/12 mit gemeinsamem Versatz“) ist schon Seed-Eintrag; geprüft wird, ob S3 genau Zweig + verlangt (dann keine neue Wahl).

## Teile
- A: Regel „Sektor liest die Ebene aus C1“: Im-Sektor nachrechnen (muss die bekannte Ablesung −15° und Zweig + geben, sonst ist die Regel falsch); Re-Sektor: Objekt = Strom, Ablesungen je t.
- B: Gegenregel „beide Sektoren lesen dasselbe Objekt“ (beide Feld, beide Strom): was gibt sie im Im-Sektor? Eine Regel, die den Im-Sektor nicht reproduziert, scheidet aus.
- C: Zweig: Folgt Zweig + im Re-Sektor aus S3 (gemeinsamer Versatz) ohne weitere Wahl? Exakt prüfen, ob Zweig − mit S3 verträglich ist.
- D: Zulässige t unter A + C (ohne Z01, Datenfenster, s_b). Bleiben 0 und 2: welche Bestands-Bedingung (Prüfgleichung, Bahn H430, Rang, H264-Vorzeichen) trennt sie, wenn überhaupt?
- E: Kontrolle: H456-Tabelle reproduzieren.

## Kriterien
- K1: Das Objekt der Ablesung im Re-Sektor folgt aus dem Bestand (H452-Zuordnung) ohne neue Wahl, und dieselbe Regel reproduziert den Im-Sektor; die Gegenregeln aus B scheitern am Im-Sektor.
- K2: Zweig + im Re-Sektor folgt aus S3 (Zweig − ist mit S3 unverträglich).
- K3: Unter K1 + K2 ist t eindeutig (ohne Z01, Daten, s_b).
- K4: Das eindeutige t ist t = 0.

## Urteilsregel
- trägt: K1–K4 ⇒ Vorschlag, B4 zu streichen (6 Zahlen, 0 Bits, 9 Setzungen); Entscheidung beim Autor.
- trägt teilweise: K1 und K2 erfüllt, K3 nicht ⇒ B4 bleibt, aber die Wahl schrumpft (z. B. von 3 auf 2 Möglichkeiten); Vorschlag an den Autor, B4 als Wahl aus 2 zu vermerken.
- widerlegt: K1 oder K2 nicht erfüllt ⇒ B4 bleibt.
- Sonderfall: K1 ergibt das Feld im Re-Sektor oder K1–K3 geben eindeutig t ≠ 0 ⇒ Spannung zwischen Bestand und gemessener Lage (Z01), als Befund an den Autor, nicht nachjustieren.
Seed-Eintrag, den der Test senken könnte: B4.

## Vorwissen geprüft
H456 (`s8_re_sektor_h456/`, Ablesungen Strom/Feld je j, Zweig je Klasse), H455, H453 (Variante Ca), H452 (`lesart_c1_begruenden_h452/`, Ebenen-Zuordnung C1 hergeleitet), H449 (Feld- und Stromebene der Prüfgleichung), H435 (C1: Re Strom, Im Feld), H430 (Ablesung der Kopie 0 bei −15°), H325/H427 (Lesart Ankunft), H273/S3 (gemeinsamer Versatz), H264 (Ströme als Kommutatoren).

## Blindheit
Teilweise nicht blind: Aus H456 ist bekannt, dass Strom + Zweig + t ∈ {0, 2} gibt. Offen und neu sind, ob die C1-Regel den Im-Sektor reproduziert (K1), ob S3 den Zweig erzwingt (K2) und ob etwas 0 von 2 trennt (K3).
