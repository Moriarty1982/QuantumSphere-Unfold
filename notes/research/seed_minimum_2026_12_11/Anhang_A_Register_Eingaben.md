# Eingaben der 27 Vorhersage-Zeilen des Registers v5.13.0 (Bestandsaufnahme, nur lesend)

Stand der Quellen: `qam/recipes/data/register_v5_13_0.json` (Kürzel JSON: `entries[i]` = Zeile i ab 0, `dependencies[...]`, `model_state[i]`, `not_registered[i]`), Rundentext `sources/research/parts/v5-research-layers.tex` Label `sec:v5-r78-register` (Z. 12066–12135; übernimmt alle 27 Zeilen aus v5-r43.3/r80.3 unverändert, die Tabelle selbst steht in `sources/research/parts/v4100-post-release-layers.tex` Z. 11810–11935 = r80.3/r80.4), `notes/research/abhaengigkeiten_modellgroessen_k525/k525_modell.py` (Kürzel k525; Registerstand v5.7.0, Zeilen laut `register_v5_13_0.json` unverändert), `notes/research/Seed_Liste.md` Z. 1–46 (Kürzel SL:Zeile). Nichts geändert; einzige angelegte Datei ist diese.

Namenskollision beachten: „S1“ in der Seed-Liste (SL:35) = Frame-Gleichberechtigung (Tausch J). „setting S1 (H125)“ im Register (`dependencies["H125"].set`, `model_state[19]`) = CP aus der Familienstruktur; das ist der frühere Seed-Eintrag S9, der gestrichen ist (SL:43).

Schlüssel zur Lesart: **E** = echte Eingabe der Rechnung (k525-Code oder Register-„set/measured“), **V** = nur Vergleichswert (Messung, gegen die geprüft wird; Register `known_data` bzw. Prüfdaten), **(E)** = Register nennt es als Eingabe, im k525-Code nicht benutzt → Lesart unklar. Elastizitäten E in Klammern aus `k525_out.txt` Abschn. 2 (partiell, φ fest) bzw. Abschn. 3 (total).

Vorbefund zum k525-Modell (selbst nachgeprüft, `python3 -I`, Lauf identisch mit gespeicherter `k525_out.txt`): (a) φ = phi_from_masses(m_e, m_μ, K = 2/3) = 0,039577340701 = Registerwert (k525_modell.py Z. 70) — φ ist numerisch dieselbe Information wie m_e/m_μ bei festem K. (b) In allen Misch- und R-Zeilen ist die Summe der Elastizitäten nach (m_e, m_μ, m_τ) null: diese Zeilen sehen nur Massenverhältnisse, keine Skala. In H102 und Koide-τ ist sie +1,000 (Skala m_μ/m_e, m_τ ist dort Ausgabe).

---------------------------------------------------------------------------------------------------

## Tabelle A: Zeile × Eingaben

Seed-Kürzel: Z1 β_sym, Z2 K, Z3 φ, Z4 λ, Z6 m_τ, Z7 Δm²31, B4 (Zuordnung Generation→Kopie, a₀ = 30°, t = 0; Wörterbuch H263), S1 Frame-Gleichberechtigung, S2 Zählregel, S3 Bäume π/6 & π/12, S4 Lage ⇔ SÂ, S6, S8, S10, S11 N̂ reell (s_b = +1).

