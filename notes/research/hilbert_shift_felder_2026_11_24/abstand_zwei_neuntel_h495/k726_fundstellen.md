# k726 · Fundstellen zu K4 (H495)

Nur gelesen, nichts geändert. Pfade relativ zu `notes/research/`. Zitate wörtlich, Zeilennummern wie im Repo am 06.12.2026.

## 1. Wie führt der Bestand Z2 (K = ⅔) und Z3 (φ)?
- `Seed_Liste.md:16`: „| Z2 | K | ⅔ | gesetzt; unter dem Tausch als Lesart fest (H317, H322); rückwärts −0,43 σ; …“ (rückwärts −0,43σ ist die Abweichung der
  drei Massen von K = ⅔, also ρ = 1, im Rahmen der m_τ-Unsicherheit; mit k726: ρ₀ − 1 = −3,3·10⁻⁶ ± 7,6·10⁻⁶ ohne P).
- `Seed_Liste.md:17`: „| Z3 | φ | 0,0395773 | reine Messzahl |“.
- `abhaengigkeiten_modellgroessen_k525/k525_modell.py:25-26`: `"K": (2.0 / 3.0, "Postulat", None, "Koide-Wert K = 2/3 …", "r63.7")`,
  `"phi": (0.0395773407, "Messzahl", 0.00000078, "gemeinsamer Versatz φ (aus m_e/m_μ unter J)", "H158d, H168")`.
- `k525_modell.py:70-75` (`phi_from_masses`): „φ = π/12 − θ_e mit θ_e aus m_e/m_μ bei festem K (Lesart H158d unter J).“ Das ist die **ungestörte Form**:
  `r2 = (3*K - 1)/2` (ρ² = ½ in der rr-Konvention, d. h. ρ = 1), Phase aus m_e/m_μ. Also ist Z3 genau das δ* aus H166a (K0 hier), umgerechnet auf
  φ = π/12 − δ*.
- Wolfram/Python-Vergleich in H166a (`delta_h166/Ergebnis_H166_Phase_der_Nebendiagonale.md`, Tabelle H166a): „mit K = ⅔ ist δ* = 0,2222220470731 …
  (2/9 − 1,751·10⁻⁷)“. Dort auch: „‚K = ⅔ exakt‘ und ‚δ = 2/9 exakt‘ schließen sich auf Polmassen gegenseitig aus (442σ)“.

## 2. Ungestörte Form oder voller Fit? (k371/k525 `charged`/`START_D`)
- `k525_modell.py:111-119` (`solve_charged`): `f = lambda q: np.sort(abs(np.linalg.eigvalsh(Cmat(q[0], q[1]) + P)))`; Fit von **ρ und δ** an die zwei
  Massenverhältnisse (`least_squares(res, [1.0, start_delta], …)`); „Massenfit der geladenen Leptonen gescheitert“ bei Residuum > 1e-9. Beide freigegeben.
- `k525_modell.py:130`: `START_D = math.pi / 12 - 0.0395773407 + 2 * math.pi / 3  # Startwert wie k371 (DE)`: nur **Startwert**, nicht Eingabe.
- `k525_modell.py:133-136` (`mixing`): Ladungssektor aus `solve_charged(P, masses, START_D)` (voller Fit), Neutrinosektor `Nhat(math.pi/6 - x_nu, sb, K)` mit
  festem K (ungestört, K = ⅔ per Eingabe, δ_ν = π/6 − φ).
- `zweig_b2_masse_h428/k658_zweig_masse_h428.py:36-45` (`charged`): derselbe Fit, `r = least_squares(res, [1.0, km.START_D], …)`, dann `rho, d = r.x`.
- `mischung_h175/k371_test_h175.py:33-40` (`solve`): gleiche Konstruktion („Massen exakt anpassen; gibt (rho, delta, Ue)“); Zeile 73 druckt dort
  `rho = {o[0]:.5f} (K = {(1 + o[0]**2)/3:.5f})`, also K aus dem gefitteten ρ wird in der Ausgabe von k371 sichtbar (`k371_out.txt:9,16,21`: ρ = 0,99925 / 0,99961 /
  0,99935 für verschiedene Zusatzterme) und nirgends bewertet.
