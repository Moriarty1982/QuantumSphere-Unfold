---
test: H653
blind: partial
not_blind: [Kriterium a (Lagrange-Funktionen, Drücke und Gleichungen standen als Handrechnung in der Vorab-Notiz), die Aussage „keine Expansion“ (a³ = J/t mit beschränktem J gilt für jedes s), die Fundstelle Z. 353–357 zu Kriterium d (aus der Vorwissen-Prüfung bekannt)]
---
# Ergebnis H653 (k928): OP5-Sonden-Lauf mit dem tatsächlichen Spannungstensor der Kompensator-Kinetik

**25.12.2026.** Vorab-Notiz: `Vorab_H653_Spannungstensor_Lauf.md` (Commit 1a0ff7b, vor der Rechnung). Rechnung:
`k928_spannungstensor_lauf.py` → `k928_out.txt`, `k928_daten.json`; Gegenprobe `k928b_gegenprobe.wl` → `k928b_out.txt`;
Wertevergleich `vergleich.json`; Bild `k928_bild.png`. Hypothese, Kriterien und Urteil: Claude Fable 5.2; Rechnung und
Gegenprobe: Claude Sonnet 5.6 mit SymPy, Python (C-Integrator aus k927) und Wolfram; Bestandssuche: Claude Haiku.
Kein Mensch hat geprüft.

## Urteil
**Trägt teilweise nach Wortlaut der Vorab-Regel** (a und b erfüllt, d nicht erfüllt). In den gerechneten Läufen hängt die
Sperre nicht an der Setzung p = ρ aus H652: auch mit dem mittleren Druck ρ/3 (n_μ fest, s = −1) erreicht J in keinem
gerechneten Punkt 10⁻⁸. Das ist numerisch belegt, kein Satz, und die Läufe mit kleinem J₀ sind überwiegend nicht bis
t = 8 gerechnet (siehe Grenzen). Der Bestand legt den Spannungstensor für einen zeitabhängigen homogenen Kompensator
nicht fest.

## Befunde je Kriterium
- **a (erfüllt, nicht blind).** SymPy 30 PASS, 0 FAIL; Wolfram bestätigt symbolisch (Rest 0), ohne die
  Konsistenzgleichung q′ − 3rb₀ = a³f.
  - n_μ = (−1, 1, 0, 0) fest: L = κ_c² a₂a₃ Tr Ḣ²/(2N a₁), Drücke (−ρ, ρ, ρ), isotropes Gewicht a¹ (s = −1), Mittel ρ/3.
  - n^μ = (1, 1, 0, 0) fest: L = κ_c² a₁³a₂a₃ Tr Ḣ²/(2N), Drücke (3ρ, ρ, ρ), Gewicht a⁵ (s = +1), Mittel 5ρ/3.
  - Rahmen fest: Gewicht a³ (s = 0), Druck ρ; nur hier ist n für jedes a null.
  - Für symbolisches s: P = μ a^(3+2s) Ḣ/N, Ṗ = −N[2λ_H a³(H − Λ) + γρ_u],
    g = ρ_vac/X⁰ + 1/(κX⁰³) − p_H^(s)/X⁰ mit p_H^(s) = (1 + 2s/3) μ a^(2s) Tr Ḣ²/(2N²) − λ_H Tr(H − Λ)², Bilanz wie in der
    Vorab-Notiz. Keine Abweichung von der Handrechnung.
