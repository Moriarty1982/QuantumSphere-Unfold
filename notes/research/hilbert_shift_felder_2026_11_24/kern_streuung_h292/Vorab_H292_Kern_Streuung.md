# Vorab-Notiz H292 (k509): Sitzt der Kern nur mit einer gewissen Wahrscheinlichkeit bei 45°? Folgt der Versatz φ als Mittel einer Verteilung des Kernwinkels?

Stand 29.11.2026, vor der Rechnung. Anlass: Frage des Autors vom 29.11.2026, 20:36 Uhr: „und was die 45° angeht, was wäre wenn der wert dort nur
mit einer gewissen wahrscheinlichkeit sitzt und sonst leicht daneben?“ Bezug: OP3; H247, H279, H288, H290, k396. Nummern H292 und k509 gegen
`main` und offene Zweige geprüft (H291/k508 sind im Parallel-Thread „Vierer-Summen“ vergeben; H292 und k509 frei).
**Teil T ist nicht blind** (steht auf Papier). **Teil C ist blind** bis auf die unten benannten Kandidaten. **Teil R ist Bericht**, kein Test.

## Frage
H290: Mit dem Kern genau bei 45° ist das Bild starr, jede Richtung trägt eine feste Phase, und es gibt keinen Kandidaten für φ. Steht der
Kern daneben, entstehen Kandidaten. Idee des Autors: Der Kern sitzt nur mit einer gewissen Wahrscheinlichkeit bei 45° und sonst daneben
(Streuung oder Überlagerung). Folgt φ = 0,0395773 als Erwartungswert einer solchen Verteilung, wenn die Verteilung aus der Struktur kommt
und nicht an φ angepasst wird?

## Vorwissen geprüft
- **H247:** Feld F = Kern + u_δ(p), Auslese a_k = cos κ + cos(δ + 2πk/3) mit Kernwinkel κ. K = ⅓ + 1/(6cos²κ) (bei Richtungsnorm 1).
  Starre Familie κ = 3δ (Ladungen 3/2 : ½ unter G): K = ⅔ nur bei δ = π/12. Daten: Kern bei 45° fest, Richtungen um φ gedreht;
  bei starrem Mitdrehen um φ wäre K = 0,6032. „Offen ist, was den Kern hält und was die Richtungen dreht.“
- **H290:** Erzeugte Elemente haben die Gestalt Kernzahl + Σ c_i e^{iα_i}e_i, c_i nur vom Kern abhängig. Die c_i sind Polynome in z und z̄;
  ein Monom z^a z̄^b trägt die Phase (a − b)κ. Bei κ = 45° sind alle Phasen Vielfache von 45°. Invariant ist der Versatz die Phase 3φ zwischen
  Kern und Richtung im Im-Sektor (π/4 − 2/3 mit δ = 2/9, Selbstbezug aus H166).
- **H279:** Eine Messung mischt die Sektoren nur mit positiven Gewichten, φ* bleibt in (π/12, π/6); für φ = x bräuchte es ein negatives
  relatives Gewicht (w = −1,6058), also eine Überlagerung mit Gegenphase. Das betraf das Sektor-Dublett im Potential H225, nicht den Kernwinkel.
- **k396:** β_sym als Erwartungswert: 1/γ_L = ½ plus Mittelwert des Flächenüberschusses der höheren Spins. Die Abweichung kommt aus der
  Casimir-Fläche √(j(j+1)) gegen j + ½, nicht aus einer neuen Quelle.
- **H288:** ½ + J hat in der Ebene (1, J) den Betrag √3/2 und die Rapidität ½ ln 3; als Winkel arctan 2.
- **H166:** Unter K = ⅔ ist die Messgröße δ* = 0,2222220; „2/9 exakt“ und „K = ⅔ exakt“ schließen sich auf Polmassen aus (442σ).
- **H225, H226, H228, H235, H236, k459:** kein Wert für φ; Ruheregel des Autors. Der heutige Auftrag hebt die Ruhe für diesen Test auf.
- Eine Verteilung des Kernwinkels ist im Bestand nicht gerechnet (Suche nach „Streuung“, „Erwartungswert“, „Überlagerung“, „Kernwinkel“
  in `notes/research/`). Zurückgestellte Ideen I1 bis I6: kein Auslöser berührt. QAM-Lese-Server in dieser Sitzung nicht verfügbar; keine
  gespeicherten Belege benutzt.

