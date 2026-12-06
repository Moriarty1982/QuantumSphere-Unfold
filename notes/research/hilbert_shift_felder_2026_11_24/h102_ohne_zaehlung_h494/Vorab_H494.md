# Vorab-Notiz H494 · Trägt die Tau-Beziehung H102 eine Lesart, in der γ_M nicht aus der Zählung kommt?

**Stand:** 06.12.2026, vor der Rechnung festgelegt. Überwiegend nicht blind (je Kriterium vermerkt). Anlass: Der Autor wählte am 06.12.2026
um 03:48 MEZ auf der Entscheidungskarte „H102 ohne Zählung? (H494)“. Hypothese, Kriterien, Vorwissen und Urteil: Fable. Rechnung,
Gegenprobe und Fundstellen: kleines Modell (Sonnet-Subagent), Python `k725_h102_ohne_zaehlung_h494.py` → `k725_out.txt`, Wolfram
`k725b_gegenprobe.wl` → `k725b_out.txt`, Fundstellen `k725_fundstellen.md`.

## Frage
H102 setzt den Fluss der geladenen Leptonen auf Φ_e = 3θ_e = π/4 − γ_M/2 mit γ_M aus der Zählregel (m_τ = 1777,134 MeV, +2,3σ). In H492
lag m_τ näher am Messwert (+0,75σ), sobald γ_M nicht mehr gezählt war (E4), und in der stimmigen Zählung der Kette (E1) fiel H102 ganz.
Frage: Gibt es eine Lesart von H102, in der die Zahl an der Stelle von γ_M ohne Zählung aus dem Bestand kommt, und trägt der Bestand dafür
einen Grund? Dann wäre der Versatz φ (Seed-Eintrag Z3, bisher reine Messzahl) über θ_e = π/12 − φ an eine Modellgröße gebunden.

## Vorwissen geprüft
- `notes/research/op3_flux_two_thirds_2026_11_13.md` (Erkundung, nicht blind): Φ_e = 0,666674, ΔΦ = π/4 − Φ_e = 0,118724; Scan mit 154
  Versuchen, ein Treffer ΔΦ = γ_BI/2 (erwartet 0,34 zufällig); Selbstbezug Φ = K (Brannens δ = K/3 = 2/9) dort genannt und nach H1 als
  allgemeines Gesetz widerlegt (Quarks, laufende Massen), gilt bei Polmassen; kein Mechanismus für γ als Fluss gefunden.
- H102 (`notes/research/predictions/Vorab_Notiz_H102_Tau_Masse_aus_gamma.md`): nachträglich gefunden, Test nur gegen künftige Daten.
  Register v5.11.0: Platzhalter CT-002 (H102); φ = 0,0395773 und die Skala m_τ sind Messzahlen (Z3, Z6).
- Z2 (K = ⅔), Z4 (λ = ⅔), H379 (K = λ nur über θ = 45°), H386 (K = ⅔ aus S1 und Vorzeichen β > 0): der Wert ⅔ im Bestand.
- H273, H290, H291: gemeinsamer Versatz der Sektoren ist Setzung; φ ist feste Phase, Kandidatenmenge für φ aus dem Kern leer (bis Grad 7).
- H492: E4 gibt γ = 0,2374758 und m_τ = 1776,997 MeV; rückwärts bräuchte m_τ = 1776,93 MeV γ = 0,2374478 (2σ: [0,2373726; 0,2375229]).
- H355: 2, ½ und 3 sind in der Zählung eine Zahl; H271: ½ ln 3 = artanh ½.
Eine Prüfung von H102 mit Kandidaten ohne Zählung und mit Zufallsmaß gibt es seit dem Scan vom 13.11.2026 nicht.

## Aufbau
Formel von H102 wie in `k224_test_h102.py`: θ_e = (π/4 − γ/2)/3, ρ² aus m_e/m_μ, daraus m_τ. Zwei Bestimmungen der nötigen Zahl γ:
(i) aus m_τ = 1776,93 ± 0,09 MeV (Wert im Bestand); (ii) aus dem registrierten Versatz φ über θ_e = π/12 − φ, also γ = 6φ, mit der
Unsicherheit von φ, wie sie der Bestand angibt (Fundstelle nennen; fehlt sie, aus m_τ fortpflanzen und das sagen).

