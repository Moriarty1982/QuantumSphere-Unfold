# v5-r67: Kanal iii Stufe 2 — Wand-Kopplungsenergie steigt am Ziel, die minimale Kinematik kann die Stelle nicht schließen (Punkt 121, k804)

Runde mit einer Rechnung (k804, mpmath dps 30, RAM-Check 10,4/31,1 GB,
**nicht blind** — Vorab-Protokoll vor der Rechnung fixiert), am 10.12.2026
(Commit 131a65fe). Stufe 2 mit der minimalen Kinematik (Vorschlag aus k803, per
„weiter“ gebilligt): **jede Leitermode ω_n = 4/(n + τ₀/π) koppelt mit dem
dokumentierten k771-ε an die M-Mode (cosh 2η) — 2×2-Mischung je Mode, exakt die
k771-Maschine.** E_W(η) = Σ_n [½(√λ₊ + √λ₋) − ½(ω_n + cosh 2η)] über
gate-passende n; Gate ω_n·cosh 2η > ε (k800-Konvention, 2×2-Positivität). Die
paarweise Zerlegung ist Teil der Setzung: die simultane (N+1)-Moden-Mischung ist
kraft k803-Vorarbeit instabil (Pfeilspitzen-Determinante verlangt
cosh²2η > ε²Σ1/ω_n², und Σ1/ω_n² divergiert). Renormierung
F_W = E_W − E_W(η_max) ist für alle Schließungsfragen irrelevant
(shift-invariant). Leiter-Bound n ≤ 120 (k797-W3); η_max = 3. Register v5.9.0,
v5.10.0, v5.11.0 und v5.12.0 (v5-r43) unverändert (eingefroren). Seed-Liste:
**6 Zahlen, 1 Bit, 8 strukturelle Setzungen** (gleich).

Ordner: `notes/research/op_stelle_aufbau_2026_12_09/` (k804 mit `run/`-Ausgabe).

| Teil | Inhalt | Urteil |
|---|---|---|
| V0 (5 Prüfungen, 0 FAIL) | (a) Die Paar-Maschine mit ω = 1 reproduziert k771 Var a E_int(η_t) EXAKT (\|diff\| = 0,0 — das Paar (M, T) IST die k771-2×2); (b) Gate-Grenzen η_e(n=8) = 0,603120, η_e(n=9) = 0,678261 gegen k803 (der n=9-Wert weicht um 1,4·10⁻⁴ — k803-Tabellenrundung, kein physikalischer Unterschied); (c) n-Bound: E_W(η_t) identisch für n ≤ 120 und n ≤ 200; (d) Asymptote im Bound-Modell: E_W(2,5) = −0,083 → E_W(3) = −0,011 → 0 (langsam, ~1/M²; am Ziel und darunter ist der Bound inaktiv, N_gate(η_t) = 8 bzw. 16) | erfüllt |
| Q1 (Kernbefund) | **E_W STEIGT am Ziel für beide ε**: E_W(η_t) = −0,4914 (ε=½) / −0,5022 (ε=1); **E_W′(η_t) = +2,313 (ε=½) / +3,011 (ε=1)**. Physikalisch: das frisch eingetretene Leitermitglied (n=15 bzw. n=8) ist bei η_t erst 0,026 bzw. 0,014 nach seiner Eintrittsschwelle (η_e = 0,5914 bzw. 0,6031) und relaxiert mit √-Profil steigend nach oben. **Der Wandterm VERSTÄRKT den k771-Anstieg (E_int′ = +0,303), kompensiert ihn nicht** — im Vorzeichen robust (h-Sensitivität durch den +∞-Kink der Eintrittskanten, aber kein Vorzeichenwechsel möglich) | Befund |
| Q2 (E_tot = E_int + E_W) | E_int aus k771 Var b (gleiches ε); Gültigkeit der Var-b-Kinematik erst oberhalb des k800-Gates det = 2sinh2η·(cosh²2η − ε²) − ε² > 0: η_pos = 0,09 (ε=½) bzw. 0,37 (ε=1) — das Ziel liegt in beiden Fällen im gültigen Bereich. **E_tot′(η_t) = +1,268 (ε=½) bzw. +2,211 (ε=1) — klar positiv.** Sweep + Bisektion über [η_pos, 3]: je ε genau 15 Vorzeichenwechsel von E_tot′ — **alle 15 liegen an Eintritts-Kanten** (Abstand ≤ 0,021 zur nächsten η_e, \|E_tot″\| ~ 10⁵–10⁶ als Kink-Krümmung) und sind Artefakte des harten Gates. **Kein einziges kink-freies Extremum von E_tot im gültigen Bereich** — eine (S)-Prüfung ist gegenstandslos (es gibt kein Extremum, das stabil sein könnte) | Befund |
| Q3 (Struktur des Wandterms) | **E_W hat KEINE glatte fallende Phase**: der segmentweise Sweep (kink-bereinigt, ±0,021 um jede Kante) findet keinen Bereich mit E_W′ < 0. Der Abstieg passiert ausschließlich sprunghaft an den Eintritts-Kanten (Stufen ε=1: −0,292 bei η=0,186, −0,278 bei 0,390, −0,256 bei 0,511, −0,234 bei 0,603, −0,214 bei 0,678, …). Niveauprofil: E_W(0) = −0,204 → −0,502 (Ziel) → Minimum ≈ −0,60 bei η ≈ 1,5–2,5 → Relaxation gegen 0. **Der fallende Anteil der Wanddynamik liegt strukturell VOR und ÜBER dem Ziel, nie AM Ziel** | Befund |

