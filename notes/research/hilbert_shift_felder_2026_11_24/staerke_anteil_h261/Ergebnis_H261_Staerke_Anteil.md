# Ergebnis H261 (k478): Stärke der θ₁₂-Störung aus dem Anteil der Kopien am Feld

**Datum:** 2026-11-29. **Vorab:** `Vorab_H261_Staerke_Anteil.md` (Commit 6659300). **Urteil nach Vorab: trägt** (T1 erfüllt, 3 von 3 blinden Varianten im
Kriterium). Python (k478) und Wolfram (k478b) stimmen.

## Befund
- **T1 (nicht blind, exakt):** Die drei Kopien bilden einen straffen Rahmen, Σ w_k w_kᵀ = (3/2)·𝟙, also u = (2/3)·Σ o_k w_k. In Anteils-Koordinaten
  c = (2/3)·o sind Kraft (3/2)-fach und Steifigkeit (9/4)-fach, die Verschiebung F/K also (2/3)-fach. Versatz- und Kraftlesart geben denselben Faktor 2/3.
  Python-Rest 6,7·10⁻¹⁶, Wolfram symbolisch null.
- **Volles Modell ohne Regel (iv), Stärke = (2/3)·H258-Normierung:**

| Variante | Lage | κ | κ/κ*(iv) | θ₁₃ | θ₁₂ | θ₂₃ | δ_CP |
|---|---|---|---|---|---|---|---|
| V1 Versatz Z01 (nicht blind) | −31,13° | 0,064625 | 1,017 | −1,22σ | +0,07σ | +1,44σ | 101,5° |
| V2 Versatz Z11 (blind) | −28,87° | 0,064625 | 1,032 | −0,98σ | +0,22σ | +1,43σ | 100,8° |
| V3 Kraft Z01 (blind) | −32,27° | 0,064024 | 1,000 | −1,50σ | +0,02σ | +1,45σ | 101,8° |
| V4 Kraft Z11 (blind) | −27,73° | 0,064024 | 1,030 | −1,03σ | +0,32σ | +1,43σ | 100,4° |
| V5 Knotenkopie (nicht blind) | −30° | 0,064613 | 1,024 | −1,10σ | +0,14σ | +1,44σ | 101,2° |

- **Exakte Stärken (Wolfram):** Versatz κ = 4√(2/3)·sin(x/2), Kraft κ = (1/3)√(2/3)·sin 6x, Knotenkopie (F3, schon ohne 2/3) κ = 2√(2/3)·sin x.
  Alle drei stimmen in erster Ordnung überein: **κ = 2√(2/3)·x + O(x³)**. Die Varianten unterscheiden sich erst in dritter Ordnung (< 1 %), die Stärke
  ist also in führender Ordnung eindeutig.
- θ₁₃ ist damit keine Eingabe mehr (Regel (iv) entfällt), sondern Vorhersage: −0,98σ bis −1,50σ je nach Variante, θ₁₂ +0,02σ bis +0,32σ.

## Hergeleitet / gesetzt / nachträglich
- **Hergeleitet:** straffer Rahmen und u = (2/3)Σ o_k w_k (exakt); Gleichheit des Faktors in Versatz- und Kraftlesart; Übereinstimmung aller drei Kopplungen
  in führender Ordnung (2√(2/3)·x).
- **Gesetzt (neu, ersetzt Regel (iv)):** Anteils-Lesart: Massen sehen den Überlapp o_k (N̂ unverändert), Ströme den Anteil c_k = (2/3)·o_k. Diese
  Asymmetrie ist nicht hergeleitet; H255 zeigte, dass die Anteils-Lesart für N̂ selbst scheitert (55σ). Weiter gesetzt wie bisher: Einzelkopie-Regel
  (Amplitude → √2·Amplitude auf der Kante, F3/H258-Normierung), Vorzeichen fürs Fenster, Zuordnung Z01/Z11 (bzw. Knotenkopie), V = cos 6δ für die Kraftlesart.
- **Nachträglich / nicht blind:** Die Zahl 2/3 war seit H254 als nachträglich passender Faktor bekannt; V1 und V5 waren nicht blind. Blind waren V2–V4.
- **Code-Korrektur im nicht blinden T1:** Im ersten Lauf stand der Testvektor als u = (cos d, −sin d), passend zu w_k nur bei umgekehrtem Umlauf; T1
  meldete deshalb Rest 1,7. Korrigiert auf u = (cos d, sin d) (dann o_k = cos(d + 2πk/3), wie in H258). Kriterien und Varianten unverändert; die Modellzahlen
  hängen nicht von T1 ab.

## Werkzeuge und Grenzen
Python für das volle Mischungsmodell (Maschinerie k475/k471), Wolfram exakt für Rahmen, Kraft/Steifigkeit und κ(x). Qiskit und HDL nicht einschlägig.
Grenze: Das Kriterium (Fenster, 5 % zu κ*) prüft Verträglichkeit, nicht Eindeutigkeit; das Verhältnis Masse ↔ Strom (o gegen c) bleibt eine Setzung.

## Vorzeichen und Zuordnung
Kein klarer Ansatz in diesem Lauf. Stand: H259 (sin 3a sieht das Vorzeichenbit, Daten im Gegensinn zur L(e₈)-Kernphase), H256 (Gegenumlauf als Regel).
Zuordnung Z01 gegen Z11 bleibt offen; beide liegen mit der Anteils-Stärke im Fenster. OP4 bleibt offen.
