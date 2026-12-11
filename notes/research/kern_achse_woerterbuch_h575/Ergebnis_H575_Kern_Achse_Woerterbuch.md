# Ergebnis H575 (k848): Die Wahl D1 gegen DW ist die Wahl zwischen J_B auf der Wand und G auf der Wand, die Zeitumkehr C trennt nicht

**11.12.2026. Vorab-Notiz `Vorab_H575_Kern_Achse_Woerterbuch.md` (Commit ace0f438, vor der Rechnung, unverändert). Skript `k848_test_h575.py`, Ausgabe `k848_out.txt` (54 PASS, 0 FAIL, 15 GB RAM gesamt, MemAvailable etwa 16 GB). Gegenprobe `k848b_gegenprobe.wl`, Ausgabe `k848b_out.txt` (Wolfram: alle Dimensionen, die zwölf Kombinationen, die Bestands-Zellen, die J1-Ergebnisse und H575c(2) stimmen mit Python überein).** Der erste Lauf `k848_out_lauf1_fehlerhaft.txt` (52 PASS, 0 FAIL) bleibt liegen: zwei Prüfungen (b.W′.2 und c1.3) behaupteten die Nullstellenfreiheit von det m nur, ohne sie auszurechnen, und eine Bemerkung zu E_C antilinear (E_G(±i) lasse noch ein Paar α, β zu) war falsch; der Block der Paarräume fehlte in der Ausgabe. Das Skript wurde danach korrigiert (ausdrückliche Prüfung, neue Prüfung z.2 „E_G(±i) + E_C(κ antilinear) = {0}“, Block der Paarräume), `k848_out.txt` ist der gültige Lauf.

**Urteil: nur umbenannt** (nach der Vorab-Regel: „Die Wahl D1 gegen DW ist genau die Wahl zwischen zwei Bestands-Gegenstücken; C trennt nicht“). H575a ist erfüllt (exakt, im Kern nicht blind), H575b und H575c sind nicht erfüllt (blind). Dazu ein zusätzlicher negativer Befund: kein Wörterbuch vom Rang 2 trägt G, C und J_B zugleich.

## Aufbau (nach der Vorab-Notiz)
Kern-Ebene mit Basis (1, e₈): G_K = [[0, 3/2], [−3/2, 0]], C = diag(1, −1), J_B = L8·C = σ_x. Wandalgebra i² = −1, j² = k² = +1, k = j·i, Seiten e±, G_j mit Eigenwerten ∓3/2 auf e± und ∓½ auf n±, Konjugation κ (e± ↔ e∓). Ein Wörterbuch D ist eine ℂ-lineare Abbildung der komplexifizierten Kern-Ebene in die komplexifizierte Wandalgebra (4×2, acht komplexe Zahlen). Bedingungen: E_G (D∘G_K = λ·G_j∘D, λ ∈ {±i, ±1}), E_C (D∘C = C_w∘D, linear und antilinear), E_J (D∘J_B = J_w∘D mit J1: J_w = L(S), S = D(e₈), und J2: Seitentausch durch κ, Ad(i) oder Ad(k)). Liste W der Wand-Kandidaten: L(x), R(x), Ad(x) für x ∈ {i, j, k}, κ, Transposition. W′: ein reeller Kern-Strahl und ein reelles Null-Element u ≠ 0 mit u·D(v) = 0. Kontrollen des Aufbaus (Teil 0 und Teil K) und die Bestands-Wörterbücher D1, D2, D3, D(χ), DW stehen in `k848_out.txt`: D1, D3 und D(χ) haben W′ bei c : s = ±1, D2 und DW nicht (det m = c² − s² gegen c² + s²).

## Befunde
**H575a erfüllt (exakt, zwei Werkzeuge).** Die drei Erwartungen der Vorab-Notiz sind bestätigt:
- E_G mit λ = ±i hat komplexe Dimension 2 (reell 4): D(1 ∓ i·e₈) = α·e±, D(1 ± i·e₈) = β·e∓. DW ist α = β = 2. Es gilt det m = (αβ/4)(c² + s²). E_G mit λ = ±1 hat Dimension 0 (G_j hat keine imaginären Eigenwerte). E_G(+i) enthält von den Bestands-Wörterbüchern nur DW.
- E_C mit C_w = κ linear hat komplexe Dimension 4: D(1) nur im 1-Anteil, D(e₈) ohne 1-Anteil. D1, D2, D3, D(χ) und DW erfüllen es alle, E_C trennt D1 und DW also nicht.
- E_J mit J1 ist nichtlinear: D(1) = S², S³ = S. Mit D(1) = 1 verlangt J1 S² = 1. Das erfüllen D1, D3 und D(χ), nicht D2 und nicht DW (beide S² = −1). Ohne die Normierung gibt es zusätzlich rangniedrige Lösungen (Idempotente, D = 0); Rang 2 nur bei S² = 1. Die Dimensionen von E_J für J_w aus W (reell 8, komplex 4; Null für L(i), R(i)) stehen in der Ausgabe.
- Zusatz: E_C mit κ antilinear gilt für D1, D2, D3 und D(χ), nicht für DW (D(e₈) = i_c·j ist nicht reell); E_G(±i) zusammen mit E_C(κ antilinear) ist {0}. Das zählt nicht für das Urteil (H414 liest C linear).