| # | ID (JSON `entries[#]`) | Größe, Wert | Status laut Register (`depends_on`) | Eingaben E aus Seed-Liste | sonstige E (nicht in Seed-Liste oder nur indirekt) | nur V |
|---|---|---|---|---|---|---|
| 0 | H227-ordering | Neutrino-Ordnung: normal | H227: Spektrum hergeleitet, K/Brannen/N̂/μ_ν gesetzt; Δm²31, φ, Mischdaten gemessen; Massen nicht blind (H213, H168) | Z2 (K), Z3 (φ), S3 (π/6−φ), S11 | H99-Zuordnung Re=Neutrinos, Brannen-Form (beide gesetzt, nicht als Seed-Eintrag geführt) | x_H176 (nur im Text „inverted −16σ von x“, nicht in k525-Rechnung); JUNO/DUNE/Hyper-K |
| 1 | H227-sum-mnu | Σm_ν = 59,30 ± 0,24 meV | H227 | Z2 (E −0,111), Z3 (−0,023), Z7 (+0,500), S3, S11 | H99, Brannen-Form; σ 0,24 = Fehler von Δm²31 (k525 Abschn. 4: 4082 ppm) | DESI DR2 (`known_data`) |
| 2 | H227-masses | m₁, m₂, m₃ = 0,379 / 8,808 / 50,11 meV | H227 | Z2 (m₁ +11,1; m₂ −1,23; m₃ 0), Z3 (−0,33/−0,14/0), Z7 (je +0,500), S3, S11 | wie 1 | — |
| 3 | H227-m-beta | m_β = 8,87 ± 0,04 meV | H227 | Z2 (−0,35), Z3 (−0,04), Z7 (+0,5), S3, S11 | gemessen: sin²θ₁₂ = 0,307 (E +0,148), sin²θ₁₃ = 0,0220 (+0,348) (k525_modell.py Z. 41, `S12_MIX`, `S13_MIX`; Register: `mixing_data`) | KATRIN, Project 8 |
| 4 | H227-m-betabeta | m_ββ = 1,29…4,00 meV (Majorana-Phasen frei); 3,49 meV „Brannen-Vorzeichenlesart“ | H227 | Z2 (min −4,75; max −0,10), Z3, Z7 (+0,5), S3, S11 | sin²θ₁₂ (min +2,15), sin²θ₁₃ (min −0,90) gemessen; „sign reading for 3.49 meV“ gesetzt (`dependencies["H227"].set`), kein Seed-Eintrag | LEGEND-1000, nEXO |
| 5 | H100-R | R = Δm²21/Δm²31: A 0,030839; B 0,030087; C 0,030375 | H99/H100: A hergeleitet ohne freie Zahl; H99 (A), „one scale“ (B), Sumino c = 1 (C) gesetzt; B, C nach NuFIT 6.1 gewählt (post hoc) | A: Z2 (−2,505), Z6 (m_τ −0,883, nur als Verhältnis), S3 (θ_ν = θ_e + π/12) | A: m_e (−0,050), m_μ (+0,932) gemessen (k525_modell.py `h100_A` Z. 171). B: MS-bar-Yukawas bei M_Z (r11), Skala; C: α(m_τ) = 1/133,47, M_Z, PMNS NuFIT 6.1 (33,76°; 43,29°; 8,62°; 212°) (`predictions/Vorab_Notiz_H100…md` Z. 22–23; B, C in k525 nicht nachgerechnet) | NuFIT 6.0/6.1 R_dm2 (`known_data`) |
| 6 | H9-s12 | sin²θ₁₂ = 0,30862 ± 0,00018 = β²/cos²θ₁₃ | H9: Lesart |U_e2|² = β² gesetzt, relation post hoc | Z1 (E +2,000) (über S2) | gemessen: sin²θ₁₃ = 0,02215 (NuFIT 6.0) (k525 `S13_H9`, E +0,023; Register `theta13`); Lesart „|U_e2|² = β²“ (gesetzt, kein Seed-Eintrag) | JUNO |
| 7 | H176-s12 | sin²θ₁₂ = 0,3019 (Band 0,3012–0,3025) | H176: Mischmatrix hergeleitet aus festem Kandidaten; Ein-Feld-Form, K = 2/3 gesetzt; x angepasst; post hoc aus 8 Varianten gewählt (χ² = 2,86) | Z6 (E −0,037, als Verhältnis); S3, S11 | **x_H176 = 0,04478 ± 0,00091 angepasst** (E −0,107); m_e (−0,004), m_μ (+0,041); (E) Δm²21 (Register `measured`, k525 benutzt es nicht); K = 2/3 laut Register gesetzt, k525-Elastizität 0 (Mischung hängt bei festem x nicht von K ab) | JUNO, NuFIT |
| 8 | K2-min-s12 | sin²θ₁₂ = 0,3195 (κ an θ₁₃ gepinnt); 0,3198 (Stärke tan φ) | K2-minimal: Spalte v₀, Richtung K₂, tan φ hergeleitet; Ein-Feld-Form, N̂ reell, „K₂ allein“ gesetzt; nicht blind | Z3 (φ, −0,017 / −0,045); S3, S11; m_τ als Verhältnis | m_e, m_μ, m_τ gemessen (Mischfit); Variante 0,3195: **gemessen sin²θ₁₃ = 0,02248** (NuFIT 6.1, E −0,026, k525 `S13_PIN`) als Pin; Ebenenwahl „K₂ allein“ (Setzung) | JUNO |
| 9 | Full-s12 | sin²θ₁₂ = 0,30405 | full-model: Rahmen/Kopien hergeleitet; Setzungen (s. u.); nicht blind, nur gegen Daten nach v5.7.0 | Z3 (−0,102), Z4 (−0,063), B4 (a₀: −0,041), S4 (SÂ = +1), S3, S11 | m_e, m_μ, m_τ gemessen (+0,039/−0,035); Register-gesetzt: Ebene G_anti (H246), Wörterbuch Kopie↔gegenüberliegende Kante (H263), Kopie = Generation (H264/H265), Knoten-Kopie-Regel (H255), δ_e > 0 (H245), Ein-Feld-Form; (E) Δm²21, Δm²31 (Register, k525 nicht) | JUNO; „+0,07σ heute“ nicht Test |
| 10 | H42-s23 | sin²θ₂₃ ≤ 0,54 | H42/H46: Schranke und Fenster aus r55 mit Maske r57; TM2-Lesart, Maske W_l, Formen S/K gesetzt; Schranke nach Auswertung bemerkt | — (Z1 nur falls ε hier eingeht: **unklar**, `dependencies["H42/H46"]` führt H42 und H46 gemeinsam; Vorab_Notiz H42 nennt ε nicht) | gemessen: Datenfenster r57 (θ₁₂ im JUNO-2σ-, θ₁₃ im NuFIT-3σ-Bereich, `Vorab_Notiz_H42…md` Z. 3–5); TM2-Lesart, Maske W_l = diag(0,0,−3), Formen S/K | NuFIT 6.0 (0,561/0,470), DUNE, Hyper-K |
| 11 | H46-s23 | sin²θ₂₃ ∈ [0,49; 0,50] | H42/H46 | Z1 (ε = artanh β_sym = 0,6174) | wie 10; CT-004; Lesart ε = η (nicht blind gewählt) | wie 10 |
| 12 | H176-s23 | 0,4954 | H176 | wie 7 (Z6 −0,004; S3, S11) | x_H176 (E −0,014); m_e, m_μ | — |
| 13 | H207-s23 | 0,49445 | H207: Werte mit Stärke tan φ hergeleitet; Ein-Feld-Form und „Zusatzterm S+d erlaubt, nicht hergeleitet“ gesetzt; teils nicht blind | Z3 (−0,017); Z6 (−0,004, Verhältnis); S3, S11 | m_e, m_μ gemessen | — |
| 14 | Full-s23 | 0,49449 | full-model | Z3 (−0,017), Z4 (−0,013), B4 (+0,003), S4, S3, S11, Z6 (Verhältnis) | wie 9 | „+1,44σ heute“ |
| 15 | H176-s13 | 0,0223 (Band 0,0218–0,0228) | H176 | Z6 (+0,166); S3, S11 | x_H176 (E +1,097); m_e, m_μ | — |
| 16 | H207-s13 | 0,02164 | H207 | Z3 (+1,131), Z6 (+0,207), S3, S11 | m_e (+0,020), m_μ (−0,226) | — |
| 17 | Full-s13 | 0,02180 (Vorhersage, „nicht mehr Eingabe des Strangs“) | full-model | Z3 (+1,141; total über K +23,7), Z4 (+0,424), B4 (−0,083), S4 (flip: θ₁₃ −22σ), S11 (flip s_b: −25σ), S3, Z6 | wie 9 | „−1,22σ heute“ |
| 18 | H176-delta | |sin δ| = 0,977 (±77,7°) | H176 | Z6 (−0,010); S3, S11 | x_H176 (−0,022); m_e, m_μ | — |
| 19 | H125-sign-delta | sin δ < 0; zusammen mit H176 ≈ 258° (257,71° Ein-Feld-Fit k373) | H125: relatives Vorzeichen Lepton/Quark hergeleitet (Stufe A, exakt); **Setzung „S1 (H125)“**; Vorzeichen J_CKM gemessen; Stufe A nicht blind | (früherer Seed-S9, gestrichen SL:43) | **Vorzeichen J_CKM > 0 (Quarkseite, gemessen)**; Setzung S1 (H125); für „≈ 258°“ zusätzlich x_H176 | DUNE, Hyper-K |
| 20 | Full-delta | |δ_CP| = 101,5°; mit H125 ≈ 258,5° (Spiegel −101,51°) | full-model; Vorzeichen offen | Z3 (+0,054), Z4 (+0,087), B4 (+0,094), S4, S11, Z6 (Verhältnis); (Vorzeichen laut `model_state[18]` unter S6, S8, B4, aber `not_registered[9]`) | wie 9; für 258,5°: Setzung S1 (H125) + J_CKM-Vorzeichen | DUNE, Hyper-K |
| 21 | H96-Omega-m | Ω_m = β_sym² = 0,30185 | H96: β² hergeleitet; Identifikation Ω_M = β², „Epoche heute“, CT-004 gesetzt; keine Messeingabe | Z1 (E +2,000) (über S2) | Identifikation Ω_M = β² (gesetzt, kein Seed-Eintrag, SL:7 nennt nur „gilt für … Ω_m“); CT-004 | DESI DR2, Planck 2018 (`known_data`) |
| 22 | H112-equality | sin²θ₁₂ cos²θ₁₃ − Ω_m = 0 | H112: Identität aus H9 und H96, „unabhängig vom Wert der Zählregel“ | (Z1 kürzt sich heraus) | beide Identifikationen von H9 und H96 (gesetzt); θ₁₃ kürzt sich | Messung von θ₁₂, θ₁₃, Ω_m |
| 23 | H15-mW | m_W = 80,3615 ± 0,0018 GeV | H15: m_W = m_Z γ_L/√(1+γ_L²) hergeleitet unter Relation cot θ_W = γ_L (gesetzt, post hoc); γ_BI aus Zählgleichung; CT-004 | Z1 (E +0,297) (über S2) | **m_Z = 91,1880 ± 0,0020 GeV gemessen** (E +1,000; 22 ppm); Relation cot θ_W = γ_L; CT-004 | m_W-Weltmittel. Rückwärts: Z1 „rückwärts aus m_W +0,13σ“ (SL:15) |
| 24 | H102-mtau | m_τ = 1777,134 MeV | H102: m_τ aus Φ_e = π/4 − γ_M/2; Relation, γ_M, CT-001, CT-002 gesetzt; in Scan (154 Versuche) post hoc gefunden; heute +2,3σ | Z1 (E +0,425, über γ_M = γ_L·ln2/(π√3)) | **m_e (−0,057), m_μ (+1,057) gemessen** (m_μ als Skala); Konstante ln2/(π√3) (in Z1-Wortlaut SL:15 als γ_T enthalten); Relation Φ_e = π/4 − γ_M/2; CT-001, CT-002; K nicht benutzt (E = 0) | gemessenes m_τ (PDG), Belle II, BESIII |
| 25 | H227-mtau-koide | m_τ = 1776,969 MeV | Koide-H227: m_τ aus m_e, m_μ bei K = 2/3; nicht blind (+0,43σ) | Z2 (E +6,646) (S1 über K) | m_e (+0,088), m_μ (+0,912) gemessen | gemessenes m_τ |
| 26 | H105-area-steps | ΔA = 4 ln2 ℓ_P², ω_n = n·ln2/(2π)·κ + mΩ_H | H105: Linien/Schritte unter Querungslesart hergeleitet; Setzung V1 (jede Horizontquerung ein T-Quant) | — (S2 **unklar**: Vorab_Notiz H105 sagt α = 4 ln2 folgt aus jeder Zählung nur mit j = ½, ABCK; S2 zählt alle Spins) | Setzung V1 (kein Seed-Eintrag); keine Messeingabe | LVK, LISA |

