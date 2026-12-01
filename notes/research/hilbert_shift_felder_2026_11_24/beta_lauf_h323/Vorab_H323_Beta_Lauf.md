# Vorab-Notiz H323: Läuft β_sym mit der Zeit, und verträgt sich das mit den Grenzen für die Drift von Naturkonstanten?

**Stand:** 2026-12-01, vor der Rechnung festgelegt. **Teilweise nicht blind:** Dass eine Kopplung von α an θ_W einen Lauf auf kosmischer
Zeitskala um viele Größenordnungen ausschließt, ist vorab überschlagen; der Lauf nach Ausweg (b) steht schon in v4.8.0-r17. **Blind** sind
die Empfindlichkeiten, die Zahlen je Epoche und die größten zulässigen Laufraten. Anlass, Autor am 01.12.2026, 12:58 MEZ: „wer sagt das es
dort anhält? es könnte lediglich unsere aktuelle gemessene geschwindigkeit zu einem zeitpunkt t!=0 sein.“ Nummern: H323 (H322 ist an den
Thread „Zeitrichtung aus dem ersten Stoß“ vergeben), k546, k546b.

## Vorwissen geprüft
- **Hauptkorpus:** `thm:dark-offset` nennt den Versatz „permanent“ und konstant (τ_n² = t_n² − β²); `thm:light-equil` rechnet mit
  v/c = β/t_n; `prop:H0-tension` und `prop:saturation` (beide archiviert) ließen β wachsen, von 0,527 bei z = 1100 auf 0,5493 heute und
  weiter gegen 1 („the universe moves continuously away from the photon frame“).
- **v4.8.0-r17 (Theoremlet r17.1):** Hält man Ω_M = β² zu allen Epochen fest, verlangt die gemessene Expansionsgeschichte dβ/dt < 0: β fällt
  von etwa 1 bei der Rekombination auf 0,558 heute und gegen 0 in der Zukunft. Drei Auswege: (a) Ω_M = β² gilt nur heute, (b) β läuft
  rückwärts, (c) andere Funktion. **Die Idee des Autors ist Ausweg (b).**
- **H96 (Vorab vom 6.11.):** Autorentscheidung für Ausweg (a), Epoche „heute“.
- **H319 bis H321:** c ist frame-fest; im Zählpostulat ist β eine Summe über Spins ohne Zeit; D_θ enthält kein Halte-Gesetz.
- **H276, H296:** Null-Fluss t = s; Feldregel als Bewegungsgleichung einer Ladung (im reinen E-Feld wächst die Rapidität linear).
- **k525:** β-Block des Registers (H15, H96, H9, H102, H42/H46). α steht nicht im Register.
- Eine Rechnung zur Drift von θ_W, α oder Massenverhältnissen bei laufendem β gibt es im Bestand nicht.
- Messgrenzen: **aus Vorwissen des Prüfers, als Größenordnungen, nicht nachgeschlagen** (bewusst großzügig gewählt, siehe unten).

## Aufbau
Skript `k546_test_h323.py` (Python, mpmath/numpy), Ausgabe `k546_out.txt`; Gegenprobe `k546b_gegenprobe.wl` (Wolfram Language:
Empfindlichkeiten symbolisch, Zahlen je Epoche unabhängig), Ausgabe `k546b_out.txt`. Qiskit und HDL-Vergleich nicht einschlägig.

**Laufgesetze (vorab fest).** t₀ = 13,8·10⁹ Jahre, H₀ = 67,4 km/s/Mpc, flaches ΛCDM mit Ω_M0 = β_sym², Ω_r = 9,1·10⁻⁵.
- G0: kein Lauf (Ausweg (a), Stand des Registers).
- G1: Ausweg (b), β(z)² = Ω_M(z) (bremsen).
- G2: archiviertes `prop:H0-tension`: β(1100) = 0,527, heute 0,5493 (beschleunigen; nur Endpunkte).
- G3: Feldregel im reinen E-Feld, β = tanh(a·t) mit a·t₀ = artanh β_sym (beschleunigen).
- G4: Null-Fluss, β = t/t₀ · β_sym (beschleunigen).
- G5: `thm:light-equil`, β ∝ 1/t (bremsen).
Die Zuordnung „Tiefe = kosmische Zeit“ in G3 und G4 ist eine Setzung des Prüfers; der Bestand nennt keine.

