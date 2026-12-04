# H412 · Was folgt im Bestand, wenn sich das Graviton schneller als das Licht bewegt? Ergebnis

04.12.2026. Die Vorab-Notiz `Vorab_H412.md` (3646795) wurde vor der Rechnung committet.

Dateien:
- Katalog: `k640_katalog.md`.
- Rechnung: `k640_test_h412.py` → `k640_out.txt`.
- Wolfram-Gegenprobe: `k640b_gegenprobe.wl` → `k640b_out.txt`. Exakt für A, C(ii) und die Schranke aus C(v). Rückgabewert Null; Warnung `Symbol::undefined2` (Symbol Ev) ohne Folge für die Print-Werte. Zwei Zeilen blieben im ersten Aufruf unausgewertet und wurden getrennt nachgerechnet; das steht in der out-Datei.

Python und Wolfram stimmen in allen verglichenen Größen überein. Qiskit kam nicht zum Einsatz.

## Urteil: widerlegt

Der Bestand liefert kein überlichtschnelles Graviton. Ein masseloses Graviton bleibt unter allen sieben geprüften Abbildungen der Frames lichtschnell. Überlichtschnelle Geschwindigkeiten entstehen nur, wenn man ein massives Graviton (m² > 0) von Hand eingibt und es mit dem komplexen Tausch J_B oder der Lesart v ↦ 1/v abbildet. Alle so erhaltenen Bestandsgeschwindigkeiten (1,30 bis 3,31 c) verletzt GW170817 um 14 bis 15 Größenordnungen. Eine negative Masse, die nicht vom Beobachter abhängt, entsteht nirgends.

Marcs Bild „Energie und quasi keine Masse“ ist als Kinematik richtig. Es ist aber kein Ergebnis des Bestands, sondern gilt für jedes Tachyon.

## Was die Rechnung zeigt

**A, Kinematik (nicht blind, exakt):**
- v > c gilt genau dann, wenn m² < 0 ist (m² = −μ², imaginäre Masse). Eine negative Masse m < 0 mit m² > 0 bewegt sich langsamer als das Licht.
- E = μ/√(v² − 1), p = μv/√(v² − 1). Für v → 1 gehen E und p gegen unendlich, für v → ∞ geht E → 0 und p → μ. Das ist „Energie gegen null, Impuls bleibt“, also Druck ohne Energie (wie H72).
- Je schneller, desto weniger Energie (dE/dv < 0). Das ist eine Eigenschaft jedes Tachyons.
- Ein einzelnes Quant hat für Beobachter mit u > 1/v negative Energie. Das hängt vom Beobachter ab.
- Moden mit k < μ wachsen exponentiell mit Rate √(μ² − k²) (tachyonische Instabilität).
- Ein tachyonisches Spin-2-Feld hat 5 Komponenten mit indefiniter Norm (3 positiv, 2 negativ). Das masselose Graviton hat 2.

**C(ii), Abbildungen der Frames (blind):**
- Die Dualitätsdrehung z ↦ iz und der komplexe Boost mit Rapidität iπ (H79) ändern Geschwindigkeit und m² nicht.
- Ein reeller Schub (H170, H285) hält den Lichtkegel fest: Was langsamer als Licht ist, bleibt es.
- Nur J_B (Rapidität iπ/2, r51, reell gelesen) gibt v ↦ 1/v und m² ↦ −m². Lesart B aus H77 gibt 1/v′² = 2 − 1/v² bzw. v′² = 2 − v².
- Das masselose Graviton (v = 1, m² = 0) ist unter allen sieben Abbildungen fest.
- Bestandsgeschwindigkeiten über 1 entstehen nur mit einem gesetzten Eingang m² > 0: 1,3031; √γ_L = 1,3655; 1/β_sym = 1,8201; γ_L = 1,8647; 1/β_sym² = 3,3129.
- Wie J_B auf ein Graviton wirkt, legt der Bestand nirgends fest (Katalog). Die Tabelle vergleicht Lesarten, sie ist keine Herleitung.

**C(iii, iv), Gas aus tachyonischen Gravitonen (blind):**
- Eine Schale mit fester Geschwindigkeit hat w = v²/3 > ⅓. Auch über Verteilungen in v gilt w ≥ ⅓. Ein solches Gas wirkt wie sehr harte Strahlung, nicht wie dunkle Energie.
- In M gelesen ist ρ > 0, in T gelesen ρ < 0, je mit Faktor ±1/γ_L. Das Vorzeichen in T kommt aus der Lesart von Konvention F, nicht aus der Kinematik. Für ein isotropes Gas behält ρ in jedem Rahmen sein Vorzeichen.
- w = −1 entsteht nur aus zwei Schalen mit entgegengesetztem Vorzeichen (wie H72). Dann ist ρ = ∓A²μ²/(8γ_L), aber das Paar der Geschwindigkeiten und A²μ² bleiben frei. Kein Paar aus Bestandszahlen gibt w = −1.

**C(v), GW170817 (blind):**
- Aus v − 1 < 7·10⁻¹⁶ folgt μ ≤ 4,6·10⁻²¹ eV (30 Hz), 1,5·10⁻²⁰ eV (100 Hz), 4,6·10⁻²⁰ eV (300 Hz).
- Alle Bestandsgeschwindigkeiten aus C(ii) sind um 14,3 bis 15,5 Größenordnungen ausgeschlossen.
- Erlaubt sind Massen der Größe der Hubble-Skala: H₀ = 1,4·10⁻³³ eV, √Λ, H₀·β_sym. Die Planck-Masse ist ausgeschlossen.
- Die Instabilitätszeit 1/μ ist bei der Schranke 12 Stunden, bei μ = H₀ eine Hubble-Zeit (14,5 Gyr).

