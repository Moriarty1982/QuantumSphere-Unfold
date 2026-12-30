---
test: H716
blind: partial
not_blind: ["Register-phi-Zeile, k525-Zeilen 29/50/61, H158d, H168, H547, H711 lagen vor (in der Vorbefund-Suche scharf gelesen)", "Issue #10/#131-Kontext (Restdefekt explizit angeben) lag vor", "Autor „weiter“"]
---

# Ergebnis H716: φ-Provenienz-Sonde — Kanalwert 6φ ohne d3/P8 extrahiert (z = +0,445σ gegen H158d), Bindung γ = 6φ ist algebraisch genau d3/P8; neue offene Kante: c-Wahl; Namens-Kollision Z3 dokumentiert

**30.12.2026. Vorab `Vorab_H716_Phi_Provenienz.md` (Commit b23d2ffc, vor der Rechnung). Skript `k991_h716_phi_provenienz.py` (`k991_out.txt`, `k991_daten.json`); Gegenprobe `k991b_gegenprobe.py` (mpmath 50, umgekehrte Traversale, Substring-Zitate) (`k991b_out.txt`); `vergleich991.json` 20/20 in Toleranz. Status: H716a–d — Urteil: **trägt (Provenienz-Sonde)**: K0 exakt (27/15/21, Klassen 14/3/3/1, 44 set-Items, 7 β-LB; φ-Zeile eine der 3 measured) und numerische Kette konsistent: δ_e = π/12 − φ = 0,2222220471 liegt **+0,445σ** an H158d δ_exp = 0,2222217 ± 7,8e-7; 6φ = 0,2374640442; γ_H102 = 2(π/4 − 3δ_e) = 0,2374640442, **|diff| = 0 exakt** — die H102-Flussrelation ist algebraisch identisch mit γ = 6φ (der (s)-Inhalt von H102 ist allein die Behauptung, dass der Zähl-Skalar das Sechsfache des gemessenen Versatzes ist); der Bogen-Wert 0,2374638 ist exakt 6·Z3(7 Dezimalen), Rundungsdifferenz zum vollen Wert 2,44e-7 (im c-Fenster H706 enthalten). **11/11 Fundstellen** aufgelöst mit Zitaten (Register-φ-Zeile, k525 Zeilen 29/50/61, H158d, H168a/b, H168- offener Punkt, H547, H711, Register-Z3-Kollision). **Provenienz-Graph 10/10 Knoten klassifiziert** (3 measured: m_e/m_μ, δ_e, φ; 3 set: Brannen-Form r4, γ=6φ-Bindung=d3/P8, K=postulate J [extern entlastet, H708, z_K = −0,43]; 1 definition: x := π/12 − δ_e (k525 (h)); 3 derived: π/12-Zweig [H168a symbolisch + H547 J_B-Invarianz 15°+n·30°, H293], Neutrino-Kreuzprobe δ_ν = π/6 − x [H168b, Identität 1e-12], 6φ [6×Definitionsgroße]). **Antwort:** (i) Der Wert 6φ wird **ohne γ** extrahiert — das H168b-Zitat (δ_e = π/12 − x, δ_ν = π/6 − x, x = 0,0395773407) enthält kein γ-Token; die Extraktion braucht nur m_e/m_μ (PDG), K = 2/3 (extern bestätigt), die Brannen-Form (set r4) und den π/12-Zweig (c = 1). (ii) Die **Bindung γ = 6φ ist das Setzungsstück d3/P8** (k525 (s), H102; H711: „π/12 − θ_e = Z3“, isoliertes Setzungsstück). (iii) **Neue offene Kante: die c-Wahl** (warum c = 0 und 1, H168 — die Zweigwahl π/12/π/4 im geladenen Sektor trifft erst Ordnung 6, H167). (iv) Restdefekt-Graph v3 für die Kanalwert-Kette: d3/P8 trägt die Bindung; der Wert trägt auf 2 internen Sets (Brannen-Form; c-Wahl offen), 1 extern entlasteten (K), 2 Messgrößen (m_e, m_μ), 1 doppelt gestützten symbolischen Zweig (π/12: H168a + H547/H293). Negative Kontrolle: Register-Negativkontrollen der φ-Zeile (H290–H294: φ nicht aus Kern-Phase fixiert) zitiert; Neutrino-Kreuzprobe als Zwei-Sektoren-Check; **Namens-Kollision dokumentiert**: Das Register-„Z3“ ist ein Wörterbuch („assignment generation -> copy t in Z3, formerly Z5, a_0 = 30 deg“, Bit B4), der Bogen nennt φ ebenfalls „Z3“ — zwei verschiedene Objekte, beide mit Zitat unterschieden. OP1/OP3 bleiben offen — kein OP wird als geschlossen dargestellt.**

