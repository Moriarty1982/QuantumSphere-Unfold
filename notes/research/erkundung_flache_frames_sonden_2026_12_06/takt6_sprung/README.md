# Warum der Anteil im Kegel nach Takt 6 auf ≈ 80 % springt (Saat 534: 82 %) (Erkundung, Punkt 78, 07.12.2026)

Marc, Karte „Warum 82 % nach Takt 6“ nach Punkt 77. Offene Frage aus Punkt 75: Unter der Regel aus H534 (an jeder Nullstelle von J das W_k mit dem größten J danach) liegt der Zustand nach Takt 6 in 82 % der Läufe im Kegel m = a − √(b² + c²) > 0, nach Takt 3–5 nur in 22–32 %.

## Rechnung
- `k_takt6.py` (Ausgabe `k_takt6_out.txt`, Daten `k_takt6_daten.json`): Regel R* aus H534, sechs Saaten (534–539, 774 Läufe bis t = 32), je Takt Zeit, k, m vor und nach.
- `k_takt6_c.py` (`k_takt6_c_out.txt`): Rate nach Takt-Nummer × Phase φ = (t − ½) mod π, Abstände der Takte.
- `k_takt6_d.py` (`k_takt6_d_out.txt`, `k_takt6_d.json`): Zustand vor Takt 6 eines Laufs (Saat 534, Muster KKOKOU) für die Gegenprobe.
- `k_takt6_b.wl` (`k_takt6_b_out.txt`): Wolfram prüft an diesem Zustand J nach allen 15 W_k, die Wahl k = 15, J(t) = a + b cos 2t + c sin 2t unter S allein (Abweichung 8·10⁻¹⁶) und m = −0,0040234 (wie Python).
- Die Tabellen zu Mustern und m-Änderung je Takt-Art stehen unten; sie wurden aus `k_takt6_daten.json` gezogen.

## Ergebnis (numerisch)
- **Kein Zufall der Stichprobe.** In allen sechs Saaten liegt die Rate nach Takt 6 bei 74–84 % (zusammen 237 von 303 = 0,80). Takt 1 und 2: 0 %, Takt 3: 21 %, Takt 4: 21 %, Takt 5: 37 %, Takt 7: 43 %.
- **Die Takte 3 bis 6 kommen als Schwall in einer Senke von J.** Takt 1 bei t ≈ 2,41, Takt 2 bei ≈ 4,00 (Abstand ≈ 1,6–1,9). Takt 3–6 folgen bei t ≈ 4,70 / 4,80 / 4,98 / 5,38, mit Abständen von nur 0,14–0,33. Hier fällt J nach jedem Takt rasch wieder auf null.
- **m wird im Schwall aufgebaut.** Der Median von m nach dem Takt ist −0,041 / −0,080 / −0,020 / −0,019 / −0,032 / +0,008 (Takt 1–6).
  - Takt 1 und 2 senken m immer (die Schwingung r wird tiefer, 0,048 → 0,121).
  - Takt 3 hebt m in 100 %, Takt 4 in 76 %, Takt 5 in 42 %, Takt 6 in 97 % der Läufe.
- **Die Regel erzeugt wenige feste Muster.** K heißt dasselbe k wie Takt 1 (immer untere Hälfte), O obere Hälfte (1–7), U andere untere. Die häufigsten Folgen sind KKU (164), KKOKOU (128), KKOUO (110), KKUO (90), KKKOOK (71), KKKOK (65).
  - Takt 1 und 2 sind fast immer dasselbe W_k (767 von 774); zweimal W_k ist die Halbdrehung H_S auf (e₀, e_k).
  - Die meisten Läufe, die Takt 6 erreichen, gehören zu den Mustern KKOKOU und KKKOOK, die mit Takt 6 enden. Dort hebt der sechste Takt m in 95–100 %.
  - Der Sprung auf 82 % ist damit das Ende dieser zwei Muster, nicht eine Eigenschaft der Zahl 6.
- **Die Phase allein erklärt es nicht.** Bei gleicher Phase φ ∈ [1,18; 1,57) liegt die Rate für Takt 3 bei 86 %, für Takt 4 bei 38 %, für Takt 5 bei 25 %. Es kommt auf den Zustand an, den die vorigen Takte hinterlassen haben.

## Einordnung
Der Sprung ist echt (sechs Saaten). Er kommt daher, dass die Wahlregel aus H534 eine kleine Grammatik von Takt-Mustern erzeugt: zweimal dasselbe W_k, dann ein Schwall von drei bis vier Takten in einer Senke von J, bis ein Takt in die untere Hälfte den Zustand in den Kegel setzt. Warum genau diese Muster entstehen, ist nicht hergeleitet.

Status: Erkundung ohne Vorab-Notiz, numerisch (Python), Einzelzustand in Wolfram gegengeprüft. Register v5.12.0 unverändert, Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), OP5 offen. Keine H- oder k-Nummer vergeben.
