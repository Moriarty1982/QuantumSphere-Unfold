# Ergebnis H307: In Einheiten der Messfehler kodiert, liest das Prüf-Qubit direkt ein χ² aus (χ² = −4 ln F); das Vorzeichen von δ wird sichtbar

**30.11.2026. Vorab-Notiz `Vorab_H307_Chi2_Kodierung.md` (Commit 623f0c8). Skript `k531_chi2_kodierung.py`, Ausgabe `k531_out.txt`;
Gegenprobe `k531b_gegenprobe.wl`, `k531b_out.txt`. Erkundung, nicht blind. Status: H307a bestätigt, H307b für beide Vorzeichen
„verträglich“ nach dem Vorab-Kriterium (p ≥ 0,0027). Register unverändert. Coprozessor nicht angefasst.**

Anlass: Marc, 30.11., 10:31, „mach das“ auf den Vorschlag aus H306.

## Kodierung
Jede Messgröße x mit Fehler σ wird ein Wellenpaket ψ(x) ∝ exp(−(x − μ)²/(4σ²)), also |ψ|² = Gauß mit Breite σ. Messung: μ = Messwert;
Hypothese: μ = Vorhersage, gleiche Breite. Dann gilt exakt
F = |⟨ψ_M|ψ_H⟩|² = exp(−χ²/4), **χ² = −4 ln F**, mit Kovarianz χ² = Δᵀ Σ⁻¹ Δ (Wolfram symbolisch). Mehrere Größen in einem Register
multiplizieren F, ihre χ² addieren sich. Für kleine χ² ist 1 − F ≈ χ²/4. Auf Qubits: 2ⁿ Gitterpunkte je Größe; ab n = 4 Qubits liegt
der Gitterfehler unter 10⁻⁹ (n = 2: +5,6; n = 3: +0,13).

## Kontrollen
| Kontrolle | Wert | Schranke | Urteil |
|---|---|---|---|
| −4 ln F (Qiskit, n = 6, 13 Qubits) gegen (Δ/σ)², je Größe | ≤ 3,7·10⁻⁹ | 10⁻⁶ | erfüllt |
| θ₁₃ und θ₂₃ in einem Register (17 Qubits) gegen Produkt der Einzel-F | 1,5·10⁻¹³ relativ | 10⁻⁶ | erfüllt |
| Wolfram: Gauß-Überlappung, Kovarianz | Rest exakt 0 | — | erfüllt |
| Wolfram: χ²-Summen | 4,9·10⁻¹¹ | 10⁻¹⁰ | erfüllt |

## Ergebnis (Register v5.7.0 gegen JUNO 2026 / NuFIT 6.1, δ 212° ± 34°)
| Größe | Vorhersage | Messung | Δ/σ | F (Prüf-Qubit) | −4 ln F |
|---|---|---|---|---|---|
| sin²θ₁₂ | 0,30405 | 0,3036 ± 0,0064 | +0,07 | 0,99876 | 0,005 |
| sin²θ₁₃ | 0,02180 | 0,02248 ± 0,00056 | −1,21 | 0,69169 | 1,474 |
| sin²θ₂₃ | 0,49449 | 0,470 ± 0,017 | +1,44 | 0,59522 | 2,075 |
| δ = 258,5° (mit H125) | 258,5° | 212° ± 34° | +1,37 | 0,62649 | 1,870 |
| δ = 101,5° | 101,5° | 212° ± 34° | −3,25 | 0,07132 | 10,56 |

- **Mit H125 (258,5°):** χ² = 5,43 bei 4 Freiheitsgraden, keine angepassten Größen, p = 0,246. Verträglich.
- **Mit 101,5°:** χ² = 14,12, p = 0,0069. Nach dem Vorab-Kriterium noch verträglich, aber δ allein liegt in der Gauß-Näherung bei
  −3,25 σ. Maßgeblich für die Registerzeile bleibt r80.3 mit der echten Δχ²-Kurve von δ; diese Rechnung ersetzt sie nicht.
- **Das Vorzeichen von δ wird sichtbar,** weil δ selbst kodiert ist (in H306 standen nur die Beträge |U_αi|², die δ allein über cos δ sehen).
- **Schussrauschen jetzt günstig:** σ(χ²) = 0,47 / 0,15 / 0,05 bei 10³ / 10⁴ / 10⁵ Schüssen (χ² = 5,4). In H306 brauchte die gleiche
  Auflösung Millionen Schüsse, weil F dort nahe 1 lag. Bei großem χ² (14,1) wird F klein und das Rauschen wächst wieder (σ 1,4 bei 10⁴).

## Lesart
- Die Kodierung macht aus Marcs „XOR-Qubit“ ein χ²-Messgerät: Messung und Hypothese als Pakete mit der Breite des Messfehlers, ein
  SWAP-Test, −4 ln F ist das χ². Korrelationen gehen über die Kovarianz ein, ohne Änderung der Schaltung.
- Weiterhin **kein Rechenvorteil**: Das χ² ist klassisch direkt berechenbar. Gewinn ist eine einheitliche Prüf-Schaltung, die dieselbe
  Zahl liefert wie die gewohnte Statistik.
- *Nachträglich (nicht gerechnet):* Mit Paketbreite κσ statt σ wird χ² = −4κ² ln F; κ ließe sich so wählen, dass F im günstigen Bereich
  liegt (kleinstes Schussrauschen etwa bei F ≈ 0,2 bis 0,5). Asymmetrische Fehler und nicht-gaußsche Δχ²-Kurven (δ, Oktant von θ₂₃)
  bräuchten Pakete mit der echten Likelihood-Form; dann ist −4 ln F kein exaktes χ² mehr.
- Mögliche nächste Schritte (nur mit neuer Vorab-Notiz): echte Δχ²-Kurven von NuFIT als Paketform; Schaltung als QAM-Rezept mit Quittung.

Vergeben: H307, k531. Nächste frei: H308, k532.
