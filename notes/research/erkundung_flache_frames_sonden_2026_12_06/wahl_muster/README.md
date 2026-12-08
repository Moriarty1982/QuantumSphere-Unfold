# Muster der Wahlregel aus H534 (Erkundung, Punkt 81, 08.12.2026)

Marc, Karte „Muster der Wahlregel herleiten“ nach Punkt 78. Die Frage: Warum erzeugt die Regel aus H534 nur wenige Takt-Muster? Die Regel nimmt an jeder Nullstelle von J das W_k mit dem größten J danach. Häufige Muster sind KKU, KKOKOU, KKOUO, KKUO, KKKOOK. Dabei steht K für dasselbe k wie Takt 1, O für die obere Hälfte und U für eine andere untere Sonde.

## Rechnung
- `k_muster.py` (`k_muster_out.txt`, `k_muster_daten.json`): Formel für ΔJ, die Regel als Vergleich von Gewichten und das reine S-Modell ab Takt 1. Saaten 534–536, 377 Läufe.
- `k_muster_c.py` (`k_muster_c_out.txt`): Gewichte an Takt 2; welche Sonde Takt 1 und 2 drehen.
- `k_muster_d.py` (`k_muster_d_out.txt`): Muster nach Startklasse (A, B), nach Vorzeichen S[A, B] und nach Kern-Anteil θ. Saaten 534–539, 774 Läufe.
- `k_muster_e.py` (`k_muster_e_out.txt`): die 6 Abweichungen der Gewichtsregel.
- `k_muster_b.wl` (`k_muster_b_out.txt`): Wolfram prüft symbolisch die Formel für ΔJ (alle 15 k, Rest 0).

## Ergebnis
- **Exakt:** Am Takt W_k gilt ΔJ = τ_k (w₀ − w_k)/4. Dabei ist w_i das Gewicht der Zeile i (beide Spalten) und τ_k = ±1 die Hälfte des Ziels. Wolfram prüft das symbolisch.
  - Die Regel ist damit ein reiner Gewichtsvergleich. Ist w₀ größer als der Mittelwert aus dem kleinsten oberen und dem größten unteren Gewicht, dreht sie e₀ in die leichteste obere Sonde (O). Sonst holt sie die schwerste untere Sonde nach e₀ (K oder U).
  - Das trifft 1839 von 1845 Takten. Die 6 übrigen sind Gleichstände zweier oberer Gewichte mit gleichem ΔJ; die Art des Takts stimmt auch dort.
- **Reines S-Modell genügt (numerisch):** Ab dem Zustand nach Takt 1 genügen die Drehung exp(A s) (A² = −1) und die Gewichtsregel, ohne C/t³. Damit entsteht dieselbe k-Folge in 335 von 377 Läufen und dasselbe Muster in 362 (96 %). Die Muster sind also eine Folge der Geometrie von S und der Wahlregel, nicht des Terms C/t³ (passt zu Punkt 77).
- **Takt 1 und 2 drehen die Start-Sonde B:** In 125 von 126 Läufen ist das k von Takt 1 die untere Start-Sonde B. Takt 2 nimmt dasselbe k (767 von 774).
  - Am Takt 2 liegt im Median 0,63 des Gewichts auf B, auf e₀ nur 0,016.
  - Zweimal W_B ist −1 auf der Ebene (e₀, e_B). Das ist der Umlauf H_S aus H527.
- **Zwei Familien nach dem Vorzeichen S[A, B]** (bei allen Treffern gilt S[B, e₈] = +1 und S[A, e₈] = −1):
  - S[A, B] = −1 (334 Läufe): KKOKOU 128, KKKOOK 71, KKKOK 65, KKOU 20, KKOK 11. In dieser Familie kehrt K nach dem Schwall zurück.
  - S[A, B] = +1 (440 Läufe): KKU 162, KKOUO 111, KKUO 84, KKOUOO 25. Hier kommt nach KK kein K mehr.
- **Innerhalb einer Familie ordnet der Kern-Anteil θ die Muster:**
  - S[A, B] = +1: KKU bei θ < 0,09, KKUO bei 0,12–0,15, KKOUO bei 0,15–0,24.
  - S[A, B] = −1: KKKOK und KKKOOK bei θ < 0,12, KKOKOU bei 0,12–0,21, KKOU bei 0,21–0,24.
  - In der größten Klasse (A, B) = (e₉, e₁₀) folgen die Muster streng nach θ: KKU → KKUO → KKOUO.
  - Die Läufe bis Takt 6 aus Punkt 78 sind damit vor allem S[A, B] = −1 mit mittlerem θ.

## Einordnung
- Exakt hergeleitet ist die Wahl als Gewichtsvergleich.
- Numerisch gezeigt sind die übrigen Befunde: Die Muster entstehen im reinen S-Modell. Takt 1 und 2 sind die Drehung der Start-Sonde B. Die Muster hängen vor allem am Vorzeichen S[A, B] und am Kern-Anteil θ.
- Nicht hergeleitet sind die Grenzen in θ und die Frage, warum S[A, B] die Rückkehr von K entscheidet.
- Status: Erkundung ohne Vorab-Notiz. Register v5.12.0 unverändert, Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), OP5 offen. Keine H- oder k-Nummer vergeben.