**Katalog (blind):**
- Eine Gravitongeschwindigkeit oder -masse steht im Bestand nirgends als Zahl. Die Metrik ist eine eigene Regel (W1/W2, H90; γ = 1 gesetzt in r81). Massiver Spin 2 kommt nur im OP5-Vergleichsmodell vor (r46, H96), dort gesetzt.
- r47: Ein Lorentz-kovariantes Feld läuft in jedem Rahmen lichtschnell. r07.2: Für das Maxwell-Feld ist die Gravitation in M und T gleich (hergeleitet).
- Negative Energie im Bestand: H71/H72/H76 (Feld negativer Norm, T-Quanten) wurden durch H78/H79 auf ein Vorzeichen der Wirkung zurückgeführt; es gibt keine eigenen T-Quanten negativer Energie. Dazu H77 (Lesart B: negative träge und schwere Masse bewegter T-Materie), H90 (negative Spin-Energiedichte). Eine rahmenunabhängige negative Masse des Gravitons steht nirgends.

Nach dem Vorab-Kriterium ist das „widerlegt“: Jede überlichtschnelle Gravitongeschwindigkeit, die aus Bestandszahlen entsteht, verletzt GW170817. Die Teilbedingung „trägt teilweise“ (eine neue Masse μ² < 0, mit GW170817 verträglich; negative Energie nur rahmenabhängig) beschreibt den Rest, der übrig bleibt. Er ist aber kein Ergebnis des Bestands, sondern eine neue Eingabe.

## Hergeleitet / gesetzt / nachträglich
- **Hergeleitet:**
  - Das masselose Graviton ist unter allen Abbildungen der Frames fest.
  - Überlichtschnell ⇔ m² < 0; negative Energie eines Quants nur rahmenabhängig.
  - Ein tachyonisches Gravitongas hat w ≥ ⅓; w = −1 nur mit freiem Zwei-Schalen-Paar.
  - Schranke μ ≲ 10⁻²⁰ eV aus GW170817.
- **Gesetzt (wäre neu):** Eine Gravitonmasse μ² < 0. Sie steht nicht im Bestand und wäre ein neuer Eintrag der Seed-Liste.
- **Nachträglich:**
  - Bei μ ≈ H₀ ist die Instabilitätszeit gleich der Hubble-Zeit, und das Graviton ist mit GW170817 verträglich (v − 1 ≈ 10⁻⁴¹). Das ist eine Lesart ohne Rechnung zur Expansion. Das Gas aus solchen Gravitonen gibt aber w ≥ ⅓, keine dunkle Energie.
  - In T gelesen trägt das Gas negative Energiedichte (−1/γ_L). Das ist die bekannte Vorzeichen-Lesart aus Konvention F, keine neue negative Masse.

## Antwort auf Marcs Frage
- **Energie und kaum Masse:** Ja, als Kinematik. Ein Graviton mit v > c hätte eine imaginäre Masse, und seine Energie sinkt mit wachsender Geschwindigkeit gegen null, während der Impuls bleibt.
- **Negative Masse:** Nein. v > c heißt m² < 0, nicht m < 0. Negative Energie misst nur ein Beobachter, der sich schnell genug bewegt (u > c²/v). Eine negative Masse für alle Beobachter entsteht nicht.
- **Im Bestand:** Er erzeugt ein solches Graviton nicht von selbst. Jede Geschwindigkeit aus Bestandszahlen ist durch GW170817 ausgeschlossen. Nur eine sehr kleine neue Masse (≲ 10⁻²⁰ eV) wäre erlaubt, und die müsste man setzen.

## Seed-Liste
**Gleich: 7 Zahlen, 2 Bits, 9 strukturelle Setzungen.** Die Gravitation steht nicht in der Liste. Eine Gravitonmasse μ² < 0 würde sie um einen Eintrag erhöhen; sie wird nicht übernommen.

## Grenzen
- Spin 2 geht in C(iii, iv) nur über die gemeinsame Kinematik ein; das Gas ist klassisch mit ebenen Wellen gleicher Amplitude je Schale.
- Fierz–Pauli-Masse als Ansatz; nichtlineare massive Gravitation (Vainshtein, Boulware–Deser) ist nicht betrachtet.
- Die Wirkung von J_B auf Gravitonen ist im Bestand nicht definiert; C(ii) vergleicht Lesarten.
- LaTeX-Runden r05, r06, r07, r46, r47, r51, r81, r83, r84 nur über Wiki und Ergebnisnotizen gelesen (Katalog, „Nicht gelesen“).

## Weggabel (für den Autor)
(a) **Strang ruhen lassen (Empfehlung):** Das Graviton bleibt lichtschnell; der Bestand gibt keinen Grund für eine Gravitonmasse.
(b) **Gravitonmasse von der Größe H₀ als Erkundung:** Prüfen, ob ein tachyonisches Graviton mit μ ≈ H₀ mit der Expansion und mit Ω_m = β² zusammenpasst. Das wäre ein neuer Eintrag der Seed-Liste und bräuchte eine Begründung aus der Struktur.
(c) **Graviton als Doppelkopie des Photons:** Die offene Frage aus der vorigen Karte. Dort wäre zu prüfen, wie M und T die Krümmung sehen.
