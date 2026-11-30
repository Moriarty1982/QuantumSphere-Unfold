# Vorab-Notiz H305: Geometrie der Abhängigkeitskarte und Teichmüller-Raum

**Stand:** 30.11.2026, vor der Rechnung festgelegt. **Teilweise nicht blind** (siehe „Was vorab schon feststeht“).
Anlass, Autor 30.11.2026, 10:01: „in der graphik hast du ja eine matrix/tabelle gebaut, welcher wert wo eingeht und wie stark. mal angenommen
das wären werte für ein 3D system, könnten wir die geometrie von dem nicht erstmal mit teichmüller untersuchen?“ Freigabe 10:04: „mach das mal“.

Register v5.7.0 (in v5.8.0 unverändert) bleibt, wie es ist. Kein Status eines offenen Problems ändert sich durch diesen Test.

## Vorwissen geprüft

- **k525** (`notes/research/abhaengigkeiten_modellgroessen_k525/`): Elastizitätsmatrix E, 25 Registerzeilen × 13 Eingaben, vier fast getrennte
  Blöcke. Größter Hebel ist K (m₁ 11,1; Koide-m_τ 6,6). Diese Tabelle ist die „Matrix“ aus der Frage des Autors.
- **k526** (`notes/research/abhaengigkeitsnetz_k526/`): dieselbe Karte als differenzierbares Netz, exakte Jacobi-Matrix; sechs Messdaten mit
  Fehlern (m_W, Ω_m, sin²θ₁₂, sin²θ₁₃, sin²θ₂₃, m_τ); vier stetig verstellbare Setzungen (β_sym, K, λ, a0).
- **k527**: Profil von β_sym aus den Messungen.
- **Companion, `sources/research/parts/v470/20_frame_and_teichmueller.tex`:** Teichmüller/Beltrami-Sprache gibt es im Bestand schon, aber für
  die Frames (μ = β_sym², Dilatation γ_L), nicht für den Raum der Eingaben. Statusvermerk r70: Der Beweis dort setzt ein Verhältnis von
  Gewichten ein, wo eines von Amplituden hingehört. Dieser Test baut **nicht** auf jenen Sätzen auf.
- **H285** (`.../rand_der_stabilitaet_h285/`): Auf der Höhenlinie t = tan(θ/2) wirken Drehung V_i = ½(1+t²)∂, Schub V_k = ½(1−t²)∂ und
  Dehnung V_j = t∂ als Möbius-Gruppen; M liegt bei t = β_sym.
- **Fisher-Metrik, Informationsgeometrie, „sloppy models“:** im Repo bisher nicht verwendet (Suche nach Fisher, sloppy, Informationsgeometrie,
  Weil-Petersson ohne Treffer zur Sache).
- **Aus Vorwissen, ungeprüft gegen Literaturwerkzeug:** Teichmüller-Räume haben reelle Dimension 6g − 6 + 2n, also immer **gerade**. Der Raum des
  Torus ist die obere Halbebene mit konstanter negativer Krümmung. Flache Tori mit freier Fläche bilden H² × ℝ (Dimension 3), flache 3-Tori
  festen Volumens SL(3,ℝ)/SO(3) (Dimension 5, Krümmung ≤ 0 mit flachen Ebenen). Die Fisher-Metrik der Normalverteilungen (Lage, Breite) ist
  selbst die hyperbolische Ebene; negative Krümmung kann in der Informationsgeometrie also ohne jede Teichmüller-Struktur auftreten.

## Aufbau

Koordinaten: x = ln(Eingaben) (13 Stück, Reihenfolge wie `k525_modell.INPUTS`), y = ln(Registerzeilen) (25 Stück). Die Karte y(x) ist die aus
k525/k526. Jacobi-Matrix in diesen Koordinaten ist die Elastizitätsmatrix E(x).

**Metriken (Fisher-Metrik = zurückgezogene Metrik des Ausgaberaums):**
- **A (Hauptfall, „die Tabelle“):** g_A = EᵀE, alle 25 Zeilen mit gleichem Gewicht (gleiche relative Genauigkeit), φ als unabhängige Eingabe.
- **B (Messfehler):** g_B = EᵀWE mit W = diag((y/σ)²) nur auf den sechs Zeilen mit Messwert aus k526 (m_W 0,0077 GeV; Ω_m 0,0086;
  sin²θ₁₂ 0,0064; sin²θ₁₃ 0,00056; sin²θ₂₃ 0,017; m_τ Koide 0,09 MeV), 13 Eingaben. Rang höchstens 6.
