# Vorab-Notiz H295 (k512): Ist die Lage „keine Gerade“ mit H242 und H265 verträglich, und ist i = ±2G eine eigene Wahl?

Stand 29.11.2026, vor der Rechnung. Anlass: Weggabel 2 aus H293, vom Autor freigegeben („weiter“). Bezug: OP4 (Setzung SÂ); H242, H264,
H265, H269, H290, H291, H293. Nummern H295 und k512 gegen `main` und die offenen Zweige geprüft.

## Frage
H293: Mit Strömen als Kommutatoren gibt jede Lage (N), die keine Gerade ist, σ = +1 (Datenzweig), jede Gerade (G) σ = −1. Offen blieben:
1. **ε:** T5(c) in H293 drehte σ mit i := −2G. Ist das eine eigene Wahl?
2. **H265:** „Kopie = Generation“ (π = id) und die Fenster-Bijektionen. Hängt σ an der Bijektion π (Ort → Kopie)?
3. **H242:** Die alte Kern-Definition (K₃ := K₁K₂, e₃ := e₁e₂) ist eine Gerade. Passt sie zu (N)?
4. Hat das Komplement der Strom-Geraden Platz für eine vierte Generation?

## Vorwissen geprüft
- **H242:** Kern-Tripel schließt als Quaternion-Algebra genau bei Σα ≡ 0 (mod π); Phasenregel α₃ = −(α₁ + α₂). Die Kerne stehen dort für die
  Sektoren Materie, Tachyon (Dual), Photon (Lichtpunkt); dass sie Generationen sind, blieb offen.
- **H265:** π = id folgt aus N̂ und Knotenkopie; im Fenster liegen π = id und (0 1). T4: C01·C12·C20 ∝ e^{−3iδ}; i ↔ +e₈ und L(e₈) sind
  **eine** Wahl.
- **H269:** exp(θG)u(φ, n) = u(φ − θ/2, n); gesetzt i := 2G („eine Drehung“).
- **H290:** Auf ℂ⁷ ist G = −i/2; Produktformel mit z̄₁w₂ + z₂w₁: Linksmultiplikation des Kerns ist antilinear, Rechtsmultiplikation linear.
- **H291:** Für drei Felder, die keine Gerade bilden, sieht der Kern erst ab Grad 6 etwas: 2(α_a − α_b) und 2(α_a + α_b + α_c).
- **H293:** σ · sign(δ) · ε · ℓ = +1.

## Schon auf Papier (nicht blind)
- **Zu 1.** Auf den Richtungen ist R(e₈) = −L(e₈), also 2G = L(e₈) und −2G = R(e₈). Im Modell ist das i der Brannen-Phase e^{iδ} dasselbe
  wie das i in j_ab = i(E_ab − E_ba). Bildet man es auf **einen** Operator I ab und erzeugt die Phase mit demselben I (Felder exp(δI)·U_k(0),
  Flavor-i = I), dann ist I = −2G gleich (b) und (c) aus H293 zusammen, und σ bleibt. **Erwartung: Unter einem ℂ-linearen Wörterbuch ist σ
  unabhängig von L/R; ε ist dann keine eigene Wahl.** T5(c) allein entspricht einem antilinearen Wörterbuch (Phase mit I, Algebra mit −I).
- **Zu 2.** Gerade Permutationen verschieben δ um 2π/3 (sin 6δ unverändert), ungerade sind H293 T5(a). Erwartung: σ für alle sechs π gleich.
- **Zu 3.** Die Ströme von (N) liegen auf einer Geraden mit den Phasen β_c = 2πc/3 + 2δ, Σβ ≡ 6δ. Das Schlusskriterium aus H242 ist |sin 6δ|,
  die Darstellungsbedingung aus H293 cos 6δ = 0. Am Baum schließt das Strom-Tripel also **nicht** als Quaternion-Algebra, sondern mit dem um
  90° gedrehten Produkt: K₃ = ±(2G)·K₁K₂. Erwartung: Die Kern-Definition gilt für die Ströme in dieser gedrehten Form.
- **Zu 4.** Für vier Felder verlangt jede der vier Tripel-Relationen 2(α_a + α_b + α_c) ≡ π/2 (mod π). Mit drei Phasen im Abstand 2π/3 müsste
  die vierte Phase zu allen dreien kongruent mod π/2 sein. Erwartung: **keine** vierte Generation in der Darstellung.

