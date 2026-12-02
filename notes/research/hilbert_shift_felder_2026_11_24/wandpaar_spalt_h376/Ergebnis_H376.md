# H376 · Wandpaar als Spalt mit G-Masse: Vergleicht der Spalt beide Raten an einer Stelle? Ergebnis

02.12.2026. Vorab-Notiz: `Vorab_H376.md` (vor der Rechnung committet, 0840c47). Hauptrechnung Wolfram (`k604_spalt.wl` → `k604_out.txt`),
Gegenprobe Python (`k604b_gegenprobe.py` → `k604b_out.txt`).

**Urteil: trägt teilweise.** Ein Wandpaar (Kink links, Antikink rechts, Abstand d) trägt beide Wandmoden in **einer** Feldkonfiguration:
Die Kern-Fast-Nullmode sitzt am Antikink, die Richtungs-Fast-Nullmode am Kink. Ihre Energien fallen mit dem Abstand wie e^{−3μd} und
e^{−μd} (allgemein e^{−2|λ|μd}), das Verhältnis der Exponenten geht gegen 3. Der Vergleich der zwei Raten ist damit eine Eigenschaft
einer Lösung, nicht mehr ein Vergleich zweier getrennter Wände. Der Spalt gibt aber keine eigene Zahl für β: Kein vorab festgelegter
ausgezeichneter Abstand d* liefert eine Lesung im Korridor, und das saubere 3 : 1 steht nur im Grenzfall d → ∞. β bleibt nur über die
Lesart β = η erreichbar.

## Befunde

| Teil | Befund |
|---|---|
| A Struktur | D = Γ₈(∂ − mΛ), Λ = Γ₈G = ½ + J symmetrisch; D†D zerfällt in Blöcke H_λ = −∂² + λ²m² + λm′ (λ = 3/2 Kern, −½ Richtungen). Im Paar ist ∫m an beiden Enden ≈ −x: exp(λ∫m) ist für kein λ normierbar, Index 0 je Block, keine exakten Nullmoden. |
| B Spektrum | μ = 1, d = 1..10: E_K von 0,545 bis 2,40·10⁻¹², E_A von 0,148 bis 1,84·10⁻⁵. Schwerpunkte: Kern bei +d/2 (Antikink), Richtungen bei −d/2 (Kink). Lokale Exponenten: Kern 3,0014 (Gitterartefakt der Vorwärtsdifferenz bei h = 0,05; Gegenprobe mit Riccati-Schießverfahren in 22 Stellen: 2,9999998), Richtungen 1,0005 bei d = 10; Fit d = 6..10: Wolfram 3,0014 : 1,0020, Gegenprobe 2,99998 : 1,00197. Exakte Exponenten 3 und 1. μ = 2: Exponenten 5,998 und 1,996, Verhältnis 3,004. |
| C Abstand | C1: E_K = E_A bei d* = 1,922 (Lesungen dort trivial 0). C2: E_K = ¼ bei d* = 1,367 (Lesungen −0,306 und −0,236). C3: ln E_K/ln E_A steigt von 0,32 (d = 1) auf 2,45 (d = 10), ½ ln davon höchstens 0,449; den Korridor erreicht es mit den exakten Exponenten erst ab d ≈ 4244, nach dem Fit nie. Quote auf d ∈ [1, 10]: 0. |
| D Einzelwand | Bei μw = 1 sehen Kern und Richtungen dieselbe Mulde −¾ sech² (λ(λ − 1) = ¾ für λ = 3/2 und −½, weil die Eigenwerte von ½ + J zusammen 1 ergeben), Pöschl–Teller ν = ½, gleiche gebundene Funktion sech^{1/2}; Energie λ² − ¼: Kern 2 (unter seiner Schwelle 9/4), Richtungen 0. |

## Einordnung

