# Ergebnis H496 · ρ = 0,9993 im vollen Modell ist eine Folge von Z2, Z3 und der Stärke von P, wenn Z2 für die volle Matrix gelesen wird

Datum 06.12.2026. Vorab `Vorab_H496.md` (Commit ce45553, vor der Rechnung, unverändert). Rechnung `k727_rho_folge_h496.py` mit Ausgabe
`k727_out.txt` (Python, sympy exakt, mpmath mit 40 Stellen, numpy und scipy für das volle Modell), Gegenprobe `k727b_gegenprobe.wl` mit Ausgabe `k727b_out.txt`
(Wolfram Language über den Wolfram-Evaluator, Ausgabe von Hand übertragen), Fundstellen `k727_fundstellen.md`. Hypothese, Kriterien, Vorwissen und
Urteil: Fable. Rechnung, Gegenprobe, Fundstellen und Notizen: Sonnet-Subagent.

## Urteil: trägt teilweise
Nach der Vorab-Regel: ρ und δ_e folgen exakt und eindeutig (K1 bis K4 erfüllt), es fehlt keine Zahl. Aber nach K5 beziehen sich alle Begründungen von Z2 im
Bestand auf die ungestörte Form (Kernzustand bei 45° beziehungsweise Wurzelvektor mit ρ = 1), keine nennt die volle Matrix M = C + P. Die Lesart (L), dass Z2
und Z3 für die gemessenen Massen und damit für die volle Matrix gelten, ist deshalb eine Umdeutung von Z2. Das ist genau die zweite Bedingung der Klausel
„trägt teilweise“.

## Befunde
Kontrolle K0 bestanden (Python und Wolfram gleich): Der volle Fit an die gemessenen Massen gibt ρ = 0,9993003786 und δ_e = 132,637720° (für s = +1 und s = −1
gleich); Abweichung von den Sollwerten −2,1·10⁻⁸ in ρ und +2,0·10⁻⁵° in δ_e (Rundung der Sollwerte). Die Eigenwerte von M sind 0,04035044, 0,58021674 und
2,37943282 (alle positiv, Summe 3). K der gemessenen Massen ist ⅔ − 2,20·10⁻⁶.

