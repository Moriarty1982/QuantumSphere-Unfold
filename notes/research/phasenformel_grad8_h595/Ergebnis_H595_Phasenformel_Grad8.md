# Ergebnis H595 (k868): Phasenformel der Kernwörter in Grad 8 und der Satz „nie bei 45°“

Stand 14.12.2026. Vorab: `Vorab_H595_Phasenformel_Grad8.md` (Commit 3cb85517, vor der Rechnung).
Rechnung `k868_test_h595.py` → `k868_out.txt` (23 PASS, 0 FAIL, Laufzeit 9 min),
Gegenprobe `k868b_gegenprobe.wl` → `k868b_out.txt` (Wolfram-MCP-Kernel).
Modell: Claude Opus 5.5 (Claude-Code-Cloud-Thread, Denktiefe nicht dokumentiert).

## Urteil: trägt (als unabhängige Nachrechnung, nicht blind)

Alle vier Kriterien sind erfüllt. Die Phasenformel θ ≡ rπ/3 − 6mδ der Pleccative-Erkundung ist in Grad 8 durch
direkte Sedenionen-Produkte **aller** 429 Klammerungen × 6561 Buchstabenfolgen (2 814 669 Wörter, 703 989
Kernwörter) bestätigt, ebenso die Zählung der Rekursion. Kein Kernwort der Lage (N) liegt bei 45°, weder am
Baumwert noch am gemessenen δ. In der Lage (G) liegen Kernwörter genau bei 45°. Kein Seed-Eintrag fällt.

## Befunde

- **a (Form), erfüllt.** Eigene Stapel-Multiplikation nach Cayley–Dickson (Kontrollen: e₁e₂ = e₃, Oktonionen
  alternativ, Sedenionen nicht, Nullteiler (e₃ + e₁₀)(e₆ − e₁₅) = 0), ganzzahlige Winkelkoeffizienten n aus freien
  Phasen (Rundungsfehler 1,8·10⁻¹²). Alle Kernwörter haben n_j gerade, Σn ≡ 0 (mod 6), |m| ≤ 1; der Strahl liegt
  am Baumwert und am gemessenen δ genau auf rπ/3 − 6mδ (0 Abweichungen über 10⁻⁸ rad). Eine zweite, direkte
  Auswertung bei festem δ (Stichprobe 25 Klammerungen je Grad, 45 708 Kernwörter) stimmt bis 2·10⁻¹⁵.
  Wolfram: 200 zufällige Wörter des Grads 8, 48 Kernwörter, alle exakt von der Form ±(cos θ, sin θ) mit
  θ − (rπ/3 − 6mδ) ∈ πℤ.
- **b (Zählung), erfüllt.** Direkte Zählung je (m, r) gleich der Rekursion in allen Graden 1 bis 8:
  Grad 2: 3; Grad 4: 105; Grad 6: (0,0) 6534, (0,1) = (0,2) 432, (±1,0) 144; Grad 8: (0,0) 504 309,
  (0,1) = (0,2) 71 136, (±1,0) 23 712, (±1,1) = (±1,2) 2496, Summe 703 989. Ungerade Grade ohne Kernwort.
  21 verschiedene Formen n in Lage (N) bis Grad 8.
- **c (45°, Lage N), erfüllt.** Am Baumwert liegen alle Strahlen auf Vielfachen von 30° (nächster Abstand zu 45°:
  15°). Am gemessenen δ = π/12 − φ (12,7324°) ist der nächste Strahl (r, m) = (2, 1) bei 43,6057° (Abstand 1,3943°,
  wie vor der Rechnung von Hand bestimmt), zuerst in Grad 8 mit n = (0, 2, 4).
- **d (Lage G, Kontrolle), erfüllt.** Mit Feldern auf e₁, e₂, e₃ (Fano-Gerade) gibt es Kernwörter in jedem Grad
  ab 2, nur fünf Formen n = k·(1, 1, 1), k ∈ {0, ±1, ±2}, also θ = −3kδ (mod π). Am Baumwert liegen die
  36 462 Kernwörter mit k = −1 (ungerade Grade) genau bei 45° (Abstand 9·10⁻¹⁶); k = +1 liegt bei 135°.

## Präzisierung zur Vorab-Notiz

Die Vorab-Notiz nannte als δ-Werte, an denen ein Kernwort der Lage (N) genau bei 45° läge, „δ ≡ 12,5° (mod 10°)“.
Vollständig sind es zwei Klassen, δ ≡ 2,5° und δ ≡ 7,5° (mod 10°) (Wolfram exakt), also z. B. 12,5° und 17,5°.
Das gemessene δ liegt 0,2324° neben 12,5°. Das ändert kein Kriterium.

## Nachträglich bemerkt (kein Befund der Vorab-Regel)

- Die Lagen (N) und (G) haben in Grad 2, 4, 6, 8 **dieselbe** Zahl von Kernwörtern (3, 105, 7686, 703 989), obwohl
  (G) auch in ungeraden Graden Kernwörter hat (12, 840, 72 072 in Grad 3, 5, 7) und nur fünf Formen kennt.
- 45° in Lage (N) bräuchte φ = 15° − 12,5° = 2,5° = 0,04363 rad statt 0,0395773 (Unterschied 10 %); kein Treffer.

## Einordnung

- **Hergeleitet:** nichts Neues; die Formel war schon hergeleitet (nachträglich, Erkundung). H595 bestätigt sie und
  die Rekursion mit einer zweiten, unabhängigen Implementierung und exakt in einer Stichprobe.
- **Nicht blind:** Form, Zählung und der 45°-Abstand standen vor der Rechnung fest (Beweis, Rekursion, Handrechnung).
- **Gesetzt bleibt:** Z2 (Kern bei 45°). Die Kernwörter der Lage (N) tragen Z2 **nicht**, auch nicht in Grad 8 und mit
  allen Klammerungen; in der Lage (G) liegen Kernwörter am Baumwert bei 45°, aber nur am Baumwert (3δ = 45°), wie
  H295/H570. Die Wahl der Lage (N) ist die Setzung SÂ.
- **Seed-Liste:** gleich (6 Zahlen, 1 Bit, 8 Setzungen). Register v5.13.0 unverändert, OP3 und Z2 offen.

## Grenzen

- Nur Grad ≤ 8 direkt (Grad 10 hat 287 Mio. Wörter, nur Rekursion).
- Felder je Lage fest (e₁, e₂, e₄ bzw. e₁, e₂, e₃), Phasen α_j = 2πj/3 − δ, nur reine Kernwörter.
- Wolfram nur Stichprobe (200 Wörter), keine Vollzählung. Der erste Wolfram-Lauf meldete 4 von 19 Wörtern falsch;
  Ursache war der Prüfcode (cos ist gerade, das Vorzeichen von θ wurde nicht aus dem Sinus-Anteil gelesen), behoben.
- Kein Bezug zu einem Frame (R, M, T, P); invariant ist der Strahl modulo π.