1. **Beide Raten in einer Konfiguration.** Im Paar liegen Kern- und Richtungsmode gleichzeitig vor, an den zwei Wänden derselben Lösung.
   Das 3 : 1 ist jetzt das Verhältnis der Abstandsexponenten einer Größe (Energie gegen Spaltbreite), nicht der Vergleich zweier Wände.
   Dafür braucht die Masse zwei Vorzeichenwechsel statt einem; Setzung (ii) aus H375 wird so mit Setzung (i) zusammengelegt, nicht
   hergeleitet.
2. **Der Spalt legt keine Zahl fest.** Bei endlichem d hängen alle Verhältnisse vom Abstand und von Vorfaktoren ab; kein ausgezeichneter
   Abstand aus der Vorab-Liste trifft den Korridor. Die Zahl ½ ln 3 erscheint nur als Grenzwert d → ∞, also wieder als η aus 3 : 1.
3. **Gleiche Mulde (nachträglich bemerkt, nicht blind).** Bei μw = 1 haben beide Blöcke an derselben Wand dieselbe Mulde und dieselbe
   gebundene Funktion, nur die Schwellen 9/4 und ¼ unterscheiden sich; der Kern ist um λ_K² − λ_A² = 2 gehoben. μw = 1 ist eine Wahl (keine
   Wandgleichung für m im Bestand).

## Hergeleitet, gesetzt, nachträglich

| Aussage | Status |
|---|---|
| Im Paar Index 0, keine exakten Nullmoden; Fast-Nullmoden Kern am Antikink, Richtungen am Kink | **hergeleitet** |
| Abstandsexponenten 2|λ|μ, Verhältnis → 3 | **hergeleitet** (numerisch, zwei μ), Erwartung aus WKB nicht blind |
| Kein ausgezeichneter Abstand im Korridor (C1–C3) | **hergeleitet** (blind, vorab festgelegte Kandidaten) |
| Zwei Vorzeichenwechsel der Masse, β = η, μw = 1 in D | **gesetzt** |
| Gleiche Mulde −¾ sech² für beide Blöcke | **nachträglich** bemerkt (Erkundung) |

## Seed-Liste

Zahl gleich. Kein Eintrag fällt weg; das Register bleibt beim Zählpostulat. Im Wandbild (H374/H375, nicht in der Liste) wird „Kink und
Antikink vergleichen“ mit „Masse wechselt das Vorzeichen“ zu „Masse wechselt zweimal das Vorzeichen“ zusammengelegt; das zählt als
Umbenennung, nicht als Herleitung. Offen bleibt die Lesart β = η.

## Grenzen

Querimpuls null (nur e₈); Paarprofil aus zwei tanh-Wänden der Breite 1; m als Ansatz ohne Feldgleichung; Diskretisierung h = 0,05
(Kern-Exponent dadurch 3,0014 statt 3, E_K bei d = 10 um 1,1 % zu klein; die Gegenprobe mit Schießverfahren bestätigt alle Urteile:
C1 d* = 1,92179, C2 d* = 1,366628 mit Lesungen −0,306209 und −0,236166, C3 q(10) = 2,453, Korridor erst ab d ≈ 4242), Rand d/2 + 14 bzw. + 30. Kein Parameter an β
angepasst.

## Bilanz und Weggabel

Der Strang H368–H376 ist neunmal „trägt teilweise“ oder „widerlegt“ ohne gesunkene Seed-Liste. Die eine offene Setzung im Wandbild ist
seit H375 die Lesart β = η (M liest die Rapidität der Stufe ab, H275 K2), eine Fassung von u² = 0. Der Spalt ändert daran nichts.

- (a) Strang ruhen lassen und H368–H376 als Runde v5-r07 einbauen (Empfehlung: Kern als gebundenes Spektrum der G-Wand und beide Raten im
  selben Wandpaar sind klare Befunde für die Runde; β = η bleibt offen).
- (b) Die Lesart β = η direkt angehen: Gibt es in der H270-Gleichung mit G-Wand eine Größe, die M als Beobachter auszeichnet (etwa ein Boost
  längs e₈, der die Kern-Fast-Nullmode in eine Richtungsmode überführt)?
