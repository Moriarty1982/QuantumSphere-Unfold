# v5-r235: H721 — Kappengröße Ω (die Entartung Ω ↔ λ exakt vermessen; kein nativer Abfluss-Anteil bricht sie)

Runde v5-r235 des Quantum Sphaera Companion (31.12.2026). Test H721 (k996/k996b), Autor „mach das mal so“.
Vorab-Notiz vor der Rechnung committet und gepusht (efab255d); keine Kriteriumsänderung, kein Nachtrag nötig.

## Befund

**H721: trägt (H721a, H721c — Identitäten), widerlegt (H721b). Gesamt: die Entartung Ω ↔ λ bleibt ungebrochen (Sonden-Befund).** Auf der Entartungslinie des Bestands φ(Ω, λ) = (π/2 − Ω)(2π − λΩ/2)/(4π − Ω) (area_between.py, 15.11., unverändert) gegen den gemessenen Fluss Φ_e = 0,6666661413 (H158d, σ_Φ = 2,34·10⁻⁶):

- **H721a trägt (nicht blind):** Ω(λ=1) = 0,2374640442 sr = 6φ exakt (z = 0; σ_Ω = 4,68·10⁻⁶); γ_M liegt 6,9·10⁻⁵ = **14,73σ** daneben (γ_Z ebenso). Algebraisch: Ω(λ=1) = 2(π/4 − Φ_e) = 6θ_e per Konstruktion.
- **H721b widerlegt (der prüfende Kern):** λ(Ω=γ_M) = 0,997315564048 (σ_λ = 1,82·10⁻⁴); gegen κ = 6φ/γ_Z = 0,9997098769: **13,14σ**; gegen 1 − γ_M/(4π) = 0,9810977: **89,02σ**. Kein nativer Abfluss-Anteil des Bestands bricht die Entartung in zwei unabhängige Bedingungen (Ω = γ_M als Flächenquant plus λ = κ als Kanalverhältnis).
- **H721c trägt (nicht blind):** λ(Ω=6φ) = 1 exakt (|λ−1| = 5,4·10⁻⁵¹) — folgt aus der H719-Identität π/4 − 3φ = 3(π/12 − φ) per Konstruktion.
- **Bericht (kein Kriterium):** Ω_ext = 2ΔΦ = 0,237448 sr (CT-001) liegt 1,6·10⁻⁵ von 6φ gegen 8,5·10⁻⁵ von γ_M — etwa fünfmal näher am Kanalwert.

## Kontrollen

- **Tabellenreplikation:** alle fünf Stützpunkte der Entartungstabelle vom 15.11. (φ = 2/3) reproduziert, max. 4,0·10⁻⁵ (within der 4-stelligen Rundung, Schranke 10⁻⁴); Gegenprobe mit findroot und umgekehrter Traversale identisch.
- **Formidentitäten:** φ(Ω,1) = π/4 − Ω/2 exakt (max. 1,3·10⁻⁵¹ über 101 Stützstellen; algebraisch per Kreuzmultiplizieren bewiesen) — H719-Form und Entartungsformel konsistent; φ(Ω,0) = φ_B exakt (0,0).
- **Gegenprobe k996b:** findroot statt Bisektion, analytische statt numerischer Ableitungen, umgekehrte Traversale; Abgleich k996 ↔ k996b ≤ 4·10⁻⁵⁰; vergleich996.json alle Checks OK.
- **Frame:** kein Frame-Wechsel gerechnet (alle Größen M-Größen, Wahl in der Vorab-Notiz); Matrix-Zeile „Bargmann-/Berry-Phase der Kern-Konfiguration“ mit diesem PR ergänzt (Status offen). Die Übersetzung ändert das Urteil nicht (not applicable).

## Lesart

Die Entartung der Kern-Notiz („Beides zusammen ist eine einzige Bedingung, keine zwei unabhängigen Treffer“) bleibt bestehen. Die Daten wählen nicht zwischen Ω = γ_M mit λ = 0,99732 und Ω = 6φ mit λ = 1; beide Lesarten reproduzieren den gemessenen Fluss exakt, und kein Strukturparameter des Bestands unterscheidet sie. Die r28-Setzung Ω = γ_M („Kern = Flächenquant des Beobachter-Frames“) ist damit weder bestätigt noch widerlegt — sie ist einer von zwei datenverträglichen Punkten auf der Linie. Was die Entartung brechen würde, ist keine Rechnung auf dieser Linie, sondern eine unabhängige Bedingung von außen: eine Herleitung des Abfluss-Anteils aus der Frame-Struktur oder eine topologische Festlegung der Kernpaar-Phase (r28: „Phase des Kernpaars, nur mit Vorab-Notiz“, bis heute nicht ausgewertet). Jede solche künftige Bedingung muss auf der hier vermessenen Linie landen: Ω(λ=1) = 6φ exakt, λ(Ω=γ_M) = 0,997315564048, kein nativer Kandidat dazwischen. Die H102-Spannung (κ neben 1 rad) ist unter keiner Lesart aufgelöst, nur umparametrisiert. Die Angriffsfläche von #10/#131 nach H721: d3-Reste (Fallwahl-Grund, CT-002-Kopplung; die Kappengröße ist jetzt als Entartungsproblem quantifiziert), Realisierungswahl (H718, Lesart), der gemessene Versatz x selbst.

## Ordner

- `notes/research/op1_kappelgroesse_h721/`: Vorab (efab255d), Ergebnis (Blindheits-Kopf: partial), k996/k996b, k996_out.txt, k996_daten.json, k996b_out.txt, vergleich996.json.
- `rounds/v5_r235_round.tex`: die Tex-Runde (Label `sec:v5-r235-kappelgroesse`).
- QAM-Receipt für H721: **nachgereicht am 31.12.2026** (Status continue; QAM-Akte, MML-Anfrage und Quittung unter `../op1_kappelgroesse_h721/qam/`; compare-Spec `vergleich996_qam.json` im Testordner, 8 Vergleiche, alle agree).

## Guard

Seed-Liste 6/1/8 unverändert; Register v5.16.0 unverändert (Audit liest nur); OP1–OP5, C5, C6/T2 bleiben offen; kein OP wird als geschlossen dargestellt; H102 bleibt eingefroren; CT-002 bleibt placeholder; nichts veröffentlicht; keine neue Λ-Rechnung (OP5-Sperre).

Nächste freie Nummern: H722, k997, v5-r236.