---------------------------------------------------------------------------------------------------

## Tabelle B: Eingabe × Seed-Liste × Zeilenzahl × Register-Klasse

Zählung nach k525-Code (E mit |E| > 0 oder dem Register-Eintrag „set/measured“); unsichere Zeilen in Klammern. „Register-Klasse“ = `model_state[i].class/kind`.

| Eingabe | in Seed-Liste? | Zeilen (Anzahl; Nr.) | Register nennt sie |
|---|---|---|---|
| β_sym (Z1) | ja, SL:15 | 6 (6, 11, 21, 23, 24; 22 kürzt sich) + (10 unklar) | „set“, kind „computed from the postulate“ (`model_state[1]`); in `dependencies` „derived“ bzw. „set“ |
| K = 2/3 (Z2) | ja, SL:16 (S1 SL:35 steht dahinter) | direkt 6 (1–5, 25) + Ordnung 0 qualitativ; nur über φ in 8, 9, 13, 14, 16, 17, 20 (Z3 ist numerisch Funktion von K und m_e/m_μ); in H176-Zeilen formal gesetzt, E = 0 | „set“, postulate (`model_state[2]`) |
| φ (Z3) | ja, SL:17 („reine Messzahl“) | 11 (1–4, 8, 9, 13, 14, 16, 17, 20) + 0; nicht in H176-Zeilen (dort x_H176) | „measured“ (`model_state[4]`, measured_keys `phi`) |
| λ = 2/3 (Z4) | ja, SL:18 | 4 (9, 14, 17, 20) | „set“ (`model_state[13]`, „share 2/3“) |
| a₀ = 30° / B4 | ja, SL:29 (früher Z5, SL:19) | 4 (9, 14, 17, 20) | „set“ (`model_state[14]` S-Â-Zeile, Wörterbuch `[11]`, Kopie = Generation `[12]`) |
| m_τ (Z6) | ja, SL:20 („Skala“) | 12 (5 A, 7, 8, 9, 12–18, 20), aber nur als Verhältnis; in 24, 25 ist m_τ Ausgabe | „measured“ (`model_state[8]` pole masses) |
| Δm²31 (Z7) | ja, SL:21 | 4 (1–4) (+ (E) in Full-Zeilen 9, 14, 17, 20 laut Register, k525 nein) | „measured“ |
| m_e, m_μ einzeln | **nicht geführt** (Z3 ist äquivalent zu m_e/m_μ bei K = 2/3; Z6 nur m_τ) | m_e, m_μ: 14 (5 A, 7–9, 12–18, 20, 24, 25); in 24 und 25 sind sie die Skala | „measured“ (`dependencies["H102"]`, `["Koide-H227"]`: `m_e`, `m_mu`) |
| m_Z | **nicht geführt** | 1 (23) (+ 5 B/C) | „measured“ (`dependencies["H15"]`) |
| sin²θ₁₃ gemessen (0,02215 / 0,0220 / 0,02248) | **nicht geführt** | 4 (3, 4, 6, 8 nur Variante gepinnt) (+ 10, 11 als Fenster, 5 C Winkel 8,62°) | „measured“ (`theta13`, `mixing_data`) |
| sin²θ₁₂ gemessen (0,307) | nicht geführt | 2 (3, 4) (+ 10, 11 Fenster) | „measured“ (`mixing_data`, `r57_window_data`) |
| x_H176 = 0,04478 | nicht geführt (SL:43 nennt H176/k373 als „abgelöster Fit-Kandidat“, S9 gestrichen) | 4 (7, 12, 15, 18) (+ 19 „≈ 258°“) | „set“, kind „angepasst“ (`dependencies["H176"].set`) |
| Vorzeichen J_CKM (S1 aus H125) | **nicht geführt** (S9 gestrichen, „Brückenaussage“, SL:43) | 2 (19, 20 nur für 258,5°) | „measured“ (`sign_J_CKM`) + „set“ S1 |
| NuFIT-6.1-PMNS, α(m_τ), MS-bar-Yukawas bei M_Z (H100 B, C) | nicht geführt | 1 (5; nur Kandidaten B, C) | „measured“ (`nufit_6_1`), „B, C chosen after NuFIT 6.1“ |
| Δm²21 | nicht geführt | Register: 8 (7, 9, 12, 14, 15, 17, 18, 20); k525-Code: 0 | „measured“ (`dm2_21`) — Lesart unklar |
| Datenfenster r57 (θ₁₂, θ₁₃ Bereiche), TM2, Maske W_l, Formen S/K | nicht geführt | 2 (10, 11) | „measured“ (`r57_window_data`) / „set“ |
| Brannen-Form, H99-Zuordnung Re/Im | nicht als Eintrag (S3 SL:37 deckt die Baumwinkel π/6, π/12; Wörterbuch-Teil unklar) | ca. 17 (0–5, 7–9, 12–18, 20) | „set“ (`model_state[3]`) |
| N̂ reell / s_b = +1 (S11) | ja, SL:45 | ~15 (0–4, 7–9, 12–18, 20) | „set“ (`model_state[5]`) |
| Bäume π/6, π/12 (S3) | ja, SL:37 | ~17 (wie oben + 5) | „set“ |
| S4 (SÂ) | ja, SL:38 | 4 (9, 14, 17, 20) | „set“ (`model_state[14]`) |
| S2 (Zählregel) | ja, SL:36 | 6 über Z1 (nicht unabhängig von Z1) | „set“, postulate (`model_state[0]`) |
| S1 (Frame-Gleichberechtigung) | ja, SL:35 | nur über Z2 (siehe dort) | „set“, postulate (`model_state[2]`) |
| S6, S8 | ja, SL:40, SL:42 | 0 direkt; nur im Satz zum Vorzeichen von δ (`model_state[18]`, `not_registered[9]`), Zeile 20 | „derived (under S6, S8, B4)“ |
| S10 | ja, SL:44 | 0 | nur Beschreibungstext (`model_state[0]`) |
| Ebene G_anti (H246), Knoten-Kopie-Regel (H255), δ_e > 0 (H245), Ein-Feld-Form | B1 gestrichen SL:27 („folgt aus Z5, Z4, S3“); H255, δ_e > 0, Ein-Feld-Form **nicht als Eintrag** (H245 nur im S11-Text SL:45) | Full-Zeilen 9, 14, 17, 20 (Ebene, H255, H245); Ein-Feld-Form 7, 12, 13, 15, 16, 18, 8, 9… | „set“ (`dependencies["full-model"].set`) |
| Identifikationen/Relationen H96 (Ω = β²), H15 (cot θ_W = γ_L), H102 (Φ_e-Relation), H9 (|U_e2|² = β²); CT-001, CT-002, CT-004; V1 | **nicht geführt** | 21 / 23 / 24 / 6 / 11, 21, 23, 24 / 26 | „set“, `model_state[19]` placeholders/settings |