- **b (erfüllt nach Wortlaut, blind).** s = −1, Saat 650, 137 Starts, bis t = 8, Zeitgrenze 150 s, Extrapolations-Abbruch
  wie im Endlauf von k927 (nach 1,5 s, wenn die Hochrechnung 2 × 150 s übersteigt).

  | (λ_H, μ) | fertig | Zeitgrenze | Hochrechnung | min J/J₀ (Median) | a(8)/a(t₀) | Bilanz, größte Abw. |
  |---|---|---|---|---|---|---|
  | (½, 1) | 117 = 85,4 % | 0 | 20 | 0,217 (0,377) | 0,25–0,54 | 1,7·10⁻⁴ |
  | (½, 0,01) | 95 = 69,3 % | 12 | 30 | 0,803 (0,942) | 0,38–0,40 | 4,4·10⁻³ |
  | (½, 100) | 116 = 84,7 % | 0 | 21 | 0,045 (0,716) | 0,20–0,49 | 2,2·10⁻⁴ |
  | (5, 1) | 126 = 92,0 % | 0 | 11 | 0,520 (0,824) | 0,32–0,41 | 8,7·10⁻⁵ |

  Jede Konfiguration liegt über 50 %. J < 10⁻⁸ und J < 10⁻¹⁰ kommen in keinem angenommenen Integratorschritt vor. Das
  kleinste J überhaupt ist der Startwert von Start 108 (5,09·10⁻⁷); ohne ihn 6,84·10⁻⁶. Min Tr P² an allen inneren Minima
  2,5·10⁻²⁸ (bei (5, 1) 2,4·10⁻²⁶), an tiefen Minima (J < J₀/2) 3,99 bei (½, 1) und 7,37 bei (½, 100); die beiden anderen
  Konfigurationen haben keine tiefen Minima. a(8) < a(t₀) in allen fertigen Läufen.
- **b′ (s = +1, Bericht ohne Wertung).** Fertig 72,3 % / 73,7 % / 50,4 % / 88,3 %; kein J < 10⁻⁸; min J/J₀ 0,789 / 0,815 /
  0,066 / 0,813; a(8) < a(t₀) in allen fertigen Läufen.
- **c (Bericht ohne Wertung), (½, 1).** min J/J₀ über alle 137 Starts, Median / Minimum: s = −1 0,377 / 0,217; s = 0
  0,765 / 0,435 (aus `k927_daten.json`, nicht neu gerechnet); s = +1 0,948 / 0,789. Nur die 84 Starts, die bei allen drei
  s fertig sind: 0,301 / 0,649 / 0,910 (Median). Die Minima werden mit kleinerem s tiefer, wie erwartet; die Sperre
  bleibt. Ausnahme vom Trend: (½, 100) hat auch bei s = +1 tiefe Minima (0,066).
- **d (nicht erfüllt, blind).** Die einzige Bestandsstelle zur Variation nach der Metrik
  (`hc-dynamics-and-geometry.tex` Z. 353–356) variiert „at fixed n, F“ vor der Null-Einschränkung und gibt
  T^HC ∝ n_μ n_ν für ein transversales Profil h(x, y); die Indexstellung von n ist nicht genannt (die kovariante Lesart
  folgt nur aus B_μ = κH n_μ, Z. 183), und Z. 372–374 lässt offen, ob eine metrisch erzwungene Null-Bedingung gilt. Kein
  Spannungstensor, kein Druck und keine Zustandsgleichung für H(t) oder einen kosmologischen Zweig im Bestand; die
  einzigen Angaben stammen aus H652. Nicht einzeln durchsucht: die Mehrzahl der `analysis/HC_Cartan_*`-Dateien.
- **Wolfram:** 18 von 18 Wertepaaren gleich (relativ 10⁻⁶, größte Abweichung 1,1·10⁻⁷).

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (zwei Werkzeuge):** die drei Lagrange-Funktionen mit Drücken und die Laufgleichungen für symbolisches s.
- **Numerisch belegt:** keine Nullstelle von J in den gerechneten Läufen für s = −1 und s = +1.
- **Gesetzt:** M → M + γH im OP5-Parent, γ, λ_H, μ, Λ = 0, Richtung, Normierung und Indexstellung von n, die isotrope
  Reduktion eines anisotropen Spannungstensors (keine Scherung), die Ablesung a³ = J/t.
- **Nachträglich:** die Aufschlüsselung der Abbrüche nach J₀; die Konvergenzprüfung an zweimal fünf Starts.

## Grenzen
- **Abbrüche treffen die Starts mit kleinem J₀.** Median J₀ der abgebrochenen Läufe 10⁻⁴ bis 10⁻³, der fertigen 4·10⁻³
  bis 7·10⁻³; von den 25 kleinsten J₀ werden je nach Konfiguration nur 0 bis 14 fertig. Start 108 wird in allen acht
  Konfigurationen bei t ≈ 0,5000 beendet, ist also nicht gerechnet. „Kein J < 10⁻⁸“ sagt über den späteren Verlauf
  gerade dieser Starts nichts.