| Teil | Befund | Status |
|---|---|---|
| K0 | Voller Fit an die gemessenen Massen: ρ = 0,9993003786, δ_e = 132,637720°, K − ⅔ = −2,20·10⁻⁶; κ = λ·6√(2/3)·sin(φ/2) = 0,064625309 (κ² = 4,17643·10⁻³) mit φ = 0,0395773407. | gerechnet, Wolfram gleich |
| K1 | Exakt (sympy, Wolfram gleich): Spur(C) = 3, Spur(P) = 0, Spur(C²) = 3 + 3ρ², Spur(CP) = 0, Spur(P²) = κ²s², also Spur(M²) = 3 + 3ρ² + κ² (mit s² = 1). Damit K_C = (1 + ρ²)/3 und K_M = ρ²/3 + 1/3 + κ²/9. K_M = ⅔ ⇔ ρ² = 1 − κ²/3, unabhängig von δ_e, a und s (c = ⅓ aus der Vorab-Vermutung). Entwicklung ρ − 1 = −κ²/6 − κ⁴/72 + O(κ⁶). Mit κ² = 32 sin²(φ/2)/3 folgt ρ² = 1 − (32/9) sin²(φ/2) = (16 cos φ − 7)/9. Seed-Fit (Eigenwerte aus K = ⅔, φ und Skala, mpmath): ρ = 0,9993036858181 gegen geschlossene Form √(1 − κ²/3) mit Rest 6,9·10⁻⁴², K_M = ⅔ auf 20 Stellen. Gemessene Massen: ρ_Fit − ρ_geschlossen = −3,307·10⁻⁶ (0,43σ in m_τ). Die Determinante enthält weder a noch s: a und s gehen in das Spektrum nicht ein. Alle Eigenwerte sind positiv, √m_j ∝ λ_j gilt ohne Betrag. | gerechnet, exakt, Wolfram gleich |
| K2 | δ_e aus einer Kubik: ρ³ cos 3δ + (κ²ρ/2) cos δ = cos 3θ mit θ = π/12 − φ = 0,2222220471 (12,7323854°). In x = cos δ: 4ρ³x³ + (−3ρ³ + κ²ρ/2)x − cos 3θ = 0; die Wurzeln gehören zu den drei Klassen δ_e = 12,7446°, 107,3378° und 132,6376° (und gespiegelt 347,2554°, 252,6622°, 227,3624°). Seed-Fit in der Klasse der Messung: δ_e = 132,637564°, Rest zur Kubikwurzel 0,0°. Gegen den Fit an die gemessenen Massen: Δρ = +3,307·10⁻⁶ (+0,434σ), Δδ_e = −1,561·10⁻⁴° (−0,434σ); die Unsicherheit aus m_τ ist σ(ρ) = 7,6·10⁻⁶ und σ(δ_e) = 3,6·10⁻⁴°. δ_e − 120° − θ = −1,655·10⁻³ rad. Proben: det M und Spur(M³) am Seed-Fit stimmen mit Produkt und Summe der Seed-Eigenwerte überein. | gerechnet, Wolfram gleich |
| K3 | Alle Lösungen zu den Seed-Massen: 24 (4 Vorzeichenmuster der Eigenwerte mit je 6 Lösungen, ρ = 0,99930, 1,05390, 2,07791, 2,19476), exakt konstruiert aus Eigenwerte = ε_j·c·s_j mit Spur M = 3 und Kubik; Raster und exakte Liste decken sich. Fortsetzung t·P von t = 1 nach t = 0: Genau 6 Lösungen (Muster +++) enden bei ρ(0) = 1 mit δ(0) = θ + {0°, 120°, 240°} und gespiegelt; die 18 übrigen haben einen negativen Eigenwert und enden bei ρ(0) = 1,0546, 2,0782 und 2,1951 (K_C(0) − ⅔ = +3,7·10⁻², +1,11 und +1,27). Außer der Z₃-Klasse (H429) und der Spiegelung bleibt keine Wahl. Nebenbefund: Das Raster aus H429 mit Startwerten ρ₀ ∈ {0,5, 1, 1,5} findet nur 20 der 24 Lösungen (vom Zweig ρ ≈ 2,19 fehlen vier); mit ρ₀ = 2 und 2,5 sind es 24. | gerechnet, Wolfram gleich |
| K4 | Die Kette schließt ohne Zirkel: (1) φ aus m_e/m_μ und K = ⅔ an der ungestörten Form (ρ = 1, P = 0), (2) P aus φ, λ, a₀ und s (κ = 0,0646253, a = −31,1338°), (3) Seed-Massen (m_τ = 1776,969027 MeV, +0,434σ), (4) ρ und δ_e als Ausgabe. P hängt von φ ab, φ nicht von (ρ, δ_e). Hält man dagegen ρ = 1 fest, ist Spur(M²) = 6 + κ², also K der Massen = ⅔ + 4,64·10⁻⁴; mit den gemessenen Massen verfehlt das die Massen wie in H495 C4 (zum Beispiel m_μ/m_e +2,05 Prozent, m_τ +57σ in der Klasse 2/9). Die Selbstkonsistenz-Variante (φ′ = π/12 − δ_e,bare, Fit an die gemessenen Massen) konvergiert nach 11 Schritten auf x = 0,04138, das liegt 4,6 Prozent neben φ (+2317σ_φ); nur berichtet, kein Teil des Urteils. | gerechnet |
| K5 | Rechnung: N = a²(2 − 3K) mit a = 3. N_C = 9(1 − ρ²), N_M = 9(1 − ρ²) − 3κ². Bei ρ = 0,9993004 gilt für C allein N_C = 1,26·10⁻² und K_C = ⅔ − 4,66·10⁻⁴; für M am Fitpunkt der gemessenen Massen N_M = 5,95·10⁻⁵ (K_M − ⅔ = −2,20·10⁻⁶); für M am Seed-Fit N_M = 0 (lichtartig). C bei ρ = 1: N_C = 0. Die lichtartige Bedingung gilt für M bei ρ² = 1 − κ²/3, für C allein nur bei ρ = 1. Fundstellen (nur gelesen): H386 (Z2 aus S1 am Kern, `Ergebnis_H386.md` Zeilen 7, 8, 15, 49), H379 (K = λ in der Ebene bei 45°), H380 (Kern fair unter der Zeitumkehr), H471 (K = ⅔ ⇔ √m-Vektor lichtartig, Umschreibung von Z2), H150/H155 (Minimum des Kopienpotentials), r63.7 (Postulat in der Ebene {1, U}) reden vom Kernzustand beziehungsweise von der ungestörten Form; keine nennt M = C + P. H208 und H246 nennen ρ = 1 ± 10⁻³ beziehungsweise ρ = 0,999, ohne K = ⅔ für M zu besprechen. Keine Quelle sagt, ob Z2 für C oder für M gelesen wird. | gerechnet; Fundstellen gelesen |

