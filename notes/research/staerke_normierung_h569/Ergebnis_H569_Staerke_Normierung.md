# Ergebnis H569 (k839): Die Stärke λ = ⅔ folgt aus keiner Normierungsregel des Bestands; die Regel ohne Anteil gibt 1/√2 und liegt im Fenster

**Datum:** 11.12.2026. **Vorab:** `Vorab_H569_Staerke_Normierung.md` (Commit 9089dfda, vor der Rechnung, unverändert).
**Rechnung:** `k839_staerke_normierung.py` → `k839_out.txt` (24 Kontrollen bestanden, 0 nicht); **Gegenprobe:** `k839b_gegenprobe.wl` → `k839b_out.txt`
(Wolfram exakt, über den MCP-Evaluator). Beide stimmen überein. Modell: Hypothese, Kriterien, Urteil Claude Fable 5.2; Rechnung Claude Sonnet (Subagent).
RAM vor dem Lauf 15 GB frei.

**Urteil nach der Regel der Vorab-Notiz: widerlegt.** Keine Regel außer der Anteils-Lesart (R0) gibt exakt λ = ⅔, und die Drehungsform (T3) zeichnet
⅔ nicht aus. Z4 bleibt gesetzt. **Zusatz (wie vorab vorgesehen):** Die Bestandsregel R2 ohne Anteil gibt λ = 1/√2 und liegt in allen drei Winkeln
innerhalb 2σ; sie ist eine offene Alternative.

## Befund
### T1 (exakt, nicht blind)
- Die Störung des Registers ist exakt P = √2·⅔·Σ_k Δo_k L_k (Wolfram: Rest symbolisch die Nullmatrix), mit Kante gegenüber Ort k, L_k = i(E_ab − E_ba),
  a < b, Vorzeichen (+, −, +) gegen die zyklische Schreibweise. Von 48 Zuordnungen (Permutationen mal Vorzeichen) passt genau eine. Das ist die Zuordnung
  Z01 des Registers in neuer Schreibweise, kein neuer Befund.
- λ_R hängt für keine Regel von x ab:

| Regel | Wortlaut | λ_R |
|---|---|---|
| R0 | Anteils-Lesart (Register) | ⅔ |
| R1 | Knotenkopie ohne Anteil (H255, H258) | 1 |
| R2 | Lie-normierte Ströme mit dem Überlapp (H264) | 1/√2 = 0,7071 |
| R3 | Prüfgleichungs-Normierung (H293) | √2 |
| R4 | gleiche Frobenius-Norm wie die Verschiebung der Brannen-Matrix (ohne Fundstelle) | ρ/√2, bei K = ⅔ gleich 1/√2 |
| R5 | Frobenius-normierte Ströme (ohne Fundstelle) | ½ |
| R2a, R3a, R5a | wie R2, R3, R5 mit Anteil | √2/3, 2√2/3, ⅓ |

- R2 und R4 fallen zusammen: Mit Lie-normierten Strömen und dem Überlapp hat die Strom-Störung genau die Größe, um die sich die Brannen-Matrix C
  beim Versatz x verschiebt, ‖P‖_F = ‖C(δ_Baum − x) − C(δ_Baum)‖_F = 2√3·ρ·sin(x/2).
- Der Faktor √2 in R0 ist ‖L_k‖_F, also die Normierung der Kantenmatrix auf Einheitsnorm; damit ist λ = ⅔ die reine Rahmenzahl. Er ist zahlengleich
  mit dem Brannen-Faktor √(6K − 2), eine gemeinsame Herkunft ist nicht gezeigt. Meine Lesart in der Vorab-Notiz („derselbe Faktor“) ist damit nicht belegt.

### T2 (blind; Massenfit je λ neu, alle Fits gelingen)
Messwerte wie in H261: sin²θ₁₂ 0,3036 ± 0,0064, sin²θ₁₃ 0,02248 ± 0,00056, sin²θ₂₃ 0,470 ± 0,017.

| λ | Regel | sin²θ₁₂ | sin²θ₁₃ | sin²θ₂₃ | δ_CP | θ₁₂ | θ₁₃ | θ₂₃ |
|---|---|---|---|---|---|---|---|---|
| ⅓ | R5a | 0,313757 | 0,017603 | 0,497441 | 96,5° | +1,59σ | −8,71σ | +1,61σ |
| √2/3 | R2a | 0,309710 | 0,019236 | 0,496267 | 98,7° | +0,95σ | −5,79σ | +1,55σ |
| ½ | R5 | 0,308876 | 0,019592 | 0,496015 | 99,2° | +0,82σ | −5,16σ | +1,53σ |
| **⅔** | **R0** | 0,304046 | 0,021797 | 0,494488 | 101,5° | +0,07σ | −1,22σ | +1,44σ |
| **1/√2** | **R2, R4** | 0,302881 | 0,022364 | 0,494101 | 102,0° | −0,11σ | −0,21σ | +1,42σ |
| 2√2/3 | R3a | 0,296143 | 0,025929 | 0,491726 | 104,8° | −1,17σ | +6,16σ | +1,28σ |
| 1 | R1 | 0,294521 | 0,026860 | 0,491117 | 105,4° | −1,42σ | +7,82σ | +1,24σ |
| √2 | R3 | 0,282903 | 0,034405 | 0,486302 | 109,0° | −3,23σ | +21,30σ | +0,96σ |