## Aufbau
Kernwinkel κ = π/4 − ε (ε > 0 heißt: zur Achse 1 hin, in den Gültigkeitsbereich des Im-Sektors, H247). Verteilung P(ε).
Richtungsphase δ = δ_Baum − m·ε mit der **Kopplung m** (wie stark die Richtung der Kernabweichung folgt):
- m = ⅓: starre Familie, Ladungen ½ : 3/2 unter G (H247);
- m = 1, 2, 3: Phasen der Monome z^a z̄^b in der Produktformel (H290), |a − b| ≤ 3.
Mit m = 0 (Kern streut, Richtung steht) gibt es keine Verschiebung der Phase; das ist Teil T.

**Mittelung (drei Lesarten):**
- **M1 Feldmittel (Erwartungswert):** F̄ = Σ P_j F_j. Dann A = Re⟨e^{iκ}⟩, B e^{iδ_eff} = ⟨e^{iδ}⟩, a_k = A + B cos(δ_eff + 2πk/3).
- **M2± Überlagerung:** wie M1, aber mit Amplituden √p und ±√q statt Wahrscheinlichkeiten (zwei Punkte; „−“ ist das Gegenvorzeichen aus H279).
- **M3 Mischung (Massen gemittelt):** m_k = Σ P_j a_k(κ_j, δ_j)², a_k = √m_k mit dem Vorzeichen des Baums; (K, δ_eff) aus den drei a_k.
Ausgabe je Kandidat: φ_eff = δ_Baum − δ_eff und K_eff = Σa_k²/(Σa_k)². Im-Sektor (δ_Baum = π/12) entscheidet; Re-Sektor (π/6) als Bericht,
dazu |φ_Im − φ_Re| (gemeinsamer Versatz). In M1 und M2 ist φ_eff für beide Sektoren von selbst gleich.

## Teil T (nicht blind, auf Papier)
- T1: Für jede um 45° symmetrische Verteilung ist ⟨e^{imε}⟩ reell. In M1 und M2 ist dann φ_eff = 0 exakt, für jede Kopplung m. Eine
  symmetrische Streuung um 45° kann φ nicht erzeugen; sie ändert nur K. Die Verteilung muss einseitig sein.
- T2: Koide begrenzt die Streuung. Für eine schmale symmetrische Streuung der Breite σ gilt in M1 K − ⅔ ≈ ⅓(1 − m²)σ², in M3 K − ⅔ ≈ (4/3)σ²
  (bei m = 0). Aus dem Messfehler von K folgt eine obere Schranke für σ. Die Rechnung gibt die Zahl.
- T3: Einseitig und starr (m = ⅓): Der Mittelwert ⟨ε⟩ = 3φ verschiebt K in erster Ordnung um −(2/3)⟨ε⟩ ≈ −0,079 (das ist K = 0,6032 aus
  H247). Ausgleich nur über die zweite Ordnung, also eine breite Verteilung. **Überschlag vor der Festschreibung (führende Ordnung, M3,
  zwei Punkte): nötig etwa q ≈ 0,24 bei ε₁ ≈ 0,5 rad.** Kandidaten in dieser Nähe (q = ¼, κ₁ = 15°) sind damit **nicht blind**.

