# Vorab H528: Taut die S2-Leiter seit dem Urknall auf? γ_L als Zuwachs an Information je Fläche

**07.12.2026, vor der Rechnung festgeschrieben.** Nummern: H528, k760 (H527 bleibt für den Erkundungs-Thread „Frames im flachen
Vier-Sektoren-Bild“ frei; geprüft gegen `origin/main` 8de2ba2 und die offenen Zweige). Teilweise **nicht blind** (siehe unten).

## Anlass
Autor, 07.12.2026: „was wäre wenn das einfach der informationszuwachs seit dem urknall ist?“ — bezogen auf die Lesart aus H519:
γ_L = σ(Zählpunkt)/σ(eingefroren), also Entropie je Fläche der vollen S2-Leiter gegen die der eingefrorenen Leiter (nur j = ½).
Bild: Am Anfang ist nur die Grundstufe j = ½ besetzt, danach tauen die höheren Spins auf; γ_L wäre der Zuwachs an Information je
Fläche zwischen „frisch nach dem Urknall“ und „voll aufgetaut“. Die Idee ist nachträglich (der Wert γ_L ist bekannt).

## Hypothese H528
Es gibt im Bestand (S2 und ein wachsender Horizont, ohne neue Zahl) einen Antrieb, unter dem die Leiter vom eingefrorenen Zustand
(Verhältnis 1, β = 0) zum Zählpunkt (Verhältnis γ_L, β = β_sym) auftaut; das Auftauen ist vor der Nukleosynthese abgeschlossen und
hinterlässt höchstens Spuren, die mit H323 verträglich sind.

## Vorwissen geprüft
- **H319** (`beta_grenzfaelle_h319/`): β → 0 ⇔ nur Spin ½ (γ_L = 1); dort θ_W = 45°, m_W = 64,48 GeV, Ω_m = 0.
- **H321** (`spin_leiter_h321/`): Leiter β(j_max), 0 → 0,5494; ab j_max ≈ 10 acht Stellen; L4: R = nur j = ½, M = alle Spins,
  Zwischenstufen liegen auf der Höhenlinie zwischen R und M bei t = β(j_max). Keine Zeit in der Leiter.
- **H323** (`beta_lauf_h323/`): keine Bewegungsgleichung für β(t) im Bestand; d ln sin²θ_W/d ln β = −2,06; zulässige Laufrate heute
  |d ln β/d ln t| < 6,7·10⁻⁸ (α hängt an θ_W) bzw. < 1,9·10⁻⁶ (Massen); bei festem α und G_F nicht gebunden.
- **H519** (`restentropie_tachyon_h519/`): γ_T = Restentropie je Fläche (x → ∞), γ_L = σ(x_M)/σ(∞); KB2: endliches Chern–Simons-Niveau k
  eines Horizonts mit Λ > 0 schneidet j ≤ k/2 ab; ABCK nur bei k = 1, also beim kleinstmöglichen Horizont (eine Punktierung).
  Damals als „Richtung umgekehrt“ zur Zwei-Horizonte-Idee vermerkt; für die Auftau-Idee ist es die passende Richtung.
- **H358**: erster Term der Zählsumme 2^(1−γ_L) (Fehlbetrag der eingefrorenen Leiter bei festem γ).
- **H473** (Zeitpfeil/Dimension, widerlegt), **H516/H525** (OP5-Lauf, de-Sitter-Augenblick): keine Zeitgleichung für die Leiter.
- Suche nach „Urknall“, „auftau“, „thaw“ in `notes/research/` und `predictions/`: kein früherer Test eines zeitlichen Auftauens.

## Was gerechnet wird (k760, Python/mpmath; Gegenprobe k760b in Wolfram Language)
Einheiten: Fläche in Einheiten 8πγℓ_P², Stufen a_j = √(j(j+1)), Gewicht 2 je Spin (S2). Verhältnis R = S_voll/S_eingefroren bei festem γ.

- **D1 Chern–Simons-Abschnitt:** Ein Horizont der Fläche A hat Niveau k ∝ A (ENP/ABCK: k = A/(4πγℓ_P²)), Spins j ≤ k/2. R(k) ist die
  Leiter aus H321. Zeitbild: Hubble-Horizont im Strahlungszeitalter, A = 16π (c t)² (R_H = 2ct).
