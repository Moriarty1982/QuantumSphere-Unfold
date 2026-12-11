# Setzungstausch Z4: λ = 1/√2 statt ⅔ (Entscheidung des Autors vom 11.12.2026)

**Stand:** 11.12.2026. **Status:** Änderung einer Setzung für die **nächste** öffentliche Version. Das Register v5.13.0 (veröffentlicht 11.12.2026,
DOI 10.5281/zenodo.25072237) bleibt unverändert und bleibt die Fassung, die als Test gegen künftige Messungen zählt.
**Grundlage:** Test H569 (`../staerke_normierung_h569/`, Urteil widerlegt, Zusatz: offene Alternative 1/√2). Entscheidung des Autors nach der
Ergebnismeldung: „übernehmen wir mal so, es passt schon mal besser, wir justieren das ganze system nach“.
**Rechnung:** `k842_register_zeilen_lambda.py` → `k842_out.txt` (Modell `k525_modell.full_model`, Massenfit neu); dieselben Zahlen in k839 (T2) und dort
die Wolfram-Gegenprobe der Normierung (k839b). Modell: Claude Fable 5.2.

## Was sich ändert
| | bisher (Register v5.13.0) | neu (für die nächste Version) |
|---|---|---|
| Z4 | λ = ⅔ | λ = 1/√2 = 0,70711 |
| Setzung dahinter | Anteils-Lesart: Massen sehen den Überlapp o_k, Ströme den Anteil ⅔·o_k (H261) | Lie-normierte Kantenströme mit dem Überlapp: P = Σ_k Δo_k·L_k, [L_a, L_b] = i ε_abc L_c (H264, H569 Regel R2) |
| gleichwertig | Rahmenkonstante 3/2 der drei Kopien | ‖P‖_F = ‖C(δ_Baum − x) − C(δ_Baum)‖_F: die Strom-Störung ist so groß wie die Verschiebung der Brannen-Matrix (bei K = ⅔; H569 Regel R4) |
| κ | 4√(2/3)·sin(x/2) = 0,064625 | 2√3·sin(x/2) = 0,068545 |

## Betroffene Zeilen des Registers (nur die vier Zeilen des vollen Modells)
σ wie in H261: sin²θ₁₂ 0,3036 ± 0,0064; sin²θ₁₃ 0,02248 ± 0,00056; sin²θ₂₃ 0,470 ± 0,017.

| Zeile | v5.13.0 (λ = ⅔) | neu (λ = 1/√2) | Abstand zur Messung alt → neu |
|---|---|---|---|
| sin²θ₁₂ (volles Modell) | 0,30405 | 0,30288 | +0,07σ → −0,11σ |
| sin²θ₁₃ (volles Modell) | 0,02180 | 0,02236 | −1,22σ → −0,21σ |
| sin²θ₂₃ (volles Modell) | 0,49449 | 0,49410 | +1,44σ → +1,42σ |
| \|δ_CP\| (volles Modell) | 101,51° | 102,04° (Spiegel 257,96°) | |
| \|U_e1\|² (kein Registerwert, Lesart SÂ) | 0,68078 | 0,68153 | |

Alle übrigen 23 Zeilen hängen nicht an Z4 (Anhang A der Bestandsaufnahme `../seed_minimum_2026_12_11/`): Neutrinomassen, Σm_ν, m_β, m_ββ (benutzen
gemessene Winkel), m_W, Ω_m, m_τ, H9, H176, H207, K2-minimal, H42/H46, H105 bleiben. Die Lage a = −30° − x/2 bleibt.

## Ehrliche Einordnung (Vorhersage-Regel vom 28.11.2026)
- **Nicht hergeleitet.** H569 hat gezeigt, dass weder ⅔ noch 1/√2 aus dem Bestand folgt. Die neue Regel ist eine Normierung (Lie-Normierung der Ströme,
  Frobenius-Norm), also wieder eine Setzung. Die Zahl der Seed-Einträge bleibt gleich (6 Zahlen, 1 Bit, 8 Setzungen).
- **Nicht blind.** Die Wahl fiel, nachdem die Abstände zu den Messwerten bekannt waren: 1/√2 liegt bei θ₁₃ um 1,0σ näher an der Messung als ⅔. Die neuen
  Werte sind deshalb **kein Test gegen die heutigen Daten** für θ₁₃ und θ₁₂. Als Test zählen nur Messungen nach der Version, in der die neue Setzung
  erstmals veröffentlicht ist.
- **Grund der Änderung:** Modellwahl des Autors (Vereinfachung der Setzung: keine Asymmetrie Masse gegen Strom, kein Rahmenfaktor), nicht ein Fehler der
  alten Zeile und nicht ein Modellfortschritt im Sinn einer Herleitung. Im Anhang „Änderungen je Version“ wird das so genannt, einschließlich des Satzes,
  dass die Wahl nach Blick auf θ₁₃ fiel.
- **Alte Fassung bleibt sichtbar.** Die Werte von v5.13.0 (0,30405; 0,02180; 0,49449; 101,5°) bleiben in den früheren Registern und in den Anhängen der
  Artikel stehen. Fällt eine künftige Messung zugunsten von ⅔ aus, zählt das für die alte Fassung.
- **Was die neue Setzung besser macht, unabhängig von den Daten:** Sie braucht die Unterscheidung Überlapp gegen Anteil nicht, die H255 für die
  Massenseite verworfen hatte (55σ) und die H261 nur für die Ströme einführte. Sie ist eine Regel für Massen und Ströme (dieselbe Größe o_k, dieselbe Norm).
- **Was offen bleibt:** eine Herleitung der Normierung aus einer Wirkung (H258); die Trennung der zwei Werte durch Daten (θ₁₃: 1,0σ; θ₁₂ mit JUNO: 0,18σ).

## Folgen im Bestand
- `Seed_Liste.md`: Z4 neu gefasst (Wert 1/√2, Setzung „Lie-normierte Ströme mit dem Überlapp“), Vorgeschichte ⅔ bleibt im Eintrag.
- B1-Streichung (H450/H451) hängt an „linear in o“ und S3, nicht am Faktor ⅔; sie bleibt gültig (die neue Regel ist ebenfalls linear in o).
- H496: ρ² = 1 − κ²/3 gilt mit dem neuen κ (ρ = 0,99922 statt 0,99930).
- `k525_modell.py` und `register_v5_13_0.json` bleiben unverändert (eingefroren, reproduzieren v5.13.0). Rechnungen für die nächste Version setzen
  `p["lam"] = 1/√2`; das nächste Register wird bei der Veröffentlichung als eigene Runde gebaut.
- Tests, die λ = ⅔ als Eingabe benutzt haben (H261 ff., H446–H451, H496–H511), bleiben als Rechnungen zur alten Setzung stehen (append-only). Ihre
  Strukturaussagen (Lage, Ebene, „nur Ströme“, Bahn) hängen nicht am Faktor; Zahlen mit κ = 0,064625 gelten für v5.13.0.
