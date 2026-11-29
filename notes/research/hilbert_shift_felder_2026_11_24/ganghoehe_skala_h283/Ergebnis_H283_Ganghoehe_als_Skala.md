# Ergebnis H283 (k500): Die Ganghöhe der gekräuselten Wand gibt keine Skala für Massen oder für Λ

Stand 29.11.2026. Vorab-Notiz: `Vorab_H283_Ganghoehe_als_Skala.md` (Commit 41500c4, vor der Rechnung). Teil A **nicht blind**, Teil B nur
eingeschränkt blind (grobe Kopfwerte waren vor der Liste überschlagen).

## Urteil
**Widerlegt** (KA erfüllt, kein Treffer in B, 0 von 36 Vergleichen). Wie erwartet.

## Befund
**Teil A (absolute Skala, symbolisch).** Mit Spiegelstärke m lautet die Lesart der Wand m·tanh(q s)/q mit q² = m² − K²/4. Unter
s ↦ λs, m ↦ m/λ, K ↦ K/λ bleiben Verhältnis, u_eff²/m², Drehwinkel und Ganghöhe·m exakt gleich (Nullrest in sympy und Wolfram; 200
numerische Stichproben mit dem Matrix-Exponential, Abweichung ≤ 9·10⁻¹⁶). Die Ganghöhe als Länge ist 2π/K = π/m und wandert mit λ mit.
- Die Ganghöhe ist **keine eigene Länge**, sondern die Einheit der Wand (1/m) mal π. m hat im Bestand keinen Wert (r56, r64).
- Sie enthält auch **keine neue Zahl**: L = π ist die Setzung K = 2 als Länge geschrieben; R = 2π/ln 3 = 5,7192 verbindet diese Setzung mit
  der Tiefe ½ ln 3 aus H271 (nicht blind).
- Damit ist die Grenze von r56 („eine Konstruktion mit eigener Länge entginge dem No-go“) nicht berührt; der Auslöser von I7 (Vermittler mit
  eigener Skala) trifft nicht zu. Gleiche Lage wie bei Λ aus der Drehrate (`lambda_drehrate_2026_11_24`): Die Skala wandert, sie entsteht nicht.

**Teil B (dimensionslose Hierarchien, Liste fest).**

| Mechanismus | bester Kandidat | Ziel | Abweichung | Treffer |
|---|---|---|---|---|
| B1 linear R^n (n = 1…4) | R³ = 187,07 | m_μ/m_e = 206,77 | −9,5 % | nein |
| B1 Moden längs der Wendel | Massen 2n (Einheit m) | – | nur ganzzahlige O(1)-Verhältnisse | nein |
| B2 e^{nR}, e^{nπ} (n = 1…3) | e^π = 23,14 | m_τ/m_μ = 16,82 | +37,6 % | nein |
| B3 Windungszahl, ln(M_Pl/v) = 38,442 | 12π | | Rest 0,74 (Toleranz 0,01) | nein |
| B3 ln(M̄_Pl/v) = 36,830 | 12π | | Rest −0,87 | nein |
| B3 ln(Λℓ_P²) = −279,855 | −89π / −49R | | Rest −0,25 / +0,39 (Toleranz 0,089) | nein |

Look-elsewhere für B3: erwartete Zufallstreffer 0,11; B1/B2 vernachlässigbar.

**Empfindlichkeit gegen K (vorab verlangt).** Liegt K statt bei 2 irgendwo im W-Fenster [1,99579; 2,00862], so verschiebt sich R um
0,64 %, e^{nR} und nR um das n-fache. Nur bei −49R auf ln(Λℓ_P²) liegt das Ziel im so überstrichenen Bereich ([−280,83; −279,04]).
- **Nachträglich (nicht in der Vorab-Notiz):** Dafür bräuchte es K = 2,00276 (±0,00021 aus 3 % Unsicherheit von Λ). Das Zählpostulat
  entspricht K = 2,00180 (H280), also 4,5 σ_Λ daneben; K = 2 liegt 13 σ_Λ daneben. Die Windungszahl 49 hat im Bestand keinen Grund. Das ist ein
  einstellbarer Parameter mit freier ganzer Zahl, keine Vorhersage.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet:** Invarianz aller Wand-Lesarten unter Umskalierung (exakt, beide Werkzeuge); daraus: keine absolute Länge aus der Ganghöhe;
  Moden längs der Wendel haben nur Massenverhältnisse 2n.
- **Gesetzt:** Modell aus H280 (gleichmäßig gedrehter Spiegel, Lesart im mitgeführten Rahmen), K = 2, Tiefe ½ ln 3; die Mechanismen B1–B3 als
  mögliche Brücken (keiner steht im Bestand); die Messwerte (PDG 2024, CODATA, Planck 2018).
- **Nachträglich:** das nötige K für −49R an Λ (siehe oben), als Kontrolle, nicht als Befund.

## Folge (wie vorab festgelegt)
- Register unverändert (Zählpostulat), OP1 und OP5 offen, r56 unverändert. Keine Companion-Runde (Auftrag); Sammlung in einer späteren Runde möglich.
- Die offene Frage aus H280 bleibt allein: Was bindet die Drehrate der Spiegelrichtung an die Spiegelstärke (K = 2)? Eine Skala braucht
  weiterhin eine Größe mit eigener Dimension außerhalb der Wand.

## Werkzeuge und Grenzen
Python (sympy symbolisch, numpy/scipy Matrix-Exponential, mpmath 30 Stellen; `k500_test_h283.py`, `k500_out.txt`). Wolfram Language
unabhängig (`k500b_gegenprobe.wl`, `k500b_out.txt`: FullSimplify-Nullrest, Grenzwert K → 2m, Matrix-Exponential, alle Kandidaten und Reste,
nachträglich das nötige K). Wolfram meldete nur Warnungen beim Grenzwert (1/√0 vor der Grenzwertbildung) und undefinierte Hilfssymbole.
Qiskit und HDL nicht einschlägig. Grenzen: nur das Wandmodell aus H280; die Kandidatenliste ist endlich, ein anderer Brückenmechanismus mit
eigener Dimension ist durch Teil A nicht ausgeschlossen, nur nicht aus der Ganghöhe allein zu bekommen.
