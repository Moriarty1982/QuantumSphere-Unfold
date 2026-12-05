# Ergebnis H458 · Feld-Lesart (t = 2) gegen die gemessene Mischung: ist die Spannung echt?

Datum 05.12.2026. Vorab: `Vorab_H458.md` (Commit ac075d9e, vor der Rechnung, unverändert). Rechnung `k688_feld_t2_h458.py` → `k688_out.txt` (Python; importiert `k525_modell.full_model` und per exec ohne Ausgaben `k684_z5_h454.py` für die Zuordnungen (t, eps) → a₀, edge, Lage, s_b-Etikett); Gegenprobe `k688b_gegenprobe.wl` → `k688b_out.txt` (Wolfram, eigene Mischungsrechnung nach dem Muster k574b, ein Lauf unter 60 s, tatsächlich gedruckte Ausgabe).
Python und Wolfram stimmen in allen 16 nachgerechneten Zeilen überein (t = 0, t = 2 beide Reihenfolgen, t = 1): s12, s13, s23, δ_CP und σ.

**Datenquelle:** wie H347 (`rueckwaerts_seed_h347/k574_test_h347.py`, Zeilen 20–27), NO, globaler Fit: sin²θ₁₂ = 0,3036 ± 0,0064 (JUNO 2026), sin²θ₁₃ = 0,02248 ± 0,00056 (NuFIT 6.1), sin²θ₂₃ = 0,470 +0,017/−0,014, δ_CP = 212 +26/−41°. Modellpunkt: Register v5.10.0 (`v5_r18_vorhersage_register_v5_10_0/register_v5_10_0.md`; eine `register_v5_10_0.json` ist im Repo nicht verfolgt, die Registerzahlen stehen dort als Text und stammen aus H261/H263, k478/k480). σ je Größe = (Modell − Messung)/Fehler der Seite des Modells; δ_CP getrennt (schwach gemessen), kleinster Abstand zu δ und 360° − δ; χ₂ = θ₁₂ + θ₁₃, χ₃ = + θ₂₃, χ₄ = + δ_CP. Konventionsübersetzung: H454 a = −a₀ − edge·x/2, full_model a = −a₀ + edge·x/2, also edge_fm = −edge_H (Kontrolle: (0, +1) = Z01 = Standard).

## Urteil: trägt teilweise (nach Wortlaut)

K1 erfüllt (Register reproduziert, 8,5·10⁻¹⁴ gegen k525). K2 erfüllt für alle t = 2-Konfigurationen mit Reihenfolge g (Feld-Lesart, Lage +88,87°): mindestens 7,5σ in θ₁₂ oder θ₁₃, auch mit freier Kante, s und s_b. K3 nach Wortlaut nicht erfüllt: mit Reihenfolge g⁻¹ (ε = −) und s_b = −1 gibt t = 2 exakt die gespiegelte Z01 (χ₂ = 1,49, δ_CP 258,49° statt 101,51°).
Einordnung (Urteil, nicht Rechnung): Die Vorab-Notiz führte die Reihenfolge unter den offenen Wahlen; das war zu weit. Die Bahn aus H430 (Bestand) schließt ε = − aus (H454: Rest 1,5 bis 1,73; H456: g⁻¹ scheidet durch die Bahn aus). Mit der Bahn ist keine Rettung von t = 2 im Bestand zulässig; dann wären K2 und K3 erfüllt. Die Feld-Lesart ist damit durch Daten plus Bahn ausgeschlossen, und aus der Strom-Lesart (t ∈ {0, 2}) bleibt t = 0. Das ist **rückwärts bestimmt**, keine Herleitung.
Nachträglich: (t, ε, s_b) = (2, −, −1) ist das Spiegelbild von (0, +, +1); die Daten trennen beide nur über das Vorzeichen von δ_CP (schwach gemessen).
Seed-Liste: **Zahl gleich (6 Zahlen, 1 Bit, 9 Setzungen).** B4 bleibt; Vermerk „Feld-Lesart durch Daten und Bahn ausgeschlossen, t = 0 rückwärts bestimmt“.