Kern:
- **Urteil: Kanal iii ist im minimalen Schema NEGATIV — die Stelle bleibt
  offen.** Die Wand-Kopplungsenergie liefert am Ziel keinen Gegenterm, sondern
  ein „Echo“ desselben Anstiegs: jede kurz zuvor eingetretene Mode relaxiert
  nach oben, und die einzige fallende Struktur des Wandterms (das stufenweise
  Einsetzen der Kaskade) liegt bei η ≈ 0,19–1,0 bzw. erreicht ihr Minimum erst
  bei η ≈ 1,5–2,5 — nicht bei 0,6175. Damit scheitert der einzige
  kanal-(iii)-Closure-Pfad, der ohne neue Setzungen auskommt (dokumentiertes ε,
  k800-Gate, paarweise Zerlegung): E_tot steigt am Ziel für beide ε um Faktor
  4–7 stärker als der k771-Term allein.
- **Verbleibende Wege:** Stufe-2-Kinematik-Varianten wären jeweils NEUE
  Setzungen (andere Gate-Form, η-abhängiges ε, Rückkopplung der Wand auf die
  M-Mode) — jede würde die Beweislast tragen; alternativ T_U-Posten,
  dokumentierte neue Gestalt, oder die Stelle ruhen lassen (Nächste Runde:
  offen — Nutzer-Entscheid).
- Nachbemerkung (Buchführung außerhalb dieser Runde): die k807-SymPy-Gegenprobe
  (v5-r70, 23/23 PASS) bestätigt die k804-Konstanten unabhängig — u. a.
  E_W′(η_t) = 2,31302058468/3,01121679318 (P6), η_e(8)/η_e(9) (P6c/P6d) und die
  Var-b E_int′/E_tot′ (P7, ≤ 4,7·10⁻⁸); dabei zwei Lektüre-Berichtigungen, die
  die dokumentierten k804/k806-Werte unverändert lassen.

Guards unverändert; OP1–OP5, C5, C6/T2 offen (OP1 bleibt offen — Guards stehen).
Register v5.12.0 unverändert, Seed-Liste gleich; keine neue H-Nummer, keine
Vorhersage berührt.
Keine Veröffentlichung, kein Zenodo-Schritt.
Nächste Runde: offen (Nutzer-Entscheid); nächste freie Nummern ab H544, k805,
Punkt 122 (gegen main und offene Zweige prüfen).
