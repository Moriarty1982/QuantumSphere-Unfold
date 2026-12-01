# Vorab-Notiz H319: Gilt c nur im Materie-Frame, und was geschieht bei β_sym → 0 und β_sym → 1?

**Stand:** 2026-12-01, vor der Rechnung festgelegt. **Überwiegend nicht blind** (Teil A und die Grenzwerte in Teil B stehen analytisch fest,
Teil D wurde beim Schreiben dieser Notiz auf Papier überschlagen). **Blind** sind die Zahlen in Teil B (zulässiger Bereich, m_τ an den Rändern)
und Teil C (abgeschnittene Zählregel). Anlass, Autor am 01.12.2026, 12:32 MEZ: „ob die lichtgeschwindigkeit wirklich nur c ist oder ob das
nur für uns im matter frame gilt? wenn wir uns nämlich dauerhaft mit ca. 0.54c zum referenzrahmen bewegen, wäre schon mal klar wieso wir da
nicht raus kommen, weil wir entweder stetig beschleunigen oder bremsen. deswegen wäre es interessant zu sehen was passiert wenn beta_sym auf 0
fällt oder gleich c wird.“

Nummern: H319 (H318 ist an den Folgetest zu H317 vergeben), k543, k543b.

## Vorwissen geprüft
- **Hauptkorpus `thm:frame-offset`, `thm:symmetric-frame`, `thm:dark-offset`, `thm:spring`, Bemerkung „Why c is constant“, `thm:light-equil`**
  (`sources/research/parts/v470/10_sphaera_and_physics.tex`): Die Idee steht in der Originalarbeit. Jeder Materie-Beobachter trägt einen
  dauerhaften Versatz; gemessene Konstanten seien Projektionen; M und T ziehen als Federn am Photon, das der kräftefreie Knoten ist; c ist
  konstant, weil der Knoten keine eigene Dynamik hat. Die Feder ist linear, im Gleichgewicht für jedes β, und legt β_sym nicht fest.
- **v4.9.0-r23/r24, r29.1, `collapse_state_typing_2026_11_16`:** Der Punkt z⁻ = 0 des Hauptkorpus ist R (reiner Zustand); P wird erst für
  β → 1 erreicht (Horizont), |b| = sech 2η. Die zwei Grenzfälle sind dort also schon typisiert: β → 0 ist R, β → 1 ist P.
- **r66.1/r66.2 (H161, H164):** Zwei Frames mit ±β haben den relativen Lorentzfaktor γ_L und die Relativgeschwindigkeit 2β/(1+β²) = 0,8436.
- **r70, H285 (k502):** Höhenlinie t = tan(θ/2): R 0, M β, P 1, T 1/β, Gegenpol ∞. Schub wirkt als t ↦ (t + tanh η)/(1 + t tanh η),
  Dualitätsdrehung als t ↦ (t + tan α)/(1 − t tan α). Erzeuger V_i = ½(1+t²)∂, V_k = ½(1−t²)∂, V_j = t∂. Fluss t′ = A + B t².
- **H296/H297 (k513, k514):** M sieht |B|/|E| = β; R und M haben dieselben Invarianten; keine Invariante legt β fest. OP1 lautet dort:
  „Warum bewegt sich M mit 0,5494 c gegen das Ruhesystem des Feldes?“ Die Feldregel ist die Bewegungsgleichung einer Ladung. Die Achse
  E/B ist eine Konvention (Dualitätsrahmen).
- **H271, H276, H317:** Lorentz-Lesart β = artanh ½; Null-Fluss t = s; Kopplung an Koide.
- **k525 (Abhängigkeitskarte):** β-Block des Registers: H15 (m_W), H96 (Ω_m = β²), H9 (sin²θ₁₂ = β²/cos²θ₁₃), H102 (m_τ über γ_M),
  H42/H46 (Maske ε = artanh β).
- **H316 (k540):** veränderte Zählregeln (Gewicht, Teilmengen der Spins) im Vergleich zu ½ ln 3; die Abschneidung bei j_max ist dort nicht
  gerechnet.
- Zurückgestellte Ideen I1 bis I6: kein Auslöser trifft zu.

Befund des Vorwissens: Die Typisierung der Grenzfälle (R und P) ist beantwortet und wird nicht neu vorgeschlagen. Neu sind: die Größen des
β-Blocks an den Rändern, die abgeschnittene Zählregel, die Frage nach c in den anderen Frames als prüfbare Aussage und die Frage nach einem
Gesetz, das M bei β_sym hält.

