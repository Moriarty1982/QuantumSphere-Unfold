# Vorab-Notiz H721: Kappengröße Ω — Zählwert γ_M oder Kanalwert 6φ? (Entartung Ω ↔ λ prüfen)

**Stand:** 31.12.2026, vor der Rechnung festgelegt. **teilweise nicht blind** – Begründung unter „Vorwissen geprüft“.
Anlass: Autor „mach das mal so“ (31.12.2026) auf den Vorschlag, die Kappengröße Ω = γ_M anzugehen (die Restlücke, die H719 mit OP1 vereint hat).

## Vorwissen geprüft

- **Kern-Notiz 15.11.** (`notes/research/op3_guarded_core_flux_2026_11_15/README.md`): Fall A „removed“ φ_A = π/4 − Ω/2, Fall B „shielded“ φ_B = (π/2 − Ω)·2π/(4π − Ω). **Entartung:** Die Daten (φ = 2/3) legen nur eine Kombination aus Kerngröße Ω und Abfluss-Anteil λ fest; Tabelle λ → nötiges Ω/γ_M: 1 → 0,9997; 0,75 → 1,0274; 0,5 → 1,0563; 0,25 → 1,0866; 0 → 1,1184. Wörtlich: „Ω = γ_M ist der Punkt λ = 1 auf dieser Linie. Wer γ_M herleiten will, muss auch begründen, dass der verdrängte Fluss ganz abfließt. Beides zusammen ist eine einzige Bedingung, keine zwei unabhängigen Treffer.“ „Offen bleibt Ω = γ_M: warum der entfernte Kern auf der Generationskugel gerade den Raumwinkel eines Flächenquants der Zählregel hat.“
- **Entartungsformel (Bestand, `area_between.py`, 15.11.):** φ(Ω, λ) = (π/2 − Ω)·(2π − λ·Ω/2)/(4π − Ω); λ = 1 ist Fall A, λ = 0 ist Fall B.
- **H719 (v5-r233, k994):** Phase_A(Ω) = π/4 − Ω/2 identisch zur H102-Form; Phase_A(γ_Z) = 0,66663168 (Abstand zu 2/3: 3,498·10⁻⁵); Phase_A(6φ) = 3δ_e exakt (Identität π/4 − 3φ = 3(π/12 − φ)); κ = 6φ/γ_Z = 0,9997098769 (2,25σ nach CT-001-σ bzw. 6,89σ nach H633-σ neben 1 rad); Fall B bei z_B = 5474σ ausgeschlossen.
- **CT-001** (`notes/research/counterterms/CT-001_gamma_halbe_einheit_entwurf.md`): γ_M = 0,237533 „aus der Zählregel des Materie-Frames (alle Spins, Gewicht 2)“; Ω_ext = 2ΔΦ = 0,237448 sr gegen γ_M = 0,237533; κ·s = 0,49982 mit 1σ-Band [0,49974; 0,49990] (aus m_τ).
- **H716/H158d:** Kanalwert 6φ = 0,2374640442 (sechsfach definierte Größe aus den PDG-Massen); gemessener Winkel θ_e = φ = 0,0395773407, σ_δ = 7,8·10⁻⁷ (H158d); γ_Z = 0,2375329580 (H633) — numerisch derselbe Zählwert wie γ_M.
- **r28-Topologie** (`notes/research/op3_topology_core_2026_11_16/README.md`): Punkt-1-Regel „Kern = Flächenquant des Beobachter-Frames“ → Ω = γ_M; „die Phase dieser Konfiguration hängt an Ω und an der Verteilung; ein Vergleich von Ω mit γ_M wäre nachträglich und müsste vorab registriert werden. Hier nicht ausgewertet.“ Genau dieser Vergleich ist Gegenstand dieser Runde.
- **Blaupause der Blindheit:** Die Entartungstabelle vom 15.11. zeigt bereits Ω(λ=1) ≈ 0,9997·γ_M für φ = 2/3, und die Identität π/4 − 3φ = 3(π/12 − φ) macht Phase_A(6φ) = Φ_e per Konstruktion wahr. **Richtung und Grobwerte von H721a/H721c sind damit aus bereits gesehenen Daten vorhersagbar (nicht blind).** Neu und nicht tabelliert ist die exakte Lage von λ(Ω = γ_M) gegenüber den nativen Kandidaten (H721b) — dazu gibt es im Bestand keine Rechnung.

## Aufbau

- Entartungsformel φ(Ω, λ) = (π/2 − Ω)·(2π − λ·Ω/2)/(4π − Ω) (Bestand, unverändert übernommen).
- Kandidaten für die Kappengröße: γ_M = 0,237533 (= γ_Z = 0,2375329580, Zählwert) und 6φ = 0,2374640442 (Kanalwert).
- Messgröße: gemessener Fluss Φ_e = π/4 − 3θ_e = 0,6666661413 (H158d) mit σ_Φ = 3·7,8·10⁻⁷ = 2,34·10⁻⁶.
- Native λ-Kandidaten: κ = 6φ/γ_Z = 0,9997098769 (Kanalverhältnis) und 1 − γ_M/(4π) = 0,9810976 (Kernanteil am Gesamtfluss, `area_between.py`: „In A verliert die Kugel genau den Anteil des Kerns am Gesamtfluss“, 1 − φ_A/φ_B = γ_M/(4π) = 0,018902).
- Skript `k996_kappelgroesse.py`, Ausgabe `k996_out.txt`/`k996_daten.json`; Gegenprobe `k996b_gegenprobe.py` (mpmath 50, umgekehrte Traversale, Bisektion statt brentq).

