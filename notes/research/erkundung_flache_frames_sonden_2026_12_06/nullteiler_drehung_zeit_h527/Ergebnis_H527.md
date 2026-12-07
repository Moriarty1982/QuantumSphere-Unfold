# Ergebnis H527: Die Drehung durch die Zeit setzt sich aus sechs Nullteiler-Vierteldrehungen zusammen

**07.12.2026. Vorab-Notiz `Vorab_H527.md` (Commit 7e783bf). Skript `k759_nullteiler_drehung_zeit_h527.py`, Ausgabe `k759_out.txt`; Wörter `k759c_wort.py`,
Ausgabe `k759c_out.txt`, `k759c_woerter.json`; Gegenprobe `k759b_gegenprobe.wl`, Ausgabe `k759b_out.txt`; nachträglich `k759d_struktur.py`, `k759d_out.txt`.
Status: K1 erfüllt, K2 erfüllt ⇒ trägt.**

## Kontrollen und Abweichungen von der Vorab-Notiz
- 84 Nullteiler-Diagonalen ẑ = (e_i ± e_j)/√2, Kern von L(ẑ) jeweils 4-dimensional, e₀ nie im Kern (Python und Wolfram).
- **Erwartung der Vorab-Notiz falsch:** L(ẑ)³ ≠ −L(ẑ). L(ẑ) und R(ẑ) haben drei Frequenzen: 0 (4 Richtungen, Kern), 1 (8) und √2 (4). Damit ist
  Q = exp((π/2) L(ẑ)) = P₀ + L(ẑ) P₁ + cos(π/√2) P₂ + sin(π/√2) L(ẑ) P₂/√2: auf dem Kern fest, auf acht Richtungen eine Vierteldrehung, auf vier eine
  Drehung um π/√2. Q hat unendliche Ordnung (Eigenwerte e^{±iπ/√2}; Wolfram: Qⁿ ≠ 1 für n ≤ 500), G_Z ist unendlich, der Abschluss entscheidet nicht.
- Invariante (Vorab-Weg): Die Lie-Algebra der L(ẑ), R(ẑ) ist so(16) (Spann 28, erzeugt 120; Wolfram gleich), die stetige Gruppe enthält W_k also trivial.
  Zusätzlich (nicht in der Vorab-Notiz genannt) die Spezialisierung e^{iπ/√2} → 1 bzw. i als Homomorphismus (zulässig, weil e^{iπ/√2} transzendent ist):
  beide Bildgruppen sind größer als 200 000 Elemente, keine Invariante gefunden. Daher nach Vorab-Regel Wortsuche.
- Wortsuche: 336 Erzeuger (Q und Q⁻¹), Treffen in der Mitte, Kugel bis Länge 3 mit 37 407 637 Elementen, Suche bis Länge 6 statt 8 (Länge 6 reichte).
  Bis Länge 5 kein Wort (vollständige Suche über Hash-Werte in `k759c`), bei Länge 6 je k 12 288 Treffer der Hash-Suche.
- Basis-Vorzeichen: statt 3 neuer Läufe strukturell. Ein Vorzeichenwechsel der Basis ist eine Umbenennung derselben Algebra; er bildet die 84 Nullteiler auf
  sich ab (bis auf Vorzeichen, Q_{−ẑ} = Q_ẑ⁻¹) und W_k auf W_k oder W_k⁻¹ = W_k³. Das Urteil hängt daher nicht von der Konvention ab.

## Ergebnis
Für jedes k = 9 … 15 gilt exakt (Python Abweichung < 5·10⁻¹⁵, Wolfram symbolisch):

  **W_k = Q_L(ẑ₁) · Q_L(ẑ₂) · Q_L(ẑ₃) · Q_R(ẑ₃) · Q_R(ẑ₂) · Q_R(ẑ₁)**

drei Nullteiler-Vierteldrehungen von links, dann dieselben drei rückwärts von rechts. Beispiele: k = 9 mit ẑ = (e₁ − e₁₀), (e₁ + e₁₀), (e₂ + e₁₁);
k = 11 und k = 13 mit (e₁ − e₁₀ bzw. e₁ − e₁₂), (e₂ − e₁₁), (e₃ − e₁₀) (alle `/√2`, Liste in `k759c_out.txt`). Damit ist W_k² = H_S = L_k R_k.

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| K1 (W_k ∈ G_Z, k = 9 … 15) | 7 von 7, Wortlänge 6 | alle | erfüllt |
| K2 (Wurzel von H_S in G_Z) | 7 von 7 (über W_k) | alle | erfüllt |

**Urteil: trägt.** Die Drehung durch die Zeit, deren Quadrat die Zeitumkehr des Nullteiler-Umlaufs mit Seitenwechsel ist (H524), setzt sich aus Nullteiler-
Vierteldrehungen zusammen. Sie lässt 14 Richtungen exakt stehen (Austritt = Eintritt) und dreht nur e₀ in e_k. Kürzer als sechs Schritte geht es nicht.

## Nachträglich (nicht Teil des Urteils)
- L(ẑ) und R(ẑ) vertauschen für alle 84 ẑ. Der Links-Teil P_L = Q_L Q_L Q_L allein bewegt alle 16 Richtungen (Eigenwinkel irrational, z. B. ±0,2331π
  bei k = 9); erst mit dem gespiegelten Rechts-Teil heben sich die √2-Drehungen auf. Bei k = 10, 12, 14, 15 vertauschen P_L und P_R, bei k = 9, 11, 13 nicht.
- Lesart (nicht geprüft): Das Wort braucht beide Seiten (links und rechts), wie die gemischte Tafel aus Punkt 29 und der Seitenwechsel aus Punkten 52–53. Die
  Vierteldrehungen der Einheiten L_a, R_a können W_k nicht bilden (Punkt 55), die der Nullteiler schon, weil sie den Kern stehen lassen.
- Was das für den OP5-Lauf heißt, ist nicht geprüft: W_k ist eine diskrete Drehung, keine Zeitentwicklung (die stetige Fassung verkürzte den Lauf, H526).

## Lesart
Marcs Regel „Zeitumkehr erlaubt, wenn per Drehung aufhebbar“ (Punkt 7) hat in den Nullteilern einen exakten Träger: Die Zeitumkehr H_S ist zweimal eine
Drehung durch die Zeit, und diese Drehung ist ein Wort aus sechs Nullteiler-Vierteldrehungen. Gesetzt bleibt die Wahl der Erzeuger (exp((π/2) L(ẑ)) als
„Vierteldrehung eines Nullteilers“).

## Seed-Liste
Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen); die Regel aus Punkt 7 steht nicht auf der Liste. Register v5.11.0 unverändert, OP5 offen.
