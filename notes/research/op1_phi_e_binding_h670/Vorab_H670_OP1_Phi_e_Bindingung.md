# Vorab-Notiz H670: Trägt oder ersetzt eine Herleitung von Φ_e die Bindung an γ_M? (H102/H494-Folge)

**Stand:** 27.12.2026, vor der Rechnung festgelegt. **Teilweise blind** (partial): die H102/H494/H633-Befunde, Z3, σ_φ, γ_M und die m_τ-Formel liegen im Bestand vor (nicht blind); blind sind die Reproduktion der drei Lesarten unter dem aktuellen Zählwert, die σ-Distanz der Bindung x = γ_M/6 zu Z3 und der Ersatz-Scan über Register/Modellzustand. Autorzitat: „weiter“ → Kandidat 1 (H632-Folge, 27.12.2026).

## Vorwissen geprüft

- **H633 / v5-r150** (k908, bindung_phi_e_gamma_m_h633): H102 = „Versatz des Im-Sektors x = γ_M/6“, Ersatz der Messzahl Z3, nicht hergeleitet; mit Zählwert 7,2σ (σ_φ = 1,6e-6) neben Z3, 2,27σ neben freier Form; m_τ(Z3-Form) = 1776.997 MeV (+0,75σ); P8 bleibt gesetzte Relation.
- **H494** (h102_ohne_zaehlung_h494): ohne Zählung sitzt H102 besser; Selbstbezug Φ_e = K (G3: γ = π/2 − 4/3) gibt m_τ = 1776,9665 MeV (+0,41σ); keine Herleitung der Bindung von Φ_e an γ_M, K oder γ(E4).
- **H632 / v5-r149** (mehrere_beta_h632): Folgetest namentlich vorgeschlagen: „ob eine Herleitung von Φ_e die Bindung an γ_M trägt oder ersetzt (H494: Selbstbezug 3δ = K mit +0,41σ)“.
- **Seed_Liste**: P8 = Φ_e = π/4 − γ_M/2 (H102), gesetzt, im Scan gefunden; Z3 = Messzahl 0,0395773407.
- **H668 / v5-r183**: γ_M (Zählwert DL/M) = 0,23753295796592066 (k943).
- **H667 / v5-r182 + H666 / v5-r181**: H666-Abschlussbedingung wird mitgeführt.

## Aufbau

Skript `k945_op1_phi_e.py` (k945), Ausgabe `k945_out.txt` + `k945_daten.json`; Gegenprobe `k945b_gegenprobe.py` (math, eigene Wurzelsuche), `k945b_out.txt`; `vergleich.json`. m_τ-Formel wortlich aus k908 (mtau_h102): t = (π/4 − γ/2)/3, r² aus ratios(r²,t)[0] = m_e/m_μ, m_τ = ratios[2]·m_μ. PDG-Massen wie k525/k908: m_e = 0.51099895 ± 1.5e-10, m_μ = 105.6583755 ± 2.3e-6, m_τ = 1776.93 ± 0.09 MeV.

## Frame und Versatz

Rechen-Frame: M (die H102-Relation ist eine Aussage über den Im-Sektor in M; P8 ist frame-gebunden an M). Gemessen: Z3 (φ), Massen. Invariant: die m_τ-σ-Abstände. Das m_W-Fenster geht nicht ins Kriterium ein. Offene Wahl: keine.

## Hypothesen und Kriterien

- **H670a (Reproduktion der drei Lesarten):** m_τ(γ* = 6·Z3) → z = 2,27σ; m_τ(γ_W, β_W = ½ ln 3) → z = 0,75σ; m_τ(γ = π/2 − 4/3, Selbstbezug Φ_e = K) → m_τ = 1776,9665 MeV, z = +0,41σ. Toleranz ±0,005σ bzw. ±0,001 MeV (wie k908).
- **H670b (Trägt der Zählwert die Bindung?):** x_γM = γ_M/6 mit γ_M = 0,23753295796592066; d = |Z3 − x_γM| / σ_φ, σ_φ = 1,6e-6 (v5-r03). Kriterium: d > 3σ ⇒ die Bindung x = γ_M/6 wird vom Zählwert nicht getragen (H633: erwartet ≈ 7,2σ).
- **H670c (Ersetzt eine Herleitung die Bindung?):** Scan über register_v5_16_0.json (model_state 21 + not_registered 19 + entries' derived-Felder): Anzahl der derived (nicht measured/set) Werte innerhalb 1e-6 von Z3 = 0,0395773407 oder innerhalb 1e-6 von π/4 − γ_M/2. Kriterium: Anzahl = 0 ⇒ keine Herleitung von Φ_e im Bestand ersetzt die Bindung.
- **H670d (Urteil, vorab festgelegt):** Bei b > 3σ und c = 0: die Bindung von Φ_e an γ_M wird weder vom Zählwert getragen noch durch eine Herleitung ersetzt; P8 bleibt gesetzte Relation, Z3 bleibt Messzahl. Urteil „trägt teilweise“ (die H102-Spannung +2,27σ bleibt als Lesartenvergleich bestehen, H632). OP1 bleibt offen (lokal geschlossen im erklärten Rahmen nach v5-r184, global offen); Seed-Liste und Register unverändert. Kein OP wird geschlossen.

## Folge, vorab festgelegt

Falls c > 0 (eine derived Φ_e nahe Z3 gefunden): das wäre ein Kandidat für „ersetzt“ — dann Nachträglichkeit prüfen (war die Quelle vor Z3 bekannt?). Ansonsten: keine Änderung am Register; nächste Frage nur mit neuer Vorab-Notiz.
