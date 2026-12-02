# H375 · Hat die H270-Gleichung selbst eine Wand mit Nullmode in Richtung e₈? Ergebnis

02.12.2026. Vorab-Notiz: `Vorab_H375.md` (vor der Rechnung committet, 498f32e). Hauptrechnung Wolfram (`k603_massenwand.wl` →
`k603_out.txt`), Gegenprobe Python (`k603b_gegenprobe.py` → `k603b_out.txt`).

**Urteil: trägt teilweise.** Ja: Mit G als ortsabhängigem Massenterm hat die H270-Gleichung längs e₈ eine Wand mit exakten Nullmoden
(Jackiw–Rebbi). Sie trennt den Kern von den Richtungen: Am Antikink sind genau die zwei Kernmoden gebunden (Abklingrate 3/2·μ), am Kink genau
die 14 Richtungsmoden (Rate ½·μ). Das gilt für jedes Profil mit Vorzeichenwechsel. Das Ratenverhältnis ist 3 : 1, also η = ½ ln 3 nach der
Stufenformel aus H275, ohne die Wandform φ⁴. G ist dabei unter den Kandidaten aus dem Bestand der einzige mit ungleichen Raten. Gesetzt
bleiben aber der Vorzeichenwechsel der Masse (dass es die Wand gibt), dass die Raten 3/2 und ½ zu zwei verschiedenen Wänden gehören (Kink und
Antikink), und die Lesart von η als β.

## Befunde

| Teil | Befund |
|---|---|
| A Kandidaten | Γ₈M auf Kern/Richtungen: M = 1 und M = J geben ±i (keine Nullmoden); L(e₈) gibt −1 überall (16 Moden, Rate 1, Kern nicht ausgezeichnet); R(e₈) gibt −1/+1 (Kern und Richtungen getrennt, Raten 1 : 1); **G gibt 3/2 / −½**. Alle vertauschen mit C. Γ₈G = ½ + J exakt (H288). |
| B Nullmoden | ψ = cosh(x₈)^{μλ} v löst Γ₈ψ′ + μ tanh(x₈) Gψ = 0 für alle 16 Eigenvektoren (symbolisch). Normierbar: Kink 14 (Richtungen), Antikink 2 (Kern). Profil μ·erf(x₈): gleiche Auswahl (λ = −½ endlich 2,9817; λ = 3/2 divergent). |
| C Verhältnis | Raten 3/2 : ½ = 3, η = ½ ln 3 = 0,549306 nach H275 (verlustfreie Stufe k₁ → k₂ ist ein Boost mit η = ½ ln(k₁/k₂)). C Γ_a C = 0 für alle Quer-Γ_a; die Quer-Γ_a vertauschen nicht mit ½ + J und antivertauschen nicht mit J: Querimpuls mischt gebundene und ungebundene Moden, die Wandmoden sind keine einfachen chiralen Wandfermionen. |
| D Korridor | η = 0,549306 liegt im Korridor [0,549074; 0,549784], aber nur über die Lesart „β = η“ (H271/H275). |

## Einordnung

1. **Der Kern ist das gebundene Spektrum einer G-Wand.** Das ist neu und blind: Die H270-Gleichung mit G als Masse unterscheidet von selbst
   die zwei Kernrichtungen {1, e₈} von den 14 Richtungen, und zwar topologisch (Index, profilunabhängig).
2. **Die 3 : 1-Wand kommt aus G, nicht aus einer gewählten Wandform.** In H275 und H374 war 3 : 1 eine Eigenschaft der φ⁴-Wand bei passender
   Normierung; hier sind es die Ladungen 3/2 und ½ von G selbst (H247). Die Setzung „Wandform φ⁴“ aus dem Wandbild von H374 entfällt damit.
3. **Was bleibt gesetzt.** (i) Die Masse wechselt ihr Vorzeichen (sonst keine Nullmode). (ii) Die beiden Raten gehören zu Kink und Antikink;
   ein Wandpaar oder eine Lesart, die beide Seiten vergleicht, ist nicht hergeleitet. (iii) β = η: M liest die Rapidität der Stufe ab (H275 K2,
   eine Fassung von u² = 0). (iv) Der Querimpuls mischt die gebundenen Moden mit den ungebundenen.
4. **Zur Zählung:** Die G-Wand braucht keine glatte Zählung; das 3 : 1 kommt aus den Ladungen. Der Konflikt aus H373 (c = 0 gegen c = 1) tritt
   hier nicht auf, weil keine Kugelleiter gezählt wird.

## Hergeleitet, gesetzt, nachträglich

| Aussage | Status |
|---|---|
| G-Masse: Nullmoden am Antikink = Kern (2), am Kink = Richtungen (14), profilunabhängig | **hergeleitet** (blind) |
| Einziger Kandidat mit ungleichen Raten: G, 3/2 : ½ | **hergeleitet** |
| η = ½ ln 3 aus dem Ratenverhältnis | **hergeleitet** mit der Stufenformel aus H275 |
| Vorzeichenwechsel der Masse, Vergleich Kink/Antikink, β = η | **gesetzt** |
| Γ₈G = ½ + J | bekannt (H288) |

## Seed-Liste

Zahl gleich. Kein Eintrag fällt weg; das Register bleibt beim Zählpostulat. Festgehalten: Im Wandbild aus H374 (+2 gegenüber der Liste)
entfällt die Setzung „Wandform φ⁴“; es bleiben „M liest die Rapidität (Lage)“ und neu „die Masse G wechselt längs e₈ das Vorzeichen“.

## Grenzen

Querimpuls null (nur die Richtung e₈); Massenterm μ·m(x₈)·G als Ansatz, nicht aus einer Feldgleichung für m; Kink- und Antikinkprofile tanh
und erf. Kein Parameter an β angepasst.

## Weggabel

- (a) Strang ruhen lassen und H368–H375 als Runde v5-r07 einbauen (Empfehlung: die G-Wand ist ein neuer, klarer Befund für die Runde; die
  Lesart β = η bleibt die eine offene Setzung).
- (b) Ein Wandpaar (Kink + Antikink) als Spalt rechnen: Gibt der Spalt mit G-Masse eine Größe, die beide Raten an einer Stelle vergleicht
  (z. B. Reflexion oder gebundene Energie), und liegt sie im Korridor?
