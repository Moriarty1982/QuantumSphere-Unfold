# H380 · Ist der Kernanteil ½ (Kern bei 45°, Z2) die faire Hälfte eines HC des Bestands? Vorab-Notiz

03.12.2026, vor der Rechnung. Auftrag: Wahl des Autors auf der Karte „H380: Kernanteil ½ aus dem HC“ (nach H379). Rechnung k608.
Seed-Eintrag, den der Test senken könnte: **Z2** (K = ⅔, Kern bei 45°). Berührt den angehaltenen Strang „t = it“ (H317, H318, H322);
der Autor hat die Wiederaufnahme auf der Karte gewählt.

## Frage
H379 hat gezeigt: K = ⅔ heißt, dass der Wurzelvektor √m zur Hälfte im Kern und zur Hälfte im Dublett liegt (Kernanteil ½). Ein HC des
Bestands teilt exakt ½ : ½ (H311: Projektor ½(1 + j) nur mit gleichen Hälften idempotent; H324: aus HS(0) ½ : ½ für jede Stärke).
Sind Kern und Dublett (bzw. im Feld die zwei Achsen 1 und e₈ des Kerns) die zwei Hälften eines HC des Bestands, und erzwingt der Bestand,
dass der Kern für diesen HC fair ist? Dann wäre 45° hergeleitet.

## Vorwissen geprüft
- H247 (`spin_lift_kreis_h247/`): Feld F = z + u_δ mit Einheitskern z = cos κ + e₈ sin κ und Einheitsrichtung; Ablesung
  √m_k ∝ cos κ + cos(δ + 2πk/3) (so auch k550). K = ⅔ ⇔ cos²κ = ½; 45° aus den Daten gesetzt.
- H290 (`komplexe_sprache_h290/`): (F/√2)³ = −1 ⇔ Kern bei ±45° (Umformulierung).
- H311 (`hc_zwei_haelften_h311/`): HC-Projektor c + d·j idempotent nur mit c = d = ½; blockungerade Einheiten erst ab drei Wänden an der
  äußeren Spiegelwand; Kern-Kompensator ½(1 + J) hat keine.
- H317, H318, H322 (`zeit_tausch_stoss_h317/`, `tiefen_erzeuger_h318/`, `postulat_tausch_h322/`): Kern bei 45° ist fest unter dem Tausch
  X_T = S(π/3)∘C (eingeschränktes Postulat T1); Polarisation 1 ∓ i·e₈ gegen Koide-Kern (1 ± e₈)/√2 unterscheidet sich um einen Faktor i;
  als Symmetrie des ganzen Feldes gibt der Tausch den Baum (widerlegt).
- H324 (`stoss_entscheidung_h324/`): Zeitumkehr C (x₈ ↦ −x₈, z ↦ z̄) ist Automorphismus mit C·G·C = −G; HS(0) ist C-fest; der HC längs der
  Laufrichtung gibt ½ : ½, die Ausgänge sind C-Bilder.
- H358, H359 (`erster_stoss_schief_h358/`, `hc_gewichte_h359/`): kein schiefer erster Stoß; HC-Gewichte aus Stromerhaltung (S10).
- H379 (`zwei_drittel_h379/`): K = λ ⇔ θ = 45°; offen: den Kernanteil ½ mit etwas Natürlichem verbinden.
- Keine frühere Rechnung liest den Kernwinkel als Fairness eines HC (Suche nach „fair“, „Hälfte“, „45“ in den Ergebnis-Notizen seit H311).

## Ansatz und Teile
Sedenionen 𝕊 mit dem Produkt aus k253/k550, G = −½L(e₈) − R(e₈), J = L(e₈)⁻¹R(e₈), C = Konjugation der zweiten Hälfte (z ↦ z̄, w ↦ w̄),
Spin-Lift S(t) = exp(tG), Kopienphase ψ, Tausch X_T = S(π/3)∘C. Kern = span{1, e₈}.

