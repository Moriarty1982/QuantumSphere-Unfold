# Vorab-Notiz H623: β − ½ gegen 4 × Rest, Grund oder Zufall

**Stand:** 22.12.2026, vor der Rechnung festgelegt. **Teilweise nicht blind:** das Verhältnis (β_sym − ½)/Rest ≈ 3,99 ist nachträglich in H622 gesehen worden (Ergebnis H622, Abschnitt „nachträglich“), und es wurde ausgewählt, weil es nahe an 4 liegt. Teil a ist deshalb nicht blind. Blind sind nur die Zahlen des Nullmodells (Teil b) und die Bestandssuche (Teil c).

Anlass: Wahl des Autors vom 22.12.2026 auf der Karte „Wie soll es mit der Abfluss-Idee weitergehen?“: „β − ½ gegen 4 × Rest“. Nummern: H621 bleibt für die √3-Frage frei, dieser Test ist **H623**, Skript **k897** (gegen main und den offenen Zweig geprüft).

## Die zwei Größen
- **β_sym − ½ = 0,0494056…** mit β_sym = 0,549405640974529 aus dem Zählpostulat (Gewicht 2, Casimir-Fläche; Seed-Eintrag S2). Als Postulat ist der Wert exakt. Gemessen ist β nur über m_W: 2σ-Fenster A = [0,549070; 0,549780] (k358), also σ_β ≈ 1,78·10⁻⁴.
- **Rest = 3φ − (π/4 − φ₁) = 0,012376**, mit φ₁ = 3 arccos(1 − 1/√2) − π = 0,679042 (Bargmann-Phase des Spin-1-Dreiecks, `op3_spin1_triangle_2026_11_15`) und φ = 0,0395773407 ± 7,8·10⁻⁷ (Z3, Messzahl aus m_e/m_μ, k525). Weil φ = π/12 − δ_e und δ_e = 2/9 + 1,75·10⁻⁷ (H495), ist Rest bis auf 5·10⁻⁷ die reine Zahl **R₀ = φ₁ − ⅔**. σ(Rest) = 3 · 7,8·10⁻⁷ = 2,3·10⁻⁶.

## Vorwissen geprüft
- **H622 (k896):** Quelle der Beobachtung; dort auch die Nähe des Kettenpunkts (+0,17 % zum Rest, +0,39 % zu β − ½), Nullmodell p = 0,052. Verglichen wurden dort die vier Zielwerte φ, 3φ, Rest, β − ½.
- **H491–H496:** nur m_W trennt Kandidaten für β im Fenster A; ½ ln 3 liegt 0,55σ unter β_sym. Jeder weitere Kandidat im Fenster ist gleich gut verträglich.
- **H607, H608, H609:** die „4“ im Bestand: λ = ¼, N = 4 Koch-Kopien, k = 4 der Wandkette, Gewicht 2 · 2. Es gibt viele Vieren, das ist selbst Look-elsewhere.
- **op3_spin1_triangle, v4.10.0-r25:** Rest als Defizit der Bargmann-Phase unter der Lepton-Phase; keine Verbindung zu β genannt.
- **H495:** δ_e liegt 1,75·10⁻⁷ neben 2/9.
- **Seed-Eintrag, den der Test senken könnte:** S2 (Zählpostulat, β_sym), falls β = ½ + 4·Rest aus dem Spin-1-Dreieck folgt; oder umgekehrt Z3 (φ), falls φ aus β_sym folgt. Beides nur bei exakter Gleichheit und Herleitung.
- **Frame:** beide Größen sind reine Zahlen. β ist im Bestand eine Rapidität bzw. Geschwindigkeit zwischen R und M, Rest eine Phase im Im-Sektor (Massen-Frame). Eine Abbildung zwischen beiden ist im Bestand nicht erklärt; ihr Fehlen ist Teil von c. Rechen-Frame: keiner (Zahlenvergleich), invariante Teile: beide Zahlen.

## Kriterien
**a (nicht blind), Genauigkeit.** R = (β − ½)/Rest.
- a1: mit β = β_sym exakt: liegt |(β_sym − ½) − 4·Rest| innerhalb 2σ der Unsicherheit 4·σ(Rest) = 9,4·10⁻⁶? Erwartung: nein (Abstand ≈ 1·10⁻⁴).
- a2: mit β gemessen: liegt β₄ = ½ + 4·Rest im Fenster A? Erwartung: ja.
- a3 (Zusatz, kein Urteil): β₄ mit exaktem R₀ statt Rest, Abstand zu β_sym, ½ ln 3, β_S in σ_β.

**b (blind in der Zahl), Nullmodell.** Gesucht: Wahrscheinlichkeit, dass ein Verhältnis so nah an einer „einfachen Zahl“ liegt.
- Abstand ε = |R/4 − 1| mit R = (β_sym − ½)/Rest.
- Menge S: alle Brüche p/q in [1, 12] mit q ≤ 4 (N1); Variante N2 nur ganze Zahlen 1…12.
- Zufallsverhältnis r mit ln r gleichverteilt auf [0, ln 12].
- p₁ = P(min_{s∈S} |r/s − 1| ≤ ε), exakt als Maß berechnet und per Monte Carlo (10⁶, Saat 623) gegengeprüft.
- Look-elsewhere: L = 5 nicht triviale Paare aus {φ, 3φ, Rest, β − ½} (3φ/φ = 3 ausgenommen); p_global = 1 − (1 − p₁)^L.
- **b erfüllt, wenn p_global(N1) ≤ 0,01.** Handabschätzung vorab: p₁(N2) ≈ 0,02, also wird b vermutlich nicht erfüllt.

**c (blind), Bestand.** Gibt es im Bestand eine Stelle, die die Bargmann-Phase des Spin-1-Dreiecks (oder δ_e, Rest) mit β, der Wandtiefe oder dem Zählpostulat verbindet, so dass ein Faktor 4 ohne neue Setzung folgt? Suche per git grep nach „Bargmann“, „spin1_triangle“, „0,679042“, „Rest“ zusammen mit β/Wand/Zählpostulat. **c erfüllt, wenn eine solche Stelle existiert.**

## Urteil
- **trägt:** a1, b und c erfüllt.
- **trägt teilweise:** b oder c erfüllt.
- **widerlegt:** b und c nicht erfüllt (das Verhältnis ist dann mit Zufall verträglich und nicht exakt).

## Werkzeuge
- Python (mpmath dps 30, numpy) `k897_beta_rest_vier.py` → `k897_out.txt`.
- Wolfram `k897b_gegenprobe.wl` → `k897b_out.txt` (exakte Werte φ₁, R₀, β₄, Maß p₁ für N1/N2 exakt per Summe der Intervalle).
