# Vorab-Notiz H301 (k518): Ist das Higgs-Vakuum die Ablesung eines Fundamentalfelds aus dem Materie-Frame?

Stand 30.11.2026, vor der Rechnung. Anlass: Idee des Autors (30.11.2026, 07:57 und 07:59 UTC): „vielleicht brauchen wir für beta_sym eine
neue definition“ und „was ist, wenn das unser higgsfeld in anderer form ist? wir messen das higgsfeld ja aus unserer perspektive, das
fundamentalfeld könnte anders sein“. Bezug: OP1 (Herkunft von β_sym), Wurzelkarte (eine Zahl, fünf einzeln gesetzte Übersetzungen).
Nummern H301 und k518 gegen `main` und die offenen Zweige (`4kxema`, `d9moli`, `vryup4`, `yr706x`, `codex/qstep2-phase-guard`) geprüft: frei.
PR #512 (v5.8.0) nutzt r85; diese Notiz vergibt keine Runde.

**Teilweise nicht blind.** Das Kriterium ist vor der Rechnung festgelegt. Mehrere Teile standen beim Aufschreiben aber schon auf Papier;
sie sind unten einzeln als „nicht blind“ markiert. Blind sind nur die ausdrücklich so markierten Größen.

## Hypothese
Es gibt ein Fundamentalfeld mit eigenem Ruhesystem. Was wir Higgs-Vakuum nennen, ist seine Ablesung aus M, also um β_sym = 0,5494056
(η = artanh β_sym = 0,617530, γ = cosh η = 1,196806, γ_L = cosh 2η = 1,8646998) geboostet. β_sym wäre dann unser Bewegungszustand gegen
dieses Feld und kein Parameter.

## Vorwissen geprüft
- **Wurzelkarte** (`notes/research/op_root_map_2026_11_18/`): fünf Übersetzungen (OP2 Versatz = β; OP3 Biegung π/4 − γ_M/2;
  OP4 |U_e2|² = β²; OP5 Ω_M = β²; cot θ_W = γ_L, H15), einzeln gesetzt; nichts im Bestand erzeugt zwei zugleich.
- **H82** (`notes/research/predictions/Ergebnis_H82_Massen_zweite_Lesart.md`): In der zweiten Lesart (M und T als ein Feld) trägt die
  Kinetik das Gewicht K = a − b, das Potential P = a + b; bei Materie-Gewichten K/P = 1/γ_L. Folge: v ∝ γ_L^(−1/2), m_H ∝ γ_L^(1/2),
  Fermionmassen ∝ γ_L, m_W und θ_W bleiben. Das ist die einzige im Bestand **hergeleitete** Frame-Abbildung des Higgs-Sektors. Sie
  erzeugt cot θ_W = γ_L nicht (Exponent 0).
- **H181** (`zwei_lesarten_h181/`): gemeinsames Wörterbuch D (cot θ_W = cosh 2η, Ω_M = tanh² η, Maske ε = η) trägt m_W, Ω_M, sin²θ₁₂, gibt
  über κ = cosh 2η aber m_h = 201 GeV. Nachträglich gesehen: κ = cosh η (der Lorentz-Faktor zu β_sym) gäbe 124,4 GeV; eingeordnet als
  Zufallsniveau. D ist eine Setzung jener Notiz.
- **k303, H135** (`feldgleichung/`): Im skalenfreien HS(3)-Bild ist eine Regel für κ eine Vorhersage von m_h; keine Regel mit Prinzip trifft.
- **k297:** Der HC als Potential V = η(B − μ²A)² hat eine Formmode m_H² = 8ημ²f²; η bleibt frei.
- **W2, r82/r83** (`notes/research/v4_10_0_r82/Wirkung_W2_Higgs.md`): Higgs-Dublett als Zusatz zu W1; μ und λ sind Eingaben; das Vorzeichen
  −μ² ist als tachyonischer Konnektor gelesen (k185: q² = −2m² sinh 2η), nicht hergeleitet.
- **I4** (`notes/research/v4_10_0_r03/Erkundung_I4_Kondensat.md`): Kondensation von Tachyon-Moden hat unter den geltenden Lesarten keinen
  Ort. Auslöser 1 von I4 („Arbeit am Higgs-Sektor“) ist hier berührt; I4 ist bereits als nicht verwirklichbar eingeordnet.
