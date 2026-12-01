# v4.10.0-r78: θ₁₂-Strang II – Kopien-Amplituden, Stärke aus dem Kopien-Anteil, Wörterbuch Kopie↔Kante, Vorzeichenbit

Register-/Berichtsrunde ohne neue Rechnung (29.11.2026). Hält H258–H269 (k475–k486) und die beiden Bilanzen der Setzungen
(`Bilanz_H254_H262.md` im Ordner `vorzeichen_zuordnung_h262/`, `Bilanz_H263_H265.md` im Ordner `haendigkeit_h266/`) fest.
Vorgänger im Strang: r77 (H246–H257, Label `sec:v4100-r77-theta12-strand-one`; H208-Korrektur dort als Remark r77.1a, Bilanz r77.11a, Autor wählte Weg 2 → r78). Das Vorhersage-Register r75 wird hier **nicht** geändert;
der Nachzug steht in r80. Label des Abschnitts: `sec:v4100-r78-theta12-copies`.

| Teil | Inhalt | Urteil |
|---|---|---|
| r78.1 | H258/k475: Kopien-Amplituden als eigener Freiheitsgrad; 12 Zuordnungen Kopien-S₃ ↔ Orts-S₃, je dim 1; Z01/Z11 bei −30° ∓ x/2; Stärke 1,53 κ* | trägt teilweise |
| r78.2 | H259/k476: Chiralität (Kernphase) wählt die Zuordnung nicht; a erst in 3. Ordnung über sin 3a | widerlegt nach Vorab |
| r78.3 | H260/k477: Kopplung an die Kraft des Kopien-Feldes; Baum-Anteil fällt von selbst weg; Kraft = Versatz × 36 | trägt teilweise |
| r78.4 | H261/k478: Stärke aus dem Kopien-Anteil, κ = 2√(2/3)·x + O(x³); Regel (iv) entfällt, θ₁₃ wieder Vorhersage | trägt (Anteil 2/3 gesetzt) |
| r78.5 | H262/k479: Kernphase exakt spiegelsymmetrisch um −30°, Z01 ≡ Z11; Vorzeichen nur über gesetzte Orientierung | Erkundung, nicht blind |
| r78.5a | Bilanz der Setzungen H254–H262 | Bilanz |
| r78.6 | H263/k480: Wörterbuch „Kopie k ↔ Kante gegenüber k“ wählt eindeutig Z01; N̂-Vorzeichen scheitern | trägt teilweise |
| r78.7 | H264/k481: Wörterbuch aus der Produktregel der G₂-Kopien, [u_a, u_b] = 2u_c(p×q) − …; Orientierung offen | Erkundung, nicht blind |
| r78.8 | H265/k482: „Kopie = Generation“ = N̂ (H173) ∧ Knotenkopie (H255); σ-Äquivalenz; Kernphase −3δ_e | trägt teilweise |
| r78.8a | Bilanz der Setzungen H263–H265 | Bilanz |
| r78.9 | H266/k483: Händigkeitsregel gibt unter Matrix-Konvention den verworfenen Zweig; „gleiche Hand“ gibt die Daten | trägt teilweise |
| r78.10 | H267/k484: Feldgleichung G = −(3/2)L(e₈) auf dem Kern, +(1/2)L(e₈) auf den Richtungen; zwei Lesarten | trägt teilweise |
| r78.11 | H268/k485: Bit erneut gesucht; Invariante s·sign(δ_e) = +1, durch keine Eingabe umkehrbar | widerlegt nach Vorab |
| r78.12 | H269/k486: „eine Drehung“ mit H242-Tripel gibt σ = −1 (verworfen); π/6 als Darstellungsbedingung | widerlegt nach Vorab |
| r78.13 | Stand des θ₁₂-Strangs: hergeleitet / gesetzt / offen; Absolutwerte des vollen Modells | Zusammenfassung |

## Absolutwerte des vollen Modells (V1: Versatz, Z01, Anteils-Stärke, s = +1, s_b = +1, π = id, K aus)

Quelle: `hilbert_shift_felder_2026_11_24/staerke_anteil_h261/k478_out.txt` Zeile 12; gleich in `kopie_kante_h263/k480_out.txt`
Zeile 25 und `bit_suche_h268/k485_out.txt` Zeile 9 (dort auch J).

| Größe | Wert | Abstand |
|---|---|---|
| sin²θ₁₂ | 0,30405 | +0,07σ |
| sin²θ₁₃ | 0,02180 | −1,22σ |
| sin²θ₂₃ | 0,49449 | +1,44σ |
| δ_CP | +101,51° (mit K: −101,51°, gleiche Winkel) | – |
| Lage a, κ, J | −31,1338°, 0,064625 (1,017 κ*), +0,03255 | – |

Variantenband V1–V5 (k478_out.txt Zeilen 12–23): sin²θ₁₂ 0,30376–0,30567, sin²θ₁₃ 0,02164–0,02193, sin²θ₂₃ 0,49438–0,49460,
δ_CP 100,35°–101,78°. V1 war nicht blind (H261).

## Setzungen (Stand nach H269)
„Kopie = Generation“ (H264; nach H265 gleichbedeutend mit N̂-Platzierung H173 und Knotenkopie F3/H255, beide gesetzt); Anteil 2/3
(Ströme c = (2/3)o, Massen o; H261); N̂ reell mit s_b = +1 (H173); Einzelkopie-Regel (Amplitude → √2·Amplitude auf der Kante,
F3/H258-Normierung); Kantenstrom ↔ Kopien-Kommutator (H264); G_anti als ℤ₃-Lesart (H246, r77); Matrix-Konvention und Flavor-i ↔ e₈
(H265/H266, nur für die Bit-Diskussion); θ = 2δ (H247); V = cos 6δ nur in den Kraft-Varianten. Zweigvorzeichen und φ > 0 sind Folge von
√m ≥ 0 und N̂ reell (H245). Gemessen: φ = x = 0,0395773, μ_e, μ_ν.

**Offen:** Vorzeichenbit = relative Orientierung zwischen geladener Brannen-Phase und Kopien-Strömen (s·sign(δ_e) = +1, äquivalent τ = −1);
physikalisch, nicht wählbar mit den vorhandenen Bausteinen. OP4 bleibt offen.

Rundentext: `rounds/v4100_r78_round.tex` (noch nicht an `sources/research/parts/v4100-post-release-layers.tex` angehängt).
Quellen: Ordner unter `notes/research/hilbert_shift_felder_2026_11_24/` (kopien_freiheitsgrad_h258 … eine_drehung_h269). Python und Wolfram
je Test; kein Qiskit, kein HDL/MMA-Vergleich. Guards unverändert, OP1–OP5, C5, C6/T2 offen.