- Rückwärts: θ₁₃ trifft den Messwert bei λ = 0,7152. |Abstand θ₁₃| ≤ 1σ für λ ∈ [0,6755; 0,7541], ≤ 2σ für [0,6349; 0,7922]; θ₁₂ schränkt nicht weiter ein.
  λ = ⅔ liegt knapp außerhalb des 1σ-Bands (−1,22σ), λ = 1/√2 darin (−0,21σ).
- R1 und R3 sind ausgeschlossen (θ₁₃ +7,8σ und +21σ).
- **Meine Überschlagserwartung für 1/√2 (θ₁₃ etwa +3,7σ) war falsch;** die Rechnung gibt −0,21σ.

### T3 (blind): Drehungsform
- X = ad(C₀)⁻¹P ist exakt linear in λ, Eigenwerte von X₁ = X/x sind {−m, 0, +m}. Mit C₀ fest wie in H498: ‖X₁‖_F = 3,29267·λ, m = 2,32827·λ; bei keinem der
  acht λ liegt ein Wert in der Menge S. Mit C₀ im Limes x → 0 (δ₀ = 3π/4): exakt ‖X₁‖_F = 2√2·λ, m = 2λ; Treffer in S bei λ = ½, 1/√2 und 1, nicht bei ⅔
  (4/3 und 1,886). Die Treffer folgen aus der Linearität und zeichnen nichts aus; für ⅔ gibt es in keiner Variante einen.
- Welche Variante „C₀ wie in H498“ meint, hatte die Vorab-Notiz nicht festgelegt; beide sind gerechnet, das Urteil hängt nicht daran.

## Kriterien
| Kriterium | Ergebnis |
|---|---|
| trägt: R1–R3 gibt exakt ⅔, oder T3 zeichnet ⅔ mit Fundstelle aus | nicht erfüllt (1, 1/√2, √2; T3 ohne Treffer bei ⅔) |
| trägt teilweise: ⅔ nur aus Regel ohne Fundstelle oder T3 ohne Auszeichnung | nicht erfüllt (R4 ⅟√2, R5 ½) |
| widerlegt: keine Regel außer R0 gibt ⅔, T3 zeichnet ⅔ nicht aus | **erfüllt** |
| Zusatz: Bestandsregel ≠ ⅔ innerhalb 2σ in allen Winkeln | R2 (1/√2): ja, offene Alternative |

## Hergeleitet / gesetzt / nachträglich
- **Hergeleitet (exakt, zwei Werkzeuge):** die Schreibweise P = √2·⅔·ΣΔo_k L_k; alle λ_R; R2 = R4 bei K = ⅔; Linearität von X in λ.
- **Gesetzt (unverändert):** die Anteils-Lesart (Z4), Zuordnung Z01 (B4), Linearität und „nur Ströme“ (P2), Baum ungestört (S3).
- **Rückwärts bestimmt:** das λ-Band aus θ₁₃. Dass 1/√2 im Band liegt, ist Verträglichkeit, kein Test.
- **Nachträglich:** Die Lesart „Strom-Störung so groß wie die Verschiebung der Brannen-Matrix“ (R4) für λ = 1/√2. Sie braucht keinen Rahmenfaktor und
  keine Asymmetrie Masse gegen Strom, ist aber ebenfalls eine gesetzte Normierung (Frobenius-Norm, Lie-Normierung der L_k). Sie wäre ein Tausch der
  Setzung, keine Herleitung, und änderte Vorhersagen (sin²θ₁₃ 0,02236 statt 0,02180, sin²θ₁₂ 0,30288 statt 0,30405, δ_CP 102,0° statt 101,5°). Das
  Register ist eingefroren; ein Wechsel wäre nur in einem neuen Register mit Begründung möglich und ist Entscheidung des Autors. Weil die Daten vorliegen,
  wäre der Wechsel nicht blind; JUNO (θ₁₂) trennt die beiden Werte heute nicht (0,18σ), θ₁₃ um 1,0σ.

## Seed-Liste
**Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen).** Z4 bleibt Klasse B (Wert ⅔, gesetzt die Anteils-Lesart). Vermerkt: konkurrierende Normierung 1/√2
(R2/R4) im 2σ-Fenster. Register v5.13.0 unverändert, OP4 offen.

## Werkzeuge und Grenzen
Python (Modell k525, Massenfit je λ), Wolfram exakt (Normen, λ_R, X₁ in geschlossener Form). Qiskit und HDL nicht einschlägig. Grenzen: Die Liste der
Regeln ist endlich und von mir gewählt; σ-Werte wie in H261 (θ₂₃ aus k257); die Vorzeichen-Zuordnung in T1 wurde durch Suche über 48 Fälle gefunden und
entspricht Z01; in `k839b_out.txt` ist die Ausgabe im Layout gekürzt (im Kopf vermerkt).

Vergeben: H569, k839. Nächste frei nach Prüfung gegen main und offene Zweige (H570 hat ein paralleler Thread).