- **H296/H297** (`frames_e_b_h296/`, `achse_konvention_h297/`): R reines E-Feld, M sieht |B|/|E| = β_sym, γ_L = u_M/u_R, strömender Anteil
  b₃ = 2β/(1 + β²) = 0,844. Keine Invariante legt β_sym fest. OP1 lautet dort: Warum bewegt sich M mit 0,5494 c gegen das Ruhesystem des Feldes?
- **H271–H288, H296:** Die Setzung u² = 0 wurde fünfmal umbenannt. Diese Notiz liefert keine sechste Umbenennung; u² = 0 kommt nicht vor.
- **Hopf-Lücke (k245):** Mit halbklassischem Spektrum ist γ_L = 2 und β = 1/√3.
- **Zufallsabschätzung** (`chance_estimate_2026_11_18/`, H219): Zahlentreffer einfacher Formen liegen auf Zufallsniveau, solange die
  Zuordnung gesetzt ist. m_H/m_Z stand dort als Ziel; kein Treffer mit Prinzip.
- Im Repo nicht vorhanden (Suche nach Schallgeschwindigkeit, chemischem Potential, Suprafluid, rotierendem Kondensat): das Modell K unten.
- Literatur aus Vorwissen, nicht nachgeschlagen: relativistisches Suprafluid (komplexes φ⁴-Feld mit chemischem Potential), Dispersion
  ω±² = k² + (3ω² − m₀²) ± √((3ω² − m₀²)² + 4ω²k²). Das Skript leitet sie selbst her.

## Werkzeugwahl
Hauptrechnung Python (sympy exakt, mpmath, numpy), Gegenprobe Wolfram Language (symbolisch, eigene Herleitung der Dispersion aus der
Fluktuationsmatrix). Qiskit nicht eingesetzt (keine Schaltung, keine Messsimulation). Kein RUN_TAPE betroffen, kein HDL-Vergleich.
QAM-Belege: keine neuen MML-Rechnungen; H15 und H82 werden als Bestand zitiert.

## Aufbau

Messwerte (wie im Repo geführt): m_Z = 91,1880 GeV, m_W = 80,3692 ± 0,0133 GeV, m_H = 125,20 ± 0,11 GeV, v = 246,2196 GeV.
β_sym aus der Zählgleichung Σ_k 2^(1 − γ_L √(k(k+2)/3)) = 1.

### Teil A: Was ein Boost an einem Vakuum ändert (Sätze, nicht blind)
- **A1.** Ein Lorentz-invariantes Vakuum (konstanter Skalar-Erwartungswert, T_μν = −V g_μν, w = −1) hat kein Ruhesystem. v, λ, m_H und
  alle Verhältnisse sind in jedem Bezugssystem gleich. Ein Boost allein kann β nicht in den Higgs-Sektor bringen.
- **A2.** Ein Medium mit Ruhesystem und Zustandsgleichung p = wρ liest ein Beobachter mit Geschwindigkeit β als
  ρ′ = γ²(1 + wβ²)ρ und Impulsdichte γ²β(1 + w)ρ. Der strömende Anteil verschwindet nur für w = −1. γ_L = ρ′/ρ verlangt w = +1 längs des
  Schubs (das Feld aus H296); dann strömen 84,4 % der Energie.
- Folge für den Aufbau: Die Idee braucht ein Fundamentalfeld, das ein Ruhesystem trägt (Teil B), oder die Gewichts-Abbildung aus H82 (Teil C).

