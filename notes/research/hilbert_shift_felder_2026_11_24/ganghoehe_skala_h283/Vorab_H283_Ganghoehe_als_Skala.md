# Vorab-Notiz H283 (k500): Gibt die Ganghöhe der gekräuselten Wand eine Skala für Massen oder für Λ?

**Stand:** 2026-11-29, vor der Rechnung festgelegt. **Teil A nicht blind** (Dimensionsargument, steht auf Papier fest), **Teil B nur
eingeschränkt blind**: Grobe Kopfwerte für R = 2π/ln 3 ≈ 5,72, R³ ≈ 187, e^R ≈ 305 und die groben Quotienten ln(Ziel)/R, ln(Ziel)/π
wurden beim Aufstellen der Liste überschlagen (keiner davon sah nach einem Treffer aus). Blind sind die genauen Abstände und das Urteil
je Eintrag. Anlass: Koordinator nach Marcs „weiter“ (29.11.2026, 17:47 MEZ), offener Punkt aus H280: „Die Ganghöhe wäre eine Länge der
Wand selbst (Bezug zu OP5/Massen ungeprüft).“ Nummern H283, k500 gegen `origin/main` (a9df201) und den offenen Zweig von H282
(`claude/project-thread-dsr3fo`, belegt H282/k499) geprüft.

## Frage
H280: Ein gleichmäßig gedrehter Spiegel (θ = K s) wirkt wie eine Verdrehung der Stärke K/2; u² = 0 genau bei K = 2. Dann dreht sich die
Spiegelrichtung einmal voll auf der Länge L = 2π/K = π (Einheit: Kehrwert der Spiegelstärke), das sind R = L/p₀ = 2π/ln 3 = 5,72
Wandtiefen (p₀ = ½ ln 3). Folgt aus dieser Länge eine Skala für Massen oder für Λ (OP5)?

## Vorwissen geprüft
- **H280/k497** (`../kraeuselwand_h280/`): L = π, R = 5,7192; Fenster aus der W-Masse K ∈ [1,99579; 2,00862]; K = 2 ist Setzung (die
  Setzung aus H276 in anderer Gestalt), p₀ = ½ ln 3 aus H271 (nicht blind).
- **r56 (Λ als Eingabe):** In der Klasse des Bestands wählt keine Gleichung Λ, es gibt keine eigene Skala; Ω_M = β² tauscht Λ gegen die
  Epoche (H96 offen). **r64:** Die Feldgleichung auf dem Turm legt keine Skala fest. **r02/r03:** Abschneideskala 1/(πΔ), Δ frei (Δ ≲ ℓ_P
  als Autorentscheidung).
- **`notes/research/lambda_drehrate_2026_11_24/`:** Λ aus einer Drehrate: Λ = 3π²(r² − 1)/ℓ², die Skala wandert zu ℓ; Umbenennung, keine
  Herleitung. Gleiche Struktur wie hier zu erwarten.
- **H167/H168** (Skala gesetzt): Die Phasen sind skalenfrei; die Skala wählt nur Zweige (Terme sechster Ordnung, 1/Λ²).
- **r73/H227:** Leptonen: drei Zahlen tragen sechs Massen; eine davon ist die absolute Skala (gemessen).
- Suche nach „Ganghöhe“, „Hierarchie“, „10^122“ in `notes/research/`, `analysis/OP5_*`, `wiki/`: Ganghöhe nur in H280 und im Wiki-Eintrag
  dazu; Hierarchie-Treffer betreffen Quarkmassen (H187–H204) und die alte Λ-Rechnung (zurückgezogen), keine Ganghöhe.
- Zurückgestellte Ideen I1–I6: kein Auslöser trifft (I7 Attraktor-Weg betrifft Λ über die Epoche, nicht über eine Länge).

## Teil A: absolute Skala (nicht blind, Erwartung steht fest)
Alle Größen der Wand (Tiefe p₀, Ganghöhe L, Drehrate K) sind in der Einheit „Kehrwert der Spiegelstärke“ gemessen; die Spiegelstärke selbst
hat im Bestand keinen Wert (r56, r64). Unter der Umskalierung s ↦ λs, Spiegelstärke ↦ Spiegelstärke/λ, K ↦ K/λ bleiben alle Lesarten
(Verhältnis, u_eff², Drehwinkel über die Tiefe) gleich. **Erwartung A:** Aus der Ganghöhe folgt keine absolute Länge und damit keine Masse
in GeV und kein Λ in m⁻². Prüfung: Invarianz symbolisch (Python sympy und Wolfram). L = 2π/K enthält außerdem keine neue Zahl: Es ist die
Setzung K = 2, als Länge geschrieben.

