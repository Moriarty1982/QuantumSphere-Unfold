# Vorab-Notiz H676: Unabhängiger Existenz-/Selbstadjungiertheits-Nachweis für D₋ und Brücke zur Spektralauslesung (OP2, Issue #189, Kandidat 2)

**Stand:** 27.12.2026, vor der Rechnung festgelegt. **Teilweise blind** — Autor „kadidat 2“ (OP2). Nicht blind (lagen im Bestand vor): H270/k487 (D₋ = A L₀ A als Kompression, J = −L(e₈)R(e₈), Clifford, Rang C=2/A=14, Anteil 7/32, D₋² = |k|² − K Rang 2, char. Polynom (x−k₈)(x+k₈)(x²−|k|²)⁶, Spektralversatz ½, β_sym − ½ = 0,0494) und Issue #189 (fehlender unabhängiger Existenz-/Selbstadjungiertheitsnachweis, fehlende Brücke zur Spektralauslesung). Blind ist die unabhängige Neuimplementierung und der Spektral-Scan. Nachträglich bemerkt (kein Befund): H545 setzte D₋ auf den Wandring und fand freies Spektrum ±|p|.

## Vorwissen geprüft

- `notes/research/hilbert_shift_felder_2026_11_24/op2_dirac_nativ_h270/` (H270/k487 + Wolfram-Gegenprobe k487b): alle P0–P5 oben.
- `notes/research/dirac_wand_h545/` (H545): D₋ auf der Wand, Schließgleichung K·L ≡ τ₀ (mod 2π), freies Spektrum.
- Issue #189: D₋ — unabhängiger Existenz-/Selbstadjungiertheitsnachweis und Brücke zur Spektralauslesung fehlen; PR #188: Grenze der hermiteschen Dreimodenreduktion.
- Register v5.16.0 für den Spektral-Scan (17 numerische Werte).
- Frame-Werkzeug-Matrix: Zeile „Ruhemassen, Polmassen“ (2.3) — Spektralauslesung in M; Zeile „Zählregeln“ (2.2).

## Aufbau

- 16-dim Cayley–Dickson-Algebra (eigene Implementierung, andere Code-Struktur als k487: explizite Multiplikationstabelle statt rekursiver mul), Lm/Rm 16×16, Γ_μ = L(u_θ(e_μ)) für μ=1..7, Γ₈ = L(e₈); H_θ(k) = Σ k_μ iΓ_μ.
- J = −L(e₈)R(e₈); C = ½(1+J), A = ½(1−J); D₋(k) = A H(k) A auf H₋ (14-dim, Indizes ohne {0,8}).
- Skript `k951_op2_dirac_dminus.py`, Ausgabe `k951_out.txt` + `k951_daten.json`; Gegenprobe `k951b_gegenprobe.py` (unabhängig; Wolfram Engine nicht aktiviert, dokumentiert).

## Frame und Versatz

- Rechen-Frame: der Sektor ist frame-neutral (Algebra); die Spektralauslesung (Vergleich mit β_sym, Z3, Register) geschieht in M (Matrix 2.3/2.2). Kein Transportfaktor auf Spektralwerte (Skalare).

## Hypothesen und Kriterien

- **H676a (unabhängiger Existenz-/Selbstadjungiertheits-Nachweis):** Clifford {Γ_μ,Γ_ν} = −2δ_μν und Γ_μ reell antisymmetrisch (max Abweichung < 1e-12); H hermitesch, H² = |k|² 1; J² = 1, diag(J) = +1 auf {0,8}, −1 sonst, Rang C = 2, Rang A = 14; [J, H(k)] ≠ 0 für generic k; D₋ hermitesch auf H₋; D₋² = |k|²·1 − K mit Rang K = 2; char. Polynom von D₋ faktorisiert als (x−k₈)(x+k₈)(x²−|k|²)⁶ (Koeffizientenvergleich < 1e-10); Spektrum: ±|k| je 6-fach, ±k₈ je 1-fach. Erfüllt gdw. alle Abweichungen < 1e-10 (numerischer Boden 1e-11 nicht unterschreiten).
- **H676b (Brücke zur Spektralauslesung):** Spektralversatz auf dem Kopien-Kreis = ½ (Moden e^{i(n+½)θ}, S(2π) = −1); Spektral-Scan: alle Eigenwerte von D₋ für 400 Zufallsimpulse + Versatz ½ + k₈-Moden + K-Eigenwerte gegen alle numerischen Register-Werte mit 5e-8 — Trefferzahl berichten; Erwartung ≈ N·27·1e-7/Bereich. Frage: liest das Spektrum von D₋ β_sym oder eine andere Register-Zahl aus?
- **K0 (Kontrolle):** H270 reproduziert — Anteil J-ungerade 7/32, Rang K = 2, Versatz ½, β_sym − ½ = 0,0494, nächste vorab-Liste √(1/3) mit 5,1 %.

## Folge, vorab festgelegt

- H676a erfüllt: Existenz und Selbstadjungiertheit von D₋ sind unabhängig (zweite Implementierung) bestätigt — ein Abschlusskriterium von #189 wäre damit dokumentiert (als Test, nicht als Beweis im veröffentlichten Sinn).
- H676b: liest das Spektrum eine Register-Zahl aus? Wenn nein: OP2 bleibt offen (D3: Versatz ½ ≠ β_sym), Register und Seed-Liste unverändert. Kein OP wird als geschlossen dargestellt.