## Aufbau
Skript `k543_test_h319.py` (Python: mpmath, numpy, scipy), Ausgabe `k543_out.txt`; Gegenprobe `k543b_gegenprobe.wl` (Wolfram Language,
symbolisch für A und D, numerisch für B und C), Ausgabe `k543b_out.txt`. Qiskit und HDL-Vergleich sind nicht einschlägig (keine Schaltung,
kein endlicher Such- oder Guard-Ablauf).

**Teil A (nicht blind): Lichtpunkt und Frames.**
- A1: Bild von t = 1 und t = −1 unter dem Schub mit beliebigem η; Lage der vier Frames in der Karte von R, von M (Schub mit −β) und von T.
- A2: Bild von t = 1 unter dem Tausch J (t ↦ 1/t) und unter der Dualitätsdrehung.
- A3: Welche Größe trägt in `thm:frame-offset` den Faktor γ_L? Nur die Zählgröße γ_M = γ_L·γ_string, oder auch eine Geschwindigkeit?
- A4: Lage der Frames, Bloch-Länge sech 2η, Feldbild |B|/|E| und Energieanteile für β → 0 und β → 1.

**Teil B (Grenzwerte nicht blind, Zahlen blind): β-Block des Registers als Funktion von β ∈ (0, 1).**
γ_L, cos θ_W und m_W, Ω_m, sin²θ₁₂ (mit sin²θ₁₃ = 0,02215), γ_M, m_τ nach H102 (θ_e = (π/4 − γ_M/2)/3, ρ² aus m_e/m_μ), Maske ε, Lorentz-Lesart
β = artanh(Stoß). Für jede Größe: Grenzwert bei 0 und 1 und der Bereich von β, in dem sie zulässig ist (reell, sin² ≤ 1, H102 lösbar mit
m_e < m_μ < m_τ). Dazu der Bereich von β, in dem alle fünf Registerzeilen innerhalb von 2σ der Daten liegen (Daten wie k358/k525).

**Teil C (blind): Zählregel, Spin für Spin.** Σ_{k=1}^{k_max} 2^{1−γ c(k)} = 1 mit c(k) = √(k(k+2)/3) für k_max = 1, 2, 3, 5, 10, 100, ∞;
daraus γ_L(k_max) und β(k_max). Erwartet (nicht blind): k_max = 1 gibt γ_L = 1, also β = 0.

**Teil D (nicht blind): Gibt es ein Gesetz, das M bei β_sym hält?** Kandidaten, vorab fest:
- D1 Feder aus `thm:spring` (linear in z⁻).
- D2 reiner Schub V_k (Feldregel im reinen E-Feld von R, H296 A2).
- D3 Frame-Leiter V_j (Dehnung, H276).
- D4 Null-Fluss V_i + V_k (H276).
- D5 allgemeiner Fluss a V_i + b V_k + c V_j mit festem Punkt bei t = β.
- D6 Flüsse, die unter dem Tausch J ihr Vorzeichen wechseln (J-ungerade), und Flüsse, die unter J fest sind.
- D7 Zählsumme S(γ) − 1 als „Kraft“.
Für jeden Kandidaten: feste Punkte, Stabilität, und ob die Lage des festen Punkts aus dem Bestand folgt oder als Parameter eingesetzt wird.

## Hypothesen und Kriterien
- **K1 (c nur in M?):** Die Aussage „c hat in R oder T einen anderen Wert als in M“ gilt im Modell als **widerlegt**, wenn t = 1 unter jedem
  Schub fest ist (symbolischer Rest 0; numerisch < 10⁻¹²) und unter J fest ist. Sie **trägt**, wenn ein Wechsel zwischen R, M und T, den der
  Bestand als Wechsel des Beobachters führt, t = 1 verschiebt. Die Dualitätsdrehung zählt dafür nicht (Konvention, H297); ihr Bild von t = 1
  wird berichtet.
- **K2 (Grenzfälle):** „Beide Grenzfälle sind entartet, M liegt echt dazwischen“ **trägt**, wenn bei β → 0 Materieanteil und Sonnenmischung
  verschwinden und bei β → 1 mindestens eine Größe des Blocks ihren zulässigen Bereich schon vor β = 1 verlässt. Berichtet wird der
  zulässige Bereich; ein Grund für den Wert 0,5494 ist das nicht.