### Teil B: Modell K, das einfachste Fundamentalfeld mit Ruhesystem (rotierendes Kondensat)
L = |∂Φ|² − m₀²|Φ|² − λ₀|Φ|⁴ mit m₀² ≥ 0 (im Ruhesystem **nicht** tachyonisch), Zustand Φ = (v/√2) e^(−iωt) in R.
- **B1 (nicht blind, auf Papier):** effektives Potential mit −μ² = m₀² − ω², also ist das negative Massenquadrat eine Ablesung der Bewegung;
  λ₀v² = ω² − m₀²; Schallgeschwindigkeit c_s² = (ω² − m₀²)/(3ω² − m₀²); Lücke der schweren Mode m_gap² = 6ω² − 2m₀². Mit c_s = tanh η:
  m_gap = 2ω cosh η, √(2λ₀) v = 2ω sinh η, m₀²/ω² = 2 − cosh 2η. Die Higgs-Lücke und der Erwartungswert wären Energie- und Impulskomponente
  einer um η geboosteten Grundfrequenz 2ω. Im skalenfreien Fall m₀ = 0 folgt c_s = 1/√3 (Hopf-Wert) und cosh 2η = 2.
  Das sind Identitäten für jedes η. Das Skript prüft sie exakt.
- **Identifikation (gesetzt):** c_s = β_sym. Das ist die eine Eingabe von Modell K; sie ersetzt β_sym durch m₀²/ω² = 2 − γ_L.
- **B2 (blind):** (i) Landau-Geschwindigkeit v_L = min_k ω₋(k)/k gegen c_s. (ii) Ablesung aus M: kleinste Energie der schweren Mode für
  einen Beobachter mit Geschwindigkeit β_sym, E′_min = min_k γ(ω₊(k) − βk), als Vielfaches von m_gap. (iii) Liste N der nativen Größen:
  - Anteile: A1 Kinetik/ρ, A2 Massenterm/ρ, A3 Quartik/ρ, A4 p/ρ, A6 strömender Anteil T⁰ˣ/T⁰⁰ in M, A7 (ρ − 3p)/ρ, A8 p/(ρ + p),
    A9 (ω² − m₀²)/ω², A10 m₀²/ω², A11 2λ₀v²/m_gap² (nicht blind: = β²).
  - Verhältnisse: V1 m_gap/ω, V2 m_gap/√(ω² − m₀²), V3 m_gap/(√(2λ₀)v) (nicht blind: = 1/β), V4 ω/√(ω² − m₀²), V5 ρ′/ρ in M,
    V6 Ladungsdichte n′/n, V7 (ρ + p)/(ρ − p), V8 ρ/p, V9 E′_min/m_gap, V10 Dispersionskoeffizient der schweren Mode dω₊²/dk² bei k = 0
    (nicht blind: 2 − β²), V11 ω²/(ω² − m₀²).
  - Ausgeschlossen, weil Definition: c_s, c_s² = dp/dρ, (1 + c_s²)/(1 − c_s²).
  Für jede Größe: exakte Form in η und Vergleich mit {β, β², 1 − β², 1/β, γ, γ², 1/γ, γ_L, 1/γ_L, tanh 2η, e^(±η), e^(±2η)}.
- **B3 (nicht blind, Folgerungen des Spielzeugmodells, kein Kriterium):** statische kubische Selbstkopplung relativ zum Standardmodell-Wert
  bei gleichem m_H und v: κ_λ = β² (naiv, ohne Mischung mit der Phase); Dispersionskoeffizient 2 − β² der schweren Mode.

### Teil C: Mechanismus G, die Gewichts-Abbildung aus H82
K/P = 1/γ_L: m_H = γ_L^(1/2) · m_H⁰, v = γ_L^(−1/2) v⁰, m_W, m_Z und θ_W unverändert.

### Teil D: Higgs-Zahlen
Kein Mechanismus legt das Verhältnis von Quartik und Eichkopplung im Ruhesystem fest. Feste Liste von Urrelationen (Quartik aus der
Eichkopplung, keine eigene Zahl): R1 m_H⁰ = m_Z, R2 m_H⁰ = m_W, R3 m_H⁰ = √2 m_W, R4 m_H⁰ = 2 m_W. Jede ist eine **neue Setzung**.
Mechanismen: K-Ruhe (Faktor 1/β, aus V3), K-aus-M (Faktor V9/β, blind), G (Faktor √γ_L). Zwölf Vorhersagen für m_H.
- **Nicht blind:** G mit R1 (√γ_L · m_Z ≈ 124,5 GeV) und K-Ruhe mit R1, R2 (≈ 166 und 146 GeV) habe ich beim Aufschreiben überschlagen.
  G mit R1 kann deshalb höchstens als nachträglicher Zahlentreffer zählen.

