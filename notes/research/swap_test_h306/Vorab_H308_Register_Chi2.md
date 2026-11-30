# Vorab-Notiz H308: Das ganze Register v5.7.0 im χ²-Prüf-Qubit, Zählpostulat gegen ½ ln 3 im selben Test

**Stand:** 30.11.2026, vor der Rechnung festgelegt. **Nicht blind:** Die Einzelabstände sind aus r80, k526 und k527 bekannt; die
Kodierung ist H307. Erkundung, kein Modelltest; das Register bleibt unverändert, als Test zählen die Kriterien in r75.3/r80.3.
Anlass: Marc, 30.11.2026 10:36 (MEZ), „weiter“ nach H307. Lesart (vom Koordinator vorgeschlagen, hier übernommen): χ²-Prüf-Qubit auf
alle messbaren Registerzeilen ausdehnen, Beitrag je Zeile, Gesamt-χ², Zählpostulat gegen ½ ln 3.

## Vorwissen geprüft
- H307 (`Ergebnis_H307_Chi2_Kodierung.md`, k531): Gauß-Pakete der Breite σ, χ² = −4 ln F, ab 4 Qubits je Größe Gitterfehler < 10⁻⁹.
- k525 (`notes/research/abhaengigkeiten_modellgroessen_k525/k525_modell.py`): alle 25 Zahlenzeilen als Funktion der Eingaben; wird
  hier importiert (β als Eingabe).
- k527 (`notes/research/abhaengigkeitsnetz_k526/k527_beta_gesucht.py`): β aus den Daten; m_W zieht leicht zum Zählpostulat, m_τ (H102)
  zu ½ ln 3, gemeinsam ohne Planck Zählpostulat +2,1σ, ½ ln 3 +0,5σ. Datenwerte von dort übernommen.
- Neutrinomassen (Σm_ν, m_β, m_ββ) sind nur als Schranken gemessen (DESI DR2 + CMB Σ < 64,2 meV, 95 %, `blind_test_search_2026_11_15`).
  Schranken haben kein Gauß-Paket; sie werden getrennt gelistet, nicht ins χ² genommen.

## Aufbau (Skript `k532_register_chi2.py`, Ausgabe `k532_out.txt`; Gegenprobe `k532b_gegenprobe.wl`, `k532b_out.txt`)
Größen mit Messwert und Fehler (je eine Lesart je Messung, sonst doppelt gezählt):
| Größe | Registerzeile | Messung |
|---|---|---|
| m_W | H15 | 80,3625 ± √(0,0077² + 0,0018²) GeV (PDG 2026, m_Z-Fortpflanzung wie k527) |
| Ω_m | H96 | 0,2975 ± 0,0086 (DESI DR2); Planck 0,315 ± 0,007 als Variante |
| m_τ | H227 Koide | 1776,93 ± 0,09 MeV (PDG); H102 als Variante (gleiche Messung, nicht beide zugleich) |
| R = Δm²₂₁/Δm²₃₁ | H100 (A) | NuFIT 6.1: 7,537·10⁻⁵ ± 0,097·10⁻⁵ / 2,511·10⁻³ ± 0,0205·10⁻³ (Fehler fortgepflanzt) |
| sin²θ₁₂ | volles Modell | 0,3036 ± 0,0064 (JUNO 2026); H9 als β-abhängige Variante |
| sin²θ₁₃, sin²θ₂₃ | volles Modell | NuFIT 6.1 wie H307 |
| δ_CP | volles Modell mit H125 | 212° ± 34° (258,5°; 101,5° als Variante) |
Keine Korrelationen im Bestand; alle Größen unabhängig gerechnet (Kovarianz wäre nach H307 ohne Änderung der Schaltung möglich).
Für jede Größe ein SWAP-Test (n = 5 Qubits je Register, 11 Qubits); Gesamt-F = Produkt, Gesamt-χ² = −4 ln F. Jede Zeile einmal mit
β = Zählpostulat (0,5494056410) und einmal mit β = ½ ln 3, alle anderen Eingaben wie im Register (k525 P0).

## Hypothesen und Kriterien
- **H308a (Kodierung):** je Größe |−4 ln F − (Δ/σ)²| ≤ 1·10⁻⁶; die Zeilen aus k525 bei β = Zählpostulat stimmen mit dem Register in
  der gedruckten Rundung überein (Kontrolle wie k525).
- **H308b (Gesamt, nicht blind):** Kernsatz (m_W, Ω_m DESI, m_τ Koide, R, θ₁₂, θ₁₃, θ₂₃, δ mit H125; 8 Größen, keine angepassten):
  p ≥ 0,0027 heißt „verträglich“. Varianten (H102 statt Koide, Planck statt DESI, δ 101,5°, H9 statt volles θ₁₂) werden gelistet.
- **H308c (β-Vergleich):** Δχ² = χ²(½ ln 3) − χ²(Zählpostulat) im Kernsatz und in der Variante mit H102. |Δχ²| < 1 heißt
  „unentschieden“, sonst wird die bevorzugte Wahl genannt. Keine Wahl wird daraus ins Register übernommen.
- **Kontrolle:** Wolfram: χ²-Summen und p-Werte aus den gedruckten Abständen bis 1·10⁻⁸.

## Folge, vorab festgelegt
- Das Ergebnis ist eine Zusammenfassung der heutigen Lage in einer Zahl je Variante, keine Bestätigung des Modells: die Daten waren
  bei der Festlegung der meisten Zeilen bekannt (nicht blind). Kein Rechenvorteil.
- β bleibt Zählpostulat im Register, gleich wie Δχ² ausfällt; ein Wechsel bräuchte eine eigene Runde mit Begründung (Regel „Vorhersagen
  je Version“).
