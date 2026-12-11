# Vorab-Notiz H563 (k832): Ein Spinorband mit einem Kopf, gebaut aus der Wandkette

**11.12.2026, vor der Rechnung festgeschrieben. Auftrag des Autors (11.12.2026, 15:10 MEZ): „teste das band nochmal, die
definition wie das band entstehen könnte habe ich dir ja gegeben aber nimm erstmal nur ein band an mit einem kopf“. Der Autor nimmt
damit den am 30.11.2026 angehaltenen Strang der Drei-Kopf-Maschine (H309/H310) vereinfacht wieder auf. OP1 und Paket V.
Modell: Claude Fable 5.2 (Hypothese, Kriterien, Urteil); Rechnung und Buchführung durch ein kleines Modell.**

## Frage
H309/H310 endeten bei: Die reine Drehung ist eine beschränkte Schleife (wie die Z3); unbeschränkt rechnet die Spirale nur mit einer
Länge je Zelle und einer Naht, die neue leere Zellen einfügt; der Bestand gab keine Länge je Zelle her. Die Wandkette (v5-r48 bis r59)
liefert inzwischen Längen und eine Naht. Frage: Ist der Ring der Kette mit einem Kopf ein wohlbestimmtes Band, liefert die Kette die
Länge je Zelle, ist dieses Band unbeschränkt, und zeichnet der Kopf den Punkt k = 4, s = +1 aus?

## Gewählte Lesart der „Entstehung des Bands“ (gesetzt, offen gesagt)
Eine einzelne Definition des Autors „wie das Band entstehen könnte“ liegt in diesem Strang in drei Formen vor: Ebene aus
aneinandergelegten Spinorlinien (H309), Spirale mit Naht (H310), an den Enden mit J verklebte Linie (H349). Hier wird **eine** solche
Linie genommen und so geschlossen, wie die Wandkette es vorgibt: Ring der Länge L = 2π/β = π(k + s·c) in Wandeinheiten
(c = τ₀/2π = −0,3597811, irrational nach k793), Verdrehung K = 2 (Ganghöhe π), Naht τ₀, Zustandswirkung eines Umlaufs nach H551
(ein Umlauf: anderer Strang; zwei: −ψ₀; vier: ψ₀). Trifft das nicht, was der Autor meint, ist der Test mit seiner Definition zu wiederholen.

## Vorwissen geprüft
- `drei_kopf_maschine_h309/` (H309, H310): Zellen, Naht, Fenster, Schwellen; „Speicher = Kopfweite“; Fallstrick Nullstellen auf
  Gitterpunkten. Paket V (V_∞: jedes Bandfenster hat ein echt längeres, kein beschränkter Zyklus).
- `spinorband_kubisch_h349/`: Klebung mit J gibt Spinorband (Viertelschritt je Umlauf, −1 nach zwei, 1 nach vier), keine Zahl.
- `llm/Ergebnis_H116…`, `H117`: Phasenauslese des Spinorbands, Schrittvorzeichen nicht aus Beträgen.
- H137 (`bandschaltung_ueberlagerung_2026_11_25`): Band der Zuse-Maschine auf Überlagerungen; anderes Objekt (Spin-j-Band).
- Wandkette: k793 (c irrational, exakt), k782/k795 (Blatt-Gitter, Near-Miss), H545 (Schließgleichung = Eindeutigkeit über die Naht),
  H551 (Monodromie d(±π), keine k-Auswahl), H553 (Kern-Kanal trägt nur den Nahtwinkel, k-unabhängig), H549 (kein Grund für k = 4).
- k805 (Stelle): nutzt die Übergabegleichung aus H310 mit drei Köpfen; ein einzelner Kopf auf dem Ring der Kette ist nicht gerechnet.
- Zurückgestellte Ideen I1–I6: kein Auslöser trifft zu.

## Aufbau
Band: Ring (k, s) wie oben. Zelle der Länge a längs des Rings. Ein Kopf mit Fenster von einer Zelle; je Schritt rückt er um a vor,
schreibt bei Schritt 0 und liest bei Schritt N. Versatz nach N Schritten: Abstand von N·a zum nächsten Vielfachen von L, in Zellen.
Rücklesen gelingt, wenn der Versatz klein ist **und** die Zahl m der Umläufe die Zustandswirkung schließt (m ≡ 0 mod 4; bis aufs
Vorzeichen m ≡ 0 mod 2). Zellenlängen (feste Liste): Ganghöhe π (Hauptfall), halbe Ganghöhe π/2, Meridian 2π, Wandeinheit 1,
Tiefe ½ ln 3.