## Kontrollen

- K0: Register exakt; z(δ_e vs δ_exp) = +0,445 ≤ 2; |6φ − γ_H102| = 0 (Identität); 6·Z3(7 Dez.) = 0,2374638 exakt (Bogen-Wert), Rundungsdifferenz 2,44e-7. PASS.
- Gegenprobe: k991b (mpmath 50 digits, umgekehrte Traversale, Substring-Zitate) — `vergleich991.json` 20/20 in Toleranz.
- Frame: Audit mit leichter Numerik; Ruhemassen invariant (Frame-Werkzeug-Matrix), δ_e/φ dimensionslose Winkel, keine Übersetzung — kein Urteil der auditierten Runden geändert.
- Entwicklungslauf offengelegt: Der erste Lauf prüfte die Register-Negativkontrollen im ±250-Fenster der φ-Zeile (zu eng, H290 lag außerhalb); die Prüfung wurde vor dem finalen Lauf auf den vollen Zeilen-Text umgestellt — kein Vorab-Kriterium geändert.
- QAM `htest_record make` für H716 (Receipt siehe tex-Kontrollabschnitt).

## Ergebnis (Tabelle: Teil | Messwert | Kriterium | Entscheidung)

| Teil | Messwert | Kriterium | Entscheidung |
|---|---|---|---|
| K0 | 27/15/21; 14/3/3/1; 44 set-Items; 7 β-LB; φ-Zeile measured; z = +0,445; Identität \|6φ − γ_H102\| = 0 | exakt, z ≤ 2, Identität | PASS |
| H716a Fundstellen | 11/11 aufgelöst (Register, k525 ×3, H158d, H168 ×3, H547, H711, Kollision) | ≥ 10, 0 fehlende | erfüllt |
| H716b Graph | 10/10 Knoten klassifiziert (3 measured, 3 set, 1 definition, 3 derived) | 0 unklassifiziert | erfüllt |
| H716c Antwort | Extraktion ohne γ (H168b-Fenster γ-frei); Bindung γ = 6φ = d3/P8 ((s)/H711); c-Wahl offen (H168); v3-Kanten benannt | Zitate je Aussage | erfüllt |
| H716d negative Kontrolle | Register-Negativkontrollen zitiert; Neutrino-Kreuzprobe; z ≤ 2; Kollision 2 Objekte unterschieden | PASS | erfüllt |

## Lesart

Die Herkunft des Massenkanalwerts ist bis auf die PDG-Massen zurückverfolgt und je Kante klassifiziert: **Der Wert 6φ ist eine sechsfache Definitionsgröße** — x := π/12 − δ_e mit gemessenem δ_e (Brannen-Phase aus m_e/m_μ bei festem K, H158d: +0,445σ) — und wird ohne jeden Rückgriff auf γ extrahiert; die Neutrino-Kreuzprobe (derselbe Versatz x in beiden Sektoren, Identität 1e-12) stützt die Messung unabhängig. **Die Bindung γ = 6φ ist algebraisch exakt der Inhalt von H102 und damit das Setzungsstück d3/P8** — die Zahl 6 ist der Vielfache, nicht Teil der Herleitung. Neu in der offenen Fläche: **die c-Wahl** (warum der geladene Sektor bei c = 1 den Zweig π/12 nimmt, H168/H167) — eine konkrete, angreifbare Frage zwischen dem doppelt gestützten π/12 (H168a symbolisch + H547 J_B-Invarianz) und dem Setzungsstück. Die Angriffsfläche von Issue #10/#131 präzisiert sich auf zwei Punkte: d3/P8 (Bindung des Zähl-Skalars an den Winkel) und die c-Wahl (Zweigwahl des geladenen Sektors). Die Namens-Kollision (Register-Z3 = Wörterbuch mit a₀ = 30°, Bogen-Z3 = φ) ist dokumentiert und sollte künftig unterschieden benannt werden. OP1/OP3 offen; menschliches Gegenlesen steht aus. Seed-Liste 6/1/8, Register v5.16.0 unverändert (Audit liest nur), nichts veröffentlicht.