- Ergebnis (k726): im vollen Fit mit P ist δ_e = 132,6377° statt π/12 − φ + 120° = 132,7324° (Differenz −1,65·10⁻³ rad), ρ = 0,9993004 statt 1
  (K − ⅔ = −4,66·10⁻⁴). Die ungestörte Form (Z2 exakt, Z3 = δ*) und der volle Fit sind zwei verschiedene Parameterpunkte. φ geht im vollen Fit nur über die
  Stärke und Lage von P (x in κ und a) und den Startwert ein; δ_e ist Fit-Ergebnis.

## 3. Ist ρ = 0,9993 (K_bare ≠ ⅔) irgendwo vermerkt oder bewertet?
Gefundene Fundstellen (Suche nach „0,9993“, „0.9993“, „ρ = 0,99…“, „K ≠ ⅔“, „ρ ≠ 1“ in `.md`, `.tex`, `.py`):
- `hilbert_shift_felder_2026_11_24/bit_spiegel_h272/Ergebnis_H272_Bit_Spiegel.md:11`: „Die Massen der geladenen Leptonen sind für s = ±1 identisch
  (ρ = 0,9993004, δ_e = 132,6377° in beiden Fällen).“ Nur Zahl, keine Wertung als Abweichung von K = ⅔.
- `versatz_brannen_h429/Ergebnis_H429.md:11`: „Der Massenfit hat bei ρ = 0,9993 sechs exakte Lösungen für δ_e: 12,74°, 132,64°, 252,66° …“; ebenso
  `v5_r19_b2_leck/rounds/v5_r19_round.tex:101` und `sources/research/parts/v5-research-layers.tex:5137`. Nur als Lösungsbeschreibung; `k659_versatz_h429.py:92,106,116,130`
  und `versatz_woerterbuch_h430/k660_klasse_woerterbuch_h430.py:69,73` filtern auf `abs(rho - 0.9993) < 1e-3`.
