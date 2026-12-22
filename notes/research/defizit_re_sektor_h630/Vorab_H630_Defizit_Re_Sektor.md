# Vorab-Notiz H630: Welcher Versatz gehört in den Re-Sektor, der der ungestörten Form oder der des vollen Modells?

**Stand:** 22.12.2026, vor der Rechnung festgelegt. Wahl des Autors vom 22.12.2026 (Karte „Welches Defizit im Re-Sektor“, Folgetest
aus H628).
Nummern: H630, k905 (gegen main b5adc6d geprüft), Runde voraussichtlich v5-r147.
Modell: Claude Fable 5.2 (Cloud-Thread) für Hypothese, Kriterien und Urteil; Bestandssuche durch einen Subagenten (Sonnet, nur lesend);
Rechnung, Gegenprobe und Notizen durch Subagenten (Sonnet) und Wolfram.

**Blindheit (offen gesagt):** teilweise blind. Nicht blind: Teil a (x_A, x_C, x_ν und die Abstände 1,78σ und 1,00σ stehen in H628;
R(x_A) = 0,030839 steht im Register; die Selbstkonsistenz-Zahl 0,04138 und der Wert bei M_Z 0,040762 sind bekannt) und der Kern von
Teil e (das Register rechnet mit x_A, die Seed-Liste definiert Z3 an der ungestörten Form). Blind: Teil b (Mischungswinkel je
Variante), Teil c (eigene Störung im Re-Sektor) und die Zahlen von Teil d.

## Frage

Im vollen Modell des Im-Sektors (geladene Leptonen) ist M = C(ρ, δ_e) + P(x). Dort gibt es zwei Versatz-Zahlen: x_A = φ = 0,0395773407
(Brannen-Phase der Massen bei K = ⅔; dieselbe Zahl baut P und N̂) und x_C = 0,04122956 (Versatz der Phase von C allein, nachdem P
dazukommt). Der Re-Sektor (Neutrinos) hat im Modell keine eigene Störung; das Register setzt δ_ν = π/6 − x_A (Setzung S3,
„gemeinsamer Versatz“). Gemessen ist x_ν = 0,043359 ± 0,002129 (aus R, K = ⅔). Frage: Legt der Bestand oder legen die Daten fest,
welcher Versatz in den Re-Sektor gehört: x_A, x_C, oder ein Wert aus einer eigenen Störung des Re-Sektors?

## Vorwissen geprüft

- H628 (k903): x_A 1,78σ, x_C 1,00σ, kein Maß ausgezeichnet; H213 (trägt): 1,78σ, bei M_Z x = 0,040762 und 1,22σ; H168; H299 T6
  (x_ν = 2φ, −15σ); H273 (gemeinsamer Versatz ist im Vakuumbild kein Gleichgewicht).
- Volles Modell: `abhaengigkeiten_modellgroessen_k525/k525_modell.py` (Z. 96 `Nhat`, Z. 139–147 volle δ_e, `full_model`, `mixing`,
  `h227`); κ = λ·6√(2/3)·sin(x/2), λ = ⅔, a = −a₀ − x/2, a₀ = 30°. H496: ρ² = 1 − κ²/3 = (16 cos φ − 7)/9, κ = 0,0646253.
  Selbstkonsistenz-Variante (P mit φ′ = π/12 − δ_e,bare) gibt x = 0,04138 (k903 K4, nur berichtet).
- Register v5.16.0: H227-Zeilen mit δ_ν = π/6 − x_A (m₁ 0,379, m₂ 8,808, m₃ 50,11 meV, Σm 59,30, m_β 8,87); H100-R Kandidat A
  0,030839; Abhängigkeit „offset as common rotation“ unter derived. Mischung: N̂ = Nhat(π/6 − x) mit x = x_A.
- Seed-Liste: S3 „Bäume π/6 und π/12 mit gemeinsamem Versatz“; Z3 φ = Funktion von m_e/m_μ bei festem K; Z2 und Z3 sind an der
  ungestörten Form definiert (H496-Historie).
- H497 (Ergebnis Z. 71) stellt offen: „Gilt die Koide-Bedingung für die Neutrinos ebenfalls für die volle Matrix?“ Keine Antwort im
  Bestand gefunden. H446–H449, H462: Ströme im Re-Sektor nur bei der Orientierung der Mischung, kein κ, ρ oder x für die Massen.
- Ruhend: der φ-Strang (Herleitung des Werts von φ, r74) und Z2 (Grund für K = ⅔). Dieser Test leitet φ nicht her und nimmt sie nicht
  wieder auf; er fragt nur, welche der vorhandenen Zahlen im Re-Sektor steht.

## Aufbau (gesetzt, mit Herkunft)

Varianten für den Versatz im Re-Sektor: **V_A** x_ν = x_A (Register); **V_C** x_ν = x_C; **V_S** x_ν = 0,04138
(Selbstkonsistenz, neu nachrechnen); **V_Z** x aus laufenden Massen bei M_Z (0,040762, H213). Daten: NuFIT 6.1 mit SK, Normalordnung
(D1, wie k903: Δm²₂₁ 7,537(97)·10⁻⁵, Δm²₃₁ 2,511(20,5)·10⁻³) und ohne SK (D2); Mischungswinkel mit den Werten und Fehlern, die
`k525_modell.py` bzw. das Register benutzt.

## Frame und Versatz