## Teil B: dimensionslose Hierarchien (eingeschränkt blind, Liste fest)
Bausteine aus der Wand: L = π, R = 2π/ln 3. Ziele (gemessen, festgelegt):
- Massenverhältnisse der geladenen Leptonen (PDG 2024): m_μ/m_e, m_τ/m_μ, m_τ/m_e.
- Logarithmische Hierarchien: ln(M_Pl/v) mit M_Pl = 1,220890·10¹⁹ GeV, v = 246,21965 GeV; ln(M̄_Pl/v) mit M̄_Pl = 2,435323·10¹⁸ GeV;
  ln(Λ ℓ_P²) mit Λ = 1,1056·10⁻⁵² m⁻² (Planck 2018), ℓ_P = 1,616255·10⁻³⁵ m, Unsicherheit von Λ 3 % (Hubble-Spannung eingeschlossen).

Mechanismen (je ein Satz Kandidaten, nicht nachträglich erweitert):
- **B1 linear (Moden längs der Wendel):** Verhältnisse R, R², R³, R⁴ gegen die drei Massenverhältnisse (12 Vergleiche). Dazu als
  Strukturaussage: Moden mit Wellenzahl 2πn/L haben in Einheiten der Spiegelstärke die Massen K n = 2n, also nur ganzzahlige O(1)-Verhältnisse.
- **B2 exponentiell (Tunneln/Windung):** e^{nR} und e^{nπ} für n = 1, 2, 3 gegen die drei Massenverhältnisse (18 Vergleiche).
- **B3 Windungszahl für die Log-Hierarchien:** Für jedes der drei Log-Ziele und jede Basis b ∈ {π, R}: n = Ziel/b, Abstand zur nächsten
  ganzen Zahl (6 Vergleiche).

## Kriterien
- **KA:** Invarianz unter der Umskalierung symbolisch null (Python und Wolfram). Erfüllt ⇒ keine absolute Skala aus der Ganghöhe.
- **KB (Treffer):** B1, B2: relative Abweichung ≤ 10⁻³. B3: |Ziel − n b| ≤ max(3σ_Ziel, 0,01) mit ganzem n. Ein Treffer zählt zudem nur,
  wenn der Exponent n im Bestand begründet ist; sonst wird er als Zahlenzufall mit Look-elsewhere-Abschätzung geführt.
- Zusätzlich angegeben: Wie stark sich die Kandidaten verschieben, wenn K statt 2 im W-Fenster [1,99579; 2,00862] liegt (für B2/B3
  vervielfacht mit n).
- **Urteil:** *trägt*: KB mit begründetem Exponenten (dann folgt eine dimensionslose Hierarchie aus der Wand; eine absolute Skala bleibt
  nach KA ohnehin aus). *widerlegt*: KA erfüllt und kein Treffer in B. *trägt teilweise*: Treffer ohne begründeten Exponenten.
- **Erwartung:** widerlegt. Die Ganghöhe ist eine Länge in Einheiten der Wand selbst und kann eine fehlende Skala nicht ersetzen.

## Folge (vorab)
- Bei „widerlegt“: Register unverändert, OP5 offen, r56 unverändert; ein Satz im Wiki (Forschungsstand, OP1-Abschnitt zu H280) und ein
  Eintrag in `Offene-Probleme.md` bei OP5 nur als Verweis. Keine Companion-Runde (Auftrag); Sammlung in einer späteren Runde möglich.
- Bei einem Treffer: dem Autor vorlegen, bevor etwas in Register oder Artikel geht.

## Werkzeuge
Python (`k500_test_h283.py`, sympy für Teil A, mpmath für Teil B), Wolfram Language unabhängig (`k500b_gegenprobe.wl`: Invarianz symbolisch,
alle Kandidaten und Abstände neu). Qiskit und HDL-Vergleich nicht einschlägig (keine Schaltung, kein endlicher Ablauf).