## Hypothese und Kriterien
- **H563a (exakt, nicht blind):** Mit a = π hat der Ring k + s·c Zellen, keine ganze Zahl. Der Versatz nach m Umläufen ist der
  Abstand von m·c zur nächsten ganzen Zahl und hängt **nicht** von k ab. Der Kopf kehrt nie exakt zurück (c irrational); die guten
  Rückkehren folgen den Näherungsbrüchen von k + s·c. Erfüllt, wenn zwei Werkzeuge das bestätigen (k-Unabhängigkeit exakt,
  Rückkehr-Tabelle bis 400 Schritte, Drei-Lücken-Struktur der besuchten Lagen).
- **H563b (blind): Auswahl von k.** Für jede Zellenlänge der Liste und die 18 Gitterpunkte k = 1…9, s = ±1: Versatz der ersten
  zustandsgeschlossenen Rückkehr (vier Umläufe), in Zellen. Erfüllt, wenn k = 4, s = +1 für mindestens eine Zellenlänge den
  kleinsten Versatz aller 18 Punkte hat **und** dieser unter 0,05 Zellen liegt. Zufallserwartung mitrechnen (5 Längen, je 1/18 für
  „kleinster“, mal Anteil unter 0,05). Für a = π und π/2 steht nach H563a fest, dass k herausfällt (nicht blind); blind sind 2π, 1, ½ ln 3.
- **H563c (teils blind): Beschränkt oder unbeschränkt.** Erwartung von Hand: Die Naht der Kette ist eine Phasen-Naht, die
  Verdrehung gleicht sie aus (Schließgleichung), also unterscheidet nur die Zustandswirkung der Ordnung 4 die Umläufe; das Band hat
  dann höchstens 4(k + s·c) Zellen (für k = 4, s = +1: 14,56) und ist beschränkt. Geprüft wird das an einem kleinen Automaten
  (blind): Kopf mit Regel 110 und mit Kopierregel auf dem vierblättrigen Ring, Zellen = Ganghöhe, überlappende Fenster nach
  Überdeckung gewichtet; gemessen wird die Zahl unterscheidbarer Bandinhalte und die Periode bis 4000 Schritte, gegen (i) einen Ring
  mit ganzzahliger Zellenzahl 14 und 15 und (ii) die Spirale aus H310 mit einer Naht, die je Umlauf eine leere Zelle einfügt.
  „Unbeschränkt“ heißt: Zahl der unterscheidbaren Inhalte wächst bis zum Laufende weiter wie bei (ii). Erfüllt (im Sinn von V_∞),
  wenn das Band der Kette wie (ii) wächst; nicht erfüllt, wenn es wie (i) sättigt.
- **H563d (Bericht, kein Kriterium):** Welche Zellenlänge machte vier Umläufe des Rings (4, +1) zu einer exakten Rückkehr
  (a* = 4L/N, N = 8…32), neben den Längen des Bestands gestellt, ohne Treffersuche; Rückkehr-Tabelle für den konjugierten Ring.

## Urteilsregel
**Trägt:** a erfüllt und (b oder c) erfüllt. **Trägt teilweise:** a erfüllt, b und c nicht, aber das Band ist als Maschine
wohlbestimmt (Zellenzahl, Blätter, Rückkehrfolge ohne weitere Wahl). **Widerlegt:** a nicht erfüllt, oder das Band braucht für jede
der Aussagen eine weitere gesetzte Größe. Erwartung (offen gesagt): a erfüllt, b nicht, c nicht (beschränkt).

## Frame und Versatz
Rechen-Frame: Wandeinheiten der Kette, Ringkoordinate; der Kopf ist ein Zähler mit Fenster, kein Feld. Invariant: Zellenzahl je Ring,
Ordnung der Zustandswirkung, Versatz in Zellen. Übersetzt: nichts in M, T oder P; das m_W-Fenster geht nicht ein (die Gitterpunkte
der Kette sind Eingabe). Gesetzt: die Lesart der Entstehung, Zelle = Ganghöhe, Fenster = eine Zelle, die Gewichtung überlappender
Fenster, die Automatenregeln.

## Seed-Liste
Kein Eintrag kann fallen (Auswahl k = 4 ist Restannahme der Wandkette, außerhalb der Zählung). Erwartung: Zahl gleich
(6 Zahlen, 1 Bit, 8 Setzungen).

## Ressourcen
Kleine Rechnungen (Brüche, Kettenbrüche mit mpmath, Automat mit numpy, 4000 Schritte). Gegenprobe Wolfram für a, b und d.
HDL-Vergleich entfällt: `RUN_TAPE` wird nicht geändert und nichts darüber behauptet. RAM vor dem Lauf prüfen.
