# Vorab H335 (k562): Was macht der Frame-Tausch der Feldgleichung auf dem farbigen Block?

Stand 01.12.2026, **vor der Rechnung**. Anlass: Autor, 01.12.2026, 23:19 MEZ: „dann lass uns an der feldgleichung arbeiten, ein paar punkte haben
wir da doch schon, oder?“ (Weggabel H334, Option 2: offene Frage aus k376, warum der Frame-Tausch J nur bei Quarks gebrochen ist). Bezug OP3, OP4.
Nummern H335 und k562 gegen `main` geprüft (frei; keine offenen PRs). Register und Festschreibung H333 bleiben unberührt; es wird nichts
nachjustiert.

## Vorwissen geprüft
- **k376:** K = (1 + tan²θ)/3; K ≠ ⅔ der Quarks ist ein J-Bruch, kein Bruch der Dreiersymmetrie. Daten bei M_Z: K_d = 0,7478 ± 0,0011,
  K_u = 0,8876 ± 0,0008.
- **H178 (k377):** Im Oktonionen-Potential (U = e₇) ist J auf {1, U} eine Spiegelung (Fixpunkt 45°), auf den Farbrichtungen J² = −1, keine feste
  Richtung. Lesart „J legt den Winkel nur für farblose Felder fest“; Größe der Abweichung angepasst. **Nicht** an der Feldgleichung D_θ geprüft.
- **H320 (k544):** In D_θ ist der Frame-Tausch J3 (Kern z ↦ i z̄, Richtungen w ↦ i w̄); Raumspiegelung mit θ ↦ −θ.
- **H322 (k550):** Tausch X(θ₀, k) = ψ^k S(θ₀) C. Die Wahlen (θ₀, k) mit Kern-Achse ±45° auf dem Leptonblock sind (π/3, 1), (π, 0), (π, 1),
  (π, 2), (5π/3, 2) (modulo 2π). Ablesung a_k = cos κ + cos(δ + 2πk/3) für F = cos κ + sin κ e₈ + u_δ(p); K = ⅓ + 1/(6 cos²κ),
  K = ⅔ ⇔ κ = 45°.
- **H327 (k554):** D_θ = S(θ) D₀ S(−θ); G erzeugt die Familie, Raten 3/2 (Kern) und ½ (Richtungen).
- **H328 (k555):** ψ_c = R(e_c) bildet den Leptonblock H_n = span(1, e₇, e₈, e₁₅) auf drei Bildräume V_c im farbigen Block ab; H = I·G ist dort
  überall ½. Der Kern landet auf Richtungen; die Ablesung ist im Bild nicht definiert.
- **H334 (k561):** Up und Down unterscheiden sich im Bestand nur durch die Ladung Q_* (OP3-Modul, Spektrum ⅓, ⅔ auf dem farbigen Block).

## Frage
Der Tausch legt auf dem Leptonblock den Kern bei 45° fest, und zwar für alle fünf Wahlen (θ₀, k) gleich. Gilt das auf den Bildern V_c auch?
Wenn nicht: Ist das der Mechanismus „J gilt bei Leptonen, nicht bei Quarks“, und gibt er eine Zahl für K_d, K_u?

## Erwartung auf Papier (nicht blind)
Die Achse einer Spiegelung „Drehung um α mal Konjugation“ liegt bei α/2. Auf dem Kern dreht S(θ₀) mit Rate 3/2, auf den Bildern nur mit ½, und ψ^k
dreht die Bilder zusätzlich (den Kern nicht). Erwartet werden daher **verschiedene Achsen für verschiedene (θ₀, k)** auf V_c, etwa 15°, 45°, 75°
(Vorzeichen und Lage aus ψ_c offen). Ob die Bilder unter den X überhaupt fest sind, ist nicht vorgerechnet.

## Schritte (k562 Python, k562b Wolfram exakt)
- **Teil A (Struktur).** Für die fünf Wahlen (θ₀, k) aus H322 und für J3: Lassen sie jeden der drei Räume V_c fest? Involution auf V_c?
  Zusätzlich J = L(e₈)⁻¹R(e₈) aus k550: J² auf Kern, Lepton-Richtungen und V_c (Prüfung von H178 in 𝕊).
- **Teil B (feste Lagen).** Quarkfeld F_q = ψ_c(F), F = cos κ + sin κ e₈ + u_δ(e₇), κ und δ gemessen in der Bildbasis ψ_c(·). Für jede Wahl:
  feste Achse des Kernbilds (κ modulo 180°) und der Richtung, je V_c, für ψ_c = R(e_c) mit allen 12 farbigen c.
- **Teil C (Zahl).** An jedem festen Kernbild K = ⅓ + 1/(6 cos²κ) (Ablesung über ψ_c⁻¹ übertragen; das ist eine **Lesart**, gesetzt) gegen
  K_d, K_u.
- **Teil D (Up/Down).** Vertauschen die X und J3 mit Q_*, oder bilden sie die Eigenräume Q = ⅓ und Q = ⅔ aufeinander ab? Liegen die festen
  Kernbilder in den beiden Ladungsklassen verschieden?

## Kriterien (fest)
- **K1 (Struktur):** Alle fünf X lassen jedes V_c fest und sind dort Involutionen.
- **K2 (Mehrdeutigkeit = Bruch):** Auf V_c liegen die festen Kernachsen der fünf X **nicht** alle bei ±45° bzw. nicht alle gleich, während sie auf dem
  Leptonblock gleich sind.
- **K3 (Zahl):** Eine feste Lage gibt K innerhalb 3σ von K_d oder K_u.
- **K4 (Up/Down):** Die festen Lagen oder die Wirkung der X unterscheiden die Ladungsklassen Q_* = ⅓ und ⅔.

## Urteil (fest)
- **trägt**, wenn K1 bis K4 erfüllt sind.
- **trägt teilweise**, wenn K1 und K2 erfüllt sind (struktureller Grund, warum der Tausch auf den Quarks keine eindeutige Bedingung stellt), K3 oder
  K4 aber nicht.
- **widerlegt**, wenn K2 nicht erfüllt ist (Tausch auf den Bildern genauso eindeutig wie auf den Leptonen, Kernbild bei 45°: dann kommt der
  J-Bruch nicht aus der Struktur des Tauschs) oder K1 nicht erfüllt ist.

## Grenzen (vorab)
Nur die Tausch-Familie aus H322 und J3; Bildabbildungen nur ψ_c = R(e_c); Ablesung im Bild übertragen (Lesart). D_θ ohne Massenterm und Kopplung.
Ein Treffer in K3 wäre nachträglich zu prüfen (Zufallskontrolle über verschobene Ziele), bevor er als Befund zählt.
