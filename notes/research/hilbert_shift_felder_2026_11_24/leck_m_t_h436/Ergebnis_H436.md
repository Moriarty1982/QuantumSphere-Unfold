# Ergebnis H436 · Energie-Leck zwischen Materie-Frame und Dual-Frame

Datum 04.12.2026. Vorab: `Vorab_H436.md` (Commit 614b9854, vor der Rechnung). Rechnung `k666_leck_h436.py` → `k666_out.txt` (Python, sympy,
Qiskit 2.6.3), Gegenprobe `k666b_gegenprobe.wl` → `k666b_out.txt` (Wolfram über MCP), Commit d5c27386. Python und Wolfram stimmen überein
(symbolische Nullreste 0, Zahlen auf mindestens 10 Stellen). Den Qiskit-Teil von T3 und T4(c)/(d) rechnet nur Python.

## Urteil: widerlegt (nach Vorab-Regel: K3 und K4 verfehlt)

Das Leck hat einen Platz im Bestand (K1) und erhält die Energie exakt (K2). Es ist aber umgekehrt sichtbar, als die Idee annimmt: Der Energiefluss
E × B ändert sich beim stetigen Leck **nicht**, M sieht es dagegen in zweiter Ordnung (K3 verfehlt). Eine Skala entsteht nicht, und die Gravitation
sieht das Leck nicht (K4 verfehlt). Das Leck ist der zeitabhängige Dualitätswinkel aus r07, ohne eigenen Vermittler und ohne Medium für Λ.

## Antwort auf die Frage des Autors
1. **Müssten die Frames bei einer Kopplung ineinander lecken?** Ja, und der Weg steht im Bestand. Von M nach T führt nur die Dualitätsdrehung R_α
   (z ↦ e^(iα) z), bei α = π/2 ist man in T. Ein Schub erreicht T nie, weil s = E² − B² + 2i E·B unter Schüben fest ist und in M und T verschiedene
   Vorzeichen hat (H296 A4, hier symbolisch bestätigt).
2. **Gleicht sich das Leck durch ein Rückleck aus?** Ja, und zwar aus S1: J_B ∘ R_α ∘ J_B = R_(−α) exakt. Das Rückleck von T nach M ist das Bild des
   Lecks unter dem Frame-Tausch. Die Energiedichte u bleibt dabei nicht nur im Mittel, sondern zu jedem Zeitpunkt erhalten.
3. **Ist es nur im elektromagnetischen Fluss sichtbar?** Nein, es ist gerade dort unsichtbar. E × B, u und der ganze Maxwell-Spannungstensor sind unter R_α
   exakt invariant (Dualitätsinvarianz). Was sich dreht, ist die Invariante s (s ↦ e^(2iα) s), also das Verhältnis von E zu B, und das sieht M.
4. **Erzeugt das Leck einen Vermittler oder ein Medium mit Skala?** Nein. Alle Größen des Lecks sind dimensionslos oder proportional zu u. Weil der
   Spannungstensor unverändert bleibt, trägt das Leck keine Energie und keinen Impuls, an die die Gravitation koppeln könnte.

## Befunde in Zahlen (β = 0,5494056, x = β², γ_L = 1,864700)
- **T1 Platz:** Scheibe M = (b_S, b_C, b_3) = (0,536279; 0; 0,844041), T = (−0,536279; 0; 0,844041). R_(π/2)(M) und J_B(M) haben beide die Scheibe von T
  (Feldvektoren gleich bis aufs Vorzeichen). R_α dreht (b_S, b_C) um 2α um die b_3-Achse, b_3 bleibt. J_B R_α J_B = R_(−α) (Nullrest 0).
- **T2 Energie:** u, S, σ_ij, |s| und b_3 unter R_α exakt invariant (allgemeine E, B; Nullreste 0). Identität u² = |s|² + 4|S|². Unter J_B: u und σ_ij fest,
  S ↦ −S, s ↦ −s̄. Für α(t) = α₀ sin ωt: ⟨sin²α⟩ = (1 − J₀(2α₀))/2 = α₀²/2 − α₀⁴/8 + …; bei α₀ = 0,1 gleich 0,00498751.
- **T3 Sichtbarkeit:**
  - E-Anteil, den M liest: E²/u = 1/(1 + x) − sin²α/γ_L. Statisch 0,768140, Zyklusmittel 0,765465, Änderung −⟨sin²α⟩/γ_L = −0,0026747 (α₀ = 0,1).
    **Erste Ordnung mittelt sich weg, die zweite nicht.**
  - Kraft auf eine ruhende Probeladung in M: F_x = 0,876436 cos α, F_y = −0,481519 sin α. ⟨F_y⟩ = 0, aber ⟨F_x⟩ = J₀(α₀)/√(1 + x) = 0,874246 statt 0,876436
    (ΔF_x ≈ −α₀²/(4√(1 + x))). M sieht netto eine geschwächte Kraft in zweiter Ordnung.
  - E × B: unter R_α nie geändert. Nur der Sprung J_B kehrt S um, |ΔS|/u = b_3 = 0,844041. J_B ist auf M gleich (räumliche π-Drehung um E) ∘ D; die
    Umkehr kommt allein von der räumlichen Drehung, nicht vom Leck.
  - Qiskit: Scheibe als Qubit (Z, X, Y) = (b_S, b_C, b_3), Leck = RY(2α) (Abweichung ≤ 3e-16). Virtuelles Leck mit J-ungerader Lücke H = (Δ/2)Z + gY,
    Δ = 2/γ_L = 1,072559, aus M: maximales ΔZ 0,031 / 0,147 / 0,268 / 0,464 für g/Δ = 0,0093 / 0,047 / 0,093 / 0,280. Das wächst fast linear in g/Δ,
    nicht wie (g/Δ)², weil M schon eine Y-Komponente (b_3) hat. Aus dem reinen E-Feld (b_S = 1) gilt die Rabi-Formel (2g/Δ)²/(1 + (2g/Δ)²).
