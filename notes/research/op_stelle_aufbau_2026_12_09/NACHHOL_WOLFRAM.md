# Nachhol-Liste: Wolfram-Gegenproben zu k771–k797

**Status 10.12.2026 (spät): vollständig.** Die Wolfram-Querverifikation der
k80x/k81x-Kette ist mit check5 abgeschlossen: k807-Konstanten (check1 6/6),
B-Anker k809/k810 (check2 2/2), S1-Profil + Ruhekarte (check3 12/12), k811
ε* dreibeinig (check4 6/6, `tools/wolfram-mcp/`) und jetzt k812/k813 —
g_119 = 0.988402570, g_630 = 0.997521, g_1250 = 0.998723, g_5 trunkiert =
0.904131 (check5 10/10, diff ≤ 1.2e-6, meist ≤ 1e-9). Damit ruht gegen die
gesamte Ziel-Routen-Kette keine offene Wolfram-Gegenprobe mehr; die
Parser-Lektionen (~200-Zeichen-Query-Grenze im Sum-Kontext) stehen im
[wolfram-mcp-README](../../../tools/wolfram-mcp/README.md).

**Abgeschlossen am 10.12.2026.** Die nachgeholten Rechnungen liefen mit Wolfram
Language 15.0.1 (MCP-Kernel, Linux x86-64). Der lokale Container ist dafür nicht nötig.
Erfasst sind k771–k797 sowie k775b. Die Gegenproben betreffen die dokumentierten
Formeln und Gitter und enthalten keine physikalischen Messungen.

| Umfang | Wolfram-Ausgaben |
|---|---|
| k771–k775 und k775b | [k771](run/k771_wolfram_out.txt), [k772](run/k772_wolfram_out.txt), [k773](run/k773_wolfram_out.txt), [k774](run/k774_wolfram_out.txt), [erweiterter k774-Scan](run/k774_wolfram_erweiterter_scan_out.txt), [k775](run/k775_wolfram_out.txt), [k775b](run/k775b_wolfram_out.txt) |
| k776–k789 | [Sammelausgabe](../op1_topologie_pruefung_2026_12_09/run/k776_k789_wolfram_gegenprobe_out.txt), [k784](../op1_topologie_pruefung_2026_12_09/run/k784_wolfram_out.txt) |
| k790–k795 | [Sammelausgabe](../op1_topologie_pruefung_2026_12_09/run/k790_k795_wolfram_gegenprobe_out.txt) |
| k796–k797 | [Sammelausgabe](run/k796_k797_wolfram_out.txt) |

**Korrekturen und Präzisierungen.** In k774 fehlt im ursprünglichen
Parabelschritt der Faktor Δ η = (2,5 − 0,0001)/5000. Die Nullkline und das
Auffinden der Minima auf dem Gitter werden davon nicht berührt. Mit der
korrekten Interpolation liegen die vier vorab gesuchten F2-Minima bei
η ≈ 1,73413 / 1,59734 / 1,43476 / 1,55912 (in der Reihenfolge
c = ½, ⅔, ¾, ln 2). Im erweiterten 80-Punkte-Scan ist der nächste
F2-Treffer η ≈ 1,44330 bei c ≈ 0,74717, der nächste F1-Treffer
η ≈ 1,36629 bei c ≈ 0,46869. Keine dieser Stellen trifft η_target.

k796 bezeichnet Variante b als k771-Minimalkonstruktion, koppelt aber M–T
und T–V. Wolfram reproduziert dafür C_req ≈ 0,07080 / 0,46990 bei ε = ½ / 1.
Die M–T- und M–V-Kopplung von k771 ergibt stattdessen 0,06504 / 0,33483.
Die 13 Ableitungen und die direkte Variante stimmen ebenso überein wie
k797, dessen Konstantenvergleich nur Variante a verwendet.

k793 ergibt 1.419 Ringtreffer einschließlich k=4 (1.418 weitere).
Bei k795 ist die obere Schranke für K_perp im Ausschluss von K=41
≈ 27,73178 und damit kleiner als 41.

**Stand 09.12.2026 (abends):** Für alle Python-Posten dieses Ordners liegen inzwischen unabhängige
Gegenproben auf anderer Code-Basis vor — k775b (sympy/mpmath), k772b (mpmath, `1f63c937`-Folge) und
k771b/k773b/k774b in EINEM reinen-Python-Skript mit handgeschriebenem analytischen Eigenwert-Solver
(2×2 geschlossen, 3×3 trigonometrische Kubik; `k771b_k773b_k774b_gegenprobe.py`, Ausgabe
`run/k771_k773_k774b_out.txt`; alle Kontrollen bestanden, Nullkline-Tabelle exakt, F2-Minima
bestätigt, keine inneren Extremstellen). Zu diesem historischen Stand fehlte ausschließlich die nach AGENTS.md
vorgesehene Wolfram-Gegenprobe selbst: Die Engine konnte am 09.12.2026 nicht aktiviert werden
(Autor-Maschine/Container: IPv6-Problem, Aktivierungsversuche scheiterten; Container gestoppt,
Volume `wolfram-license` bleibt erhalten, Neustart per `docker start wolfram-engine`). Die
Wolfram-Skripte liegen fertig im Repo (siehe unten).