- **D2 endliche Fläche (Erneuerungszählung):** Zahl N(A) der Folgen von Punktierungen mit Σ a_j ≤ A, N(A) = 1 + Σ_j 2 N(A − a_j);
  eingefroren: nur j = ½. R(A) = ln N_voll(A)/ln N_eingefroren(A). Numerisch auf einem Raster (A bis einige Hundert), dazu die
  Asymptotik N ~ C e^{sA} mit C = 1/(s·Σ 2 a_j e^{−s a_j}) für große A. Gleiches Zeitbild.
- **D3 Temperatur (Kontrolle):** Boltzmann-Gewicht exp(−(a_j − a_½)/τ) zusätzlich in der Zählsumme, fallende Temperatur τ(t).
- Für D1 und D2: Zeitpunkt, an dem 1 − R/γ_L unter 10⁻², unter 7·10⁻⁸ (H323, α-Grenze) und unter 10⁻¹⁶ fällt; Restabweichung bei der
  Nukleosynthese (t = 1 s), am Ende einer Inflation mit H_inf = 6·10¹³ GeV und heute (Hubble-Fläche).
- Zwischenstufen: β, sin²θ_W (cot θ_W = γ_L), m_W, Ω_m = β² an den Stufen j_max = ½, 1, 3/2, 2, 5 und den zugehörigen Zeiten.
- K4: Gesamtentropie des Hubble-Horizonts (A/4) bei t_P, bei der Nukleosynthese und heute gegen den Faktor γ_L.

## Kriterien (vor der Rechnung)
- **K1 Antrieb:** D1 oder D2 gibt ohne neue Zahl (nur ℓ_P, γ und die Horizontfläche) ein monotones Auftauen von R = 1 beim kleinsten
  Horizont zu R → γ_L. D3 dient als Kontrolle; gibt D3 die Gegenrichtung (Abkühlen friert ein), zählt D3 nicht als Antrieb.
  Erfüllt, wenn D1 oder D2 monoton auftaut.
- **K2 Verträglichkeit mit H323:** Restabweichung |Δβ/β| bei t = 1 s und heute < 7·10⁻⁸ in D1 und D2.
- **K3 Spuren:** Gibt es eine Epoche nach dem Ende einer Inflation (t ≳ 10⁻³² s) oder in beobachtbarer Zeit, in der |Δβ/β| > 10⁻⁸ ist?
  Ja ⇒ messbare Spur (benennen); nein ⇒ keine Spur.
- **K4 Abgrenzung:** Faktor des Gesamtzuwachses der Horizontentropie gegen γ_L (nur festhalten).

**Urteil:** trägt, wenn K1 und K2 erfüllt sind und K3 eine prüfbare Spur liefert oder ein Seed-Eintrag hergeleitet wird.
Trägt teilweise, wenn K1 und K2 erfüllt sind, aber keine Spur und kein Seed-Eintrag fällt (dann ist das Zeitbild eine verträgliche
Lesart, also im Kern eine Umbenennung des Nenners von Z1 als „Anfangszustand“). Widerlegt, wenn K1 nicht erfüllt ist (nur D3 oder nur
mit neuer Zahl) oder K2 verletzt ist.

## Nicht blind
- D1 ist die Leiter aus H321 mit einer Zeitachse; dass sie bei Horizonten von wenigen Planck-Flächen auftaut, folgt aus H319/H321/H519.
- Dass Abkühlen Stufen einfriert und nicht auftaut (D3), ist Standardthermodynamik und vorab erwartet.
- Blind ist: wie schnell D2 konvergiert (Potenz- statt Exponentialgesetz), die Zeitpunkte, die Restabweichungen und K3.

## Seed-Liste
Könnte senken: Z1 (Wortlaut „Nenner liest den eingefrorenen Zustand“), falls der eingefrorene Zustand als Anfangszustand aus dem Bestand
folgt *und* das das Verhältnis heute als Lorentz-Faktor festlegt. Erwartung: Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen).