## Was das heißt
1. **Kein Fit im eigentlichen Sinn.** Weil P spurfrei ist und Spur(CP) = 0 identisch gilt, ist Spur(M²) = 3 + 3ρ² + κ². K = ⅔ für die gemessenen Massen (alle
   Eigenwerte positiv) ist deshalb gleichbedeutend mit ρ² = 1 − κ²/3. Mit κ = 4√(2/3)·sin(φ/2) (λ = ⅔) heißt das ρ² = (16 cos φ − 7)/9. Das gibt
   ρ = 0,9993036858 (Rest gegen den Fit an die Seed-Massen 6,9·10⁻⁴²). Der Wert 0,9993004 aus dem Fit an die gemessenen Massen unterscheidet sich davon um
   3,3·10⁻⁶; das ist genau die bekannte Abweichung der Messwerte von Koide (0,43σ in m_τ).
2. **δ_e folgt aus einer Kubik:** ρ³ cos 3δ + (κ²ρ/2) cos δ = cos 3θ mit θ = π/12 − φ. Die Wurzeln sind die drei Klassen (12,7446°, 107,3378°, 132,6376°
   und gespiegelt). Lage a und Vorzeichen s gehen in das Spektrum nicht ein.
3. **Eindeutigkeit.** Von 24 Lösungen hängen genau 6 (drei Klassen mal Spiegelung) stetig an ρ = 1 bei abgeschalteter Störung; die 18 übrigen haben einen
   negativen Eigenwert und enden bei ρ ≠ 1. Außer der in H429 schon vermerkten Klasse und der Spiegelung bleibt keine Wahl.
4. **Die Kette schließt ohne Zirkel:** φ aus m_e/m_μ und K = ⅔ an der ungestörten Form, P aus φ, λ, a₀ und s, dann ρ und δ_e als Ausgabe. Die Seed-Liste ist
   für die geladenen Leptonen im vollen Modell vollständig.
5. **Was sich an der Lesart ändert.** K = ⅔ gilt im vollen Modell für die volle Matrix M (lichtartige Bedingung N_M = 0 aus H471), nicht für C allein
   (N_C = 9(1 − ρ²) = 1,26·10⁻², K_C = ⅔ − 4,66·10⁻⁴). Die Begründungen von Z2 (H386 „aus S1 am Kern“, H379, H380, H471, r63.7) reden vom Kernzustand bei 45°
   beziehungsweise von der ungestörten Form. Ob sie für M gelten, also ob die Störung P den „Koide-Anteil“ κ²/3 mitträgt, ist nicht gezeigt. Gemeldet, nichts
   geändert; die Einordnung ist Sache des Autors.
6. **Für H495:** Die dort gemeldete Beobachtung (ρ = 0,9993) ist damit geklärt; es fehlt keine angepasste Zahl. Die Nähe von δ zu 2/9 gehört weiter zur
   ungestörten Form.