## Urteilsvorschlag (Regel der Vorab-Notiz): trägt teilweise

K1 erfüllt. K2 erfüllt, wenn t = 2 die Feld-Lesart mit Reihenfolge g (eps = +1, Lage +88,87°) meint, so wie die Hypothese und H456/H457 es führen. K3 nicht erfüllt: **eine Wahl rettet t = 2, nämlich die Reihenfolge g⁻¹ (eps = −1) mit dem Zweigpartner s_b = −1.** Das ist die Konfiguration (t, eps) = (2, −1), Lage −148,87° (Z09), s = +1, s_b = −1; sie liefert genau die Z01-Zahlen (sin²θ₁₂ 0,30405, sin²θ₁₃ 0,02180, sin²θ₂₃ 0,49449, 1,2σ bei θ₁₃) mit gespiegeltem δ_CP = 258,49° statt 101,51° (das ist der Zweig sin δ < 0 von H125).
**Hinweis zur Lesart von K2 (offen gesagt):** Liest man K2 streng als „alle t = 2-Konfigurationen einschließlich Reihenfolge eps = −1“, ist es nicht erfüllt, und die Regel gäbe **widerlegt** („t = 2 mit den Daten verträglich, B4 hat zwei verträgliche Werte“). Beide Lesarten sind sich in der Sache einig: Die Daten schließen t = 2 **nicht** aus. Was sie ausschließen, ist die Kombination Feld-Lesart + Reihenfolge g (+88,87°, ≥ 7,5σ). Die Spannung ist also nicht „echt“ im Sinn der Hypothese, sondern hängt an der Reihenfolge (g gegen g⁻¹) beziehungsweise am Zweigpartner. Entscheidung über das Wort beim Autor.

## Befunde

**K1 (Kontrolle).** t = 0, eps = +1, s = +1, s_b = +1: Lage −31,1338° (= Z01), sin²θ₁₂ 0,3040456, sin²θ₁₃ 0,0217967, sin²θ₂₃ 0,4944876, δ_CP 101,5106°. Abweichung zum k525-Standard 8,5·10⁻¹⁴ (< 10⁻⁶); gerundet auf die Registerstellen (5 Stellen, δ auf 0,1°) identisch zu 0,30405 / 0,02180 / 0,49449 / 101,5. Die Registerzahlen selbst sind auf 5 Stellen gerundet, eine Abweichung < 10⁻⁶ gegen die gerundeten Zahlen ist nicht prüfbar (Differenz 2–4·10⁻⁶ ist reine Rundung); deshalb gegen den ungerundeten Standard. s → −s ist numerisch genau a → a + 180° (Differenz 0). Wolfram: dasselbe (0,304046, 0,0217967, 0,494488, 101,511; Rundungsabweichung 0).

**Tabellen A/B (die 6 natürlichen (t, eps) × s × s_b, σ je Größe, χ²), die Zeilen mit χ₂ < 10; alle 24 in `k688_out.txt`:**

| t | eps | a(φ) | s | s_b | sin²θ₁₂ | sin²θ₁₃ | sin²θ₂₃ | δ_CP | z₁₂ | z₁₃ | z₂₃ | z_δ | χ₂ | χ₃ | χ₄ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | +1 | −31,13° (Z01) | + | + | 0,30405 | 0,02180 | 0,49449 | 101,5° | +0,07 | −1,22 | +1,44 | +1,79 | 1,49 | 3,57 | 6,77 |
| 1 | +1 | −151,13° | + | − | 0,30501 | 0,02193 | 0,49438 | 259,2° | +0,22 | −0,98 | +1,43 | +1,82 | 1,02 | 3,07 | 6,37 |
| 1 | −1 | −28,87° (Z11) | + | + | 0,30501 | 0,02193 | 0,49438 | 100,8° | +0,22 | −0,98 | +1,43 | +1,82 | 1,02 | 3,07 | 6,37 |
| 2 | −1 | −148,87° (Z09) | + | − | 0,30405 | 0,02180 | 0,49449 | 258,5° | +0,07 | −1,22 | +1,44 | +1,79 | 1,49 | 3,57 | 6,77 |
| 2 | +1 | +88,87° (Z03) | + | + | 0,35440 | 0,01830 | 0,49736 | 67,5° | +7,94 | −7,47 | +1,61 | +3,10 | 118,8 | 121,4 | 131,0 |
| 2 | +1 | +88,87° | + | − | 0,35459 | 0,01802 | 0,49759 | 292,7° | +7,97 | −7,97 | +1,62 | +3,11 | 127,0 | 129,6 | 139,3 |
| 2 | +1 | −91,13° | − | + | 0,29394 | 0,01537 | 0,49975 | 114,7° | −1,51 | −12,70 | +1,75 | +1,28 | 163,7 | 166,7 | 168,4 |
| 2 | +1 | −91,13° | − | − | 0,29371 | 0,01569 | 0,49949 | 245,5° | −1,55 | −12,13 | +1,73 | +1,29 | 149,4 | 152,5 | 154,1 |