### Teil E: Zufallskontrolle
(E1) Dieselben zwölf Vorhersagen für 200 000 Werte β′ gleichverteilt in [0,30; 0,80] (Startwert 301): Anteil der β′ mit mindestens einem
Treffer im Fenster ±1,0 % um 125,20 GeV. (E2) Breiter Katalog: 16 Formen f(β) × 4 Urrelationen × {f, 1/f}, Trefferzahl bei β_sym und
Verteilung über β′.
(E3, ohne Kriterium) Beim Aufschreiben gesehen: 2 − γ_L = 0,135300 liegt bei e⁻² = 0,135335 (relativ 2,6·10⁻⁴). Das Skript zählt, wie
viele Ausdrücke c·b^p (b ∈ {e, π, 2, 3, ln 2}, p ∈ {±½, ±1, ±2, ±3}, c ∈ {1, 2, 3, ½, ⅓}) in [0,10; 0,20] liegen, und gibt die erwartete
Trefferzahl bei dieser Genauigkeit an. Kein Befund, nur Einordnung.

## Hypothesen und Kriterien
- **H301a (Higgs-Zahlen ohne neue Eingabe):** erfüllt, wenn ein Mechanismus (K oder G) ein Verhältnis m_H/m_Z, m_H/m_W oder m_H/v **ohne**
  Urrelation festlegt und der Wert innerhalb ±1,0 % der Messung liegt (Baumniveau; Schleifenkorrekturen von einigen Prozent sind hier nicht
  gerechnet). Erwartung vorab (nicht blind): nicht erfüllt, weil in K (m₀, ω, λ₀) ↦ (v, m_gap, c_s) und in G (μ, λ, g, g′) ↦ (v, m_H, m_W, m_Z)
  gleich viele Eingaben wie Ausgaben stehen. Das Skript prüft die Zählung über den Rang der Jacobi-Matrix.
- **H301a′ (Zahlentreffer mit einer neuen Setzung, blind außer den oben genannten drei):** eine der zwölf Vorhersagen im Fenster ±1,0 %
  **und** E1 < 0,05. Zählt nicht als H301a, wird als Kandidat mit seiner Setzung berichtet.
- **H301b (zweite Übersetzung, blind):** erfüllt (in der Form), wenn in Liste N außer A11 ein Anteil identisch β² **und** ein Verhältnis
  identisch γ_L ist. Notwendig, nicht hinreichend: Die Anbindung an den jeweiligen Sektor (Ω_M, |U_e2|², cot θ_W) wäre damit noch nicht gezeigt.
- **Kontrollen:** symbolische Reste exakt 0; numerische Reste < 10⁻¹⁰; Dispersion aus zwei unabhängigen Herleitungen (Python, Wolfram).

## Folge, vorab festgelegt
- H301a und H301b erfüllt: **trägt**. Dann eigene Vorab-Notiz für die Anbindung an die Sektoren, Register bleibt bis dahin unverändert.
- Genau eines erfüllt: **trägt teilweise**.
- Keines erfüllt: **widerlegt** als Quelle der Zahlen. Ein Treffer nur in H301a′ ändert das Urteil nicht. Was Teil A und B als Lesart exakt
  hergeben, wird getrennt berichtet und zählt nicht als Bestätigung.
- In keinem Fall wird das Register geändert; OP1 bis OP5 bleiben offen, kein Guard wird geschlossen.

## Bilanz der Setzungen vor der Rechnung
| Größe | Status |
|---|---|
| β_sym | Zählpostulat (Register), hier eingesetzt |
| Modell K (ein komplexes Skalarfeld, φ⁴, rotierender Zustand) | gesetzt (einfachstes Feld mit Ruhesystem); im Standardmodell fehlt die dafür nötige ungeeichte Phase |
| c_s = β_sym | gesetzt (einzige Identifikation von Modell K) |
| K/P = 1/γ_L | hergeleitet in H82 unter der zweiten Lesart |
| Urrelationen R1 bis R4 | gesetzt (neue Eingabe) |
| Fenster ±1,0 % | gesetzt vor der Rechnung |