Die Rechnungen des Ordners wurden in Python (numpy/scipy) gerechnet; die vorgesehene unabhängige Gegenprobe in Wolfram Language (AGENTS.md,
„Rechnung und Gegenprobe") konnte am 09.12.2026 nicht laufen, weil auf der Rechnermaschine kein aktivierter Wolfram-Kernel verfügbar war. Als
Ersatz lief k775b in sympy/mpmath — eine unabhängige Zweitimplementierung, aber **nicht** die nach AGENTS.md vorgesehene. Diese Liste hält fest,
was nachgeholt werden muss, sobald die Wolfram Engine aktiviert ist (Container `wolframresearch/wolframengine` ist gezogen; Aktivierung mit
`docker run -it --rm wolframresearch/wolframengine:latest wolframscript -activate`).

## Zu verifizierende Rechnungen

| Nr. | Skript / Ausgabe | Was die Wolfram-Gegenprobe prüfen soll | Wichtigste Zahl |
|---|---|---|---|
| k771 | `k771_gleichgewicht_eta.py`, `run/k771_stdout.txt` | Keine innere Extremstelle von E_int(η) in beiden Varianten (a: direkte Kopplung, b: Vermittler k185) auf dem η-Gitter; Bestätigung, dass E_int streng monoton wächst | 0 Extremstellen in 60 ε × 5001 η |
| k772 | `k772_resonanzstellen.py`, `run/k772_stdout.txt` | Die vier Resonanzwerte (analytisch nachrechenbar, exakt prüfbar) | η = 0,2406 (γ_L = 1,1180), η = 0,4407 (**γ_L = √2 exakt**), m_M = 1,050997 ω_T, m_T = 0,563656 ω_T |
| k773 | `k773_freie_energie.py`, `run/k773_stdout.txt` | Keine inneren Extremstellen der freien Energie in der τ–ε-Wolke (τ ∈ {0,1; 0,3; 1; 3}, ε-Liste) | 0 Extremstellen |
| k774 | `k774_laufende_kopplung.py`, `run/k774_stdout.txt` | Nullkline-Werte ε′_req am Zielwert; Familien-Scan (nur F2/Variante b hat Minima, bei η ≈ 0,97–1,94); c* = 0,7472 | ε′_req(η_target) = 0,7006 / 0,8203 (ε = ½), 1,4276 / 1,6844 (ε = 1) |
| k775 | `k775_besetzte_stelle.py`, `run/k775_stdout.txt` | Kein (ε, N_V)-Paar mit irgendeinem inneren Minimum (N_V ∈ {1,2,3,4,5,6,8,10}) | 0 Minima |
| k775b | `k775b_gegenprobe_monotonie.py`, `run/k775b_out.txt` | Die beiden Monotonien unabhängig bestätigen: (A) min dE_int/dη > 0 im ganzen stabilen Bereich je ε; (B) getrackter V-Zweig überall wachsend | min Steigung +6,8·10⁻⁶ (ε = ½) |
| k776 | `../op1_topologie_pruefung_2026_12_09/k776_monodromie_dualitaet.py`, `run/k776_out.txt` | Fünf Strukturprüfungen in der Wandalgebra exakt nachführen: u² = −AB, Rang 2/1 (P1), Blattvertauschung durch k = σ_x (P2), Ad-Rotation und j↔k-Vertauschung bei θ = π/2 (P3), Achsen-Identifikation σ_z/σ_x (P4), b_S ↦ −b_S, b_C fest (P5) | alle exakt; die (j,k)-Rotation ist der einzige numerisch geprüfte Teil (Stützstellen) |
| k777 | `../op1_topologie_pruefung_2026_12_09/k777_drehsinn_monodromie.py`, `run/k777_out.txt` | P6 exakt (−j = k·j·k, π-Rückkehr = Deck-Bild); P7: β = 2w/(k + τ₀/2π), τ₀ = −2 arctan(3/√2) — Fenster-Scan w ∈ 1…5, k ∈ 2…30 | genau ein Treffer: w = 1, k = 4, β = 0,5494175 |
| k778 | `../op1_topologie_pruefung_2026_12_09/k778_pi_sprung_b_basis.py`, `run/k778_out.txt` | P8–P11 exakt: Monodromie = Austausch CC↔AA ⇒ diag(+1,−1) auf B± (π auf B−); Φ± auf b_S; b_C/p₊ allgemein invariant (σ_x³ = σ_x); ψ = αB+ + βB− ↦ αB+ − βB−, Kohärenz αβ ↦ −αβ, Besetzungen invariant/paarweise vertauscht | alle exakt; Vorab-Annahmen I1 (Blatt = Sektor-Konfiguration) und I2 (Monodromie = Austausch, nicht Einzelblatt-Phase) im Skriptkopf |
| k779 | `../op1_topologie_pruefung_2026_12_09/k779_pi_sprung_interferometrie.py`, `run/k779_out.txt` | qiskit 2.6.2 (exakte Zustandsvektoren, kein Sampling): Interferometer mit Wand-Gate = kontrollierte Monodromie, sechs Vorab-Prognosen V1–V6 (Weg-Routing B+/B−, Nullmodell, π-Blindheit ohne Rekombination, Roh-Basis-Gleichmischung) | alle exakt bestätigt; unabhängige Zweitimplementierung der k778-Algebra + Messvorschrift; optional in Wolfram: Zustandsvektor-Wahrscheinlichkeiten derselben Schaltung nachführen |
| k780 | `../op1_topologie_pruefung_2026_12_09/k780_hopf_band_r_p3.py`, `run/k780_out.txt` | P1 Verschlingungszahl der (1,1)-Kurve = 1 (Torus-Homologie exakt); P2 Maschinenkontrolle (Unknoten → 0, Kleeblatt → 3); P3 Hopf-Link: V + Vᵀ = [2], Smith-Normalform → H₁ = ℤ/2 → L(2,1) = RP³ = SO(3); P4 Unlink → H₁ = ℤ (S² × S¹) | alle exakt über ℤ; Literatur-Fakten aus eigenen Daten nachgerechnet; in Wolfram: Smith-Normalform/`Det[V + Transpose[V]]` nachführen |
| k781 | `../op1_topologie_pruefung_2026_12_09/k781_lift_halbverschiebung.py`, `run/k781_out.txt` | P1 Lift-Kriterium ℤ₂: lk = 1 ungerade → Lichtlinie liftet als EIN Kreis doppelter Länge, Monodromie = Halbverschiebung (nicht Kopienaustausch); P2 Phasenbilanz π/2π = B−-Eigenphase; P3 Blatt-Schließung 2·K·L ≡ 2·τ₀ — Monodromie-π additiv nicht enthalten; P4 π ≢ τ₀ (mod 2π), τ₀ = −2 arctan(3/√2) | alle exakt; in Wolfram: `ArcTan[3/Sqrt[2]]`, mod-2π-Bilanz nachführen |
| k782 | `../op1_topologie_pruefung_2026_12_09/k782_blatt_schliessung_eindeutigkeit.py`, `run/k782_out.txt` | P1 Blatt-Gitter β = 4w/(n + τ₀/π) exakt, Basis-(w,k) = Blatt-(w,2k); P2 Re-Scan w ∈ 1…10, n ∈ 2…120: genau ein Treffer (w=1, n=8) = k581/k777-Wert; P3 Near-Miss (w=8, n=59) β = 0,5490693, 6,86·10⁻⁷ unter der Unterkante; P4 Eindeutigkeit robust | exakt (30 Stellen); in Wolfram: Scan `4 w/(n + tau0/Pi)` über dasselbe Gitter nachführen |
| k783 | `../op1_topologie_pruefung_2026_12_09/k783_kopien_lift.py`, `run/k783_out.txt` | P1 alle sechs (1,1)-Kopien liften einzeln als EIN Kreis (Grad 2, Halbverschiebung) — keine Kopienpaarung; P2 Seifert-Scheibe mit einem K-Schnitt liftet als eine verzweigte Scheibe (Grad 2); P3 Multiplikativität lk(Γᵢ, Γⱼ) = 2·lk = 2 für alle 15 Paare, lk(Γᵢ, K) = 2; P4 k579-Hopf-Kriterium ist Basis-Aussage, liftet nicht | exakt (π₁-Klassen/2ℤ-Kriterium); in Wolfram: Klassen-Parität und Schnittpunktzählung nachführen |

## Wolfram-Fallstricke (aus AGENTS.md und bisherigen Threads)

- `N` vor `Sort` anwenden, sonst sortieren die Wolfram-Wurzeln falsch.
- Eigenwerte der 3×3-Matrizen über `Eigenvalues[N[K]]`; Stabilitätsprüfung wie im Python-Code: kleinster Eigenwert < 0 ⇒ instabil (NaN in der
  Energie, nicht 0 setzen).
- Moden-Tracking (k775, Lesung ii): V-Anteil = Quadrat der dritten Eigenvektorkomponente; Zweig über maximalen V-Anteil zuordnen, dann
  Monotonie des Zweigs prüfen.
- Die Vorab-Listen (ε, τ, m, N_V, c) stehen in den Skriptköpfen und in `README.md` — in Wolfram identisch übernehmen, nicht erweitern.

## Priorität

1. **k775b (A)+(B)** — trägt das Abschlussurteil über die Oszillator-Klasse; wenn die Monotonien in Wolfram fallen, fällt das Urteil.
   *(Zweitimplementierung sympy/mpmath liegt vor: bestanden.)*
2. **k772** — exakt nachrechenbar (Resonanz mit M bei m = ω_T ⇒ γ_L = √2); schnellste vollständige Prüfung.
   *(Zweitimplementierung mpmath liegt vor: bestanden, k772b.)*
3. k771/k773/k775 (Extremstellen-Scans) — reine Numerik, Priorität nach k775b und k772.
   *(k771/k773 liegen als dritte Code-Basis vor: bestanden, k771b/k773b inkl. feingitter-Monotonie. k775-Scans: nur Wolfram offen.)*
4. k774 — nur die Nullkline-Tabelle am Zielwert ist essentiell; der Familien-Scan ist Diagnose.
   *(Dritte Code-Basis liegt vor: bestanden, k774b — Nullkline-Tabelle exakt, F2-Minima bestätigt, kein c legt ein Minimum auf eta_target.)*

## Wolfram-Läufe nach Aktivierung (Skripte liegen fertig im Repo)

Die Aktivierung läuft einmalig (Autor, PowerShell): `docker exec -u wolframengine -it wolfram-engine wolframscript -activate`.
Container `wolfram-engine` ist persistent (Lizenz-Volume `wolfram-license`, Restart-Politik gesetzt; IPv6-Problem der Aktivierung
behoben: `gai.conf` bevorzugt IPv4, da der Container kein IPv6 hat und die DNS AAAA zuerst lieferte).

Danach je Gegenprobe (aus dem Repo-Wurzelverzeichnis, Git Bash; `MSYS_NO_PATHCONV=1` verhindert Pfadverbiegung):

```
MSYS_NO_PATHCONV=1 docker cp "notes/research/op1_topologie_pruefung_2026_12_09/k784_wolfram_gegenprobe.wl" wolfram-engine:/tmp/k784.wl
docker exec wolfram-engine wolframscript -file /tmp/k784.wl > "notes/research/op1_topologie_pruefung_2026_12_09/run/k784_wolfram_out.txt"

MSYS_NO_PATHCONV=1 docker cp "notes/research/op_stelle_aufbau_2026_12_09/k772_wolfram_gegenprobe.wl" wolfram-engine:/tmp/k772.wl
docker exec wolfram-engine wolframscript -file /tmp/k772.wl > "notes/research/op_stelle_aufbau_2026_12_09/run/k772_wolfram_out.txt"

MSYS_NO_PATHCONV=1 docker cp "notes/research/op_stelle_aufbau_2026_12_09/k775b_wolfram_gegenprobe.wl" wolfram-engine:/tmp/k775b.wl
docker exec wolfram-engine wolframscript -file /tmp/k775b.wl > "notes/research/op_stelle_aufbau_2026_12_09/run/k775b_wolfram_out.txt"
```

Die drei Skripte übernehmen die Vorab-Listen identisch aus den Python-Läufen (nicht erweitert) und drucken die
Erwartungsvergleiche mit. Ergebnisse danach hier abhaken und die Out-Dateien mit committen.

## Stand

- [x] k772 — **Zweitimplementierung geliefert (09.12.2026, k772b)**: mpmath 50 Stellen, ohne numpy; alle 6 Kontrollen bestanden
      (`../op_stelle_aufbau_2026_12_09/k772b_gegenprobe.py`, `run/k772b_out.txt`). γ_L = √2 an der M-Resonanz exakt, doppelte Wurzel s = 1 per
      polyroots, m_M = 1,050997, ln 3 nächster Kandidat. Wolfram-Ausgabe siehe oben.
- [x] k784 — **Zweitimplementierung geliefert (09.12.2026, k784b)**: mpmath 50/100 Stellen + Fraction + explizite Schleifen, kein sympy; alle 12
      Kontrollen bestanden (`../op1_topologie_pruefung_2026_12_09/k784b_gegenprobe.py`, `run/k784b_out.txt`). Nebenbefund dokumentiert: sympy `N(,30)`
      rundete die 30. Stelle von β um 1 zu hoch (…769 statt korrekt …768; mpmath dps=100 und sympy N(,60) stimmen überein) — reines Anzeigeartefakt,
      dokumentierte 13 Stellen und der symbolische Anker unberührt. Wolfram-Ausgabe siehe oben.
- [x] k775b am 10.12.2026 mit Wolfram Language 15.0.1 nachgerechnet ([Ausgabe](run/k775b_wolfram_out.txt)).
- [x] k776 in Wolfram nachgerechnet
- [x] k778 in Wolfram nachgerechnet
- [x] k772 am 10.12.2026 mit Wolfram Language 15.0.1 nachgerechnet ([Ausgabe](run/k772_wolfram_out.txt)).
- [x] k771 in Wolfram nachgerechnet
- [x] k773 in Wolfram nachgerechnet
- [x] k774 (Nullkline) in Wolfram nachgerechnet
- [x] k775 in Wolfram nachgerechnet
- [x] k784 am 10.12.2026 mit Wolfram Language 15.0.1 nachgerechnet ([Ausgabe](../op1_topologie_pruefung_2026_12_09/run/k784_wolfram_out.txt)) — Gitter-Abzählung exakt: p = 2π/K = π; Ungleichungskette ½ < ½ ln 3 ⟺ ln 3 > 1 ⟺ 3 > e symbolisch;
  ceiling(2d)/2 = 1 bzw. ceiling(4d)/4 = ¾; Schließungen β = 2r/(k + τ₀/2π) mit k = kleinste ganze Zahl ≤ 1/√2; Anker-Identität 8π/β − 2τ₀ − 16π = 0;
  Fenster-Scans beider Gitter bis r = 5 (erwartet: nur (r = 1, k = 4) in A und B, C leer); Sensitivität β(½) = 0,60967 außerhalb.
- [x] k785 in Wolfram nachgerechnet (09.12.2026, Punkt 103) — Lesart A abgeleitet: Q2 Monodromie d(±π)·j·d(±π)⁻¹ = −j = k·j·k exakt (Matrizen);
  Q3 Gleichung Θ = K·2πr + π ≡ π (mod 2π) nach r lösen (erwartet r = z/2); Q4 Deck-Wirkung {1, k} auf (Blatt, j) aufzählen (kein Träger für B);
  Q5 b_C/p₊-Invarianz unter σ_x; Q6 β(r=1,k=4) auf 30 Stellen (…4768, mpmath-korrekt; sympy N(,30)-Artefakt beachten, k784b C11) und n = 8.
- [x] k786 in Wolfram nachgerechnet (09.12.2026, Punkt 104) — Naht-Klasse abgeleitet: P1 2·cos(2·arctan(3/√2)) = −14/11 exakt (`FullSimplify`);
  P2 Niven-Anwendung (−14/11 ∉ {−2,−1,0,1,2} → a/π irrational) als logische Kette; P3 lineares System J((1,1)) = 1, J((0,1)) = 0 (erwartet α = 1, β = 0);
  P4 Verschub-Gitter r = z/2 − β·τ₀/(4π), r = 1 darauf ⟺ τ₀/π ∈ ℚ — Widerspruch; P6 Anker-Identität 8π/β − 2τ₀ − 16π = 0 exakt, n = 8.
- [x] k787 — **Zweitimplementierung geliefert (09.12.2026, k787b)**: mpmath 50/100 Stellen + handgeschriebene 2×2-Matrixarithmetik + Fraction +
  explizite Schleifen/LCG, kein sympy; alle 11 Kontrollen C0–C10 bestanden
  (`../op1_topologie_pruefung_2026_12_09/k787b_gegenprobe.py`, `run/k787b_out.txt`): P1 Operator-Identität (+sin-Version) numerisch über 206
  deterministische Winkel, Abweichung < 10⁻⁴⁵; Monodromie Ad_d(π)·j = −j und Deck-Bild k·j·k = −j numerisch identisch; Anker-Residuen beider Seiten
  < 10⁻⁴⁰; Blatt-Zeilen beider Seiten n = 8; positive Familie: Fenster-Treffer genau k = 4, konjugierte Familie: kein Treffer in k ∈ −1000…1000,
  zusätzlich exaktes Fraction-Strukturargument (noetiges Intervall [100000/27489, 200000/54907] ⊂ (3,4), also nur k = 3 möglich; nötig wäre
  a/π ∈ [17533/27489, 35279/54907] ≈ [0,6378; 0,6425], ist aber 0,3598 — Abstand 0,278); β⁻ zu 4 Stellen = 0,4587 (k777-Gegensinn-Wert);
  30-Stellen-Rundungen …4768 (β⁺) und …153 (β⁻) konsistent mit k784b C11. Nebenbefund: veraltetes Kopfstück im k787-Dateikopf
  („cos·j − sin·k" statt +sin-Version) als KORREKTUR im k787-Kopf vermerkt — Dokumentationsartefakt, keine Rechenabweichung.
  Wolfram hat P1 symbolisch und das P3-Intervall in der Sammelausgabe geprüft.
- [x] k788 in Wolfram nachgerechnet (09.12.2026, Punkt 106) — Registrierung des Bits (H540): Pfadmodell U_s(f) = e^{i·s·π·f/2}·[cos(s·π·f/2)·I − i·sin(s·π·f/2)·X] exakt; P1 U_s(1) = X für beide s (`FullSimplify`); P2 U_s(½)·B− = e^{i·s·π/2}·B− (Phase ±i) und Nicht-Global-Äquivalenz der Teildurchgangs-Operatoren; P3 V8-Herleitung P(wandfrei) = (1+s)/2 (Teildurchgang f = ½, Eingang B−, π/2-Shunt) bzw. ½ ohne Shunt.
- [x] k789 in Wolfram nachgerechnet (09.12.2026, Punkt 107) — Rückholung der k581-Drehbilanz: P1 exakte Identität 8π/β − 2τ₀ − 16π = 0 ⟺ 4π/β = 8π − 2·arctan(3/√2) (`FullSimplify`, beta = −2π/(a − 4π) in beiden Formen); P2 β⁺ = 2/(4 − a/π) auf 9 Stellen (0.549417509, k581-Zeile) und β⁻ auf 7 Stellen (0.4587386, k581-Variante n=4,+2ψ); P3 rel(β⁺, β_sym = 0.5494056) = +2.17e−05.
- [x] k790 — **Zweitimplementierung geliefert (10.12.2026, k790b)**: mpmath dps 100 (+ dps 200) + Fraction + handgeschriebene Intervall-Logik, kein sympy;
  alle 13 Kontrollen C0–C12 bestanden (`../op1_topologie_pruefung_2026_12_09/k790b_gegenprobe.py`, `run/k790b_out.txt`): C0 Konstanten 25-stellig
  stringgleich; C5 alle sechs K_perp-Intervalle 9-stellig k790-konsistent; C6 Minimalitäts-Filter mit Margins (engste surviving Margin +0.0199 bei (k=3,z=4));
  C7 ganzzahlige Membership {1, 2} mit **bewiesener rationaler Einschließung von c** (Breite exakt 2e−150, Endpunkte monoton in c, alle Margins > 1e−6);
  C8 Scans unabängig codiert: q ≤ 12 genau {1/1, 2/1}, q ≤ 40 genau 16 Überlebende (14 Extra, erste sechs stringgleich k790: 51/37, 40/29, 102/37, 91/33,
  80/29, 153/37); C9 Anker 8π/β − 2τ₀ − 16π = 0 bis 1e−90 (Kette 8π/β = 4π(4+c) = 16π + 2τ₀); C10 β⁺ 30 Stellen …4768 stringgleich;
  C12 k=3-Insel-Stichproben 40/29 → r = 29/40, β = 0.549197 und 51/37 → r = 37/51, β = 0.549568 (beide im Fenster, bestandsfremd).
  Die Wolfram-Gegenprobe steht in der Sammelausgabe k790–k795.
- [x] k790 in Wolfram nachgerechnet (10.12.2026, Punkt 108) — Zerlegung von „Schlauch = Wandregion": P1 Θ = K_perp·2πr + π ≡ π (mod 2π) nach r lösen (erwartet r = z/K_perp); P2 Familien-Identität R(θ) = I + sin θ·J + (1 − cos θ)·J² mit J² = −I, R(θ)R(φ) = R(θ+φ), R(π)·j = −j (Matrizen); P4d Schranke k < (1 − c + √2·w₂·c)/(1 − √2·w₂) = 4,85429 (erwartet 4 < Wert < 5); K_perp-Intervalle I(k,z) = [2z/(w₂(k+c)), 2z/(w₁(k+c))] für (k,z) ∈ {(4,1),(4,2),(3,1),(3,2),(3,3),(3,4)} mit Minimalitäts-Filter (z−1)·r_hi < z·d; ganzzahlige Punkte genau {1, 2}; P5 β(r=1,k=4) auf 30 Stellen (…4768, mpmath-korrekt; sympy N(,30)-Artefakt beachten, k784b C11) und Anker exakt.
- [x] k791 in Wolfram nachgerechnet (10.12.2026, Punkt 109) — Faserphasen-Alternative für die Meridianrate: P1 Holonomie Θ_H = 2π·sin²χ symbolisch (Kappenfluss ∫₀^{2χ}∫₀^{2π} ½·sin θ dφ dθ = π(1−cos 2χ); Euler-1-Normierung ∫_{S²}F = 2π nachintegriert; Normierung ×2: 4π·sin²χ); P2 Θ_H = 2π·β² = 1,896640 rad, Abstände zu 0/π/τ₀ = 1,896640/1,244953/2,125974, gekoppelte Schließung K_perp·r + β² am Ausgang 0,3019 von ℤ entfernt (beide Bestandsraten); P3 exakt [w₁², w₂²] ∩ {0, ¼, ½, ¾, 1} = leer (Fraction); P4 gekoppelte Wurzelform β = (−A+√(A²+4z))/2, A = K_perp(k+c)/2, Scan k = 2…60, z = 1…80, K_perp ∈ {1,2} unter den k790-Filtern leer; Roh-Fenstermitglied (K_perp=2, k=18, z=10, β = 0,549753447104, Margin 2,7·10⁻⁵) an z-/k-Minimalität gescheitert; engster Fehlschlag der Auswahl-Logik (K_perp=1, k=3, z=1): β = 0,538141, 0,0109 unter dem Fenster; P4a Kontrolle (1,4,1)/(2,4,2) mit β 30 Stellen …4768.
- [x] k792 in Wolfram nachgerechnet (10.12.2026, Punkt 110) — Hintergrundphasen-Audit Teil 2 (Längsrichtung + Halbquantisierung): P1 Faser-Holonomie ∮α = 2π symbolisch (α = Im(z̄₁dz₁ + z̄₂dz₂) entlang der Faser (e^{iψ}z₁⁰, e^{iψ}z₂⁰) = dψ; n·α → 2πn ≡ 0) und Meridian direkt ∮_C α = 2π·cos²χ (α|_C = cos²χ dφ, ψ = ψ₀ konstant) ≡ ∓2π sin²χ (mod 2π) — deckungsgleich k791; Annulus-Stokes ∮_C α − ∮_Faser α = −2π sin²χ; P3 Ring-Kopplung K·L + φ ≡ τ₀ → β = 2/(k + c − φ/2π), k-Intervalle [4,49760; 4,50230] (φ = π) und [4,24760; 4,25230] (φ = π/2) — kein ganzzahliges k; P4 Meridian-Scans K_perp·r ± f·sin²χ = z mit f ∈ {½, 1, 2}, β = (−A+√(A²+4fz))/(2f) bzw. (A−√(A²−4fz))/(2f), A = K_perp(k+c)/2, Scan k = 2…60, z = 1…80, K_perp ∈ {1,2} unter den k790-Filtern: alle 6 Varianten leer; Regression f=1: genau ein Roh-Fenstermitglied (K_perp=2, k=18, z=10) tot an z-Minimalität; f=½: (1,18,5), (2,11,6); f=2: (1,20,6), (2,12,7) — alle tot an z-Minimalität; P0 β = 2π/L mit L = π(k+c) exakt, β⁺ 30 Stellen …4768.
- [x] k793 in Wolfram nachgerechnet (10.12.2026, Punkt 111) — Der K-Scan (Ringrate ganzzahlig frei): P0 Irrationalitäts-Lemma c = τ₀/2π ∉ ℚ (cos(2·arctan(3/√2)) = −7/11 exakt; 2cos(τ₀) = −14/11 als 2cos(2πq) algebraisch ganz, als rationale Zahl ganz — Widerspruch); P1 β = K/(k+c) (Ring-Schließung K·L = 2πk + τ₀ mit L = 2π/β aus der Schicht r = βR = 1; Blatt-Zeile n = 2k K-verallgemeinert exakt); P2 K-Scan: für k = 1…2000 das Intervall [w₁(k+c), w₂(k+c)] ∩ ℤ — k = 1, 2, 3 leer ([0.351525, 0.351980], [0.900595, 0.901760], [1.449665, 1.451540]), k = 4 genau {2} ([1.998735, 2.001320], Margins 1.27·10⁻³/1.32·10⁻³), erster Re-Treffer (K, k) = (41, 75) mit β = 0.549302, 1.418 weitere Treffer bis k = 2000 (1.419 einschließlich k = 4); P3 z-Minimalität bei r = 1: K_perp ≤ 2.219 → {1, 2}; P4 K = 2 = die minimale tragfähige ganzzahlige Rate (K = 1 tot), H283 Ganghöhe π = 2π/K folgt mit.
- [x] k794 in Wolfram nachgerechnet (10.12.2026, Punkt 112) — Die Meridian-Windung als verstecktes ℤ-Bit (K_perp ∈ {1,2}): P1 Voll-Loop-Blindheit exakt (alle 6 dokumentierten Relationen enthalten K_perp nur als 2πz ≡ 0 (mod 2π); Kernidentität e^{2πiz} = 1; Monodromie-Konsistenz U_z(1) = diag(1, −1) für beide z; CC/AA-Form = X); P2 Halb-Meridian-Pfadmodell U_z(f) = |B+⟩⟨B+| + e^{i(π+2πz)f}|B−⟩⟨B−| — f = ½: U_1(½) = diag(1, −i) vs. U_2(½) = diag(1, +i), nicht globalphasen-äquivalent (λ = 1 aus der ersten Komponente, −i ≠ +i); P3 Messvorschrift V10 (die Meridian-V8): Teildurchgang f = ½, Eingang B−, π/2-Referenz auf dem wandfreien Arm — P = (1 + (−1)^z)/2 (z = 1: 0, z = 2: 1, 0/1-Entscheidung), ohne Referenz ½ beidseits (betragsblind), V8-Kreuzcheck P = (1+s)/2; qiskit 2.6.2 (exakte Zustandsvektoren) bestätigt; P4 H540 (s) und z als Geschwister-Bits; H542 am Rundenende auf Nutzer-Entscheidung registriert (`../v5_r58_h542_registrierung/README.md`).
- [x] k795 in Wolfram nachgerechnet (10.12.2026, Punkt 113) — Das Exoten-Audit: Ring- × Blatt-Schließung gekoppelt: P0 Kontrollen (β⁺ …4768, τ₀/π = 2c, k793-Reproduktion, k782-Reproduktion (1, 8), Near-Miss (8, 59) mit 6,86·10⁻⁷ unter der Kante); P1 Identität w = K·r/2 exakt — Ring β = K·r/(k+c) und Blatt β = 4w/(2k + τ₀/π) mit τ₀/π = 2c aufgelöst nach w, Korollar Blatt-Ganzzahligkeit ⟺ K·r ∈ 2ℤ (Invariante K·r = 2w = 2·w_min, H280s „Rate 2“); P2 ceil-Familie z = ⌈d·K_perp⌉ (Intervall der Länge 1: genau ein Kandidat je K_perp; r(1) = r(2) = 1, r(3) = r(6) = 2/3, r(4) = 3/4); P3 Joint-Scan k ≤ 2000, K_perp ≤ 100: k = 1, 2, 3 und 5…9 leer, k = 4 GENAU {(2,1,1,1), (2,2,2,1), (3,3,2,2/3), (3,6,4,2/3)} alle w = 1, β = 2/(4+c) exakt identisch, erstes Blatt-Mitglied danach (w, k) = (26, 95); P3.g (41, 75) blatt-tot ohne Minimalität (41 prim → 41 | K_perp nötig, tragfähig-Schranke K_perp < 27,732 — Widerspruch); P4 Achsen-Karte (K/z/K_perp-minimal je (2,1,1,1), r-maximal das k790-Paar, Rivalen teilen (β, k, n, w) exakt); P5 von 1419 k793-Treffern 711 (50,1 %) blatt-tot (ungerades K), 708 (49,9 %) filter-lebendig aber k-minimalitäts-tot, erster genuin neuer Blatt-überlebender (52, 95); zu prüfen: die Identität w = K·r/2 symbolisch, die ceil-Familie als Intervallaussage, die (41, 75)-Schranke 1/(2w/41 − d) < 41, die Blatt-Mitgliedschaft von k = 4 und k = 95.
- [x] k796 in Wolfram nachgerechnet (10.12.2026, Punkt 114) — Der Fall-Audit: Inventar aller dokumentierten η-Abhängigkeiten des Bestands (17 Zeilen mit Quellen), Monotonie-Klassifikation sympy-exakt: genau eine fallende Funktion — sech 2η in zwei Rollen (|b| = Frame-Versatz r24.3; φ = Registerbreite/Beobachtergröße r29), beide NICHT in der Stellen-Bilanz (k771–k775 nur cosh/sinh); Existenz-Probe: d/dη [C·sech 2η] = −2C·sinh 2η/cosh² 2η < 0; Anforderung C_req(η_target) = E_int′/(2·sech 2η·tanh 2η): Variante a 0,0379 (ε = ½) bzw. 0,1814 (ε = 1), Variante b 0,0708 bzw. 0,4699; zu prüfen: die Ableitungen der 13 geschlossenen Zeilen, die C_req-Tabelle (Eigenwerte 2×2 geschlossen, 3×3 numerisch).
- [x] k797 in Wolfram nachgerechnet (10.12.2026, Punkt 114) — Das Wand-Bedingungsprofil: W2 exakt — ω_T = 1 exakt nicht-resonant mit dem Blatt-Gitter (4w/(n + τ₀/π) = 1 ⟺ τ₀/π ∈ ℤ, Widerspruch zur Irrationalität von τ₀/π = 2c, k793); W3 Blatt-Scan γ_L (w ≤ 10, n ≤ 120, 1190 Versuche): bester Nah-Treffer (9, 20) mit Abstand 0,00248, lokales Nullmodell (ρ = 70/Einheit) E[Nachbar] = 0,00714, Poisson-p = 0,293 — rauschkompatibel; W4 Quantisierungs-Profil: keine vorab festgelegte T_U-Lesart trifft γ_L·T_U ≡ τ₀ (mod 2π) (bester Abstand 0,1927 rad bei \|τ₀\|), Anforderungsprofil T_U,req(m) = (τ₀ + 2πm)/γ_L (m = 1: 2,1572, Abstand 0,1033); W5: C_req trifft keine der 12 dokumentierten Wand-Konstanten; zu prüfen: die W2-Identität symbolisch, der Blatt-Scan und die T_U-Residuen.
