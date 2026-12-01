# Ergebnis H308: Das ganze Register v5.7.0 im χ²-Prüf-Qubit: χ² = 9,1 bei 8 Größen (p = 0,33); Zählpostulat und ½ ln 3 unentschieden, außer mit H102

**30.11.2026. Vorab-Notiz `Vorab_H308_Register_Chi2.md` (Commit a74d267; lokal zuerst als 1b4b9d6 vor der Rechnung committet, danach ungepusht auf main umgesetzt, Autorzeit unverändert). Skript `k532_register_chi2.py`, Ausgabe `k532_out.txt`;
Gegenprobe `k532b_gegenprobe.wl`, `k532b_out.txt`. Erkundung, nicht blind. Status: H308a erfüllt (mit bekannter H9-Rundung, s. u.),
H308b alle Varianten verträglich, H308c im Kernsatz unentschieden, mit H102 ½ ln 3 bevorzugt. Register unverändert.**

Anlass: Marc, 30.11., 10:36, „weiter“ nach H307.

## Aufbau in Kürze
Kodierung aus H307: jede Messgröße ein Gauß-Paket mit der Breite ihres Fehlers, SWAP-Test je Größe (5 Qubits je Register, 11 Qubits),
χ² = −4 ln F; Gesamt-F ist das Produkt. Modellzeilen aus `k525_modell.py` (Import), einmal bei β = Zählpostulat 0,5494056410 und einmal
bei β = ½ ln 3 = 0,5493061443; alles andere wie im Register. Keine Korrelationen im Bestand.

## Kontrollen
| Kontrolle | Wert | Schranke | Urteil |
|---|---|---|---|
| |−4 ln F − z²| je Größe (24 SWAP-Tests) | 1,5·10⁻⁹ | 10⁻⁶ | erfüllt |
| Modellzeilen gegen Register (gedruckte Rundung) | alle außer H9: 0,308684 gegen 0,30862 | Rundung | bekannt aus k525 (Register-H9 aus gerundetem β, k358), Abstand 6·10⁻⁵ < Register-σ 0,00018 |
| Wolfram: χ² aller Varianten, m_W und Ω_m unabhängig aus β | 4,7·10⁻¹³ | 10⁻⁸ | erfüllt (erster Lauf 1,2·10⁻⁷ nur wegen 12 gedruckter Stellen; offengelegt in `k532b_out.txt`) |

## Ergebnis
**Beitrag je Größe (Kernsatz, Zählpostulat):**
| Größe | Messung | Register | z | χ² | Anteil |
|---|---|---|---|---|---|
| R = Δm²₂₁/Δm²₃₁ (H100 A) | 0,03002 ± 0,00046 (NuFIT 6.1) | 0,03084 | +1,80 | 3,24 | 35 % |
| sin²θ₂₃ | 0,470 ± 0,017 | 0,49449 | +1,44 | 2,07 | 23 % |
| δ_CP (H125) | 212° ± 34° | 258,5° | +1,37 | 1,87 | 20 % |
| sin²θ₁₃ | 0,02248 ± 0,00056 | 0,02180 | −1,22 | 1,49 | 16 % |
| Ω_m (H96) | 0,2975 ± 0,0086 (DESI) | 0,30185 | +0,51 | 0,26 | 3 % |
| m_τ (Koide, H227) | 1776,93 ± 0,09 MeV | 1776,969 | +0,43 | 0,19 | 2 % |
| m_W (H15) | 80,3625 ± 0,0079 GeV | 80,3615 | −0,13 | 0,02 | 0,2 % |
| sin²θ₁₂ (volles Modell) | 0,3036 ± 0,0064 (JUNO) | 0,30405 | +0,07 | 0,005 | 0,1 % |

**Gesamt und Varianten (8 Größen, keine angepassten):**
| Variante | χ² Zählpostulat | p | χ² ½ ln 3 | p | Δχ² (½ ln 3 − Zählp.) | Urteil |
|---|---|---|---|---|---|---|
| Kernsatz | 9,14 | 0,33 | 9,56 | 0,30 | +0,43 | verträglich; β unentschieden |
| H102 statt Koide für m_τ | 14,10 | 0,079 | 9,93 | 0,27 | −4,16 | verträglich; ½ ln 3 bevorzugt |
| Planck statt DESI für Ω_m | 12,41 | 0,13 | 12,91 | 0,11 | +0,50 | verträglich; unentschieden |
| δ = 101,5° statt H125 | 17,83 | 0,023 | 18,25 | 0,019 | +0,43 | verträglich; unentschieden |
| H9 statt volles Modell für θ₁₂ | 9,76 | 0,28 | 10,16 | 0,25 | +0,40 | verträglich; unentschieden |

**β-Abhängigkeit:** Nur m_W (Δχ² +0,44 zugunsten des Zählpostulats), Ω_m (−0,01 bzw. +0,06), H9 (−0,03) und m_τ über H102 (−4,59
zugunsten von ½ ln 3) hängen an β. Die Mischung, R und m_τ nach Koide hängen nicht an β. Das bestätigt k527 in der χ²-Sprache: Der
Zug zu ½ ln 3 kommt allein aus der gesetzten Lesart H102; ohne sie entscheidet heute nur m_W, und das schwach.

**Schranken (nicht im χ²):** Σm_ν = 59,30 meV liegt unter DESI DR2 + CMB (< 64,2 meV, 95 %); m_β 8,87 meV und m_ββ 1,29–4,00 meV liegen
weit unter den heutigen Grenzen.

## Lesart
- In einer Zahl: Das Register v5.7.0 liegt heute bei χ² = 9,1 für 8 gemessene Größen (p = 0,33), ohne angepasste Größe. Drei Viertel
  davon tragen R, θ₂₃ und δ; die β-Zeilen (m_W, Ω_m) und m_τ passen gut.
- Nicht blind: Die meisten Zeilen wurden mit bekannten Daten festgelegt. Die Zahl fasst die heutige Lage zusammen; als Test zählen
  die vorab festgelegten Kriterien je Zeile (r75.3, r80.3).
- Die Prüf-Schaltung bleibt ohne Rechenvorteil; sie zeigt, dass ein Prüf-Qubit je Größe genügt, um das gewohnte χ² auszulesen.
- β bleibt Zählpostulat im Register (Vorab-Folge). Ein Wechsel zu ½ ln 3 hinge an H102 und bräuchte eine eigene Runde mit Begründung.
- Mögliche nächste Schritte (nur mit neuer Vorab-Notiz): echte NuFIT-Δχ²-Kurven (δ, θ₂₃ nicht gaußsch) als Paketform; Korrelationen
  der globalen Anpassung als Kovarianz; die Auswertung als QAM-Rezept, damit jede neue Messung das Gesamt-χ² mit Quittung liefert.

Vergeben: H308, k532. Nächste frei: H309, k533.
