# Werkzeugvergleich: Friedman gegen Kasiski (05.12.2026)

Anlass: Marc, Thread „Persistenz-Analyse als Skill bauen“: „prüfe ob der Friedmantest nicht besser wäre“.
Vorab festgeschrieben und committet vor der Rechnung: [Vorab_Friedman_gegen_Kasiski.md](Vorab_Friedman_gegen_Kasiski.md).
Werkzeugvergleich, kein Modelltest; Seed-Liste gleich geblieben.

| Datei | Inhalt |
|---|---|
| `friedman_kasiski.py` → `vergleich_out.txt`, `vergleich_out.json` | Hauptlauf nach Vorab-Notiz (Teile A, B, C) |
| `vergleich_out_lauf1_newton_alt.*` | erster Hauptlauf; nur die Newton-Spalte in B weicht ab (alter Newton brach bei zu großem Schritt ab, statt ihn zu halbieren; behoben). Nachweis-, Richtig- und Urteilszahlen identisch |
| `friedman_kasiski_nachtrag.py` → `nachtrag_out.txt` | **nachträglich** (nach dem Hauptlauf): Teilerregel, Markov-Nullmodell, ganze Kette |
| `nachtrag_out_lauf1.txt` | Nachtrag mit der ersten Bombe-Fassung („Muster wiederholt sich genau“); Teil 3 danach berichtigt (χ²-Test der Unterspalten) |

Aufruf aus dem Repo: `python3 tools/krypto/vergleich/friedman_kasiski.py --json out.json` (rund 20 s auf 4 Kernen),
`python3 tools/krypto/vergleich/friedman_kasiski_nachtrag.py` (rund 30 s).

## Ergebnis nach Vorab-Kriterium: **gleichwertig/gemischt** (nicht „Friedman besser“)
Gezählt wurden 52 von 90 Zellen. Friedman ist in 42 davon um mindestens 5 Prozentpunkte besser, Kasiski in 10.
Das Kriterium verlangt für „Friedman besser“ zusätzlich, dass Friedman nirgends mehr als 5 pp zurückliegt; der größte
Rückstand ist 38 pp. Deshalb lautet das Urteil nach der Regel „gemischt“.

Woran es liegt: 9 der 10 Zellen mit Kasiski vorn haben Periode P = 12 (Teil A). **Nachweisen** kann Friedman die Periode dort
immer (Nachweisrate 1,00 gegen Kasiski 0,935–1,00), er **benennt** sie aber oft falsch: Der Kamm-Schätzer nimmt das kleinste
L mit mehr als halbem Maximalüberschuss, und Teiler 6, 4, 3 eines Musters der Länge 12 erreichen das zufällig. Kasiski
gewichtet mit L und hat das Problem nicht. Die zehnte Zelle ist B (N = 400, P = 12,5, σ = 0,5, ohne Dämpfung): Kasiski 0,08,
Friedman 0,00 richtig; beide praktisch blind, das Spektrum hat dort 1,00.

Mittelwerte „richtig“ (Nachweis und Periode getroffen): Symbolströme A — Kasiski 0,531, Friedman 0,747, Spektrum 0,319;
Schwingungen B — Kasiski 0,111, Friedman 0,250, Spektrum 0,623.

## Weitere Befunde (zusätzlich gemeldet, nicht Teil des Urteils)
- **Rauschen:** Bei Ersetzungsrauschen q = 0,7 und N = 400 findet Friedman die Periode in 0,31–1,00 der Läufe, Kasiski in
  0,05–0,62 (Friedman in jeder dieser neun Zellen vorn). Bei acht Symbolen und N = 120 versagt Kasiski fast ganz (Dreierblöcke wiederholen sich zu selten). Das war vorab
  erwartet (nicht blind in der Richtung).
- **Schwingungen mit nicht ganzzahliger Periode** (7,3; 12,5): Kasiski und Friedman finden praktisch nichts (≤ 0,005 richtig),
  das Spektrum 0,96–1,00 bei σ ≤ 1 und N = 400. Bei ganzzahliger Periode 7 ist Friedman nah am Spektrum.
  Für Schwingungsgleichungen ist also das Spektrum der richtige erste Schritt, nicht Kasiski oder Friedman.