- **A (exakt, nicht blind).** Auf dem Kern ist C die Spiegelung diag(1, −1); seine HC-Hälften sind die Achsen 1 und e₈. Gewichte
  w± = |½(1 ± C)z|² = ½(1 ± cos 2κ). Also: Kern fair unter der Zeitumkehr ⇔ cos 2κ = 0 ⇔ K = ⅔. Dazu die Identität im Wurzelraum:
  ⟨x, R_KD x⟩ ∝ cos 2κ für x = √m, R_KD = P_Kern − P_Dublett (H379 „Kernanteil ½“ = Fairness des Kerns unter C).
- **B1 (blind).** Welche reellen Operatoren des Bestands (Wörter der Länge ≤ 3 aus L(e₈), R(e₈), G, J, C, ψ, S(π/6), S(π/3), X_T und der
  vollen Konjugation K) lassen den Kern fest und antikommutieren dort mit C? Nur deren Eigenvektoren sind automatisch fair. Liste mit
  Wirkung auf dem Kern (Drehung oder Spiegelung) und den reellen Eigenachsen.
- **B2 (blind).** Kern aus dem C-festen Anfang 1 (HS(0)) durch einen Schritt des Bestands: S(t)·1 hat Kernwinkel 3t/2; welche
  Parameter des Bestands (π/6 der festen Gleichung D_π/6, π/3, 2π/3, Stoß ½ als tanh p = ½, Stärke m = ⅘ und m = 2β/(1 + β²) aus H324)
  liefern 45°, und ist der Parameter selbst gesetzt oder hergeleitet?
- **B3 (blind).** Die HC-Projektoren des Bestands, auf den Kern eingeschränkt: ½(1 + C), ½(1 + J), ½(1 + X_T), ½(1 + K), ½(1 + L(e))
  für die geteilten Einheiten e der Wandalgebra mit e² = +1 aus H311. Ihre Hälften im Kern und die Kernwinkel, bei denen sie fair sind.
- **C (Daten, Bericht).** κ_rück aus K_rück (H347): Abstand von 45° in σ; Gewicht w₊ − ½ des Datenkerns unter C.

## Kriterien (vor der Rechnung)
- **trägt:** Ein Operator oder Schritt des Bestands erzwingt ohne neue Setzung, dass der Kern unter C fair ist (z. B. der Kern ist reeller
  Eigenvektor eines Bestandsoperators, der auf dem Kern mit C antikommutiert, und der Bestand legt fest, dass der Kern so ein Eigenvektor ist;
  oder ein Schritt aus dem C-festen Anfang trifft 45° mit einem hergeleiteten Parameter). Dann fällt Z2.
- **trägt teilweise:** A gilt exakt (K = ⅔ ⇔ Kern fair unter der Zeitumkehr), aber die Fairness wird nur durch schon gesetzte Stücke erzwungen
  (X_T bzw. T1, der Faktor i bei den Eigenvektoren von G, ein gewählter Parameter wie π/6). Zahl gleich.
- **widerlegt:** A gilt nicht (die Hälften des Zeitumkehr-HC sind nicht die Größen der Koide-Ablesung) oder kein HC des Bestands hat auf dem
  Kern zwei gleich große Hälften.

## Erwartung (offen: A und Teile von B nicht blind)
Auf Papier: A gilt. L(e₈) und G drehen den Kern um 90° bzw. um 3t/2 und antikommutieren mit C, haben aber keine reellen Eigenvektoren (nur
1 ∓ i·e₈, der Faktor i aus H318). Reelle Spiegelungen, die mit C antikommutieren, sind die an den 45°-Achsen, also X_T (T1). S(π/6)·1 liegt
bei 45°, π/6 ist aber genau die feste Gleichung aus H322, also gewählt. Erwartet: **trägt teilweise**, Seed-Zahl gleich. Blind sind die
vollständige Liste in B1, die Kernwinkel in B2 für die Stoßparameter und die Hälften der Projektoren in B3.

## Werkzeuge
Hauptrechnung Wolfram exakt (`k608_kern_hc.wl` → `k608_out.txt`). Gegenprobe Python (`k608b_gegenprobe.py` → `k608b_out.txt`) durch einen
unabhängigen Subagenten ohne Einblick in das Wolfram-Skript, dazu Qiskit für A (Kern als Qubit, Messung in der C-Basis: Gewicht cos²κ).
