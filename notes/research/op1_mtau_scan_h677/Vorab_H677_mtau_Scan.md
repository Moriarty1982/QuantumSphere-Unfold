# Vorab-Notiz H677: Registerweiter Scan des m_τ-Korridors — welche Werte liegen in [0,5491263; 0,5493881], und ist ln3/2 der einzige ausgezeichnete? (Kandidat 3, H675-Folge)

**Stand:** 27.12.2026, vor der Rechnung festgelegt. **Teilweise blind** — Autor „danach kandidat 3“. Nicht blind (lagen im Bestand vor): H675/v5-r190 fixierte den 2σ-Schnitt m_W∩m_τ = [0,5491262780; 0,5493880890] in β und die Kandidaten-Tabelle (β_sym 0,5494056410 außerhalb, ln3/2 = 0,5493061443 внутри); H319-Korridore; H271. Blind ist der registerweite Scan. Nachträglich bemerkt (kein Befund): ln3/2 = artanh ½ ist zugleich β_W der E4-Lesart (H633/H673).

## Vorwissen geprüft

- H675 (v5-r190, k950): m_τ-2σ-Korridor in β = [0,549126277972; 0,54938808905] (m_W-Korridor [0,549074216209; 0,549783899408]); z_τ(β_sym) = +2,2684σ.
- H319: 2σ-Bereiche m_W, m_τ, Ω_m, θ₁₂; „Zählpostulat liegt im m_τ-Bereich nicht, ½ ln 3 liegt in allen“.
- Register v5.16.0 (`qam/recipes/data/register_v5_16_0.json`): 27 entries + model_state + dependencies (derived/set/measured/post_hoc) + not_registered — Quelle für den Scan.
- Frame-Werkzeug-Matrix: „Ruhemassen, Polmassen“ (2.3), „Zählregeln“ (2.2).

## Aufbau

- Korridor: m_τ-2σ in β, reproduziert aus z_τ(β) = ±2 via H102/m_τ-Formel (k908/k950): [t_lo, t_hi].
- Scan-Quellen (vorab festgelegt): alle numerischen Werte aus register_v5_16_0.json — entries[*].prediction.value (numerisch parsebar), model_state, dependencies[*].{derived,set,measured,post_hoc} numerisch, not_registered numerisch — mit Quelle (id/pfad).
- Ausgezeichnete (nicht registrierte) Strukturwerte: ln3/2, 1/√3, √2/2, Fixpunkt β=2^(1−γ_L(β)), 2^(1−γ_L), β_pair(H668).
- Skript `k952_op1_mtau_scan.py`, Ausgabe `k952_out.txt` + `k952_daten.json`; Gegenprobe `k952b_gegenprobe.py` (unabhängig; Wolfram Engine nicht aktiviert, dokumentiert).

## Frame und Versatz

- Rechen-Frame M (β ist M-Wert); Korridor aus m_τ-Ablesung in M; kein Transportfaktor. Vergleich in M.

## Hypothesen und Kriterien

- **H677a:** Liste aller Register-Werte (mit Quelle) innerhalb [t_lo, t_hi]; Kriterium: Bericht — „trägt“, wenn mindestens ein **derived** Register-Wert im Korridor liegt (dann wäre eine Herleitung im m_τ-Korridor).
- **H677b:** Liste der ausgezeichneten Strukturwerte im Korridor; Bericht, ob ln3/2 der einzige ist.
- **K0:** Korridor reproduziert H675: t_lo = 0,549126277972, t_hi = 0,54938808905 (±1e-9); z_τ(β_sym) = 2,2684.
- **K1 Zufall:** Erwartung E = N_register × (t_hi − t_lo) / Wertebereich der Register-Werte; Bericht observed vs. expected.

## Folge, vorab festgelegt

- Unabhängig vom Ausgang: keine Herleitung von β_sym; Z1/S2 bleiben gesetzt; Seed-Liste gleich, Register v5.16.0 unverändert; OP1 lokal geschlossen (v5-r184), global offen. Kein OP wird als geschlossen dargestellt.