Das Register bleibt unverändert. Eine Empfehlung, den Strang anzuhalten, wird nicht ausgesprochen.

## Hergeleitet / gesetzt / nur umbenannt / nachträglich
- Hergeleitet (exakt): die Spur-Identitäten, ρ² = 1 − κ²/3, die Kubik für δ_e, die Eindeutigkeit des Zweigs (24 Lösungen, 6 an ρ = 1), K_C und N_C, N_M.
- Gesetzt: die Lesart (L), dass Z2 und Z3 für die gemessenen Massen und damit für die volle Matrix M gelten.
- Nur umbenannt: nichts.
- Nachträglich: die geschlossene Form (16 cos φ − 7)/9; der Fixpunkt der Selbstkonsistenz-Variante (x = 0,04138, 4,6 Prozent neben φ; nur berichtet).
- Nicht blind: die Form ρ² = 1 − c·κ² mit c = ⅓ (in der Vorab-Notiz als Vermutung von Fable genannt); blind waren K2 bis K5.

## Seed-Liste
Zahl der Einträge **gleich** (6 Zahlen, 1 Bit, 8 Setzungen). Der Test konnte keinen Eintrag senken und hat es nicht getan. Im vollen Modell sind ρ und δ_e Folgen
von Z2, Z3 und der Stärke von P, wenn Z2 und Z3 für die gemessenen Massen, also die volle Matrix, gelesen werden; keine weitere Zahl ist nötig. Die Begründungen
von Z2 beziehen sich aber auf die ungestörte Form. Die Tabelle der Einträge bleibt unverändert.

## Grenzen
- Wolfram-Erstlauf: `FindRoot` mit der Standardmethode (Sekantenverfahren) lief in Aufruf 1 auf eine falsche Wurzel (ρ = 0,0179, Eigenwerte 0,956, 0,988,
  1,056; Rest gegen die geschlossene Form −0,98); der Fehler lag am Solver und an der Sprungstelle der Sortierung, nicht an der Matrix. Aufruf 2 mit
  Newton gibt die richtige Wurzel; die drei betroffenen Ausgaben stehen in `k727b_out.txt` als „Erstlauf fehlerhaft“ markiert.
- Warnungen in Wolfram: Symbol::undefined2 (nicht lokalisierte Namen im Skript ohne Module) und General::messages; Part::partw in einem früheren Versuch von
  Aufruf 2 (Table ohne ?NumericQ-Schutz), in Aufruf 3 behoben.
- `k727b_out.txt` ist aus drei Aufrufen des Wolfram-Evaluators von Hand übertragen (Exponentenformat 10^−n statt der zweizeiligen Darstellung); das Skript
  `k727b_gegenprobe.wl` wurde als Ganzes nicht erneut ausgeführt.
- Die Python-Ausgabe enthält berichtigte Zusatzausgaben (Einzelheiten stehen nicht in den Ausgabedateien); `k727_out.txt` ist die Ausgabe des berichtigten Laufs.
- Das Raster aus H429 (Startwerte ρ₀ ≤ 1,5) war für K3 zu eng; erweitert um ρ₀ = 2 und 2,5. Die exakte Konstruktion (B) deckt alle 24 Lösungen ab.
- K5 ist für die Fundstellen eine Textprüfung (nur gelesen); die Rechnung zu N_C und N_M ist exakt.
- Die Selbstkonsistenz-Variante in K4 ist eine Erkundung ohne Kriterium und zählt nicht.
- Die Aussagen gelten für den Fit mit Z3 an m_e/m_μ und Skala an m_μ; die Seed-Massen unterscheiden sich in m_τ um 0,434σ von der Messung.

## Mögliche nächste Frage (nicht gerechnet)
Gilt die Begründung von Z2 aus S1 (H386: Frame-Tausch J_B auf dem Kern) auch für die volle Matrix mit P, das heißt ist P mit dem Tausch verträglich, sodass
K = ⅔ für M folgt und nicht nur gelesen wird?