- **K3 (Halten):** „M wird bei β_sym gehalten“ **trägt**, wenn ein Kandidat aus D, der im Bestand steht, bei β_sym einen stabilen festen
  Punkt hat und dessen Lage festlegt. **Trägt teilweise**, wenn ein stabiler fester Punkt möglich ist, seine Lage aber als Parameter
  eingesetzt wird. **Widerlegt**, wenn kein Kandidat einen stabilen festen Punkt bei 0 < t < 1 zulässt.
- **Gesamturteil:** trägt, wenn K1 trägt oder K3 trägt; trägt teilweise, wenn K2 trägt und K3 mindestens teilweise; sonst widerlegt.
- **Kontrollen:** Registerwerte bei β = 0,5494056410 müssen wie in k525 herauskommen (m_W 80,3615 GeV, Ω_m 0,30185, sin²θ₁₂ 0,30862,
  m_τ 1777,134 MeV; Abweichung < 10⁻³ der letzten Stelle); Zählregel k_max = ∞ gibt γ_L = 1,8646998.

## Erwartung des Prüfers (vor der Rechnung)
K1 widerlegt (der Lichtpunkt ist fest), K2 trägt, K3 trägt teilweise (ein Fluss mit M als Anziehungspunkt lässt sich bauen, sein Gewicht
ist aber β in anderer Schreibweise). Gesamt: trägt teilweise.

## Folge, vorab festgelegt
- Kein Ergebnis ändert das Register; OP1 bleibt offen, solange K3 nicht voll trägt.
- Ein Gewicht, das nur β umschreibt, zählt nach der Bilanz-Regel als Umbenennung, nicht als Grund.
- Die Bilanz H311 bis H317 wird fortgeschrieben.

## Nachtrag vom 01.12.2026, 12:45 MEZ (vor dem Lauf k543c): Teil E, lichtartige Mode und Faktor i
Anlass: Hinweis aus H318 (PR #544) und Auftrag des Autors von 12:39 MEZ („mach das“). Der Lauf k543 (Teile A bis D) ist zu diesem Zeitpunkt
gelaufen und bleibt unverändert; seine Kriterien K1 bis K3 und das Gesamturteil bleiben, wie sie oben stehen. Teil E ist **nicht blind**
(die Möbius-Identitäten standen beim Schreiben auf Papier); blind sind nur die Zahlen in E1. Skript `k543c_mode_faktor_i.py`, Ausgabe
`k543c_out.txt`; die Gegenprobe `k543b_gegenprobe.wl` rechnet E mit.

- **E1 Lichtartige Mode gegen β_sym → 1.** Mode aus H318 mit Geschwindigkeit v_m = k/ω = tan κ, Kern der Norm 1, also q² = cos 2κ
  = (1 − v_m²)/(1 + v_m²) (Normierung wie H317 Teil C), Lesart β = ρ(p₀; q²) bei fester Tiefe p₀ = ½ ln 3. Berichtet werden β für v_m von 0
  bis ∞, das Fenster von m_W in v_m, und die Tiefe, die β = 0 und β = 1 verlangen.
- **E2 Faktor i.** Verhältnis t = Koeffizient der Einheit : Koeffizient der 1. Koide-Kern (1 ± e₈)/√2: t = ±1. Lichtpolarisation 1 ∓ i·e₈:
  t = ∓i. Geprüft wird: feste Punkte von Schub, Dualitätsdrehung, J (t ↦ 1/t) und Tachyon-Abbildung (z ↦ iz, auf der Höhe t ↦ −1/t);
  Wirkung von S: t ↦ it auf diese Abbildungen; Zusammenhang von cos 2κ mit der Höhe h = (1 − t²)/(1 + t²) aus r70.
- **Kriterium KE:** „Der Faktor i folgt aus dem Bestand“ **trägt**, wenn der Bestand eine Regel enthält, die J und die Tachyon-Abbildung
  gleichsetzt oder S als Symmetrie führt. Sonst ist der Faktor **verortet, aber gesetzt**. KE geht nicht in das Gesamturteil ein.
- Erwartung: E1: Die lichtartige Mode ist nicht der Grenzfall β_sym → 1; der hängt an der Tiefe. E2: S vertauscht die festen Punkte
  von Schub (±1) und Drehung (±i) und macht aus J die Tachyon-Abbildung; KE nicht erfüllt.