## Teil C: festgeschriebene Kandidaten (blind, mit der Ausnahme aus T3)
**C1 Zwei-Punkt-Verteilungen:** Gewicht p bei 45°, Gewicht q = 1 − p bei κ₁.
- Lagen κ₁ (16): −45° (anderes Vakuum V−), 0° (Achse 1, Kopie, Leck-Minimum), 90° (Achse e₈), 135°; Raster π/12: 15°, 30°, 60°, 75°;
  cos²κ₁ = ⅔ und ⅓ (35,264°, 54,736°; Koide-Zahl und glatter Wert 1/√3); arctan ½ und arctan 2 (26,565°, 63,435°; ½ + J aus H288);
  arcsin β_sym, arccos β_sym, arcsin(1/γ_L), arccos(1/γ_L) (Zählregel; β_sym = 0,5494056, γ_L = 1,8646998).
- Gewichte p (19): ½ (Spinor-Hälfte); ⅓, ⅔ (ℤ₃); ¼, ¾ (G: ½ und 3/2 von 2); 1/10, 9/10 (G quadratisch); ⅛, ⅞ und 1/16, 15/16 (HS: Kern 2 von
  16, Einheit 1 von 16); p₁ = 2^{1−γ_L} = 0,5491607 und 1 − p₁; 1/γ_L und 1 − 1/γ_L; β_sym und 1 − β_sym; p₊ = (1 + 1/γ_L)/2 und 1 − p₊ (k396).
- Kopplungen m ∈ {⅓, 1, 2, 3}; Lesarten M1, M2+, M2−, M3. Zusammen 16 · 19 · 4 · 4 = 4864 Kandidaten.

**C2 Mehrpunkt- und stetige Verteilungen** (M1 und M3, m wie oben):
- E1: drei Punkte 45°, 45° ± Δ zu je ⅓, Δ = 15°, 30° (symmetrisch; Kontrolle zu T1).
- E2: Zählregel über Spins k = 2j = 1, 2, …: Kernwinkel = Winkel des Vektormodells, cos κ_k = j/√(j(j+1)) (j = 1 gibt genau 45°), Gewichte
  glatt 2^{−k} und Casimir 2^{1−γ_L a_k}, a_k = √(k(k+2)/3).
- E3: gleichverteilt auf [0°, 45°] (Gültigkeitsbereich des Im-Sektors), rein und gemischt mit Gewicht p ∈ {½, ⅔, ¾} bei 45°.
- E4: gleichverteilt auf [0°, 90°]; E5: Dichte ∝ sin² 2κ auf [0°, 90°] (Leck-Energie 168a²b²; beide symmetrisch, Kontrolle).

## Teil R: Rückwärtssuche (Bericht, kein Kandidat)
Für jede Lesart (M1, M2±, M3) und jede Kopplung m: Welches Paar (q, κ₁) einer Zwei-Punkt-Verteilung gibt φ_eff = x **und** K_eff = ⅔ exakt?
Zwei Gleichungen, zwei Unbekannte; eine Lösung ist deshalb keine Vorhersage. Bericht: die nötigen Werte und ihr Abstand zu den Lagen und
Gewichten aus C1. Ein nachträglich „erkannter“ Wert zählt nicht.

## Zielwerte, Fenster, Trefferregel
- x = 0,0395773; enges Fenster ± 1,56·10⁻⁶ (2σ, wie H228 und H290); weites Fenster ± 1 %.
- K: Sollwert ⅔; enges Fenster 2σ_K mit σ_K aus m_τ = 1776,93 ± 0,09 MeV (die Rechnung gibt die Zahl); weites Fenster ± 10⁻³.
- **Treffer:** ein Kandidat aus C im engen Fenster für φ (Im-Sektor) **und** für K, und die Zufallserwartung
  λ = N · [3,12·10⁻⁶/(π/12)] · f_K kleiner als 0,05; N = Zahl der Kandidaten, f_K = Anteil der Kandidaten im engen K-Fenster (mindestens 1/N).
- **Naher Kandidat (Bericht):** beide weiten Fenster. Zufallserwartung dafür: N · [2 · 0,01 · x/(π/12)] · f_K,weit.

## Kriterien und Urteil
- **K1:** T1 gilt exakt (E1, E4, E5 und symbolisch); T2 gibt eine Schranke.
- **K2:** Treffer nach der Trefferregel.
- **Urteil:** *trägt*: K1 und K2. *trägt teilweise*: K1, kein Treffer, aber ein naher Kandidat mit Zufallserwartung unter 0,05.
  *widerlegt*: kein Treffer und kein solcher naher Kandidat.