---------------------------------------------------------------------------------------------------

## Liste C

**C1. Seed-Einträge, die keine Registerzeile benutzt**
- S10 (SL:44): in keiner Abhängigkeitszeile; kommt nur im Beschreibungstext vor (`model_state[0]` „with current conservation S10 compatible only at m = 0 (H415)“, `model_state[2]` HC-Projektor).
- S6 (SL:40) und S8 (SL:42): keine Zeile nennt sie als Eingabe; sie stehen nur in der Aussage zum Vorzeichen von δ_CP im vollen Modell (`model_state[18]`, nicht registriert, `not_registered[9]`). Zeile 20 führt das Vorzeichen als „not fixed by the model“ (JSON `entries[20].prediction.text`). Zuordnung S6/S8 → Zeile 20: unklar.
- S1 (SL:35) und S2 (SL:36) treten nur vermittelt auf: S1 über Z2 (K = 2/3, `model_state[2]`), S2 über Z1 (`model_state[0]`, `[1]`). Beide ohne eigene Zeile.
- Z5 (SL:19) ist nach B4 verschoben; B1, B2, S5, S7, S9 gestrichen (kein Eintrag mehr).

**C2. Zeilen, deren Abhängigkeit mehrerer Einträge nur über eine feste Kombination läuft**
- H9 und H96 (6, 21): nur β² = (γ_L−1)/(γ_L+1), also Z1 nur über das Quadrat (H9 zusätzlich /cos²θ₁₃).
- H15 (23): nur über γ_L = (1+β²)/(1−β²) → m_W = m_Z·γ_L/√(1+γ_L²).
- H102 (24): nur über γ_M = γ_L·ln2/(π√3) (Z1 × Konstante) → 3θ_e = π/4 − γ_M/2; m_e, m_μ nur als m_e/m_μ (Phase) und m_μ (Skala).
- H112 (22): Identität, hängt von keiner Eingabe ab (k525 „Zeilen ohne stetige Abhängigkeit“).
- H227 (1–4): nur über (K, φ) im Brannen-Winkel δ_ν = π/6 − φ (S3, S11) und w = √(6K−2); Skala √(Δm²31/(q₃²−q₁²)); alle m_i ∝ √Δm²31 (E = 0,500 exakt).
- Mischzeilen (7–9, 12–18, 20): nur Massenverhältnisse (Σ E(m_e,m_μ,m_τ) = 0). Z6 wirkt also nicht als Skala, sondern als m_τ/m_μ- und m_τ/m_e-Information (zusammen mit m_e/m_μ ≈ φ). K wirkt auf die Mischung bei festem φ gar nicht (k525-Notiz „Neu bemerkt“, `Abhaengigkeiten_Modellgroessen.md` Abschn. 2: N̂−1 homogen vom Grad 1 in w), nur über φ(K, m_e/m_μ) (φ-Elastizität nach K +20,76).
- Volles Modell (9, 14, 17, 20): k525_modell.py Z. 139–147: κ = λ·6·√(2/3)·sin(φ/2), Richtung a = −a₀ + edge·φ/2, P = s·κ·(cos a·E₁ + sin a·E₂): Z4 und φ gehen nur über das Produkt λ·sin(φ/2) in die Stärke ein, B4 (a₀) nur zusammen mit φ in a, das Vorzeichen S4 (s = Â) nur als Faktor vor κ. φ geht zusätzlich in die Neutrinophase π/6 − φ ein (separate Rolle).
- H100 A (5): nur über K (ρ² = (3K−1)/2), θ_e (aus drei Massenverhältnissen) und den festen Versatz π/12.
- Koide-τ (25): m_τ = m_μ·g(K, m_e/m_μ), homogen vom Grad 1 in (m_e, m_μ).
- Redundanz: φ (Z3) = φ(K, m_e/m_μ) numerisch; Koide-τ, H102 benutzen m_e, m_μ, die Mischzeilen φ und die Massen daneben. Ob die Seed-Liste m_e/m_μ nur einmal (als φ) zählt, ist aus SL:17 („reine Messzahl“) nicht ausdrücklich zu lesen (unklar).