Rechen-Frame ist M (Ablesung von Massen, R und Winkeln). Die Mischungswinkel des vollen Modells werden mit den Funktionen des
Bestands gerechnet, einschließlich ihrer Übertragung nach M (Maske, H45), unverändert. Die Möglichkeit, dass der Versatz bei einer
anderen Skala bzw. Ablesung gilt, wird gerechnet, nicht behauptet: das ist V_Z. Ein Frame-Faktor zwischen den Sektoren wurde in H628
geprüft (kein Treffer) und wird hier nicht wiederholt.

## Kriterien

- **a (nicht blind):** Für V_A, V_C, V_S, V_Z: R, Abstand z_R zu D1 und D2 (σ aus Monte Carlo mit 10⁶ Ziehungen wie k903, Saat 630,
  und linear), m₁, m₂, m₃, Σm, m_β. Erfüllt, wenn V_A und V_C die Abstände aus H628 wiedergeben (1,78σ und 1,00σ auf ±0,02).
- **b (Daten, blind):** Für jede Variante die Mischung des vollen Modells in zwei Fassungen: (b1) nur N̂ mit dem neuen x_ν, P
  unverändert mit x_A; (b2) x überall ersetzt (N̂ und P). Zugwerte für sin²θ₁₂, sin²θ₁₃, sin²θ₂₃ und χ² = z_R² + Summe der
  Zugquadrate (δ_CP wird berichtet, zählt nicht). **Erfüllt**, wenn eine Variante in einer Fassung ein χ² hat, das um mindestens 4
  unter dem jeder anderen Variante liegt, und alle ihre vier Zugwerte höchstens 2 sind.
- **c (eigene Störung, blind):** Der Re-Sektor bekommt eine Störung nach derselben Bauregel: κ_ν = λ·6√(2/3)·sin(x_A/2), Winkel
  a = −a₀′ − x_A/2 mit a₀′ ∈ {30°, 60°}, Vorzeichen s = ±1, ρ_ν entweder 1 oder aus ρ² = 1 − κ²/3, Phase von C_ν gleich π/6 − x_A.
  Das sind 8 Varianten. Abgelesen wird R aus den Eigenwerten (Normalordnung, vorzeichenbehaftete Wurzeln wie im Bestand).
  **Erfüllt**, wenn eine Variante |z_R| ≤ 1 gibt. Kontrolle: 2000 zufällige Störungen (a₀′ gleichverteilt in [0, 360°), Stärke
  κ_ν · u mit u gleichverteilt in [0, 2], Saat 630); Anteil mit |z_R| ≤ 1. c zählt nur als Befund, wenn dieser Anteil unter 0,05
  liegt; sonst als „erreichbar durch Wahl“.
- **d (Zusatz, kein Urteil):** Mit den JUNO-Zielen (Δm²₂₁ 0,3 %, Δm²₃₁ 0,2 %, wie in H628, nicht am Original geprüft): Abstand der
  Varianten voneinander in σ_R, und Unterschied in Σm und m_β.
- **e (Bestand):** Gibt es eine Stelle, die **herleitet** (nicht nur definiert oder setzt), dass der gemeinsame Versatz die Phase
  der Massen (x_A) oder die Phase von C (x_C) ist? Dazu exakt prüfen: Wie ist „offset as common rotation“ im Register begründet
  (Fundstelle lesen), und bleibt diese Begründung gültig, wenn P dazukommt (ist die gemeinsame Drehung dann die Phase von C oder die
  der Eigenwerte von M)? **Erfüllt**, wenn die Fundstelle eine der Varianten erzwingt.

## Urteil nach Wortlaut

- **trägt:** a erfüllt, b und e erfüllt, für dieselbe Variante.
- **trägt teilweise:** a erfüllt und genau eines von b, e erfüllt, oder c als Befund erfüllt.
- **widerlegt:** b, c und e nicht erfüllt. Dann legen weder Bestand noch Daten den Versatz im Re-Sektor fest; die Wahl x_A im
  Register bleibt Teil der Setzung S3.
- Liegt jede Variante in a mehr als 3σ neben den Daten, ist zusätzlich der gemeinsame Versatz selbst in Frage gestellt (nicht
  erwartet).

**Erwartung (offen gesagt):** a erfüllt; b nicht erfüllt (der Unterschied in z_R² ist etwa 2,2, die Winkel hängen schwach an x_ν);
c erreichbar durch Wahl; e nicht erfüllt (definiert, nicht hergeleitet). Erwartetes Urteil: widerlegt.

## Seed-Liste

Betroffen ist S3 (gemeinsamer Versatz) und die Definition von Z3. Bei „trägt“ würde der Wortlaut von S3 enger (eine Wahl weniger),
die Zahl der Einträge fiele nicht. Kein Eintrag kann durch diesen Test fallen.

## Werkzeuge

Python (numpy, scipy, mpmath; Funktionen aus `k525_modell.py` importieren oder wortgleich übernehmen, relative Pfade), Ausgabe
`k905_out.txt`. Gegenprobe in Wolfram (`k905b_gegenprobe.wl`): R und Massen je Variante, Eigenwerte und Mischungswinkel der vollen
Matrizen, die 8 Varianten aus c; Monte Carlo und Zufallskontrolle nur in Python. Frame-Werkzeug-Matrix: Rechen-Frame M, invariant
Polmassen, Δm², K, δ; übersetzt die Mischungswinkel (Maske, im Bestandscode). Qiskit bringt hier nichts. Arbeitsspeicher vor dem
Lauf prüfen.
