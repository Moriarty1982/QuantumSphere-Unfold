# H427 · Ist das Vorzeichen des Im-Baums dasselbe Bit wie das Vorzeichen von δ_CP? Vorab

04.12.2026, vor der Rechnung festgeschrieben. Auftrag: Marc wählt auf der Entscheidungskarte „Im-Baum gegen δ_CP-Vorzeichen (H427)“
(Weggabel nach H426). Hypothese, Kriterium und Urteil schreibt das starke Modell, Rechnung und Gegenprobe das kleine. Nummern H427, k657
(gegen `origin/main` und offene Zweige geprüft).

## Ausgangslage
- H426: Die Kette „schwerste Generation zuerst, dann der Zeit nach, links geklammert“ (Lesart „Ankunft“) trifft K = ⅔ nur bei δ_I = +π/12,
  mit δ_I = sign(c)·δ_R. Felder U_k = u(2πk/3 − δ, n_k), also Richtungsphase der Kopie k gleich 2πk/3 − δ.
- H325: G = −I·H, I = R(e₈). Der Fluss aus dem reellen Feld erreicht den Im-Baum mit Richtungsphase −θ/2 = −15° bezüglich I. sin δ_CP hat
  das Vorzeichen von δ_e, und δ_e = δ_I (ℂ-lineares Wörterbuch S8). Mit den Daten-Vorzeichen (s · sign δ_e = +1, H268) folgt bezüglich I
  sin δ_CP < 0 (258,5°).
- Seed-Liste: B2 = Vorzeichen von δ_CP (gesetzt über H325). Das Vorzeichen des Im-Baums bezüglich I ist nach H426 Teil von S3
  (Klammerungs-Bit, Lesart „Ankunft“), kein eigener gezählter Eintrag.

## Vorab-Analyse (offen, nicht entschieden)
Ob „δ“ in H426 und „δ_I“ bzw. δ_e in H325 dieselbe Größe sind oder sich um ein Vorzeichen unterscheiden, ist nicht auf Papier geklärt. U_k
trägt die Phase −δ, H325 spricht von der Phase −θ/2. Davon hängt ab, ob die Kette 258,5° oder 101,5° ergibt. Genau das entscheidet die Rechnung.
Bekannt ist der Datenstand (sin δ_CP < 0 schwach bevorzugt) und H125 (258,5°). Das Ergebnis ist daher gegenüber den Daten nicht blind, nur
gegenüber der Konventionsfrage.

## Hypothese
Im selben Feld und bezüglich derselben Einheit I legen der Bestand und das ℂ-lineare Wörterbuch eine feste Beziehung zwischen dem Vorzeichen
des Im-Baums, den die Kette trifft, und dem Vorzeichen von δ_CP fest. Mit der Lesart „Ankunft“ ergibt sich sin δ_CP < 0.

## Tests
Rahmen: Bausteine aus `k656_vorzeichen_c_h426.py`, `k655_zeitordnung_h425.py` und aus H325 (`k552_test_h325.py`, `k552c_nachtrag_konvention.py`,
Modell `k525_modell.py`). Alle 1344 (N)-Fälle, zur Kontrolle 336 (G)-Fälle.
- **T1 Eine Phase, zwei Ablesungen:** Für den Zustand, den die Kette bei K = ⅔ trifft, die Richtungsphase der Kopien bezüglich I = R(e₈) direkt
  aus den Oktonionen ablesen (wie Teil C in H325) und mit δ aus H426 vergleichen. Ergebnis: δ_I(H325-Ablesung) = +δ oder −δ, für alle Fälle.
- **T2 Kette gegen Fluss:** Erreicht der Fluss exp(θG) aus dem reellen Feld (H325 Teil A) einen Zustand, den die Kette als Baum erkennt? Bei
  welchem Vorzeichen von θ (Zeitrichtung c > 0 entspricht wachsendem θ nach H325/H425 prüfen)? Wort, Kernwinkel und cos² ausgeben.
- **T3 Wörterbuch:** Mit δ_e = δ_I (S8) und dem Modell k525 (s aus den Daten, s · sign δ_e = +1) sin δ_CP für den Baum der Kette ausrechnen,
  in Lage (N) mit Konvention (i) und Lage (G) mit Konvention (ii) wie im Nachtrag k552c. Zusätzlich das Spiegelbild (c, δ) ↦ (−c, −δ) aus H426.
- **T4 Unabhängigkeit:** Gibt es im Bestand eine Wahl (Konvention, Lage, Bijektion π, Orientierung der Kopien-Nummerierung k ↦ −k), die
  das Vorzeichen des Kettenbaums umdreht, ohne sin δ_CP umzudrehen, oder umgekehrt? Jede solche Wahl einzeln durchspielen.
- **Gegenprobe Wolfram:** T1 und T3 exakt im kanonischen Fall (e₁, e₂, e₄).

## Urteil (vor der Rechnung festgelegt, in dieser Reihenfolge geprüft)
- **widerlegt:** T4 findet eine Wahl des Bestands, die eines der beiden Vorzeichen umdreht, ohne das andere umzudrehen. Dann sind es zwei
  getrennte Bits. Netto 0.
- **trägt:** Die Beziehung ist fest (T4 leer), und die Kette mit Lesart „Ankunft“ gibt sin δ_CP < 0 (258,5°). Dann folgt B2 aus S3 (Kette
  mit Lesart „Ankunft“, H425/H426) und S8. Bits 2 → 1. Ausdrücklich zu vermerken: gegenüber Daten und H125 nicht blind; Zufallsquote ½.
- **trägt teilweise:** Die Beziehung ist fest, aber die Kette mit Lesart „Ankunft“ gibt sin δ_CP > 0 (101,5°). Dann ist es ein Bit, aber die
  Lesart „Ankunft“ widerspricht dem gesetzten B2 (und H125). Entweder bleibt B2 und die Kette braucht die umgekehrte Lesart, oder die Lesart
  bleibt und B2 kehrt sich um. Netto 0, Spannung offen benennen.

## Welcher Eintrag könnte sinken
B2 (Bits 2 → 1), nur beim Urteil „trägt“. Umbenennen zählt nicht: Fällt B2 nur, weil die Lesart „Ankunft“ neu als Setzung eingeführt wird,
ist das eine Umbenennung. Gezählt wird nur, wenn die Lesart bereits in S3 steht (H425/H426), was der Fall ist.

## Werkzeuge
Python `k657_baum_dcp_h427.py` → `k657_out.txt`; Wolfram `k657b_gegenprobe.wl` → `k657b_out.txt`. Qiskit nicht einschlägig.
