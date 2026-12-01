# Vorab-Notiz H276 (k493): Folgt „innerer Feldwert = Lage in der äußeren Wand“ aus der Feldregel ψ′ = u w ψ?

**Stand:** 2026-11-29, vor der Rechnung festgelegt. **Überwiegend nicht blind** (Erkundung mit festem Urteilskriterium): Teil A und der Kern von
Teil B sind vor der Rechnung auf Papier überschlagen (siehe „Schon überschlagen“). Blind sind die Klassifikation über alle Vorzeichenmuster
(Teil C) und die Zahlen des Fensters in Teil D. Anlass: Marc, 29.11.2026, 12:59 MEZ: „den Test machen wir noch“ (Folgetest zu H275).
Nummern H276, k493 gegen `origin/main` (0bcbdc9) und alle Zweige geprüft.

## Frage
H275 ließ eine Setzung offen: „Der Feldwert der inneren Stufe ist die Lage in der Wand der äußeren Stufe, in Wandbreiten, mit Anschluss erster
Ordnung in der Mitte.“ Nur mit ihr wird die Rapidität ½ ln 3 selbst zu β_sym. Folgt sie aus der Feldregel ψ′ = u w ψ (k253), angewandt auf die
Wände des Turms (k449, k452)?

## Vorwissen geprüft
- **H275/k492** (`../rapiditaet_wand_h275/`): Wandgleichung = Boost-Gleichung; Additivität hergeleitet; Richtung nur mit der Setzung oben.
  Bestand: 1/γ_L = tanh(−ln β). Kandidat C6 (β = e^(−β)) liegt bei +97σ.
- **k253** (`../README.md`): Feldregel ψ̇ = uωψ in A_n, u Einheits-Imaginäre; dim Der = 0, 0, 3, 14, 14; L_u² = −1 nur bis 𝕆.
- **k449/k452**: Wand je Stufe, Produkt (a, b)(c, d) = (ac + g·d̄b, da + bc̄) mit g = ℓ² = ±1; g = +1 Spiegel (stabil, split), g = −1 Verdrehung.
  Offen dort: „woher die Verdrehung kommt“.
- **k405**: ℝ[ℤ₂] = ℝ⊕ℝj, j² = +1, Spiegel M ↔ T.
- **r70** (Wiki Forschungsstand, „Kugel der Feldzustände“): HC = ½(1 + σ_x) im Feld-Dublett; Frames als Höhe b_C: R 1, M 1/γ_L, P 0, T −1/γ_L;
  Portgewichte (1 ± b_C)/2; von R führen der Schub ε = artanh β_sym und die Dualitätsdrehung α mit tan α = β_sym auf die Höhe von M.
- **k395/k396**: Rückführregel x = (1−b)/(1+b) ist dort **gesetzt** (Wörterbuch b = 1/γ, x = β²).
- **H271**: tan ½ und arctan ½ (Dual-Frame-Lesarten) liegen außerhalb des Korridors.
- Suche nach „split-komplex“, „hyperbolisch“, „nilpotent“, „parabolisch“, „Nullrotation“ in `notes/research/hilbert_shift_felder_2026_11_24/` und im
  Wiki: split-komplex nur in k405/k449 (Algebra der zwei Bereiche); die Feldregel mit einer Einheit u² = +1 oder u² = 0 ist nirgends gerechnet.
- Zurückgestellte Ideen I1–I7: kein Auslöser trifft.

## Suchrichtung (rückwärts)
Ziel: ein Komponentenverhältnis, das **exakt linear** im Parameter der Regel ist. Für ψ(s) = exp(u w s) ψ₀ hängt das nur an u²: u² = −1 gibt
tan, u² = +1 gibt tanh, u² = 0 gibt die Identität (exp(u w s) = 1 + u w s). Notwendig ist also eine Einheit mit u² = 0. Die Rechnung prüft, ob der
Turm mit Wänden g = ±1 solche Einheiten enthält, welche Wandmuster sie brauchen und ob der Bestand sie für unseren Frame auszeichnet.

## Schon überschlagen (nicht blind)
- Spiegelwand (g = +1), u = j: Verhältnis j-Anteil zu 1-Anteil = tanh(ws); Verhältnis der Idempotent-Anteile e∓ = (1 ∓ j)/2 gleich e^(−2ws).
  Der Basiswechsel (1, j) ↔ (e₊, e₋) ist genau x = (1−b)/(1+b).
- Eine Spiegel- und eine Verdrehungseinheit, die antikommutieren: (i + j)² = 0. Für diese Null-Einheit ist das Verhältnis gleich ws.
- Vermutet: Zwei Spiegelwände geben als Produkt eine Verdrehung, (ℓ₁ℓ₂)² = −1.
- Für das Zählpostulat bräuchte die Familie in Teil D ein leicht negatives q² (Größenordnung −2·10⁻³).

## Aufbau (Skript `k493_test_h276.py`, Gegenprobe `k493b_gegenprobe.wl`)
- **Teil A, eine Wand (nicht blind):** Regel mit u = j (g = +1) und u = i (g = −1) im Dublett; Verhältnisse gegen tanh, tan, e^(−2ws); Abgleich mit
  dem Bestand: x = (1−b)/(1+b), γ_L = (1+x)/(1−x), Frames R, M, P, T als Punkte η_b = ∞, −ln β_sym, 0, −(−ln β_sym); die drei linearen Parameter
  desselben Frames M: η_b = −ln β, α = arctan β, ε = artanh β.