- **Erwartung:** widerlegt für φ. Als Ertrag erwartet: die Schranke aus T2 und die Aussage aus T1/T3, dass Streuung um 45° und Koide
  zusammen nur eine breite, einseitige Verteilung zulassen.

## Werkzeugwahl
Python (numpy, scipy) für die Kandidatenliste und die Rückwärtssuche (`k509_test_h292.py` → `k509_out.txt`). Wolfram Language unabhängig:
T1 und T2 symbolisch, eine Stichprobe der Kandidaten exakt, die Rückwärtssuche mit FindRoot (`k509b_gegenprobe.wl` → `k509b_out.txt`).
Qiskit: nicht nötig (keine Schaltung; die Überlagerung zweier Kernlagen ist eine Summe zweier komplexer Zahlen). HDL-Vergleich nicht einschlägig.

## Folge, vorab festgelegt
- Kein Treffer: φ bleibt Messzahl, die Ruheregel gilt wieder; Register unverändert; OP3 offen; keine Companion-Runde.
- Treffer: Der Wert wird so festgehalten, wie die Regel ihn liefert, ohne Nachjustieren; Entscheidung über Register und Runde beim Autor.
- In jedem Fall: Wiki und OP-Register nachziehen.

## Nachtrag vom 29.11.2026, 20:40 Uhr, vor der Rechnung (noch kein Lauf): β_sym als Wahrscheinlichkeit
Ergänzung des Autors (20:37 Uhr): „prüfe bitte ob diese wahrscheinlichkeit mit unserem beta sym zusammenhängen könnte, denn die zahl könnte
auch einfach eine wahrscheinlichkeit sein in manchen kontexten“.
- β_sym und 1 − β_sym standen schon in der Gewichtsliste von C1. **Neu festgeschrieben** (vier Gewichte): p = β_sym² = 0,3018466 und
  1 − β_sym²; p = (1 + β_sym)/2 = 0,7747028 und (1 − β_sym)/2 = 0,2252972. Die Liste hat damit 23 Gewichte, C1 hat 16 · 23 · 4 · 4 = 5888
  Kandidaten. In E3 kommen als Gewicht bei 45° β_sym und (1 + β_sym)/2 dazu.
- **Teilfrage β (eigener Bericht in der Ergebnis-Notiz):** die zehn Gewichte aus der Zählregel (β_sym, 1 − β_sym, β_sym², 1 − β_sym²,
  (1 ± β_sym)/2, p₁, 1 − p₁, 1/γ_L, 1 − 1/γ_L) über alle Lagen, Kopplungen und Lesarten, mit derselben Trefferregel. Dazu in Teil R je
  Lesart und Kopplung: Welches κ₁ wäre nötig, wenn p = β_sym (und die drei verwandten Werte) fest ist und φ_eff = x gelten soll, und
  welches K ergibt sich dann? Das ist eine Gleichung für eine Unbekannte; K ist dann eine Vorhersage ohne Freiheit und wird gegen ⅔
  geprüft (enges und weites K-Fenster).
- k396 dazu: Dort ist p₁ = 2^{1−γ_L} = 0,5491607 der Anteil der Spin-½-Durchstoßpunkte und liegt 0,045 % neben β_sym. „β_sym als
  Wahrscheinlichkeit“ hat also im Bestand schon eine Lesart; E2 (Zählregel über Spins mit Vektormodell-Winkeln) setzt sie hier um.
- Hinweis zur Blindheit: Der Überschlag aus T3 (q ≈ 0,24 bei ε₁ ≈ 0,5 rad) war vor diesem Nachtrag bekannt. (1 − β_sym)/2 = 0,225 liegt
  in dieser Nähe; die Kandidaten mit q = (1 − β_sym)/2 und κ₁ = 15° sind deshalb ebenfalls **nicht blind**.
