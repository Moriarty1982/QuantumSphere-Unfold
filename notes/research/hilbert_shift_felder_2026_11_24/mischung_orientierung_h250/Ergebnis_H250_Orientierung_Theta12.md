# Ergebnis H250 (k467): Kanonische Orientierungsabbildung für das Vorzeichen der θ₁₂-Richtung

**Datum:** 2026-11-28. **Vorab:** `Vorab_H250_Orientierung_Theta12.md` (Commit cc9c6e0). **Rechnung:** `k467_test_h250.py` → `k467_out.txt`;
**Gegenprobe:** `k467b_gegenprobe.wl` → `k467b_out.txt` (Wolfram, exakt in Teil A/B1, eigener Massenfit in C/D; Werte stimmen mit Python überein).

**Urteil nach Vorab: widerlegt.** Keiner der vorab festgelegten Kandidaten B1–B3 ist kanonisch. Das Vorzeichen der θ₁₂-Richtung bleibt gesetzt.
Erwartet war „trägt teilweise“. Die Nebenbefunde stehen unten: ein neuer Kandidatenwinkel mit blinden Zahlen und der Ausschluss einer Majorana-Lesart.

## Befunde
**Teil A (blind, exakt bestätigt).** Für die Wirkungen auf das Paar (δ, a) bezeichnet „Rest“ den Anteil des Bildes außerhalb von G_anti.

| Operation | δ | a | erhält G_anti |
|---|---|---|---|
| Konjugation mit T | fest | a − 120° | ja |
| reelle Zirkulantendrehung R(t), R(2π/3) = T | fest | a − t (Wolfram: R X(a) Rᵀ = X(a − t) exakt) | ja |
| Kopien-Umbenennung k → k+1 | δ − 120° | – | nein (Anteil 0,5, Rest 0,87) |
| komplexe Konjugation | −δ | a + 180° (exakt X(a)* = X(a + π)) | ja |
| Transposition | −δ | a + 180° | ja |
| allgemeiner unitärer Zirkulant (Umeichung) | fest | – | nein (Rest 0,34 im Beispiel) |

- In der kanonischen Ladungsbasis gilt X(a)₀₁ = −½(−1)^{5/6} e^{ia}, X(a)₀₂ = −½(−1)^{1/6} e^{−ia}, X(a)₁₂ = 0. **G_anti koppelt nur die Nabe
  Kopie 0 an die Kopien 1 und 2.**
- Die beiden ℤ₃ sind tatsächlich Fourier-dual: Uhr (T, dreht a, lässt δ fest) und Verschiebung (Umbenennung, verschiebt δ, verlässt G_anti).
- Keine Operation, die G_anti erhält, verbindet a mit δ gleichsinnig. Die Konjugation bildet (δ, a) auf (−δ, a + 180°) ab. Mit κ > 0 ist das kein Bild
  einer linearen Abbildung a = s·δ + c für s = ±1.

**Teil B (blind).**
- **B1 Fourier-Dual:** Mit kanonischen DFT-Phasen gilt a_F = −150° − δ (F, Steigung −1) bzw. a_F = +30° + δ (F′ = F·Parität, Steigung +1).
  - Bei δ_ν ergibt das −177,7° bzw. +57,7°, beides außerhalb des 1σ-Fensters [−40°, −18°].
  - Das Ergebnis hängt von den Eigenvektorphasen ab. Wolfram gibt die Projektion exakt als Funktion von (p₁, p₂) an, mit dem Faktor cos((p₁+p₂)/2).
  - Über 1000 zufällige Umeichungen streut a_F über den ganzen Kreis (Standardabweichung 104°), und der Projektionsanteil reicht von 0 bis 0,816.
  - **Nicht kanonisch.**
  - Eichinvariant ist nur die Phase des Dreierprodukts der Kopplungen: arg(P₀₁P₁₂P₂₀) = ∓3δ_ν, also der Kern 3δ aus H247.
- **B2 Nabe:** Der Abstand des Feldes von der Nabe ist δ. Die vorab formulierte Orientierungsregel ist zweideutig:
  - Lesart (a): a = −δ, also −27,73° (Re), −12,73° (Im) und −30° (Baum).
  - Lesart (b): a = +δ.
  - Teil A zeichnet keine der beiden aus. Der Anker „K₂ ↔ Feld auf der Nabe“ ist zudem gesetzt. **Nicht kanonisch.**
  - Nachträglich: F bildet T auf die Kopienverschiebung k → k+1 ab (Wolfram) und hat Steigung −1 wie Lesart (a). F′ bildet T auf k → k−1 ab.
    Wer „Dual von T = Verschiebung +1“ verlangt, bekommt also Lesart (a). Die Gegenforderung an die Uhr gibt aber F′, weil F² = Parität. Das Bit
    wandert damit nur in die Wahl, welche der beiden Fourier-Bedingungen gilt.