Kandidaten, vorab festgelegt (keine weiteren nach Sicht der Zahlen):
- **G1** Register: γ_M = γ_L γ_T aus der Zählung (Referenz).
- **G2** E4 aus H492: γ = cosh(2 artanh β_A)·γ_T, β_A = ½ ln 3 (nur T gezählt).
- **G3** Selbstbezug: Φ_e = K mit K = ⅔ (Z2), also γ = π/2 − 2K; gleichbedeutend θ_e = 2/9 und φ = π/12 − 2/9.
- **G4** Winkel der Tiefe: γ/2 = Winkel, dessen Sinus tanh η ist, geteilt durch die Zahl der Generationen mal Kern-Dimension, also
  γ = 2·arcsin(tanh η)/6 mit η = ½ ln 3 (arcsin ½ = π/6, γ = π/18). Mechanisch gebildet, ohne Blick auf den Zielwert.

Fester Scan (nur als Zufallsmaß, kein Kandidat): γ = q·X und γ = π/2 − 2·q·X mit q ∈ {1, ½, 2, ⅓, 3, ¼, 4, 1/6, 6, ⅔, 3/2} und
X ∈ {η, tanh η, e^{−2η}, arcsin(tanh η), η², η/π, ln 2, ln 2/π, ln 3/π, ln 3/(π√3), ln 2/(π√3), K} mit η = ½ ln 3, K = ⅔; 264 Versuche.

## Kriterien
- **K0 (Kontrolle):** G1 gibt θ_e = 0,2222106 und m_τ = 1777,134 MeV (± 0,001); die Rückwärtszahl aus H492 (0,2374478) wird reproduziert.
- **K1 (nicht blind für G1 bis G3):** je Kandidat γ, θ_e, φ = π/12 − θ_e, Koide-Wert K aus den drei Massen, m_τ, z gegen m_τ und Abstand zu
  Bestimmung (ii) in σ. Bekannt vor der Rechnung: G1 +2,3σ, G2 +0,75σ; G3 gibt γ = 0,2374630 und φ = 0,0395772 gegen Z3 = 0,0395773 (von
  Fable beim Schreiben überschlagen). Blind: G4, die genauen z-Werte von G3, Bestimmung (ii).
- **K2 (blind): Zufallsmaß.** Zahl der Scan-Treffer innerhalb 1σ und 2σ von Bestimmung (i), dazu die erwartete Zahl bei zufälligen Werten
  (logarithmisch gleichverteilt über den Wertebereich des Scans) und die Liste der Treffer.
- **K3 (Fundstellen): Grund im Bestand.** Für jeden Kandidaten innerhalb 2σ: Führt der Bestand eine Herleitung, die den Fluss Φ_e an
  diese Größe bindet (Status hergeleitet), oder nur eine Setzung oder gar nichts? Für G3 ausdrücklich: Was sagen H1, H379, H386 und die
  Notizen zum Platzdreieck über Φ_e = K, und gilt der Einwand aus H1 (laufende Massen, Quarks) für die Lepton-Lesart des Bestands?
- **K4 (blind):** Trennung der Kandidaten untereinander: welche Messgenauigkeit von m_τ trennt G1, G2, G3 paarweise mit 3σ, und was ist
  absehbar (Belle II, BES III; Quelle nennen oder als ungeprüft kennzeichnen).

## Entscheidung, vorab
- **trägt:** ein Kandidat ohne Zählung (G3 oder G4) liegt in beiden Bestimmungen innerhalb 1σ, und K3 findet im Bestand eine Herleitung
  der Bindung. Dann wäre Z3 an eine Modellgröße gebunden; die Streichung bliebe Entscheidung des Autors.
- **trägt teilweise:** G2 oder G3 liegt in beiden Bestimmungen innerhalb 2σ und näher am Messwert als G1, aber K3 findet nur eine Setzung
  oder nichts. Dann ist die Lesart mit den Daten verträglich, aber nicht begründet.
- **widerlegt:** kein Kandidat außer G1 liegt innerhalb 2σ, oder die Scan-Treffer in K2 liegen so dicht (mehr als das Dreifache der
  Kandidaten G2 bis G4 innerhalb 1σ), dass die Nähe von G2 und G3 nichts aussagt.

## Folge, vorab festgelegt
Das Register bleibt unverändert; H102 bleibt, wie am 13.11.2026 festgeschrieben, ein Test gegen künftige Daten mit γ_M aus der Zählung.
Ein besserer Sitz eines anderen Kandidaten ist nachträglich und kein Beleg. φ bleibt Messzahl, solange kein Grund hergeleitet ist. Die
Ruheregel für φ (Strang vom Autor offen gelassen) wird nicht berührt: Hier wird keine neue Herleitung von φ versucht, nur die Lesart von
H102 geprüft.

## Seed-Liste
Der Test könnte Z3 (φ) nur beim Urteil „trägt“ senken (Stand 6 Zahlen, 1 Bit, 8 Setzungen). Bei den anderen Urteilen bleibt die Zahl gleich.