Übrige Zeilen (alle ≥ 4,9σ in θ₁₂ oder θ₁₃, χ₂ 24 bis 660): siehe `k688_out.txt` Tabelle B. Spiegelung: (t, eps, s_b) = (2, −1, −1) ist die Spiegelung von (0, +1, +1) (gleiche Winkel, δ → 360° − δ); (1, +1, s_b = −1) ist die von (1, −1, s_b = +1).

**Tabelle C (t = 2, alle offenen Wahlen frei: a₀ ∈ {−90°, 150°} aus beiden Reihenfolgen, edge ±1 auch unnatürlich, s ±1, s_b ±1 = 16 Konfigurationen).** 2 von 16 liegen unter 3σ in θ₁₂ und θ₁₃: (a₀ = 150°, edge_fm = +1·(−1), s = +1, s_b = −1) = die natürliche Konfiguration (2, −1) (χ₂ 1,49) und (a₀ = 150°, edge_H = +1, s = +1, s_b = −1) (χ₂ 1,02), die aber nur durch freie Kante entsteht und mit der natürlichen Konfiguration von t = 1 (eps = +1) zusammenfällt, also kein eigener t = 2-Fall ist. Von den 8 natürlichen (a₀, edge)-Paaren (2 Reihenfolgen × s × s_b) liegt genau 1 unter 3σ (eps = −1, s = +, s_b = −). Alle t = 2 mit eps = +1 (Feld-Lesart, 8 Zeilen mit freier Kante): kleinster Abstand max(|z₁₂|, |z₁₃|) = 7,47σ (7,94σ bei natürlicher Kante).
Zusatz (nicht Teil der Kriterien): stetige Lage a (s = +1, Schritt 1°): θ₁₂ und θ₁₃ innerhalb 3σ für a ∈ [−45°, +6°] (s_b = +1) bzw. [−180°, −135°] ∪ [174°, 180°] (s_b = −1); Minimum 0,56σ bei a = −24° bzw. −156°. Die Feld-Lage +88,87° liegt in keinem Fenster; −148,87° (eps = −1) liegt im Fenster s_b = −1. Das stimmt mit der H347-Rückwärtsbestimmung a₀ = 28,3° ± 11,4° überein.

**Tabelle D (Einordnung t = 1).** Lage −151,13° (eps = +1, s_b = −1): χ₂ 1,02, χ₃ 3,07, χ₄ 6,37 (θ₁₂ +0,22σ, θ₁₃ −0,98σ, θ₂₃ +1,43σ, δ_CP 259,2°, +1,82σ), also etwas besser als Z01 (χ₂ 1,49); das ist die schon aus H347 („Kante +1“, χ² 1,02) bekannte Z11-Lage, hier ohne Anpassung. Mit s_b = +1 bzw. s = −1: 25,6σ bzw. 4,9σ daneben. Beste natürliche Konfiguration je t: t = 0 und t = 2 (über eps = −1) gleich (χ₂ 1,49, χ₃ 3,57), t = 1 χ₂ 1,02. Das Modell trennt t = 0, 1, 2 über θ₁₂, θ₁₃ nicht, solange Reihenfolge und Zweigpartner freigegeben sind; θ₂₃ (1,4σ bis 1,6σ) und δ_CP trennen ebenfalls nicht.

