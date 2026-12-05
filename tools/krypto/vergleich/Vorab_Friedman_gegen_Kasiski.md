# Vorab-Notiz: Friedman gegen Kasiski für die Periodensuche (Werkzeugvergleich)

Stand 05.12.2026, vor der Rechnung festgeschrieben. Anlass: Marc, Thread „Persistenz-Analyse als Skill bauen“:
„prüfe ob der Friedmantest nicht besser wäre“. Werkzeugvergleich, kein Hypothesentest am Modell; keine H-Nummer,
kein Eintrag der Seed-Liste betroffen (Seed-Liste bleibt gleich).

## Frage
Findet der Friedman-Test (Koinzidenzindex der Spalten, `krypto_scan.friedman_scan`) eine Periode in einem
Symbolstrom zuverlässiger als der Kasiski-Test (Abstände wiederholter Dreierblöcke, `persistenz.kasiski_scan`)?
Als dritte Spalte läuft das Spektrum (Fisher-g, `methoden/spektrum.py`) mit, weil es nach dem diskreten
Wiener–Chintschin-Satz (METHODEN.md) dieselbe Koinzidenzgröße C(d) über alle Verschiebungen auswertet.

## Vorwissen geprüft
- `notes/research/v4_10_0_r71_friedman_koinzidenz/` (k419): Friedman findet die Periode 7 im Beispielstrom; Kasiski auch.
- `tools/krypto/METHODEN.md`: Spektrum und Friedman sind Fourier-Paare derselben Größe C(d).
- Companion `rem:role-of-kasiski`: Kasiski ist nur Wiederholungs- und Abstandsdetektor.
- Erwartung vorab (deshalb **nicht blind in der Richtung**): Kasiski braucht drei unverfälschte Symbole hintereinander an
  zwei Stellen, bei Ersetzungsrauschen q also ungefähr (1 − q)⁶ je Paar; Friedman nutzt jede einzelne Koinzidenz.
  Friedman sollte daher bei Rauschen stärker sein. Blind ist das Ausmaß und das Verhalten bei Schwingungen.

## Aufbau (fest)
- Statistiken: Kasiski T_K = max_{L ≤ 21} s(L); Friedman T_F = max_{2 ≤ L ≤ 21} (Spalten-IC(L) − IC); Spektrum T_S = Fisher-g.
  Schätzer der Periode: kleinstes L im Kamm (> 0,5 · Maximum) bei Kasiski und Friedman, N/k* beim Spektrum.
- Kalibrierung: Schwelle je Statistik = 99-%-Quantil aus 1000 unabhängigen Gleichverteilungsströmen gleicher Länge N und
  Alphabetgröße c (Seed 1). Damit haben alle drei dieselbe Fehlalarmrate α = 0,01.
- **A Symbolströme:** zufälliges Muster der Periode P über c Symbolen, jede Stelle mit Wahrscheinlichkeit q durch ein
  zufälliges Symbol ersetzt. N ∈ {120, 400}, c ∈ {2, 4, 8}, P ∈ {5, 7, 12}, q ∈ {0,2; 0,5; 0,7}; 200 Läufe je Zelle (Seed 2).
- **B Schwingungen:** x_n = e^{−γn} cos(2πn/P + φ) + σ ε_n, φ gleichverteilt, ε Gauß; P ∈ {7; 7,3; 12,5},
  σ ∈ {0,5; 1; 2}, γ ∈ {0; 0,005}, N ∈ {120, 400}; Symbolisierung in 4 Quantilklassen (`symbolize bin`); 200 Läufe (Seed 3).
  Schwelle aus 1000 Strömen von reinem Gauß-Rauschen, gleich symbolisiert.
  Danach Newton-Nachschärfung (`persistenz.newton_frequenz`) auf den Zahlen ab dem Spektrum-Bin; Fehler |P̂ − P| vorher/nachher.
- **C Fehlalarm bei Struktur ohne Periode:** Markov-Kette erster Ordnung (c = 4, Verweilwahrscheinlichkeit 0,6), N ∈ {120, 400},
  500 Läufe (Seed 4). Erwartet: jede Meldung ist ein Fehlalarm.
- Kennzahlen je Zelle: Nachweis = T > Schwelle; richtig = Nachweis und Schätzer trifft P (A: L̂ = P; B: |L̂ − P| ≤ 0,5).

## Entscheidungskriterium (fest)
Gezählt über alle Zellen von A und B, in denen nicht beide Verfahren ≥ 95 % oder beide ≤ 5 % richtig haben:
- **Friedman besser**, wenn Friedman in mindestens zwei Dritteln dieser Zellen mindestens 5 Prozentpunkte mehr „richtig“ hat
  als Kasiski und in keiner Zelle mehr als 5 Prozentpunkte schlechter ist.
- **Kasiski besser**, spiegelbildlich.
- **gleichwertig/gemischt** sonst.
- Zusätzlich gemeldet (ohne Einfluss aufs Urteil): Fehlalarm in C, Spektrum im Vergleich, Newton-Gewinn in B.
Schwellen, Zellen und Seeds werden nach dem Lauf nicht geändert. Weitere Läufe gelten als nachträglich.