---------------------------------------------------------------------------------------------------

## Liste D

**D1. Laut Kopf der Seed-Liste ausdrücklich nicht enthalten (SL:7)**: „Die Liste gilt für Leptonen, Bosonmassen und Ω_m; Quarks sind nicht enthalten (vier freie Kopplungen, H192–H204).“ Λ, Higgs, Gravitation o. Ä. werden in SL:1–46 nicht genannt (weder ein- noch ausgeschlossen). Das Register führt Λ nur als „no value for Lambda, OP5 open“ (`not_registered[13]`) und die Koide-Quarkwerte H333 als „not registered“ (`not_registered[5]`).

**D2. Im Register als Eingabe gefunden, in SL:1–46 nicht als Eintrag** (Fundstellen oben):
1. m_e, m_μ einzeln (Zeilen 5 A, 7–9, 12–18, 20, 24, 25).
2. m_Z (23).
3. gemessene Mischungsdaten sin²θ₁₂ = 0,307, sin²θ₁₃ = 0,0220 / 0,02215 / 0,02248 (3, 4, 6, 8) und Datenfenster r57 (10, 11).
4. x_H176 = 0,04478 (angepasst; 7, 12, 15, 18, 19).
5. Vorzeichen J_CKM > 0 und Setzung „S1 (H125)“ (19, 20; früher S9, gestrichen).
6. H100 B/C: MS-bar-Yukawas, α(m_τ), NuFIT-6.1-PMNS (5).
7. Δm²21 (Register-„measured“ in 9, 14, 17, 20, 7, 12, 15, 18; k525 benutzt es nicht).
8. Relationen/Identifikationen: Ω_M = β² (H96), cot θ_W = γ_L (H15), Φ_e = π/4 − γ_M/2 (H102), |U_e2|² = β² (H9); Platzhalter CT-001, CT-002, CT-004; V1 (H105).
9. Brannen-Form und H99-Zuordnung (`dependencies["H227"].set`, `["H99/H100"].set`): S3 (SL:37) deckt die Baumwinkel, die Zuordnung Re = Neutrinos selbst ist als Eintrag nicht ausgewiesen (unklar).
10. Full-model-Setzungen: Ebene G_anti (B1 gestrichen als folgend), Knoten-Kopie-Regel H255 (nur Stichwort „Knotenkopie“ SL:27 in anderem Zusammenhang), δ_e > 0 (H245), Ein-Feld-Form; „TM2-Lesart, Maske W_l, Formen S/K“ (H42/H46); „K₂ allein“ (8); „Zusatzterm S+d“ (13); „sign reading for 3.49 meV“ (4).
11. Konstanten ohne eigenen Eintrag: ln2/(π√3) (im Wortlaut von Z1 SL:15 enthalten), Gewicht √2 (= K), ABCK-Zählung (H105).