## Kriterien
- **K1 erfüllt.** Abweichung zum Standard 8,5·10⁻¹⁴, gerundet = Register (Python und Wolfram).
- **K2 erfüllt unter der Lesart „Feld-Lesart mit Reihenfolge g“ (eps = +1)**: alle vier (s, s_b) ≥ 7,5σ neben der Messung in θ₁₂ oder θ₁₃ (θ₁₃ ≥ 7,5σ, θ₁₂ ≥ 7,9σ bei s = +); auch mit freier Kante (8 Zeilen) ≥ 7,5σ. **Nicht erfüllt unter der strengen Lesart „alle t = 2 einschließlich eps = −1“**: (2, −1, s = +, s_b = −) liegt bei 1,2σ.
- **K3 nicht erfüllt.** Es rettet die Wahl Reihenfolge g⁻¹ (eps = −1, a₀ = 150°, Kante −) zusammen mit s_b = −1 (in k684 als „Partner“ gekennzeichnet; für eps = +1, t = 2 steht dort „keiner“). s und Kante allein retten t = 2 bei eps = +1 nicht. Die Zusatzkonfiguration mit freier Kante ist die t = 1-Konfiguration.

## Hergeleitet, gesetzt, rückwärts, nachträglich, nicht blind
- **Hergeleitet (Rechnung):** Observablen und σ je Konfiguration; (2, −1, +, −) ≡ gespiegelte Z01 (gleiche Winkel, δ → 360° − δ); s → −s ≡ a → a + 180°; Feld-Lage +88,87° ≥ 7,5σ.
- **Gesetzt:** Modellpunkt (Register v5.10.0: λ = 2/3, a₀-Wörterbuch, K = 2/3, φ), die 6 (t, eps)-Zuordnungen aus H453/H454 (N1), die Zuordnung der Lagen zu t laut H456/H457.
- **Rückwärts bestimmt:** Die Auswahl durch Daten ist rückwärts, keine Herleitung; die Messwerte und Fehler sind die aus H347. Die stetige Lagenabtastung ist reine Einordnung.
- **Nachträglich gefunden:** dass (2, −1) mit s_b = −1 die Z01-Zahlen exakt spiegelt (nach der Rechnung erkannt, nicht vorab erwartet); dass die freie Kante die t = 1-Konfiguration als „t = 2“ ausgibt.
- **Nicht blind:** teilweise. H454 hatte a₀ = 270° bei ≈ 5σ in a₀ ausgeschlossen, das gilt für eps = +1 und bestätigt sich hier. Neu: der Fall eps = −1, der in der Vorab-Notiz als „Reihenfolge“ offen stand, und seine Rettung durch s_b = −1.
- **Grenzen:** H456/H457 rechneten t-Mengen für Reihenfolge g; ob die Feld-Lesart mit Zweig + bei Reihenfolge g⁻¹ den Zweigpartner s_b = −1 tatsächlich verlangt, wurde hier nicht hergeleitet (nur das k684-Etikett „Partner“ übernommen). Ein Fit mit freien Parametern wurde nicht gemacht (Registerpunkt, keine Nachjustierung). δ_CP ist schwach gemessen (Gauß-Näherung der asymmetrischen Fehler).

## Seed-Liste
Der Test kann keinen Eintrag senken (Vorab). **Gleich: 6 Zahlen, 1 Bit (B4), 9 Setzungen.** B4 bleibt; t = 2 ist nicht durch Daten ausgeschlossen (nur t = 2 mit Reihenfolge g), t = 0 wird durch die Daten nicht bestimmt. Wer t = 2 verwirft, muss die Reihenfolge g festlegen, das ist eine zusätzliche Wahl neben B4. `Seed_Liste.md`, Wiki und PRs nicht angefasst.