- **Teil B, Null-Einheit (Kern nicht blind):** Cayley–Dickson-Produkt aus k452 mit zwei Wänden (g₁, g₂) ∈ {±1}². Für jede Einheit
  u = c₁e₁ + c₂e₂ + c₃e₃: u² ausrechnen, Null-Einheiten suchen, exp(L_u s) numerisch gegen 1 + L_u s; Verhältnis der Komponenten gegen s.
- **Teil C, Klassifikation (blind):** alle Vorzeichenmuster für 1, 2 und 3 Wände: Quadrate aller Basiseinheiten, Zahl der Einheiten mit Quadrat
  +1/−1, Signatur der Form u ↦ u² auf den Imaginären, Existenz und Dimension des Null-Kegels; ob L_u² = (u²)·1 gilt (sonst schließt die Regel nicht).
  Gesondert: der reine Divisionsturm (alle g = −1) und der reine Spiegelturm (alle g = +1).
- **Teil D, Familie zwischen Spiegel und Verdrehung (blind in den Zahlen):** u = c_m j + c_t i mit q² = c_m² − c_t²; Verhältnis
  ρ(p) = tanh(q p)/q (für q² < 0: tan(|q| p)/|q|), Steigung 1 bei p = 0 für jedes q. Bei p = ½ ln 3: Fenster für q², in dem ρ im 2σ-Korridor
  [0,549074; 0,549784] liegt, und das q², das das Zählpostulat gäbe. **Kein Abgleich von q mit φ:** Das Fenster enthält jeden Wert von 0 bis zur
  Fenstergrenze, ein Vergleich wäre ohne Aussage (φ wird nicht angepasst).
- **Teil E, drei Lesarten derselben Tiefe:** p = ½ ln 3 ⇒ Spiegel ½, Null 0,5493, Verdrehung tan p; und umgekehrt für β_sym (Zählpostulat):
  tanh β_sym, arctan-, artanh-, −ln-Parameter. Liste fest, keine weiteren Kandidaten nach der Rechnung.

## Kriterien
- **K1:** Die Regel an der Spiegelwand gibt tanh und e^(−2ws) und reproduziert das Wörterbuch x = (1−b)/(1+b) samt Frame-Leiter exakt (Rest ≤ 10⁻¹²).
- **K2:** Im Turm mit Wänden g = ±1 gibt es eine Einheit u, für die die Regel ein Komponentenverhältnis exakt gleich w s liefert (Rest ≤ 10⁻¹²),
  und die Klassifikation nennt die nötigen Wandmuster.
- **K3:** Der Bestand zeichnet ohne neue Setzung aus, (i) dass an der Wand, über die M erreicht wird, Spiegel und Verdrehung gleich stark sind
  (u² = 0), und (ii) dass die Spiegel-Lesart derselben Tiefe ½ ist (eine unabhängig als ½ definierte Bestandsgröße von M, die im Korridor
  tanh β ∈ [0,499826; 0,500358] liegt). Typfestlegung vorab: P (1 : 1, b_C = 0) ist der Punkt gleicher Portgewichte, **nicht** automatisch
  „Spiegel und Verdrehung gleich stark“; das zählt nur, wenn die Rechnung es als dieselbe Bedingung ausweist.
- **Welcher Wert als Erfolg zählt:** ½ ln 3 nur mit K1–K3. Zählpostulat nur, wenn die Regel γ_L = 1,8646998 auf |Δβ| < 10⁻⁶ liefert, ohne die
  Zählsumme. Sonst „woanders“ mit σ-Lage.
- **Urteil:** *trägt*: K1–K3. *trägt teilweise*: K1 und K2 erfüllt, K3 nur mit Setzung. *widerlegt*: K2 scheitert (kein linearer Fluss aus der Regel)
  oder K1 scheitert.
- **Kontrollen:** Wolfram exakt (symbolische Nullreste) für A, B, D; Klassifikation in beiden Werkzeugen gleich; Alternativität/Assoziator der
  2-Wand-Algebren als Nebenkontrolle (Rest ≤ 10⁻¹²).

## Folge, vorab festgelegt
- *trägt*: ½ ln 3 wird hergeleitete Alternative; Entscheidung über das Register beim Autor.
- *trägt teilweise*: Register bleibt beim Zählpostulat. Festgehalten wird die verbleibende Setzung in ihrer schärfsten Form. Für Preprint und
  „One Object, Three Frames“ taugt, was unter K1 und K2 exakt hergeleitet ist (als Mathematik des Wandbilds, mit den Setzungen benannt).
- *widerlegt*: Die Setzung aus H275 folgt nicht aus der Feldregel; die Lorentz-Lesart bleibt Zahlennähe.
- OP1 bleibt in jedem Fall offen. Keine Companion-Runde aus diesem Thread (r81 baut der v5.7.0-Thread).

## Werkzeugwahl
Python (numpy, scipy.linalg.expm, mpmath) für Hauptrechnung und Klassifikation; Wolfram Language für exakte Algebra (symbolische Quadrate,
MatrixExp). Qiskit nicht (keine Schaltung). HDL-Vergleich nicht einschlägig.