- **T4 Skala:** (a) u, |S|, |s| sind J_B-invariant, b_S wechselt das Vorzeichen; jede J_B-gerade Energie gibt E_M = E_T, das Leck ist resonant,
  ohne Lücke und ohne Reichweite. (b) Nur eine J_B-ungerade Energie (b_S, Lagrange-Dichte) gibt eine Lücke: Δ/u = 2/γ_L = 1,072559; sie bricht S1.
  (c) σ_ij und T^(0μ) = (u, S) unter R_α invariant: die Gravitation sieht das Leck nicht. (d) Dimensionslos: α, α₀, g/Δ, b_S, b_C, b_3, β, γ_L;
  proportional zu u: Δ, g, |S|, σ; proportional zu ω: nur eine gesetzte Rate. Eine Einheit liefert nur u, und u hat im Bestand keinen Absolutwert (r56, H283).
- **T5 Medium:** Zuwachs des B-Anteils im Zyklusmittel u(1 − J₀(2α₀))/(2γ_L), exakt proportional zu u. Dichte und Druck bleiben gleich; der Zuwachs ist eine
  Umverteilung E ↔ B bei festem u. Ein solches „Medium“ verdünnt mit dem Feld und hat keine Zustandsgleichung w = −1.

## Kriterien
| | Ergebnis |
|---|---|
| K1 Platz | **erfüllt:** R_α (und der Sprung J_B); Rückleck = J_B-Bild (S1) |
| K2 Energie | **erfüllt:** u, S, σ_ij exakt erhalten, nicht nur im Mittel |
| K3 Sichtbarkeit | **verfehlt:** E × B unverändert; M sieht −⟨sin²α⟩/γ_L im Port-Anteil und ΔF_x ≈ −α₀²/(4√(1+x)) |
| K4 Skala | **verfehlt:** nur Verhältnisse und Größen ∝ u; Spannungstensor unverändert, keine Quelle für Λ |

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet** (exakt, zwei Werkzeuge): einziger stetiger Weg M → T ist die Dualitätsdrehung; Rückleck = Bild unter S1; Energie, Impuls und
  Spannungen exakt erhalten; Sichtbarkeit für M in zweiter Ordnung mit Faktor 1/γ_L; keine Skala.
- **Gesetzt** (wenn man das Leck annimmt): Amplitude α₀ und Rate ω (zwei neue Zahlen); für ein virtuelles Leck zusätzlich die Kopplung g und eine
  J-ungerade Energie, die S1 bricht.
- **Nachträglich (nicht in der Vorab-Notiz):** Der Faktor 1/γ_L in der Sichtbarkeit ist s/u von M (H296: γ_L = u/|L|). Ein virtuelles Leck aus M wächst
  linear statt quadratisch in g/Δ, weil M schon „fließt“ (b_3 ≠ 0).
- **Nicht blind:** K1 und K2 standen vorab analytisch fest (Vorab-Notiz). Blind waren T3, T4(b)–(d) und T5; T3 widerspricht der Erwartung der Idee.

## Seed-Liste
Zahl gleich (7 Zahlen, 2 Bits, 9 Setzungen). Kein Eintrag fällt weg; das Ziel (Skala für Λ) steht nicht auf der Liste. Ein angenommenes Leck würde
mindestens zwei Zahlen (α₀, ω) hinzufügen; es wird nicht in das Modell übernommen.

## Was offen bleibt
- Ob der Dualitätswinkel physikalisch ist (r07), entscheidet der Test nicht. Physikalisch würde er nur über Ladungen sichtbar, die an E allein koppeln.
- Für Licht (P, s = 0) ist eine Dualitätsdrehung eine Drehung der Polarisationsebene. Ein langsam veränderlicher Winkel α(x, t) entspräche einer
  axion-artigen Kopplung (θ E·B) mit Doppelbrechung als Beobachtungsgröße (Vorwissen, nicht gerechnet). Eine Skala bräuchte auch dort ein eigenes Potential.
- Der Sprung J_B (S ↦ −S bei festem u, Impulsübertrag b_3·u) passt als einziger Weg zum Bild „nur im Fluss sichtbar“, ist aber kein stetiges Leck.

## Werkzeuge und Grenzen
Python (sympy symbolisch, numpy numerisch) und Qiskit (Statevector) für die Hauptrechnung; Wolfram unabhängig für T1, T2, T3 (ΔS, F), T4(a)/(b), T5,
Linter-Hinweis „Global symbols undefined“ ohne Rechenfehler. Grenzen: homogene Felder, keine Ortsabhängigkeit von α; die Gravitation nur über die
Invarianz des Spannungstensors (keine Feldgleichung gerechnet). Vorzeichen s ↦ e^(±2iα) s hängt an der Konvention z = E + iB.