**H575b nicht erfüllt.** Von 968 Kombinationen aus λ, C_w (linear oder antilinear) und J_w sind 956 der Nullraum. Die 12 übrigen haben alle C_w ∈ {L(j), R(j)} antilinear und J_w ∈ {Ad(i), Ad(k), κ}, reelle Dimension 1, Rang 2. Die Lösung ist DW mit verdrehter Phase (D(1 − i e₈) = 4e+, D(1 + i e₈) = 4i e−, also α = 4, β = 4i), hat kein W′ und kein J1. Das sind keine Bestands-Gegenstücke (C ist im Bestand κ, nicht L(j) antilinear). Mit den Bestands-Gegenstücken (λ = ±i, C_w = κ) gilt:
- E_G + E_C(κ linear) = die Gerade α·DW (Rang 2, α = β).
- Nimmt man J1 oder J2 dazu, bleibt nur D = 0 (J2 für κ, Ad(i), Ad(k): Dimension 0).
- E_G + J1 allein: nur D = 0 (α, β ∈ {0, −2} aus D(1) = S², {0, 2} aus S = S·D(1)).
- E_C(κ linear) + J1 (ohne G) enthält D1: D(1) = 1 mit S² = 1.
- Struktur: D1 hat E_C und J1, aber nicht E_G; DW hat E_G und E_C, aber weder J1 noch J2. Weder (i) (alle zugleich, Rang 2, eindeutig) noch (ii) (genau eines von J1, J2 verträglich mit E_G und E_C) ist erfüllt, und das Ergebnis hängt nicht von linear oder antilinear und nicht vom Vorzeichen von λ ab.

**H575c nicht erfüllt.**
- (1) Kein D vom Rang 2 hat E_G (λ = ±i oder ±1) und W′: det m = (αβ/4)(c² + s²) ist für αβ ≠ 0 und reelles (c, s) ≠ 0 nie null. Die Rang-1-Mitglieder (αβ = 0) haben W′, gehören aber nicht zur Frage.
- (2) Umgekehrt: Für D1, D3 und D(χ) (D(1) = 1, W′) verflicht kein Operator a·L(x) + b·R(x) (x ∈ {i, j, k}, auch nicht der mit sechs Parametern) die Gleichung D∘G_K = Oh∘D. Allgemein: Spalte 1 gibt S = −(2/3)·Oh(1), Spalte 2 verlangt S² = −1; jedes verflechtende D mit D(1) = 1 hat dann det(c + s·S) = c² + s² und nie W′. D2 löst mit Oh = a·L(i) + b·R(i), a + b = −3/2 (die H288-Gewichte (−½, −1) liegen darauf), hat aber kein W′. DW löst mit einem Operator in j (a + b = −3i/2), ohne W′. Es gibt also keine Gewichte (a, b), die mit (−½, −1) verglichen werden könnten.

## Lesart
Die Wahl D1 gegen DW ist die Wahl „J_B auf der Wand (J1, Spiegel-Lesart H276/H488)“ gegen „G auf der Wand (DW, H479)“. Beide sind Bestands-Gegenstücke, sie schließen sich aus, und die Zeitumkehr C trennt nicht (E_C gilt für beide). Z2 („Kern bei 45°“) und die Spiegel-Lesart bleiben gesetzt. Das bestätigt H479 („W′ gehört zu D1, |A| = |B| zu DW, beide zugleich gehen nicht“) auf der Ebene der Gegenstücke und liefert die Begründung über E_G, E_C, E_J.