- `theta12_z3_h246/Ergebnis_H246_Theta12_Z3.md:22`: Spaltenkopf „Massen (ρ = 1)“; `:36`: „Die Stärke ist an θ₁₃ gepinnt, die Massen sind exakt nachgeführt, ρ = 0,999.“
- `theta12_tm1_h208/Vorab_H208_Theta12_TM1.md:27`: „(b) Massen-Erhaltung (Koide ρ = 1 ± 1e-3 …“, also ein Kriterium mit Toleranz 10⁻³, das 0,9993 gerade noch erfüllt
  (|ρ − 1| = 7·10⁻⁴).
- `delta_h166/Vorab_Notiz_H166_Phase_der_Nebendiagonale.md:18` (H154): „Abweichung von K = ⅔ ist Messrauschen (0,43σ, aus m_τ); QED-Laufen an gemeinsamer Skala
  verschiebt K um 1,2·10⁻³.“ Das betrifft Polmassen ohne P, nicht das ρ des vollen Fits.
- Nicht gefunden: eine Stelle, die ρ = 0,9993 (K = 0,666201 im Ladungssektor) als Abweichung von Z2 benennt oder gegen 438σ/442σ-Schranken bewertet. In H203, H207
  (`staerke_h168_h207`), H246–H269, H429 und der Seed-Liste steht nichts dazu.

## 4. Was ist P?
- `k525_modell.py:139-146` (`full_model`) und `k658_...py:31-35` (`Pmat`):
  `kap = P0["lam"] * 6 * sqrt(2/3) * sin(X/2)` mit λ = ⅔ (`"lam": (2.0/3.0, "Setzung", None, "Anteil 2/3: Ströme sehen c_k = (2/3) o_k", "H261")`, `k525_modell.py:34`),
  `a = radians(-a0) + edge*x/2` mit a₀ = 30° (`"a0": (30.0, "Setzung", …, "Lage der θ₁₂-Störung a = −a0 − x/2 [Grad] (Wörterbuch Kopie↔Kante)", "H263")`, `:35`, edge = −1),
  `P = s * kap * (cos a * E1 + sin a * E2)`, s = ±1 (Bit SÂ).
- `staerke_anteil_h261/Ergebnis…:20`: „Versatz κ = 4√(2/3)·sin(x/2), Kraft κ = (1/3)√(2/3)·sin 6x, Knotenkopie … κ = 2√(2/3)·sin x. Alle drei stimmen in erster Ordnung
  überein: **κ = 2√(2/3)·x + O(x³)**“ (x = φ). Die Stärke ist also nicht frei, hängt aber an der Messzahl φ und den Setzungen λ = ⅔, a₀ = 30°, Bit s.
- P ist rein imaginär-antisymmetrisch (k726: |P|_max = 0,0373, vgl. k726b), wirkt additiv auf die **Ladungs-Matrix C(ρ, δ_e)** der geladenen Leptonen
  (`Cmat(q[0], q[1]) + P`, `k525_modell.py:112`), nicht auf die gemeinsame Matrix und nicht auf die Neutrinomatrix N̂ (diese kommt aus `Nhat`, `:133-136`).
  H272 A1 (`Ergebnis_H272_Bit_Spiegel.md:10`): Das charakteristische Polynom von C(ρ, δ) + s·P ist exakt gerade in s, daher dieselben Massen für s = ±1 (von k726 bestätigt).
- Kommutator (H429 T2, `Ergebnis_H429.md`): C(ρ, δ + 2π/3) = D·C·D⁻¹ exakt, aber D·P·D⁻¹ ≠ P (Abweichung 0,0646), darum Z₃-Klassen von δ_e nicht gleichwertig; k726 findet
  für ρ = 1, δ = 2/9 + {0, 120°, 240°} mit P m_μ/m_e = 211,00 / 234,95 / 229,11 (statt 206,77), also P ändert die Massen um 2 bis 14 % und kann nur durch Nachfit (ρ, δ_e)
  die Massen erhalten.

## 5. Welche Registerzeilen hängen an welcher Fassung?
Quelle: `k525_modell.py:208-228` (`rows`), `v5_r28_vorhersage_register_v5_11_0/register_v5_11_0.md`.
- **Ungestörte Form** (ρ = 1, K = ⅔ exakt, φ als δ*-Größe): „H227 m_τ Koide [MeV]“ (`koide_tau`, 1776,969), „H227 Σm_ν, m₁–m₃, m_β, m_ββ“ (`h227`, Neutrinos, Brannen mit K = ⅔,
  δ_ν = π/6 ± φ), „H102 m_τ [MeV]“ (`h102`, 1777,134; Φ_e = π/4 − γ_M/2, ρ² aus m_e/m_μ gelöst, also K nicht ⅔ in h102), „H100 R (A)“ (`h100_A`, Phase aus gemessenen Massen).
- **Voller Fit mit P** (ρ, δ_e frei, K des Ladungssektors 0,666201): „Voll sin²θ₁₂ / sin²θ₂₃ / sin²θ₁₃ / δ_CP“ (`full_model` → `mixing` → `solve_charged`), ebenso H176, H207 und K2-min
  (`mixing(P, …)` mit anderem P): Das Register-δ_CP (258,49° nach H468) und die Winkel hängen am gefitteten Ladungssektor, nicht an (1, 2/9).
- **Beides nicht:** „H9 sin²θ₁₂“, „H96 Ω_m“, „H15 m_W“ (kein Leptonmassen-Eingang außer über β).
- Folge für H495: Z2 und Z3 stehen im Register an der ungestörten Form; die Mischungszeilen benutzen den Fit. Die Frage „2/9 und K = ⅔ zugleich“ betrifft die ungestörte Form
  (k726 K0, C1–C3); im Fit-Teil liegt der Parameterpunkt (ρ, δ_e) um 7,0·10⁻⁴ bzw. 1,65·10⁻³ rad daneben (C4 d), ohne dass der Bestand das als Abweichung führt.
