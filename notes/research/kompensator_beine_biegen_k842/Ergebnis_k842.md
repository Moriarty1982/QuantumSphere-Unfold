# Ergebnis k842 (Erkundung, 11.12.2026): Beine des Kompensators verbiegen

Status: **Erkundung**, kein Urteil, keine H-Nummer. Vorab `Erkundung_k842_vorab.md` (Commit b17099b7, vor der Rechnung).
Anschluss: k841, H570. Python `k842_biegen.py` → `k842_out.txt`, Wolfram exakt `k842b_gegenprobe.wl` → `k842b_out.txt`.
Seed-Liste: Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen). Register v5.13.0 unverändert. Z2, OP3 offen.

## Bauart (Lesart gesetzt)
Bein = Spiegelung J(t, s) = U J_B Uᵀ mit U = e^{tG + sK}, K = (L8 + R8)/2. K ist null auf den 14 Richtungen, dreht nur den Kern und vertauscht mit G (exakt).
t stellt das Bein auf ein Feld, s („Biegung“) dreht nur seinen Kernstrahl: Achse im Kern = 45° − 3t/2 + s.

## Befunde
1. **Hergeleitet (exakt):** Feld k (Lage (N)) schließt einseitig bei t_k = 2δ + 270° − 240°·k. Die drei Feld-Beine unterscheiden sich um den Kopienschritt
   (120° mod 360°) und haben ungebogen alle denselben Kernstrahl bei −3δ (Baum 135°, gemessen 141,803°).
2. **Nötige Biegung:** s_k = 3δ − 60°·k. Am Baum 45°, −15°, −75°; am gemessenen δ 38,197°, −21,803°, −81,803°.
   Welches Bein auf welche Marke geht, ist frei (alle sechs Zuordnungen schließen); die drei Biegungen sind immer dieselben.
3. **Mit diesen Biegungen decken sich die Kreise ganz:** 414 von 414 Kernwörtern und 3 von 3 Feldern zugleich, am Baum und am gemessenen δ.
4. **Die Biegung zerfällt in zwei Teile.** (a) Ein gemeinsamer Teil 3δ für alle Beine: Kern gegen Richtungen um die Kernphase gedreht (bekannte Beziehung
   „Kernphase = 3δ“, H290/H291: eine Phase von ℂ⁷ gegen den Kern). Am Baum ist das 45°, die Viertelphase; am gemessenen Wert 45° − 3φ.
   (b) Ein Schritt von 60° je Kopie: das entsteht, wenn der Kopienschritt mit −L8/2 statt mit G geführt wird (Rate ½ auch im Kern statt 3/2).
   Geprüft: gemeinsame Biegung 3δ plus Kopienschritt mit −L8/2 schließt 414/414 und 3/3.

## Einordnung
- Hergeleitet: Formeln für Achse, t_k, s_k (Wolfram exakt).
- Gesetzt: Lesart „Bein mit zwei Parametern“, der Bieger K, einseitiger Abschluss, die Biegungen selbst. Der Bestand kennt den Fluss nur mit G;
  ein getrenntes Drehen des Kerns (K) bzw. der Kopienschritt mit −L8/2 steht dort nicht.
- Rückwärts bestimmt: Am gemessenen δ enthält die Biegung φ (45° − 3φ). Sie ist dort abgelesen, nicht vorhergesagt.
- Kein Seed-Eintrag berührt. Die Deckung ist erreichbar, kostet aber genau eine Phase (Kern gegen Richtungen) und den Tausch G → −L8/2 im Kern.

## Mögliche Folgefrage (Entscheidung des Autors)
Test mit Vorab-Notiz: Ist „Kopienschritt mit L8 allein“ im Bestand begründbar (H295: L(e₈) = 2G auf den Richtungen; H288: G = −L(e₈)(½ + J))?
Dann bliebe als einzige Setzung die gemeinsame Phase 3δ, also die schon bekannte Kernphase.
