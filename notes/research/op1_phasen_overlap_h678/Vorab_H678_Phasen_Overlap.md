# Vorab-Notiz H678: 2–3 phasenverschobene Wurzeln im m_τ-Korridor, deren Überlapp β_sym ergibt? (Autor-Idee, H675/H677-Folge)

**Stand:** 27.12.2026, vor der Rechnung festgelegt. **Teilweise blind** — Autor „was wäre wenn wir da eigentlich 2-3 wurzeln haben die sie nur phasenverschoben überlappen?“ → „ja“. Nicht blind (lagen im Bestand vor): H675-Korridore (m_τ-2σ [0,5491262780; 0,5493880890], β_sym = 0,5494056410 oberhalb der Kante, z_τ = +2,27σ), H677 (Korridor registerweit leer), H164 (Überlapp zweier Lichtrichtungen = Geschwindigkeit des Gegen-Systems; Mischung zweier Auslesen Bloch-Länge 0,5493; Tetraeder bei 1/√3, beim gemessenen β höchstens 3; „drei Kerne im gleichen Abstand vom Pol“, ℤ/3-Bahn), H633 d1 (drei Kopien, Φ = 3θ), H275 (Rapiditäten addieren sich: η_ges = Σ η_k, β = tanh Σ artanh r_k). Blind ist die Scan-Rechnung. Nachträglich analytisch abgeschätzt (Dokumentation, kein Befund): kohärente/inkohärente Amplituden-Überlappung ist ≤ max |r_k| ≤ Korridor-Kante < β_sym; nur die rapiditäts-additive Regel kann β_sym erreichen.

## Vorwissen geprüft

- H675/v5-r190 (k950) und H677/v5-r192 (k952): Korridore, z_τ, registerweiter Scan.
- H164 (`beta_sym_ueberlapp_h164`): Überlapp-Lesart, Bloch-Länge 0,5493 der Mischung, Tetraeder/SIC bei 1/√3.
- H275 (`rapiditaet_wand_h275`): Wand-Additivität der Rapiditäten.
- H633 (k908): drei Kopien, Koide-Phasen 2πk/3 in ratios().
- Register v5.16.0 für Zufallskontrolle.

## Aufbau

- Korridor [t_lo, t_hi] reproduziert aus z_τ(β) = ±2 (H102/k908/k950).
- Modell: n ∈ {2,3,4} Wurzeln z_k = r·e^{i(φ₀ + 2πk/n)}, k = 0..n−1, mit r im Korridor (Gitter 20 000), φ₀ ∈ [0, 2π/n) (Gitter 720).
- Überlapp-Regeln (vorab festgelegt): (R1) kohärent β = |Σ z_k|/n; (R2) inkohärent β = √(Σ|z_k|²/n); (R3) rapiditäts-additiv (H275) β = tanh(Σ artanh|z_k|) = tanh(n·artanh r).
- Skript `k953_op1_phasen_overlap.py`, Ausgabe `k953_out.txt` + `k953_daten.json`; Gegenprobe `k953b_gegenprobe.py` (unabhängig; Wolfram Engine nicht aktiviert, dokumentiert).

## Frame und Versatz

- Rechen-Frame M (β ist M-Wert); Korridor aus m_τ-Ablesung in M; kein Transportfaktor. H164-Lesart (Himmelskugel der Lichtrichtungen) ist die geometrische Einbettung der Phasen; Vergleich in M.

## Hypothesen und Kriterien

- **H678a:** ∃ n ∈ {2,3,4}, r im Korridor, φ₀, Regel R ∈ {R1,R2,R3} mit |β_overlap − β_sym| ≤ 5e-8. Urteil „trägt“ gdw. mindestens ein Treffer.
- **H678b:** R3 exakt invertiert: r*(n) = tanh(artanh(β_sym)/n); Bericht, ob r*(n) im Korridor liegt (n = 2,3,4).
- **K0:** Korridor reproduziert H675 (t_lo, t_hi, z_τ(β_sym) = 2,2684); H164-Werte: Bloch-Mischung 0,5493, Tetraeder 1/√3 = 0,5773503.
- **K1 (Zufall):** alle β_overlap-Werte des Scans gegen nonzero Register-Werte bei 5e-8; Erwartung berichten. Zusätzlich: z_W(β_overlap) vs. z_W(r) — liest m_W die Überlappung oder die Einzelwurzel?

## Folge, vorab festgelegt

- Trifft H678a: 2–3 phasenverschobene Korridor-Wurzeln überlappen zu β_sym → OP1 global einen Mechanismus näher; Seed-Liste prüfen.
- Trifft nichts: „widerlegt“ — auch die phasenverschobene Überlappung erreicht β_sym nicht aus dem m_τ-Korridor; OP1 bleibt global offen, S2/Z1 gesetzt, Seed-Liste gleich, Register v5.16.0 unverändert. Kein OP wird als geschlossen dargestellt.