- **B3 Relativwinkel:** ±2(δ_ν − δ_e) = ±30° ist der Baumwinkel, mit derselben Vorzeichenfrage. ±(δ_ν − δ_e) = ±15° liegt knapp außerhalb des Fensters.

**Look-elsewhere:** 12 Kandidatenwerte, das Fenster ist 22° breit (6,1 % des Kreises). Zufällig erwartet werden 0,73 Treffer; tatsächlich liegen 2 im
Fenster (−27,7° und −30°), beide mit gesetztem Vorzeichen. Das ist nicht signifikant.

**Teil C (Zahlen).** Regel (ii) ist κ = tan x·|K-2|, Regel (iii) ist κ = tan x·|K-2|/cos a (nachträglich aus k466c, gesetzt).

| a | Herkunft | Regel | θ₁₃ | θ₁₂ | θ₂₃ | δ_CP | m_ββ (+++ / Vorzeichen) | Kriterium C |
|---|---|---|---|---|---|---|---|---|
| −27,73° | B2a Re, **neu, blind** | iii | −1,22σ | +0,36σ | +1,44σ | +100,3° | 3,940 / 3,444 meV | erfüllt |
| −27,73° | B2a Re, neu, blind | ii | −3,05σ | +0,67σ | +1,48σ | +99,3° | 3,917 / 3,418 meV | nicht erfüllt |
| −30° | Baum, aus k466c bekannt | iii | −1,09σ | +0,14σ | +1,44σ | +101,2° | 3,924 / 3,428 meV | erfüllt (nicht blind) |
| −15° | B3, neu | iii | −1,60σ | +1,42σ | +1,44σ | +95,7° | 4,017 / 3,521 meV | nicht erfüllt |
| −12,73° | B2a Im, neu | iii | −1,61σ | +1,60σ | +1,44σ | +95,0° | 4,029 / 3,532 meV | nicht erfüllt |
| +27,73° | B2b Re, neu | iii | +0,15σ | +4,74σ | +1,40σ | +82,0° | 4,201 / 3,711 meV | nicht erfüllt |

Die Wolfram-Gegenprobe mit eigenem Massenfit bestätigt die Zeilen −27,73° (ii, iii) und −30° (iii) auf alle angegebenen Stellen.

**Teil D (blind).** S(2π) bildet alle Wurzeln auf ihr Negatives ab (H247).
- Die Lesarten η = (+,+,+) und η = Vorzeichen der Wurzeln sind invariant.
- Die Spinor-Lesart (Majorana-Phase π/2 für ν₁) ist **nicht** invariant: m_ββ springt von 3,613 auf 3,753 meV (Python; Wolfram 3,632 → 3,767 bei a = −δ_ν).
- **Die Spinor-Lesart ist damit ausgeschlossen.** Zwischen den beiden übrigen entscheidet die Orientierungsabbildung nicht. Die komplexe Konjugation
  kehrt alle Majorana-Phasen um, |m_ββ| bleibt.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt):**
  - Struktur von G_anti (Nabe Kopie 0, a als Kopplungsphase).
  - R(t) dreht a um −t bei festem δ.
  - Die Konjugation wirkt als (δ, a) → (−δ, a + 180°).
  - Das Fourier-Dual ist nicht eichinvariant; eichinvariant bleibt nur der Kern 3δ.
  - Die Spinor-Lesart der Majorana-Phase verletzt die S(2π)-Invarianz.
- **Gesetzt:** Kopie k ↔ Ladungsindex k, Kandidatenliste B1–B3, Anker der Nabe, Stärke-Regel (iii) (aus k466c), Vorzeichen von a.
- **Nachträglich:** F ist das Fourier-Dual, das T auf die Kopienverschiebung +1 abbildet, und hat die Steigung der Daten-Lesart. Das ist eine Lesart,
  keine Herleitung (F² = Parität).

## Was bleibt
- Das Vorzeichen der θ₁₂-Richtung ist dasselbe Bit wie die Orientierung der Fourier-Dualität zwischen Uhr und Verschiebung. Im jetzigen Modell legt es
  nichts fest. Ein Kandidat dafür ist eine Feldgleichung, die die beiden ℤ₃ nicht symmetrisch behandelt (die Leck-Energie ist symmetrisch).
- Ein neuer Vorhersagekandidat ist a = −δ_ν (Feld relativ zur Nabe) mit Regel (iii): θ₁₂ +0,36σ, θ₁₃ −1,22σ, δ_CP ≈ 100°. Gegenüber −30° ist das nicht
  besser; die Unterschiede liegen weit unter der heutigen Messgenauigkeit.
- Majorana: offen zwischen 3,44 und 3,94 meV (Bereich 3,40–3,94 über die Kandidaten im Fenster). Die Spinor-Lesart ist gestrichen.
- OP4 offen, OP1–OP3, OP5 unberührt.

Vergeben: H250, k467. Nächste frei: H251, k468 (vor Vergabe gegen `main` prüfen).