**Nachträglich bemerkt (kein Befund der Vorab-Regel):** der Grund für „kein D trägt alle drei“. Auf dem Kern antikommutieren C und J_B (J_B·C = L8, L8² = −1), die Wand-Gegenstücke κ und Ad(i), Ad(k), κ dagegen vertauschen (ihr Produkt quadriert zu +1). Mit E_G allein und J_w = κ gibt es eine Lösung mit α = −iβ, aber E_C(κ) verlangt α = β. Prüfstand dieses Absatzes: von k848 gedeckt sind J_B·G_K·J_B = −G_K und C·G_K·C = −G_K (Prüfung 0.5), J_B = L8·C = σ_x, κ² = 1 und Ad(x)² = 1 (Prüfung 0.7), E_G + E_C(κ linear) mit α = β (Prüfung b.Best.1) und E_G + J2(κ) mit reeller Dimension 2 (eine komplexe Gerade, Paarliste). Nicht in k848 geprüft, vom Hauptagenten von Hand: die Antikommutation C·J_B = −J_B·C und L8² = −1 als ausgeschriebene Aussage, die Vertauschung von κ mit Ad(i), Ad(k) und κ, und die Zahl α = −iβ für E_G + J_w = κ (Nebenrechnung: J_B(1 − i e₈) = −i(1 + i e₈), also D J_B(1 − i e₈) = −iβ e− und κ D(1 − i e₈) = α e−; C(1 − i e₈) = 1 + i e₈ gibt dagegen β e− = α e−).

## Lesart: hergeleitet, gesetzt, nur umbenannt, nachträglich
- **Hergeleitet (exakt):** die Lösungsräume aus Teil a, die gemeinsamen Lösungsräume aus Teil b und die Unverträglichkeit (kein Rang-2-D mit G, C und J_B zugleich), H575c (1) und (2) mit dem allgemeinen Beweis über S² = −1.
- **Gesetzt:** Kern-Basis und Operatoren G_K, C, J_B; Wandalgebra und G_j; die Liste der Gegenstücke C_w, J_w (W, endlich); die Klasse ℂ-linearer D von 2 nach 4 Dimensionen; W′ als Existenz eines reellen Strahls und eines reellen Null-Elements; J1 und J2 als die zwei Bestands-Gegenstücke; die Details G1 bis G15 aus `k848_out.txt`.
- **Nur umbenannt:** D1 gegen DW = J_B gegen G auf der Wand.
- **Nachträglich bemerkt:** der Grund „Antikommutation auf dem Kern gegen Vertauschung auf der Wand“ (oben).
- **Rückwärts bestimmt:** nichts.

## Kontrollen und Grenzen
Frame und Versatz wie in der Vorab-Notiz: rahmenfreie lineare Algebra, kein Messwert, kein Fenster; Tachyon-Abbildung (Faktor i_c in E_G) und Zeitumkehr (C) werden getrennt geführt. Werkzeuge: Python/sympy exakt und Wolfram als unabhängige Gegenprobe (Qiskit passt nicht). Ein HDL-Vergleich entfällt (`RUN_TAPE` unberührt).
- Nur ℂ-lineare D von 2 nach 4 Dimensionen (antilineare nur als Zusatz für E_C).
- Endliche Liste von Gegenstücken (W mit 11 Operatoren, dazu J1); ein anderes J_w oder C_w außerhalb von W ist nicht ausgeschlossen.
- H575c (2) nur für D(1) = 1 (G14); D(1) ≠ 1 nicht untersucht.
- Kein Wörterbuch auf die Richtungen ℂ⁷, nur auf Kern und Wandalgebra.
- Namenskollision: D1 bis D3 hier sind die Wörterbücher aus H479, nicht die Setzungen D1 bis D3 aus H570.

## Bilanz
- **Seed-Liste:** gleich geblieben (6 Zahlen, 1 Bit, 8 Setzungen). Der Test hätte Z2 senken können (ein „trägt“ zugunsten D1 oder DW), hat es nicht; `Seed_Liste.md` nicht geändert. Register v5.13.0 unverändert, Restannahmen der Wandkette unverändert, OP1 bis OP3 offen; kein OP ist geschlossen.
- **Mögliche Folgetests (nur als Möglichkeit):** ein Wörterbuch auf Kern plus Richtungen (ℂ⁷) statt auf Kern und Wandalgebra allein; ein J_w, das mit κ antikommutiert (statt vertauscht).
- H575 steht in keiner Runde (v5-r86 = H572, H573; eine spätere Runde wäre v5-r87).
- Nächste freie Nummern voraussichtlich H576, k849 (vor Vergabe gegen main und offene PRs prüfen).
- **Rollen:** Hypothese, Kriterium, Vorwissen und Urteil: Claude Fable 5.2; Rechnung, Gegenprobe und Notizen: Claude Sonnet (Subagent); Cloud-Container, Denktiefe nicht dokumentiert.
