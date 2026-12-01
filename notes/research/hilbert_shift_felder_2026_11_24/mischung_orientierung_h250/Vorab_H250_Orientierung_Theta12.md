# Vorab H250 (k467): Legt eine kanonische Orientierungsabbildung das Vorzeichen der θ₁₂-Richtung fest?

**Datum:** 2026-11-28, vor der Rechnung committet. **Anlass:** Marc „push und weiter“ (23:56 MEZ) nach H249; Auftrag des Koordinators: eine kanonische
Abbildung zwischen dem Halbwinkel des Feldes (H247) und der Ebene G_anti (H246) suchen, die das Vorzeichen der θ₁₂-Richtung ohne Daten festlegt, und die
Majorana-Lesart mitprüfen. Nummern H250/k467 gegen `origin/main` geprüft (zuletzt vergeben H249/k466).

## Vorwissen geprüft
- **H246/k463, k463c:** In G_anti = span{K₂, e₂} trifft X(a) = cos a·K₂ + sin a·e₂ den Datenwert sin²θ₁₂ bei a = −29,47° (κ an θ₁₃ gepinnt).
- **H249/k466:** ℤ₃ (Konjugation mit T) dreht G_anti um genau −120°. Die Halbschritte liegen bei ±30°, ±90°, ±150°; −30° liegt 0,53° neben dem Datenwert.
  Das Vorzeichen −30° war gesetzt. Majorana-Lesart offen: m_ββ 3,400 meV (η = Vorzeichen der Wurzeln) bzw. 3,899 meV (η = +,+,+) bei κ = tan x.
- **k466c (nachträglich, nicht gewertet):** Bei a = −30° mit κ = tan x / cos a (K₂-Anteil bleibt tan x) liegen θ₁₃ −1,09σ, θ₁₂ +0,14σ,
  θ₂₃ +1,44σ, δ_CP = +101,16°, m_ββ 3,924 / 3,428 meV. **Diese Zahlen sind bekannt. Sie können hier kein blinder Test mehr sein**; blind kann nur
  die Herleitung von Lage und Vorzeichen sein und jede Zahl an einem Winkel, der nicht −30° ist.
- **Aus der k466-Ausgabe bekannt (Ladungsbasis, Spalten = T-Eigenvektoren zu ω⁰, ω¹, ω²):** X(a) hat nur die Einträge (0,1) = −(i/2)e^{ia} und
  (0,2) = −(i/2)e^{−ia} (plus hermitesch konjugiert); der Eintrag (1,2) ist 0. **G_anti koppelt also nur Kopie 0 an die Kopien 1 und 2**
  (Kopie 0 ist „Nabe“), und a ist die halbe Phasendifferenz der beiden Kopplungen.
- **H173/H249:** Kopie k ↔ Ladungsindex k, denn C(ρ, δ) hat auf dem T-Eigenvektor zu ω^k den Eigenwert 1 + √2ρ·cos(δ + 2πk/3) = 1 + √2ρ·o_k.
  Re-Baum bei δ_ν = π/6 (o₂ = 0), Daten δ_ν = π/6 − x; Im-Sektor δ_e = π/12 − x; θ_ν − θ_e = π/6 (θ = 2δ).
- **H247:** Spin-Lift S(θ), Feld trägt δ = θ/2, Kern 3δ; S(2π) = −1.

## Vor der Rechnung von Hand festgestellt (nicht blind)
- V1: Es gibt zwei verschiedene ℤ₃ auf dem Ladungsraum. (i) Konjugation mit T (Uhr in der Ladungsbasis): lässt C(ρ, δ) und δ fest und dreht G_anti um
  −120°. (ii) Umbenennung der Kopien k → k+1 (Verschiebung in der Ladungsbasis): verschiebt δ um 2π/3, führt aber aus G_anti heraus, weil sie die Nabe
  wechselt. δ und a sind also Phasen unter zwei zueinander Fourier-dualen ℤ₃ (Uhr und Verschiebung).
- V2: Die Mehrdeutigkeit der Ladungsbasis (Phasen der Eigenvektoren) ist die Konjugation mit unitären Zirkulanten U(T). Sie lässt C fest. Ihre reelle
  Untergruppe (Drehungen R(t) um die Achse von T, T = R(2π/3)) erhält G_anti und dreht a um −t. **Der Winkel a ist also nur relativ zum neutralen Sektor
  physikalisch** (K₂ ist über U_ν definiert), nicht relativ zum geladenen Sektor allein.
- V3: Eine Fourier-Abbildung zwischen Uhr und Verschiebung gibt es in zwei Orientierungen (F und F⁻¹ = F·Parität). Erwartung: Die Orientierung ist
  genau das offene Bit (Parität k → −k, gleichwertig komplexe Konjugation), außer eine weitere Struktur (Nabe, neutraler Sektor, Spinorbild) zeichnet
  eine Orientierung aus.

