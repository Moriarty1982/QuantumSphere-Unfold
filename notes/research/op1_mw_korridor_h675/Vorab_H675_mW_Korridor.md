# Vorab-Notiz H675: β_sym über den m_W-Fehlerkorridor — welche Kandidaten überleben m_W UND m_τ? (H271/H319-Folge, Kandidat 2)

**Stand:** 27.12.2026, vor der Rechnung festgelegt. **Teilweise blind** — Autor „dann versuche das“ (Kandidat 2: β_sym über den m_W-Korridor). Nicht blind (lagen im Bestand vor): H271-Tabelle (m_W = m_Z·γ_L/√(1+γ_L²), γ_L = (1+β²)/(1−β²), PDG 2026 m_W = 80,3625 ± 0,0077 GeV; 2σ-Korridor β ∈ [0,549074; 0,549784]; Kandidaten-Z: β_sym −0,13σ, 2^(1−γ_L) −1,47σ, Fixpunkt −0,62σ, ½ ln 3 −0,68σ); H319 (2σ-Bereiche: m_τ über H102 [0,549126; 0,549388], Ω_m [0,5294; 0,5610], sin²θ₁₂ [0,5333; 0,5562]; Zählpostulat liegt im m_τ-Bereich nicht (+2,3σ), ½ ln 3 liegt in allen); H102/m_τ-Formel (k908), γ_T = ln2/(π√3), PDG m_τ = 1776,93 ± 0,09 MeV, m_e/m_μ (k525/k908). Blind ist die gemeinsame Korridor-Analyse.

## Vorwissen geprüft

- `notes/research/hilbert_shift_felder_2026_11_24/beta_lorentz_h271/` (H271): m_W-Formel und Kandidaten-Z-Tabelle.
- `notes/research/hilbert_shift_felder_2026_11_24/beta_grenzfaelle_h319/` (H319): 2σ-Korridore in β je Messgröße.
- `notes/research/bindung_phi_e_gamma_m_h633/k908_test_h633.py`: m_τ(H102) via ratios(r², t), t = (π/4 − γ/2)/3, γ = γ_L(β)·γ_T.
- H670/H673: m_τ-Lesarten z = 2,2678σ (Zählwert γ_Z) bzw. 0,7473σ (γ_W = γ_L(ln3/2)·γ_T).
- Frame-Werkzeug-Matrix Zeile „Ruhemassen, Polmassen“ (2.3, belegt): m_W aus der Zählregel in M gelesen; Zeile „Zählregeln“ (2.2).

## Aufbau

- γ_L(β) = (1+β²)/(1−β²); m_W(β) = m_Z·γ_L/√(1+γ_L²), m_Z = 91,1876 GeV; PDG m_W = 80,3625 ± 0,0077 GeV → z_W.
- m_τ(β) via H102/k908 mit γ = γ_L(β)·γ_T, γ_T = ln2/(π√3); PDG m_τ = 1776,93 ± 0,09 MeV → z_τ. m_e = 0,51099895, m_μ = 105,6583755 MeV.
- Kandidatenmenge C = {β_sym = 0,5494056 (Z1), β_pair = √((γ_L−1)/(γ_L+1)) mit γ_L = γ_M/γ_T (H668), 2^(1−γ_L), Fixpunkt β = 2^(1−γ_L(β)) selbstkonsistent, ln3/2}.
- Skript `k950_op1_mw_korridor.py` (mpmath 40, wie k908), Ausgabe `k950_out.txt` + `k950_daten.json`; Gegenprobe `k950b_gegenprobe.py` (unabhängig; Wolfram Engine nicht aktiviert, dokumentiert).

## Frame und Versatz

- Werkzeuge: „Ruhemassen, Polmassen“ (Matrix 2.3, belegt; m_W in M gelesen) und „Zählregeln“ (2.2). Rechen-Frame M; m_W, m_τ sind M-Ablesungen; keine Transportfaktoren auf Massen (Skalare). Vergleich in M.

## Hypothesen und Kriterien

- **H675a:** für jeden Kandidaten β_c ∈ C: z_W(β_c) und z_τ(β_c). Kandidat „überlebt beide“ gdw. |z_W| ≤ 2 UND |z_τ| ≤ 2. Bericht der Tabelle.
- **H675b (Korridor-Schnitt):** 2σ-Schnitt in β: m_W-Korridor ∩ m_τ-Korridor; Bericht, welche Kandidaten im Schnitt liegen (H319: ½ ln 3 ja, Zählpostulat nein).
- **K0 (Kontrolle):** reproduziert H271: z_W = −0,13 / −1,47 / −0,62 / −0,68 für die vier H271-Kandidaten; H319-Korridore; H670: z_τ(γ_Z) = 2,2678σ, z_τ(γ_W) = 0,7473σ.
- **K1 (Zufall/Scan):** 20 000 β gleichverteilt im m_W-2σ-Korridor [0,549074; 0,549784] (Saat 675): Anteil p mit |z_τ| ≤ 2 (Schnitt-Anteil), und Perzentil von β_sym in der |z_τ|-Verteilung; außerdem argmin |z_W| im Korridor (ist β_sym der m_W-Minimierer?).

## Folge, vorab festgelegt

- Die Korridor-Analyse kann Z1 nicht herleiten, aber eingrenzen: überlebt β_sym beide scharfen Korridore (m_W, m_τ), oder liegt nur ½ ln 3 im Schnitt? Unabhängig vom Ausgang: Seed-Liste gleich (Z1 bleibt gesetzt, es sei denn ein Kandidat wird hergeleitet — hier nicht der Fall), Register v5.16.0 unverändert, OP1 lokal geschlossen (v5-r184), global offen. Kein OP wird als geschlossen dargestellt.
