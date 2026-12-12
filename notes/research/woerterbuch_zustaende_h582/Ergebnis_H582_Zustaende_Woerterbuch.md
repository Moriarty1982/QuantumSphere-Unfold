# H582 (k855) · Trägt der komplexe Kern die vier Frames (Wörterbuch Kern↔Feld-Dublett)? Ergebnis

12.12.2026. Vorab `Vorab_H582.md` (Commit 1e1235fa, vor der Rechnung, unverändert). Rechnung
`k855_test_h582.py` → `k855_out.txt` (Python: sympy exakt, numpy-Raster und Zufallszustände, mpmath dps 30),
Gegenprobe `k855b_gegenprobe.wl` → `k855b_out.txt` (siehe unten: lokale Wolfram Engine derzeit nicht
aktiviert; Ersatz über die Wolfram|Alpha-API, Teilgegenprobe). Hypothese, Kriterium, Vorwissen und Urteil:
Claude Fable 5.2. Folgetest aus H579 (Abschnitt „Folgen"), Strang Z2 (OP3).

## Urteil: trägt teilweise (Wörterbuch verträglich; der Schub bleibt gesetzte Zutat)

Die Höhen stimmen, und J_B, Dualitätsdrehung und Zeitumkehr haben auf dem komplexen Kern genau die
bekannten Wirkungen — exakt, ohne neue Zutat. Der Schub dagegen kommt weiterhin aus der gesetzten
Maske r66.2(b): keine Abbildung der Kern-Algebra reproduziert ihn (saubere Invariante: alles, was
die Kern-Algebra auf V erzeugt, erhält b₃; der Schub ändert b₃). Damit ist Z2 nach der Vorab-Regel
weiterhin ein eigenes Bit neben der Kugel-Lesart; die Seed-Liste bleibt unverändert (6, 1, 8).

## Befunde

| Teil | Befund | Status |
|---|---|---|
| H582-0 | J_B\|_V = σ_x, C\|_V = σ_z, G_dial\|_V = [[0,1],[−1,0]] (−R8 auf V), L8⁻¹R8\|_V = 1, G_dial²\|_V = −1; H489s Uhr-G = −(3/2)R8 hat dieselben Eigenvektoren (Faktor 3/2) | erfüllt (nicht blind) |
| a Höhen | Familie ψ(χ) = (1, e^{iχ})/√2 ↦ (cos χ, 0, \|sin χ\|): R bei χ = 0, M bei χ = 2α = 57,5693°, P bei χ = 90°, T bei χ = π − 2α; alle b_S = 0; Norm ≡ 1 (3601-Raster, Rest < 3,3·10⁻¹⁶) | erfüllt (nicht blind) |
| b J_B | (b_C, b_S, b₃) ↦ (b_C, −b_S, b₃) exakt (sympy 0; 2000 Zufallszustände Rest 0); alle vier Frames fix | erfüllt (nicht blind) |
| c Dualitätsdrehung | e^{θG} wirkt auf dem Wörterbuch als Rotation um die b₃-Achse um 2θ (sympy exakt, 2000 Zufallszustände, Rest < 6,7·10⁻¹⁶); e^{αG} mit tan α = β_sym trägt R entlang des Rands b₃ = 0 um 2α zu (cos 2α, sin 2α, 0) — genau die Route 2 aus r70.2(d) | erfüllt (nicht blind) |
| e Zeitumkehr | C: (b_C, b_S, b₃) ↦ (−b_C, b_S, b₃) exakt; C(M) = T exakt; C(R) = Gegenpol (−1, 0, 0) (kein Frame) | erfüllt (nicht blind) |
| d1 Schub | Kein Kandidat der Kern-Algebra (Drehungen um b₃ mit Rate 2 und 3, J_B, C, alle Produkte, nichtselektiver Schritt) bildet auch nur einen der Frames R, M, T auf sein Boost-Bild ab; kleinster Maximal-Abstand über die Frames 0,9630. Invariante: alle Gruppen-Kandidaten erhalten b₃, der Schub ändert b₃ (R: 0 → tanh 2ε = 0,844041); P ist sein einziger Fixpunkt | nicht erfüllt (blind) |
| d2 gesetzter Boost | Die Identitäten cos 2α = sech 2ε = 1/γ_L und sin 2α = tanh 2ε sind exakt (sympy, WA, mpmath): die gesetzte Rapidität ε (Maske H45, r66.2(b)) trifft auf dem Meridian genau den Familienpunkt χ = 2α; R → M. Kette mit jeder gesetzten Zutat: Boost-Maske (r66.2(b)) → Populationen (1/(1+β²), β²/(1+β²)) = (0,7681, 0,2319) → Entphasung (gesetzt, r66.4(b)) → Bloch-Länge 1/γ_L = b_C von M | erfüllt mit gesetzter Zutat (blind) |
| mpmath | γ_L = 1,8646995798675325691, 1/γ_L = 0,53627941508467522494, 2α = 57,569280139863986705°, K am 45°-Strahl = ⅔ exakt | Kontrolle bestanden |

## Wolfram-Gegenprobe (Teilgegenprobe; vollständiger Lauf offengelassen)

Die lokale Wolfram Engine ist derzeit nicht aktiviert (wolframscript meldet Lizenzproblem; die
einmalige Freischaltung braucht das Wolfram-ID-Passwort des Autors). Nach Autor-Entscheidung Ersatz
über die Wolfram|Alpha-API: Die zentrale Identität (1 − tanh²u)/(1 + tanh²u) = sech 2u gibt WA exakt
als 0 zurück, und WA selbst schreibt (1 − tanh²u)/(1 + tanh²u) = sech 2u (damit cos 2α = 1/γ_L über
u = arctan β_sym). Die übrigen WA-Abfragen (Doppel-Tangens-Hyperbolicus, Zahlen- und
Instanz-Abfragen) liefen wiederholt in den 60-s-Timeout der API und wurden nicht erneut versucht.
Die vollständige Gegenprobe `k855b_gegenprobe.wl` (W1–W11, exakt) liegt bereit und sollte
nachgeholt werden, sobald die Engine wieder aktiviert ist. Details: `k855b_out.txt`.

## Hergeleitet / gesetzt / umbenannt / nachträglich

| Aussage | Status |
|---|---|
| Höhen-Wörterbuch (b_C, b_S, b₃) = (2 Re āb, \|a\|² − \|b\|², 2\|Im āb\|) ist mit den Frame-Höhen r70.1 verträglich; die Frames liegen auf der Familie ψ(χ) | hergeleitet (exakt; das Wörterbuch selbst bleibt gesetzt aus H579) |
| J_B-, Dualitätsdrehungs- und Zeitumkehr-Wirkung auf dem komplexen Kern = die bekannten Wirkungen | hergeleitet (exakt, drei Werkzeuge) |
| Der Schub ist keine Kern-Algebra-Abbildung (Invariante b₃) | hergeleitet (exakt) |
| Der Schub trägt mit der gesetzten Maske r66.2(b) und der gesetzten Entphasung r66.4(b) | gesetzt (Bestandssetzung, hier nur verifiziert) |
| Komplexifizierung des Kerns: formal (ψ = a e₀ + b e₈ ∈ ℂ², i äußerer Skalar wie H489); keine Sedenionen-Einbettung mit i = e₁ (G wäre nicht ℂ-linear: G e₁ = 0 ≠ −e₁ e₈) | geklärt (neue Klarstellung) |
| nichts | rückwärts bestimmt |

## Bilanz zur offenen Voraussetzung (Z2)

H579 hatte gefragt, ob Z2 an die Frame-Kugel gebunden werden könnte, wenn das Wörterbuch trägt.
Antwort: Das Wörterbuch trägt in den Höhen und in drei der vier Frame-Abbildungen exakt; nur der
Schub braucht weiterhin seine gesetzte Maske. Nach der Vorab-Regel reicht das nicht für „trägt“:
Z2 bleibt ein eigenes Bit („Kern-Zustand ist Ausgang der HC-Messung im J_B-Kanal“, H579), das nun
aber eine exakte Kugel-Lesart neben sich hat („Kern liegt auf dem Meridian der Frames“, k852c).
Die beiden Lesarten sind verträglich; gebunden ist Z2 dadurch noch nicht.

## Grenzen

- Die Quellenliste ist endlich; Stellen außerhalb der Liste sind nicht geprüft.
- Die Kandidatenliste zu d1 ist die der Bestands-Abbildungen auf V (r04.1, r04.2(b), H489, H388);
  ein beliebiger Operator auf V ist nicht gemeint — die Gruppe ⟨e^{θG}, J_B, C⟩ erhält b₃, das ist
  der Beweisgrund, die Liste ist seine Verifikation.
- Der vollständige Wolfram-Lauf (W1–W11) steht aus (Engine nicht aktiviert); die Abdeckung läuft
  über sympy exakt, numpy-Raster und mpmath dps 30 plus die WA-Kernidentität.
- Die Meridian-Lesart braucht den komplexifizierten Kern und die Achsenwahl (H297); beides bleibt
  gesetzt aus H579/k852c.

## Folgen

- **Seed-Liste:** unverändert (6 Zahlen, 1 Bit, 8 Setzungen); kein gezählter Eintrag ändert sich.
- **Register v5.13.0** unverändert; Runde v5-r91 ergänzt den Befund. OP3 bleibt offen (Z2 ungebunden).
- **Nachholen:** vollständiger Wolfram-Lauf `k855b_gegenprobe.wl`, sobald die Engine aktiviert ist.
- **Offene Folgefrage (nächster Kandidat):** ob die Meridian-Lesart den Schub als Drehung deuten
  kann (Randscheibe vs. Meridian sind zwei verschiedene Großkreise — r70.2(d) sagt, der Kompensator
  unterscheidet die zwei Routen nicht; ob der Kern das auch kann, ist nicht geprüft).