- **Fehlalarm bei rotem Rauschen (Teil C, Markov-Kette ohne Periode):** Kasiski 0,002/0,004, Friedman 0,024/0,014,
  **Spektrum 0,58/0,92** (N = 120/400). Fisher-g setzt unabhängige Werte voraus; jede kurze Korrelation erhöht die Leistung bei
  tiefen Frequenzen und wird als „Periode“ gemeldet.
- **Newton-Nachschärfung** (Teil B, ab dem besten Spektrum-Bin): Bei nicht ganzzahliger Periode sinkt der mittlere Fehler stark,
  z. B. N = 120, P = 7,3, σ = 0,5: 0,202 → 0,015; P = 12,5: 0,502 → 0,039. Liegt die Periode genau auf einem Bin (12,5 bei
  N = 400), wird es durch Rauschen leicht schlechter (0 → 0,006). Ist das Start-Bin falsch (hohes σ mit Dämpfung), hilft Newton
  nicht; das ist gewollt, er wählt keinen neuen Bereich.

## Nachträglich (zählt nicht als Test; erst an neuen Daten)
1. **Teilerregel** (L* = argmax, dann kleinster Teiler mit ≥ 0,9 · Überschuss) für beide Schätzer: Friedman 0,778 gegen
   Kasiski 0,479 im Mittel über A; Friedman in **keiner** Zelle mehr als 5 pp schlechter, Kasiski in 37 von 54.
   Mit dieser Regel würde das Vorab-Kriterium „Friedman besser“ ergeben. Die Regel steht jetzt als `persistenz.teilerregel`
   im Periodenmenü (Quelle `friedman-teiler`); `friedman_scan` selbst bleibt unverändert (k419-Werte).
2. **Markov-Nullmodell** (Ersatzströme aus der Übergangsmatrix, 99 je Strom): Fehlalarm in C sinkt beim Spektrum auf 0,000
   (Friedman 0,005/0,010); der Nachweis bei Schwingungen bleibt (Spektrum 1,00 bei P = 7; 7,3; 12,5, N = 400, σ = 1).
   Option `--null markov` im Befehl `pipeline`.
3. **Ganze Kette** (`pipeline`, Sieb α = 0,01): richtig gewählte Periode 1,00 / 0,94 / 0,96 / 0,44 in den Zellen
   (400, 4, 12, 0,5) / (400, 4, 7, 0,7) / (120, 2, 12, 0,2) / (400, 2, 12, 0,7); in der letzten Zelle meldet die Kette in 0,44
   gar keine Periode statt einer falschen. Die erste Bombe-Fassung (Muster gleich) ließ Vielfache 14, 21 stehen (0,24 bei P = 7);
   berichtigt durch den χ²-Test der Unterspalten (`vielfaches_test`).

## Antwort auf die Frage
Für die **Periodensuche in Symbolströmen ist Friedman besser als Kasiski**, sobald die Periode über eine Teilerregel
benannt wird; mit dem alten Kamm-Schätzer ist das Vorab-Urteil nur „gemischt“, weil Friedman Perioden mit vielen Teilern zu
kurz benennt. Kasiski bleibt nützlich als unabhängiger Wiederholungsdetektor mit sehr wenig Fehlalarm bei rotem Rauschen.
Für **Schwingungen** schlagen beide gegen das Spektrum mit anschließender Newton-Nachschärfung; dort braucht es das
Markov-Nullmodell, sonst gibt es Fehlalarme. Alles rein diagnostisch.

Grenzen: nur synthetische Ströme (gleichverteilte Ersetzung, eine Periode, eine Schwingung, Gauß-Rauschen), lmax = 21,
N ≤ 400. Kasiski hier in der Fassung „Dreierblöcke, aufeinanderfolgende Wiederholungen“ (`krypto_scan.kasiski_distances`).