---------------------------------------------------------------------------------------------------

## Abschnitt 5: Elastizitäten (k525_elastizitaeten.py)

Lauffähig: `free -g` 15 GB gesamt, 15 frei; Skript in temporärer Kopie mit `python3 -I` ausgeführt (nichts im Repo geschrieben; Kopie gelöscht), Ausgabe Zeile für Zeile identisch mit der gespeicherten `notes/research/abhaengigkeiten_modellgroessen_k525/k525_out.txt` (195 Zeilen, 25 Zahlenzeilen; Kontrolle gegen Register in gedruckter Rundung stimmt). k525 rechnet 25 Zahlenzeilen (ohne Ordnung, H42/H46, H125, H105, H112 und die Kandidaten B, C von H100; Σm_ν, m₁–m₃, m_β, m_ββ min/max einzeln). Partielle Elastizität ∂ln y/∂ln p, |E| > 0,01 (Spalten: beta, K, phi, me, mmu, mtau, dm31, f12 = sin²θ₁₂-Daten, f13 = sin²θ₁₃-Daten, mZ, lam, a0, xH176):

| Zeile | nichttriviale Elastizitäten |
|---|---|
| H227 Σm_ν | K −0,111; φ −0,023; Δm²31 +0,500 |
| H227 m₁ | K +11,103; φ −0,328; Δm²31 +0,500 |
| H227 m₂ | K −1,230; φ −0,142; Δm²31 +0,500 |
| H227 m₃ | Δm²31 +0,500 |
| H227 m_β | K −0,350; φ −0,042; Δm²31 +0,500; f12 +0,148; f13 +0,348 |
| H227 m_ββ min | K −4,749; φ −0,226; Δm²31 +0,500; f12 +2,146; f13 −0,900 |
| H227 m_ββ max | K −0,100; φ −0,115; Δm²31 +0,500; f12 +0,632; f13 +0,259 |
| H100 R (A) | K −2,505; m_e −0,050; m_μ +0,932; m_τ −0,883 |
| H9 sin²θ₁₂ | β +2,000; f13 +0,023 |
| H176 sin²θ₁₂ | m_μ +0,041; m_τ −0,037; x −0,107 |
| H176 sin²θ₂₃ | x −0,014 |
| H176 sin²θ₁₃ | m_e +0,017; m_μ −0,183; m_τ +0,166; x +1,097 |
| H176 \|sin δ\| | m_μ +0,011; x −0,022 |
| K2-min s12 (gepinnt) | φ −0,017; f13 −0,026 |
| K2-min s12 (tan φ) | φ −0,045 |
| H207 sin²θ₂₃ | φ −0,017 |
| H207 sin²θ₁₃ | φ +1,131; m_e +0,020; m_μ −0,226; m_τ +0,207 |
| Voll sin²θ₁₂ | φ −0,102; m_μ +0,039; m_τ −0,035; λ −0,063; a₀ −0,041 |
| Voll sin²θ₂₃ | φ −0,017; λ −0,013 |
| Voll sin²θ₁₃ | φ +1,141; m_e +0,021; m_μ −0,228; m_τ +0,208; λ +0,424; a₀ −0,083 |
| Voll δ_CP | φ +0,054; m_μ −0,023; m_τ +0,020; λ +0,087; a₀ +0,094 |
| H96 Ω_m | β +2,000 |
| H15 m_W | β +0,297; m_Z +1,000 |
| H102 m_τ | β +0,425; m_e −0,057; m_μ +1,057 |
| Koide m_τ | K +6,646; m_e +0,088; m_μ +0,912 |