**Kopplungen (vorab fest).** Der Bestand sagt nur cot θ_W = γ_L (H15). Was dabei fest bleibt, ist offen; drei Fälle:
- S1: g und v fest. Dann α ∝ sin²θ_W.
- S2: α und G_F fest (g läuft mit). Dann ändert sich bei niedrigen Energien nur der neutrale Strom.
- S3: α und m_Z fest (wie die Registerzeile m_W = m_Z cos θ_W). Dann v ∝ sin 2θ_W, also G_F ∝ 1/sin² 2θ_W und alle Fermionmassen ∝ v;
  μ = m_p/m_e ∝ 1/v (Protonmasse überwiegend aus der QCD-Skala, fest gehalten).

**Grenzen (Größenordnungen, großzügig):** Atomuhren |α̇/α| < 10⁻¹⁷/Jahr, |μ̇/μ| < 10⁻¹⁶/Jahr; Oklo (vor 1,8·10⁹ Jahren) |Δα/α| < 10⁻⁷;
Quasar-Absorber (z = 1 bis 3) |Δα/α| < 10⁻⁵, |Δμ/μ| < 10⁻⁵; CMB (z = 1100) |Δα/α| < 10⁻², |Δm_e/m_e| < 10⁻¹; Nukleosynthese
|Δα/α| < 5·10⁻², |ΔG_F/G_F| < 5·10⁻².

**Gerechnet wird:**
- A: Empfindlichkeiten d ln X/d ln β für cos θ_W, sin²θ_W, sin 2θ_W, Ω_M, sin²θ₁₂, m_τ (H102), γ_M.
- B: für jedes Laufgesetz die heutige Rate x = d ln β/d ln t und β bei Oklo, z = 1, 2, 3, 1100 und zur Nukleosynthese (z = 4·10⁸).
- C: für jede Kopplung die vorhergesagte Drift gegen die Grenze, als Verhältnis.
- D: die größte Laufrate |x|, die jede Kopplung zulässt.
- E: innere Verträglichkeit: Passt ein Lauf zum Zählpostulat (zeitlos), zur Tiefe ½ ln 3 (fest) und zu H96 bei allen Epochen (Vorzeichen)?

## Hypothesen und Kriterien
- **K1 (Bewegungsgleichung):** erfüllt, wenn der Bestand eine Gleichung für β(t) samt Zeit-Zuordnung enthält, die ohne neue Setzung gilt.
- **K2 (Drift):** Ein Laufgesetz gilt in einer Kopplung als **ausgeschlossen**, wenn eine vorhergesagte Drift ihre Grenze um mehr als den
  Faktor 10 übersteigt, als **verträglich**, wenn alle darunter liegen, als **nicht gebunden**, wenn keine begrenzte Größe an β hängt.
- **Urteil:** *trägt*, wenn K1 erfüllt ist und ein Laufgesetz mit |x| ≥ 0,01 in allen drei Kopplungen verträglich oder nicht gebunden ist.
  *Trägt teilweise*, wenn ein solcher Lauf nur in einer Kopplung übrig bleibt, in der keine begrenzte Größe an β hängt, oder wenn K1 fehlt.
  *Widerlegt*, wenn jeder Lauf mit |x| ≥ 0,01 in allen drei Kopplungen ausgeschlossen ist.

## Erwartung des Prüfers
K1 nicht erfüllt (Ausweg (b) ist notiert, nicht gewählt; keine Zeit-Zuordnung der Tiefe). S1 und S3: ausgeschlossen um viele
Größenordnungen. S2: nicht gebunden. Urteil: trägt teilweise.

## Folge, vorab festgelegt
Register unverändert. Die Wahl zwischen Ausweg (a) und (b) bleibt beim Autor; ein Wechsel zu (b) wäre eine neue Setzung und änderte die
Lesart von H96 (nur mit Freigabe).
