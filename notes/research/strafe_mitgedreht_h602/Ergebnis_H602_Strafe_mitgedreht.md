# H602 · Ist die mit θ mitgedrehte Strafe J_B(θ) im Bestand begründet? Ergebnis-Notiz

15.12.2026. Vorab-Notiz: `Vorab_H602_Strafe_mitgedreht.md` (Commit d6510929, vor der Rechnung). Rechnung `k875_test_h602.py` →
`k875_out.txt` (4 PASS, 4 FAIL), Wolfram `k875b_gegenprobe.wl` → `k875b_out.txt` (W0–W3 exakt), Nachtrag `k875c_nachtrag.py` →
`k875c_out.txt` (nachträglich, ohne Vorab). Modell: Claude Opus 5.5 (Hypothese, Vorab, Rechnung, Urteil).

## Urteil: widerlegt (nach Wortlaut der Vorab-Regel)

Die mitgedrehte Strafe trägt den Deckel bei jedem θ, aber nur, weil sie der feste J_B im gedrehten Rahmen ist (a, nicht blind). Beim
Bestandswinkel verletzt J_B(θ) die Bestandsaussagen, die mit J_B gerechnet sind: die Klein-Gruppe mit den festen X, J_L schließt in keinem
Sektor (b1), die Kern-Fixstrahlen liegen nur beim Re-Baumwert bei 45°/135° (b2, b3), beim gemessenen φ in beiden Sektoren nicht. Keine
Bestandsfundstelle führt den Frame-Tausch mitgedreht oder legt den Winkel der Stelle auf θ ≡ 0 mod π (c).

| Teil | Befund | Status |
|---|---|---|
| a | S(θ) J_B S(θ)ᵀ reell, symmetrisch, Involution; Strafe = 2λ + Vanti(J_B(θ), −2λ) für 12 θ; stabil in 480 Läufen (max Re 6·10⁻⁸, Rundung am Jordan-Block); Wolfram θ = π/3: charpoly (1 + x²)³², dim ker(A − i) = 16, dim ker(A − i)² = 32 | erfüllt, nicht blind (Konjugation, D_θ = S D₀ Sᵀ) |
| b1 | [J_B(θ), X] ≠ 0 bei allen vier Bestandswinkeln (Norm 4,2–6,5; θ = π/3 exakt √42); die Klein-Gruppe schließt nur bei θ ∈ πℤ | nicht erfüllt |
| b2 | J_B(θ) auf dem Kern = Spiegelung am Strahl 45° − 3θ/2 (Wolfram exakt: ((sin 3θ, cos 3θ), (cos 3θ, −sin 3θ))). Im-Baum (θ = π/6): 0°/90°; Im gemessen (θ = π/6 − 2φ): 6,80°/96,80°; Re-Baum (θ = π/3): 45°/135° (mit vertauschten Rollen); Re gemessen (θ = π/3 − 2φ): 51,80°/141,80° | nur beim Re-Baumwert |
| b3 | Reine Fixpunkte von Φ_g auf dem Kern = Eigenstrahlen von J_B(θ), wie b2 | nur beim Re-Baumwert |
| c1 | Fundstellen vor H597 mit „mitgedreht“ betreffen den Kern (H249, H272: „Kern mitgedreht“ gegen „Kern fest“), den Wand-Rahmen (H280, H284, H545) oder Seiten (H282), nie den Frame-Tausch J_B | nicht erfüllt |
| c2 | keine Fundstelle legt den Winkel der Stelle fest; H599–H601 rechnen bei θ = 0 als Wahl | nicht erfüllt |

Python 4 PASS, 4 FAIL: die vier FAIL sind die vier b-Prüfungen (je Sektor und Wert), keine Rundungsschwellen.

## Zusatz d (Bericht)
- J_B(θ) = J_B genau bei θ ∈ 2πℤ (Wolfram Reduce); Fixstrahlen-Menge {45°, 135°} und [J_B(θ), X] = 0 genau bei θ ∈ πℤ (Raster), b2 allein
  bei θ ∈ (π/3)ℤ (Formel). Auf den Richtungen weicht J_B(θ) stark ab (Norm 2,11 bei π/6, 3,57 bei π/3).

## Nachträglich (k875c, ohne Vorab-Notiz, kein Befund der Vorab-Regel)
- Feste Strafe J_B über θ ∈ [0, π] (eine Richtung, λ = ½): Deckel (16/32 Jordan) nur bei θ = 0 und π. Für kleine |θ| (bis etwa 0,17π bei
  λ = ½) stabil **ohne** Jordan-Block (also nicht auf dem Deckel), darüber instabil (max Re bis 0,99 bei π/2). Der Stabilitätsrand hängt
  von Richtung und λ ab (λ = ½: 0,172π–0,25π je Richtung; λ = 1: unter 0,15π), ist also kein Bestandswinkel. Dass θ = π/6 und der gemessene
  Im-Winkel in H600 und hier stabil erschienen, ist dieser Bereich, kein Deckel.
- Mitgedreht: bei allen 25 Rasterwerten 16/32, also Deckel bei jedem θ (wie a).

## Hergeleitet / gesetzt / nicht blind
- Hergeleitet (exakt, zwei Werkzeuge): Strafe mit J_B(θ) ≅ Strafe mit J_B bei θ = 0 (Konjugation mit S(θ)); Kern-Wirkung von J_B(θ) als
  Spiegelung an 45° − 3θ/2; Unverträglichkeit mit der festen Klein-Gruppe für θ ∉ πℤ.
- Nicht blind: a und b2/b3 standen per Handrechnung fest (Vorab-Notiz); blind waren b1 und c.
- Gesetzt bleibt: „Kompensator als Strafe auf das Feld“ (H600), der Winkel der Stelle (θ = 0), T-Vorzeichen (H77 Lesart B), u² = 0.
- Rückwärts bestimmt: nichts.

## Einordnung
Der Deckel der Stelle braucht einen Frame-Tausch, der mit dem Feldwinkel mitläuft; der Bestand führt J_B aber fest (Klein-Gruppe, K = ⅔
über die Fixstrahlen bei 45°). Beides zugleich geht nur bei θ ∈ πℤ. Bei den Bestandswinkeln der Leptonen (θ = 2δ) verschiebt der
mitgedrehte J_B die Kern-Fixstrahlen um 3δ, beim Im-Sektor um nahezu 45° (Z2 ginge verloren), beim Re-Baum um genau 90° (Menge bleibt).
Die Wahl „Stelle bei θ = 0“ ist damit gleichwertig mit „fester J_B“: die Spannung H597 bleibt, als Wahl des Winkels der Stelle.

## Buchführung
Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen). Register v5.13.0 unverändert. OP1–OP5 offen.

## Grenzen
- Bestandswinkel nur als θ = 2δ der Leptonen (H247/H250), Baumwert und gemessenes φ; andere Lesarten des Winkels der Stelle nicht geprüft.
- Stabilität numerisch über Zufallsrichtungen, exakt nur bei θ = π/3, Richtung e₁.
- Suche c nach fester Begriffsliste.

## Möglicher Folgetest
Hat die Stelle einen eigenen Winkel? Prüfen, ob eine Bestandsgröße (Wand, Kräuselung H280, Kopien bei kπ/3) den Winkel θ der Stelle auf
πℤ legt, z. B. ob die Stelle im Kern-Sektor (Wandalgebra auf span{1, e₈}) liegt, wo G nur als Phase wirkt.