Damit sind die Erwartungen zu allen vier Fragen vorab notiert; **die Rechnung ist überwiegend nicht blind** und dient als exakte Kontrolle.
Blind sind nur die Zahlenwerte in T5 und die Vollständigkeit der Abzählungen.

## Tests
- **T1 (ε):** Für I ∈ {L(e₈), R(e₈)}: Felder exp(δI)U_k(0) mit U_k(0) = u(2πk/3, n_k), Flavor-i = I; σ bei δ = π/12 für alle 1344 Fälle (N)
  und 336 Fälle (G). Dazu die zwei antilinearen Paarungen (Phase mit I, Algebra mit −I). Vorprüfung: L(e₈) = 2G, R(e₈) = −2G auf den
  Richtungen.
- **T2 (π):** σ für alle 6 Bijektionen π (Phasen 2ππ(k)/3 − δ), alle Fälle beider Lagen.
- **T3 (H242):** Für die Ströme K₁ = Y₁₂, K₂ = Y₀₂, K₃ = Y₀₁ in (N): Rechtwinkligkeit; Phase von K₁K₂ gegen K₃; Schlussrest von
  span{1, K₁, K₂, K₃} über δ; Rest von K₁K₂ ∓ (2G)K₃ am Baum. Dasselbe für die Felder selbst in (G) und (N).
- **T4 (vierte Richtung):** n₃ := (n₀n₁)n₂; viertes Feld u(α₃, n₃); sechs Ströme; Prüfgleichung für die Algebra so(4) (j_ab, a < b ∈ 0..3)
  mit gemeinsamem λ > 0; kleinster Rest über α₃ ∈ [0°, 360°) und σ, bei δ = π/12. Kontrolle: Rest der drei alten Relationen allein.
- **T5 (Kernphase, blind in den Werten):** Niedrigste Kernwörter am Baum δ = π/12: für (G) die Tripel-Wörter (Phase ∓3δ), für (N) die
  Wörter vom Grad 6 aus H291 (Phase ∓6δ); Winkel im Kern für beide Klammerungen. Bericht, kein Kriterium.
- **T6 (nicht blind):** Gesamtmodell für π = id und (0 1) mit s = +1 (k485), nur als Bezug zu H265.

## Kriterien
- **K1:** T1: σ(N) = +1 und σ(G) = −1 für I = L(e₈) **und** I = R(e₈) in allen Fällen; die antilinearen Paarungen drehen σ.
- **K2:** T2: σ für alle sechs π gleich, in allen Fällen.
- **K3:** T3: Die Ströme von (N) erfüllen am Baum K₁K₂ = ±(2G)K₃ exakt für alle drei zyklischen Relationen mit **einem** Vorzeichen.
- **K4:** T4: kleinster Rest der so(4)-Prüfgleichung über α₃ deutlich über 0 (> 0,1).
- **Urteil:** *trägt* (verträglich): K1 bis K4. *trägt teilweise:* K1 und K2, aber K3 oder K4 fällt. *widerlegt:* K1 oder K2 fällt (σ hängt an
  L/R trotz ℂ-linearem Wörterbuch oder an π).
- **Was „trägt“ hieße und was nicht:** (N) wäre mit dem Bestand verträglich, und statt des Vorzeichens ε bliebe die Forderung „das Wörterbuch
  ist ℂ-linear“. **Hergeleitet wäre (N) damit nicht.** SÂ bliebe im Register Setzung, bis der Autor entscheidet.

## Suchrichtung
Rückwärts: Gesucht ist ein Bestandsbefund, der (N) ausschließt oder erzwingt. Notwendig für einen Ausschluss wäre, dass H242 oder H265 die
Generationen auf eine Gerade legt. H242 legt die **Kerne** (Sektoren) auf eine Gerade, H265 handelt von Phasen, nicht von Richtungen. Ein
Ausschluss ist daher nicht zu erwarten; geprüft wird, ob die Kern-Gerade die Strom-Gerade sein kann.

## Werkzeugwahl
Python (numpy; Maschinerie k510, Gesamtmodell k485). Wolfram exakt: T1 und T3 symbolisch in δ, T4 symbolisch in α₃. Qiskit und HDL-Vergleich
nicht einschlägig.

## Folge, vorab festgelegt
Register unverändert. Wiki und OP-Register nachziehen. Keine Companion-Runde ohne Entscheidung des Autors.