## Frame und Versatz

- Werkzeug „Bargmann-/Berry-Phase der Kern-Konfiguration (Fall A/B, Kern-Notiz 15.11.)“ **fehlt in der Frame-Werkzeug-Matrix** → Zeile wird mit diesem PR ergänzt, Status „offen“. Wahl vorab festgelegt: **Frame M (Materie)**, alle Vergleiche in M. Die Fall-A/B-Formen sind im Bestand als Lesart geführt („Nichts hiervon ist hergeleitet“, Kern-Notiz); Φ_e, Ω_ext, γ_M, 6φ sind M-Größen (Auslesung im Materie-Frame), keine Übersetzung nach R/T nötig und keine durchgeführt. Übersetzung das Urteil ändernd: nicht applicable, weil kein Frame-Wechsel gerechnet wird.
- H158d-Messung θ_e: M-Größe (Auslesung), keine Übersetzung.

## Hypothesen und Kriterien

- **H721a (Kappe bei vollem Abfluss):** Löse φ(Ω, 1) = Φ_e nach Ω (σ_Ω aus σ_Φ via |dφ/dΩ| an der Lösung). **Trägt**, wenn |Ω(λ=1) − 6φ| ≤ 3σ_Ω und |Ω(λ=1) − γ_M| > 3σ_Ω; **widerlegt** sonst. *(nicht blind: aus Tabelle 15.11. und der H719-Identität vorhersagbar.)*
- **H721b (Entartung brechen):** Löse φ(γ_M, λ) = Φ_e nach λ (σ_λ aus σ_Φ via |dφ/dλ|). **Trägt** (Entartung in zwei unabhängige Bedingungen zerlegbar: Ω = γ_M als Flächenquant plus λ als native Größe), wenn |λ(Ω=γ_M) − κ| ≤ 3σ_λ **oder** |λ(Ω=γ_M) − (1 − γ_M/(4π))| ≤ 3σ_λ; **widerlegt** (Entartung bleibt, Kappengröße weiter Setzung), wenn keiner der beiden nativen Kandidaten trifft. *(teilweise blind: λ(Ω=γ_M) ist im Bestand nicht tabelliert.)*
- **H721c (Gegenrichtung):** Löse φ(6φ, λ) = Φ_e nach λ. **Trägt** die Lesart „Kappe = Kanalwert bei vollem Abfluss“, wenn |λ(Ω=6φ) − 1| ≤ 3σ_λ; sonst widerlegt. *(nicht blind: folgt aus der H719-Identität per Konstruktion.)*
- **Kontrolle:** (i) Reproduktion der fünf Tabellen-Stützpunkte vom 15.11. (φ = 2/3) auf ≤ 10⁻⁶; (ii) φ(Ω, 1) gegen die H719-Form π/4 − Ω/2 (max. Abweichung berichten, Schranke 10⁻¹²); (iii) φ(Ω, 0) gegen φ_B = (π/2 − Ω)·2π/(4π − Ω) (Schranke 10⁻¹²); (iv) Gegenprobe k996b mit umgekehrter Traversale und Bisektion.

## Folge, vorab festgelegt

- **Trägt H721a + H721b:** Die r28-Setzung Ω = γ_M bleibt als Flächenquant bestehen, aber mit nativeem Abfluss-Anteil λ statt λ = 1 — die „einzige Bedingung“ der Kern-Notiz zerfällt in zwei unabhängige Treffer; die H102-Spannung (κ neben 1 rad) wäre dann als messbarer Abfluss-Anteil lesbar statt als Kappenfehler.
- **Trägt H721a + H721c, nicht H721b:** Die Kappe ist der Kanalwert 6φ bei vollem Abfluss; die r28-Regel „Kern = Flächenquant des Beobachter-Frames“ müsste auf den Massenkanal zeigen — die Kanalspaltung H700 säße dann in der Kappengröße selbst.
- **Widerlegt H721b (und H721c wie erwartet trivial trägt):** Die Entartung bleibt ungebrochen — die Daten wählen nicht zwischen Ω = γ_M (mit λ ≈ 0,997) und Ω = 6φ (mit λ = 1); die Kappengröße bleibt eine Setzung, und die Runde liefert nur die exakte Quantifizierung der Entartung (Sonden-Charakter).
- **Was in keinem Fall folgt:** keine Herleitung von γ_M oder 6φ selbst; keine Änderung an Register v5.16.0 oder Seed-Liste 6/1/8; H102 bleibt eingefroren; CT-002 bleibt placeholder; OP1–OP5, C5, C6/T2 bleiben offen; kein Guard wird aufgehoben; nichts wird veröffentlicht.

Nächste freie Nummern nach dieser Runde: H722, k997, v5-r236.
