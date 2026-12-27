# Vorab-Notiz H671: Liefert die Kaskadendynamik (r28.2(c)-Attraktor) β_sym an einem ausgezeichneten Winkel?

**Stand:** 27.12.2026, vor der Rechnung festgelegt. **Teilweise blind** — Autor „Kandidat 2“ (Kaskaden-Attraktor → β_sym, die globale OP1-Frage aus v5-r184). Beim Festlegen der Readouts fiel nachträglich die Näherung artanh(½) = 0,5493061 vs β_sym = 0,5494056 (Δ = 9,9e-5) auf; deshalb wird R6 (β = artanh b) mitgeführt, die Schranke bleibt 5e-8 und wird **nicht** gelockert. r28.2(c)/r23.4(a)-Werte, Register-Werte und die H668-Readouts lagen im Bestand vor (nicht blind für die Eingabewerte).

## Vorwissen geprüft

- `notes/research/cascade_endpoint_2026_11_16/README.md` und `sources/research/parts/v4100-post-release-layers.tex` r23.4(a): Attractor des offenen Systems mit Tachyon-Reservoir |b|∞ = sin²θ/(1 − cos²θ·cos 2α); bei α = π/6: 0,0006 (θ=1°), 0,40 (30°), 0,86 (60°), 1,0000 (89,9°); am Hopf-Punkt sin²θ = 1/3 folgt |b|∞ = ½ = (1−x)/(1+x).
- Frame-Werkzeug-Matrix: neue Zeile „Kaskaden-Attraktor“ (Status offen) in `notes/anleitungen/frame-werkzeug-matrix.md` + JSON; verwandt: Zeile „Feldenergie, E/B-Anteile“ (2.3, belegt: in M ist |B|/|E| = β_sym) und „Zählregeln“ (2.2, belegt; Z1 bleibt Setzung).
- Register v5.16.0 (`qam/recipes/data/register_v5_16_0.json`): Z1 β_sym = 0,5494056 (7 Stellen, Rundung ±5e-8); γ_L = 1,8646996 (H668 full 1,86469976460937); η = artanh β_sym = 0,6175295; 27 entries für die Zufallskontrolle.
- v5-r184 (H669): OP1 lokal geschlossen im erklärten Rahmen; **global offen = Herleitung von β_sym aus der Kaskadendynamik** — genau diese Frage.

## Aufbau

- Attractor bei festem α = π/6 (wie r23.4(a)): b∞(θ) = sin²θ/(1 − ½cos²θ) = 2u/(1+u), u = sin²θ ∈ (0,1).
- Ausgezeichnete Winkel: θ_Hopf = arcsin(1/√3) (sin²θ = 1/3), θ = π/6, θ = π/12 (Baumwinkel S3).
- Readouts (festgelegt): R1 β = b; R2 β = √((1−b)/(1+b)); R3 β = √((γ−1)/(γ+1)) mit γ = 1/√(1−b²); R4 η = artanh(b); R5 γ = (1+b²)/(1−b²) (= cosh 2η); R6 β = artanh(b).
- Ziele: T_β = β_sym = 0,5494056 (Z1), T_γ = γ_L = 1,8646996, T_η = η = 0,6175295; alle mit Rundung ±5e-8.
- Skript `k946_op1_kaskade.py`, Ausgabe `k946_out.txt` + `k946_daten.json`; Gegenprobe `k946b_gegenprobe.py` (unabhängig: math + eigene Bisektion; Wolfram Engine in dieser Umgebung nicht aktiviert, dokumentiert).

## Frame und Versatz

- Werkzeug: Kaskaden-Attraktor r28.2(c)/r23.4(a) — neue Matrix-Zeile (Status **offen**), Heimat-Frame = offenes System zwischen P und R; verwandte belegte Zeile: „Feldenergie, E/B-Anteile“ (2.3): in M gilt |B|/|E| = β_sym.
- Rechen-Frame: der Attractor ist eine Aussage des offenen Systems; die Readouts R1–R6 sind **M-Lesarten** (β = |B|/|E|, η = artanh β, γ_L = cosh 2η sind M-Größen). Vergleich mit β_sym/γ_L/η erst in M.
- Invariant: die geschlossene Form b∞(θ, α). Übersetzt: nichts — die Readouts bilden b∞ direkt auf M-Größen ab. Offene Wahl: α = π/6 festgesetzt (Wahl aus r23.4(a)); θ wird im Test variiert.

## Hypothesen und Kriterien

- **H671a (direkt):** ∃ Readout R ∈ {R1..R6}, ausgezeichnetes θ ∈ {θ_Hopf, π/6, π/12}, Ziel T ∈ {T_β, T_γ, T_η} (passend zum Readout) mit |R(b∞(θ)) − T| ≤ 5e-8. Urteil „trägt“ genau dann, wenn mindestens ein Treffer.
- **H671b (invers):** löse R(b) = T nach b, dann b∞(θ) = b nach θ (Bisektion); Treffer, wenn θ* innerhalb 1e-6 rad eines ausgezeichneten Winkels liegt. (Falls θ* frei wählbar wäre, wäre die Aussage generisch und kein Befund.)
- **Kontrolle K0:** r23.4(a)-Werte reproduziert: b∞ bei θ = 1°, 30°, 60°, 89.9° (α = π/6) = 0,0006 / 0,40 / 0,86 / 1,0000 innerhalb deren Rundung; Hopf-Punkt b∞ = ½ auf 1e-12.
- **Zufallskontrolle K3:** 20 000 θ gleichverteilt in (0, π/2), alle 6 Readouts gegen alle 27 Register-Werte: Treffer mit |Δ| ≤ 1e-6 zählen; Erwartungswert ≈ 6·27·20000·(2e-6)/(π/2) ≈ 4,1; Bericht observed vs. expected.

## Folge, vorab festgelegt

- Trifft H671a oder H671b: die Kaskade liefert β_sym an einem ausgezeichneten Winkel → OP1 global einen Schritt näher; Seed-Liste prüfen, ob Z1/S2 fallen können (nur mit weiterer Herleitung, nicht allein aus H671).
- Trifft nichts: „trägt nicht“ für diese Behauptung — OP1 bleibt global offen (Kaskadendynamik liefert β_sym nicht an ausgezeichnetem Winkel), S2/Z1 bleiben gesetzt, Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.16.0 unverändert. Kein OP wird als geschlossen dargestellt.
