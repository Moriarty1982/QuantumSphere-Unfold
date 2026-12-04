# Vorab H441 · Gibt der Bestand ein Abstandsprofil für die Kopplung zweier J_B-Paare?

Datum 04.12.2026, vor der Rechnung. Anlass: Entscheidung des Autors vom 04.12.2026 (Karte nach H440, Option „Abstandsprofil im Bestand suchen“).
Hypothese, Kriterium und Urteil schreibt das starke Modell, Rechnung und Gegenprobe das kleine. Nummern H441, k671 (mit dem Koordinator abgestimmt).

## Vorwissen geprüft
- **H440** (`schwankung_zweite_ordnung_h440/`): W = 4p₁·p₂ + 4s₁s₂ q₁·q₂; mit Sprungamplitude Γ Grundenergie −√(J² + 4Γ²), Bindung immer negativ; Kraft nur mit
  Abstandsprofil (fehlte), Γ gesetzt.
- **H296** (A2, A4): M ist R (reines E-Feld) für einen Beobachter mit Geschwindigkeit β_sym; Feldregel = Lorentz-Kraft in Spinorform.
- **H344** und **r81 (W1)**: Einstein–Cartan mit Yang–Mills/Maxwell im Bestand; Lichtablenkung über Schwarzschild. Damit ist das Maxwell-Feld einer Punktquelle
  (Coulomb, 1/r²; Strahlung 1/r) Teil des Bestands, sobald eine Sonde als Punktladung gelesen wird.
- **H368/H370** (`kern_zweite_ordnung_h370/`): Zylinder ℝ × S³; mit der Setzung „Tiefe = ln r“ haben die Kernkomponenten die Exponenten m und −m − 2 (harmonische
  Funktionen in vier Dimensionen); bei k = 0 nur der wachsende Zweig.
- **r56, H283**: keine Länge im Bestand.

## Hypothese H441
Der Bestand gibt für das Feld eines J_B-Paares ein Abfallgesetz, entweder (a) über Maxwell (W1) mit der Lesart „die Sonde ist eine Punktquelle, M ist ihr Feld für einen
Beobachter mit β_sym“ oder (b) über die Tiefe = ln r (H370). Damit wird die Bindung aus H440 eine Kraft mit festem Vorzeichen und festem Exponenten, und gegebenenfalls
entsteht eine Länge.

## Tests
- **T1 Feld einer bewegten Punktladung (a):** Exaktes Feld einer gleichförmig bewegten Ladung (Geschwindigkeit β_sym): E, B = v × E an Punkten im Abstand r und Winkel α
  zur Bewegung. |B|/|E| = β sin α? E ⊥ B? Wo liegt der Zustand M (α = 90°)? p, q und |q|, |p| als Funktion von r und α; Exponent in r.
- **T2 Integrierte Kopplung (a):** Für zwei ruhende Punktquellen (im Ruhesystem R) die Wechselwirkungsenergie ∫ 2(E₁·E₂ + B₁·B₂) d³x als Funktion des Abstands (Erwartung
  ∝ 1/r); für den J_B-Paar-Fall (Sprungzustand s_i vertauscht elektrische und magnetische Ladung, e_i ↔ g_i) die Form J(r) = κ/r mit κ aus (e − g)-Anteilen. Zusätzlich der
  Fall beider Quellen mit gleicher Geschwindigkeit β_sym (Korrektur in γ_L).
- **T3 Bindung:** J(r) = κ/r in E₀ = −√(J² + 4Γ²): Reihe für große r (Exponent, Vorzeichen der Kraft), Grenzfall kleiner r (E₀ → −|κ|/r), Übergangslänge ℓ = |κ|/(2Γ).
  Qiskit: zwei Qubits für einige r/ℓ, ⟨Z₁Z₂⟩ und E₀.
- **T4 Weg (b):** Harmonische Moden r^m und r^(−m−2) in vier Dimensionen (Tiefe = ln r): Exponent der Kopplung zweier Moden und der Bindung; Vergleich mit (a).
- **T5 Skala:** Welche Länge entsteht (ℓ = |κ|/(2Γ)), woran hängt sie (Γ, Ladungen), gibt es eine Länge ohne Γ?

## Kriterien
- **K1 Profil:** Der Bestand gibt ein Abfallgesetz der Kopplung ohne neue Setzung (eine benannte Lesart zählt als Setzung).
- **K2 Kraft:** Mit diesem Profil gibt die Bindung aus H440 eine Kraft mit festem Vorzeichen und Exponenten.
- **K3 Skala:** Eine Länge oder Energie folgt ohne Γ oder eine andere neue Zahl.

## Urteil (Regel vor der Rechnung)
- **trägt:** K1, K2, K3 erfüllt.
- **trägt teilweise:** K2 erfüllt und K1 nur mit einer benannten Lesart oder K3 verfehlt.
- **widerlegt:** Kein Profil auch mit Lesart (K2 dann leer), oder K2 verfehlt.

## Erwartung vor der Rechnung (teilweise nicht blind)
Nicht blind: Coulomb-Feld 1/r², Wechselwirkungsenergie zweier Punktquellen ∝ 1/r, harmonische Exponenten in vier Dimensionen (H370). Erwartet: Profil nur mit Lesart
(Punktquelle bzw. Tiefe = ln r), Kraft anziehend mit J ∝ 1/r ⇒ Bindung ∝ −κ²/(4Γ r²) für r ≫ ℓ und ∝ −|κ|/r für r ≪ ℓ; Potenzgesetze haben keine eigene Länge, die
Übergangslänge ℓ hängt an Γ. Erwartetes Urteil: trägt teilweise. Blind: Lage von M im Feld der bewegten Ladung (T1), Form von κ im J_B-Paar und die γ_L-Korrektur (T2),
Weg (b) gegen (a).

## Seed-Liste
Kein Eintrag kann sinken. Eine Lesart „Sonde = Punktquelle“ oder „Tiefe = ln r“ (schon in S2 vermerkt) wird nicht neu übernommen; Γ bleibt draußen.