- **C (Setzungen):** wie B, aber nur die vier stetigen Setzungen β_sym, K, λ, a0 als Koordinaten und φ als Knoten aus m_e/m_μ und K
  (wie die inverse Frage in k526).

**Effektive Dimension.** Eigenwerte λ₁ ≥ λ₂ ≥ … der Metrik am Registerpunkt. Maße:
- d_gap: Stelle der größten Lücke log₁₀(λ_i/λ_{i+1}) unter den Eigenwerten oberhalb 10⁻¹² λ₁;
- Teilnahmezahl PR = (Σλ)²/Σλ²;
- N₃ = Anzahl der Eigenwerte ≥ 10⁻³ λ₁.

**Effektive Untermannigfaltigkeit S_d.** x(u) = x₀ + Σ_{i≤d} u_i v_i mit den d obersten Eigenvektoren v_i von g_A am Registerpunkt; eingebettet
über y(x(u)) in ℝ²⁵. Krümmung über die Gauß-Gleichung R_ijkl = ⟨II_ik, II_jl⟩ − ⟨II_il, II_jk⟩, II = Normalanteil der zweiten Ableitungen
(zweite Ableitungen als zentrale Differenzen; zwei Schrittweiten zur Kontrolle). Gerechnet werden d = 2 (Gauß-Krümmung) und d = 3
(Schnittkrümmungen, Ricci-Eigenwerte, Skalarkrümmung), dazu d = d_gap, falls es davon abweicht und ≤ 5 ist (nur Vorzeichen).

**Global heißt hier:** auf einem Gitter im Quader |u_i| ≤ L_i (7 × 7 für d = 2, 5 × 5 × 5 für d = 3). L_i ist der größte Wert aus
{0,2; 0,1; 0,05; 0,02; 0,01; …}, für den die Karte im ganzen Quader lösbar ist und keine Zeile ihr Vorzeichen wechselt. L_i wird allein nach
Lösbarkeit festgelegt, bevor eine Krümmung angesehen wird. Größe des Gebiets in der Metrik: ℓ_i = √λ_i · L_i.

**Kontrollen gegen Zufall:**
- Dimension: 1000 Zufallsmatrizen mit demselben Muster von Null und Nicht-Null wie E; die Nicht-Null-Einträge von E werden zufällig auf das
  Muster verteilt, mit zufälligem Vorzeichen. Verteilung von d_gap, PR, N₃.
- Krümmung: 500 Zufallskarten y_a = E_ab x_b + ½ H_abc x_b x_c mit dem echten E und zufällig auf das Muster der echten zweiten Ableitungen
  verteilten Einträgen (je Zeile a, zufälliges Vorzeichen). Verteilung der Krümmungen von S₂ und S₃ am Registerpunkt.
- Numerik: Jacobi-Matrix gegen die gespeicherte aus k526 (`k526_jacobi_autograd.npy`), Schranke 10⁻⁵; Krümmung bei halber Schrittweite,
  Schranke 2 % relativ oder 10⁻⁶ absolut.

Skripte: `k529_geometrie.py` (Python, Hauptrechnung), `k529b_gegenprobe.wl` (Wolfram: Eigenwerte aus der Matrix; Gauß-Krümmung eines
geschlossen angebbaren Teilblocks symbolisch gegen das Python-Verfahren). Qiskit und HDL: nicht einschlägig (keine Schaltung, kein endlicher
Auswahlablauf).

## Hypothesen und Kriterien

- **H305a (Dimension ≈ 3):** erfüllt, wenn in Metrik A d_gap = 3 mit einer Lücke von mindestens einer Dekade ist **und** höchstens 5 % der
  Zufallsmatrizen d_gap = 3 mit mindestens so großer Lücke haben. Schwächer („niedrigdimensional“): d_gap ∈ {2, 3} in A und in B oder C.
  Nicht erfüllt sonst. PR und N₃ werden berichtet, entscheiden aber nicht.
- **H305b (Teichmüller-Geometrie):** Kandidat je Dimension:
  - d = 2: obere Halbebene (Torus). Erfüllt, wenn die Gauß-Krümmung an allen Gitterpunkten negativ ist, ihre Streuung
    (Standardabweichung/|Mittel|) höchstens 0,2 beträgt und |Mittel| · ℓ_max² ≥ 0,1 ist (sonst ist das Gebiet zu klein, um konstant von flach
    zu unterscheiden; das zählt als nicht erfüllt).
  - d = 3: kein Teichmüller-Raum hat Dimension 3. Kandidat ist H² × ℝ (flache Tori mit freier Fläche): Ricci-Eigenwerte im Muster (0, −κ, −κ)
    mit |r₁| ≤ 0,1 κ, |r₂ − r₃| ≤ 0,2 κ an allen Gitterpunkten, Streuung von κ höchstens 0,2 und κ · ℓ_max² ≥ 0,1. Zusätzlich berichtet:
    H³ (alle Schnittkrümmungen negativ und auf 20 % gleich).
  - d = 4 oder 5: nur berichtet, ob alle Schnittkrümmungen der Koordinatenebenen ≤ 0 sind.
  Dazu muss das Muster seltener als in 5 % der Zufallskarten auftreten.