## Tests und Kriterien
**Teil A (blind): Wirkungen auf das Paar (δ, a).** Numerisch und exakt berechnen, wie die folgenden Operationen auf δ (Feld des geladenen Sektors) und
auf a (Störrichtung in G_anti) wirken und ob sie G_anti erhalten: (1) Konjugation mit T, (2) reelle Zirkulantendrehung R(t), (3) Kopien-Umbenennung,
(4) komplexe Konjugation, (5) Transposition, (6) diskrete Fourier-Abbildung der Ladungsbasis (kanonische DFT-Phasen mit dem Vorzeichen D aus T = DPD) in
beiden Orientierungen, (7) Umeichung der Eigenvektorphasen. Bericht als Tabelle.

**Teil B (blind): kanonische Kandidaten für a.** Vorab festgelegt, keine weiteren:
- **B1 Fourier-Dual:** P(δ) = F·Φ(δ)·F⁻¹ mit Φ(δ) = e^{iδ}T + e^{−iδ}T², projiziert auf G_anti; a_F(δ) = Winkel der Projektion. Eingesetzt für δ = δ_ν
  und δ = δ_e, beide Orientierungen von F.
- **B2 Nabe:** Die Nabe von G_anti ist Kopie 0. Das Feld wird an der Kopie verankert, an der es im Baum senkrecht steht bzw. anliegt (N2 aus H249:
  Re-Baum senkrecht auf Kopie 2, 30° neben Kopie 0). a = Abstand des Feldes von der Nabe, mit der Orientierung, die die Kopplungsphase zu Kopie 1 (e^{ia})
  mit der Lage von Kopie 1 im δ-Kreis (o₁ = cos(δ + 2π/3)) gleichsinnig macht.
- **B3 Relativwinkel der Sektoren:** a = ±2(δ_ν − δ_e) = ±π/6 bzw. ±(δ_ν − δ_e) = ±π/12 (Vorzeichen aus derselben Orientierungsregel wie B2).

**Kriterium „kanonisch“:** Ein Kandidat zählt nur, wenn sein Ergebnis von den Konventionen in Teil A (7) (Eigenvektorphasen) und von der Wahl der
Orientierung unabhängig ist (modulo der ℤ₆-Bilder, die die Physik nicht ändern), oder wenn genau eine Orientierung durch eine Struktur aus Teil A
ausgezeichnet wird. Sonst: „nicht kanonisch“, Vorzeichen bleibt gesetzt.

**Teil C (Zahlen, blind nur wo neu):** Für jeden kanonischen Kandidaten mit a_pred ≠ −30° das volle Modell (Maschinerie k463/k466 unverändert) mit zwei
Stärke-Regeln: (ii) κ = tan x·|K-2| (H249) und (iii) κ = tan x·|K-2| / cos a (K₂-Anteil = tan x; **Regel nachträglich aus k466c, gesetzt**). Ausgabe
θ₁₃, θ₁₂, θ₂₃, δ_CP, J, Majorana-Phasen, m_ββ. Für a_pred = −30° werden die k466c-Zahlen nur wiederholt und als „nicht blind“ geführt.
Kriterium C: sin²θ₁₂ innerhalb 1σ, θ₁₃ und θ₂₃ innerhalb 2σ, |sin δ| > 0,9.

**Teil D (blind): Majorana-Lesart.** Drei Lesarten: η = (+,+,+) (M = μ²N̂²), η = Vorzeichen der Wurzeln (M = μ²N̂|N̂|), Spinor-Lesart (negative Wurzel
trägt im Halbwinkelbild die Phase e^{iπ/2} statt e^{iπ}, Majorana-Phase des ν₁ = π/2). Kriterium D: Die Orientierungsabbildung legt die Lesart fest,
wenn genau eine Lesart mit den in Teil A als Symmetrie des Datenpunkts erkannten Operationen verträglich ist. m_ββ aller drei Lesarten wird berichtet.

**Zufallskontrolle:** Für 1000 zufällige unitäre Umeichungen der Ladungsbasis (Teil A (7)) und zufällige Fourier-Phasen wird der Kandidat B1 neu
berechnet; berichtet wird die Streuung von a_F. Look-elsewhere: Zahl der Kandidaten × Breite des 1σ-Fensters in a (aus H249: 6,9 % des Kreises).

**Gesamturteil:** trägt = mindestens ein Kandidat kanonisch, a_pred im 1σ-Fenster und Kriterium C erfüllt; trägt teilweise = Lage festgelegt, Vorzeichen
nicht (oder umgekehrt), oder D nicht festgelegt; widerlegt = kein kanonischer Kandidat oder kanonischer Kandidat außerhalb des 1σ-Fensters.
**Erwartung vorab: trägt teilweise**, weil die Fourier-Orientierung (V3) dem offenen Bit entspricht.

## Werkzeuge
Python `k467_test_h250.py` → `k467_out.txt` (Maschinerie k463/k466 eingebunden, unverändert); Wolfram `k467b_gegenprobe.wl` → `k467b_out.txt` (Teil A
exakt, B1 symbolisch in δ, Majorana-Lesarten). Qiskit und HDL-Vergleich nicht einschlägig.

## Gesetzt
Alles aus H173, H205–H207, H227, H246, H247, H249; Kopie k ↔ Ladungsindex k; die Kandidatenliste B1–B3; in C die Stärke-Regel (iii) (nachträglich). OP3/OP4
bleiben offen; Kopien = Generationen bleibt ungezeigt.