Totale Elastizitäten (φ läuft mit, `k525_out.txt` Abschn. 3): ∂ln φ/∂ln K = +20,76, ∂ln φ/∂ln m_e = +0,450, ∂ln φ/∂ln m_μ = −0,450. Damit z. B. Voll sin²θ₁₃: K +23,7; m_e +0,535; m_μ −0,742; Voll sin²θ₁₂: K −2,107; m_ββ min: K −9,44; m₁: K +4,29.

Diskrete Schalter (k525_out.txt Abschn. 5, `Abhaengigkeiten_Modellgroessen.md` Abschn. 4): SÂ umgeklappt θ₁₃ 0,0218 → 0,0101 (−22σ), θ₁₂ 0,34434 (+6,4σ); s_b = −1: θ₁₃ → 0,0083 (−25σ); Z01 → Z11 nur schwach (θ₁₂ 0,3050, θ₁₃ 0,0219).

Grenzen: k525 hat Registerstand v5.7.0 und Wolfram-Gegenprobe in 4.–6. Stelle; H100 B/C, H42/H46, Ordnung, H125, H105 sind dort nicht gerechnet; Δm²21 und Δm²31 gehen in k525 nicht in die Mischungsrechnung ein, das Register führt sie dort aber als gemessene Eingaben (Lesart unklar).

Neue, möglicherweise merkenswerte Beobachtungen (aus dieser Lektüre, nicht aus Memory): (1) φ ist numerisch Funktion von (K, m_e/m_μ) (Rechenkontrolle: 0,039577340701 vs. Register 0,0395773407). (2) Z6 wirkt in allen Zeilen, in denen m_τ Eingabe ist, nur als Verhältnis; als Skala wirkt in der Lepton-Sparte m_μ/m_e (Zeilen 24, 25), wo m_τ Ausgabe ist. (3) Namenskollision S1 (Seed) / S1 (H125).