- **Mangel der Vorab-Notiz:** der vorgeschriebene Extrapolations-Abbruch aus k927 rechnet mit g ∝ t hoch; für s = ±1
  muss das nicht passen. Er wurde wie festgeschrieben unverändert benutzt.
- Die Anteile „fertig“ hängen an der Zeitgrenze und der Maschine.
- **Einzelbahnen sind spät nicht punktweise konvergiert** (rtol 10⁻⁹ gegen 10⁻¹¹): größte relative Abweichung von J(t)
  2,45 bei (½, 1) und 0,75 bei (½, 100) für s = −1, ab t ≈ 3,2 über 1 %. min J ist stabiler (höchstens 1,7·10⁻² bei
  s = −1). Die Aussagen gelten für Verteilungen und Minima, nicht für J(t) einzelner Bahnen bei späten Zeiten.
- Tr P² ≈ 2,5·10⁻²⁸ an einem inneren Minimum, gleich für μ = 0,01, 1, 100: vermutlich ein Minimum kurz nach t₀, wo P noch
  nahe null ist (Zeit nicht gespeichert, nicht geprüft). Die Skizze aus Punkt 3 der Vorab-Notiz (Tr P² ≠ 0) trägt dort
  nichts.
- Geprüft wird nur an angenommenen Integratorschritten. Kleine μ (unter 0,01) sind wie in H652 offen.
- Die Wolfram-Wertepaare liefen im invarianten Unterraum in Einzelaufrufen, Ausgaben von Hand übertragen; die `.wl` ist
  nicht am Stück ausgeführt.
- Keine Expansion in jedem s. Kein Wert für Λ.

## Seed-Liste
Unverändert: 6 Zahlen, 1 Bit, 8 Setzungen. Register v5.16.0 unverändert. OP1–OP5 offen.

## Offen und prüfbar
- Ein Satz zur Sperre mit Kinetik (für alle s ≥ −1 oder mit der Schwelle s = −3/2 aus der Skizze).
- Die Starts mit kleinem J₀ mit einem Verfahren, das die steife Phase aushält.
- Ein Lauf mit Scherung (anisotrope Reduktion), wozu der Bestand erst eine anisotrope OP5-Wirkung bräuchte.

## Nachtrag vom 25.12.2026 (Lücken der Notiz, beim Einbau der Runde gemeldet; Urteil unverändert)
- **Zu c:** J(t = 2) an den fünf Starts mit größtem J₀, (½, 1), für s = −1 / 0 / +1: Start 37: 1,3614·10⁻² / 6,585·10⁻³ /
  1,2931·10⁻²; Start 123: 1,1658·10⁻² / 7,045·10⁻³ / 1,1409·10⁻²; Start 74: 9,324·10⁻³ / 7,578·10⁻³ / 1,1875·10⁻²;
  Start 134: 1,1157·10⁻² / 6,632·10⁻³ / 1,1064·10⁻²; Start 129: 1,2787·10⁻² / 7,087·10⁻³ / 1,1171·10⁻².
- **Zu b′:** Bei s = +1 hat nur (½, 100) tiefe Minima; dort ist min Tr P² = 5,1·10⁻⁴ (47 Läufe). Konvergenz bei s = +1:
  J(t) weicht bei (½, 100) bis 0,49 ab, min J bis 3,8·10⁻²; bei (½, 1) 2,5·10⁻² bzw. 1,6·10⁻⁴.
- **Herkunft zweier Angaben unter „Grenzen“:** Die Aufschlüsselung der Abbrüche nach J₀ (Median J₀, „von den 25 kleinsten
  0 bis 14 fertig“) und „ab t ≈ 3,2 über 1 %“ stammen aus Zusatzprüfungen des Rechners im Terminal; sie stehen nicht in
  `k928_out.txt` und sind nicht unabhängig nachgerechnet. In `k928_out.txt` steht dazu nur J am Ende der abgebrochenen
  Läufe (10/50/90 %).