- **H305c (Anschluss an H285, nicht blind):** Längs β allein (die β-Zeilen Ω_m, H9, m_W, H102) ist das Linienelement ds² = g_ββ dβ².
  Geprüft wird, unter welcher der drei Möbius-Gruppen aus H285 es invariant ist: Schub (ds ∝ dβ/(1−β²)), Drehung (ds ∝ dβ/(1+β²)),
  Dehnung (ds ∝ dβ/β). Erfüllt für eine Gruppe, wenn das Verhältnis über β ∈ [0,3; 0,8] um höchstens 10 % schwankt.
  Vorab erwartet: Ω_m = β² und H9 geben ds = 2 dβ/β; also am ehesten die Dehnung, nicht der Schub. Eine eindimensionale Linie hat keine
  eigene Krümmung; H305c sagt nur etwas über die Parametrisierung.
- **Modulgruppe:** nicht prüfbar. Eine diskrete Symmetrie des ganzen Raums lässt sich auf einem endlichen Gebiet nicht aus der Metrik lesen.
  Berichtet wird nur, welche diskreten Symmetrien die Karte nachweislich hat (Brannen-Phase: δ ↦ δ + 2π/3, δ ↦ −δ; das ist eine endliche
  Diedergruppe, keine Modulgruppe; nicht blind).

**Urteil:** trägt, wenn H305a und H305b erfüllt sind. Trägt teilweise, wenn genau eines erfüllt ist (auch H305a nur in der schwächeren Form).
Widerlegt, wenn keines erfüllt ist. H305c wird getrennt berichtet.

## Was vorab schon feststeht (nicht blind)

- Die Matrix E ist bekannt (k525). Die Eigenwerte von EᵀE sind noch nicht gerechnet, aber die Blockstruktur lässt mehrere unabhängige
  Richtungen erwarten, und K ist als größter Hebel bekannt. H305a ist deshalb nur eingeschränkt blind.
- Reine Potenzgesetze (Ω_m = β², Massen ∝ √Δm²₃₁, m_W ∝ m_Z) sind in logarithmischen Koordinaten gerade Linien und tragen keine Krümmung bei.
  Die Krümmung kann nur aus den nichtlinearen Teilen kommen: Brannen-Wurzeln nahe der Nullstelle (m₁), Mischung, m_ββ min.
- Die Krümmung hängt nicht von den Koordinaten ab, wohl aber die Wahl von S_d (oberste Eigenrichtungen in logarithmischen Eingaben) und die
  Gewichtung der Zeilen. Das ist eine Grenze des Tests.
- Blind sind: Vorzeichen, Größe und Gleichmäßigkeit der Krümmung, die Lage der größten Lücke, die Zufallsverteilungen.

## Folge, vorab festgelegt

- Trägt: ein Hinweis auf eine niedrigdimensionale, hyperbolische Organisation der Karte; nächste Frage wäre, welche Bestandsgröße der
  Modulparameter τ ist. Kein Beweis einer Teichmüller-Struktur, keine neue Vorhersage.
- Trägt teilweise oder widerlegt: Die Karte hat in dieser Lesart keine Teichmüller-Geometrie. Das sagt nichts gegen die Teichmüller-Sprache der
  Frames im Companion (anderer Gegenstand) und ändert keine Registerzeile.
- In keinem Fall wird eine Setzung nachjustiert (Regel r80.1).

Vergeben: H305, k529.

## Nachtrag 30.11.2026 (nur Nummern, Inhalt unverändert)

Diese Notiz wurde als „H304, k528“ festgeschrieben (Commit 3dc9e57). Beide Nummern hat am selben Vormittag ein paralleler Strang vergeben
(PR #519, Planck-Länge). Der Test heißt deshalb H305, die Rechnung k529. Hypothesen, Kriterien und Aufbau sind wortgleich geblieben.
Ein erster Lauf (noch als k528) lief ins Zeitlimit und wurde abgebrochen; seine Teilausgabe liegt als `k529_out_lauf1_abgebrochen.txt` bei.
Der zweite Lauf rechnet dasselbe, nur parallel auf vier Kernen und mit sofort geschriebener Ausgabe.
