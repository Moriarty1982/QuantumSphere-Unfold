# v5-r70 — SymPy-Gegenprobe der k800–k806-Konstanten (k807, Punkt 124)

## Ergebnis in einem Satz

Die SymPy-Gegenprobe (zweite Implementierung, dps 50, symbolische Differentiation, Charakteristiken statt eigsy) bestätigt die k800–k806-Konstanten implementierungsunabhängig — 23/23 PASS — und bringt zwei Berichtigungen der Lektüre (Gate-Lektüre in einem k806-Kommentar, P5-Zuordnung in der Vorab-Notiz) sowie einen Neuwert, die Paarableitung E_int′(ω = 1, ε = 1) = 0.1642440641.

## Auftrag

Die Wolfram-Querverifikation der Positionsrunden war blockiert (jede erreichbare Wolfram-Quelle lieferte nur 15.0/1.14.0, dessen Legacy-Auth am abgeschalteten API hängt; Diagnose in tools/wolfram-mcp/README.md). Am 10.12.2026 fiel die Werkzeugwahl per Beschluss des Autors auf SymPy als unabhängige zweite Implementierung; die Konstanten von k800–k806 wurden nachgerechnet. Die B-Stationarität (k806 L3) blieb per Vorab-Notiz aus dem Umfang → v5-r71.

## Methode/Skripte

- Skript: `notes/research/op_stelle_aufbau_2026_12_09/k807_sympy_gegenprobe.py`, Protokoll `run/k807_out.txt`.
- Vorab-Notiz: `notes/research/op_stelle_aufbau_2026_12_09/Vorab_k807_sympy_gegenprobe.md` — **vor** dem Lauf committed (Commit `8568fe3e`).
- Unabhängigkeit: dps 50 statt 30, `sympy.diff` symbolisch statt rein numerisch, Eigenwerte der 3×3 über die Charakteristik und `nroots` statt `eigsy`; keine Imports aus den k804/k806-Skripten.
- Umfang (feste Checks): P1 Konstanten; P2 Variante-b-Schranke ε_b* symbolisch aus det = 0; P3 Freigabegrenze η_min; P4 Bare-Slope-Differenz symbolisch differenziert; P5 Paarmaschine bei (ω, ε) = (1, 1); P6 Leiter E_W′ und Eintrittspunkte; P7 Variante-b E_int′/E_tot′ in beiden nackten Konventionen; P8 Hierarchie am Ziel.
- Aus dem Umfang ausgeschlossen: die B-Stationarität der Kaskade (k806 L3, später k808), eine Simulationskaskade ohne geschlossene Form.
- Toleranzen (Vorab-Notiz, Nicht-Blind-Prinzip): absolut < 5e-7 gegen 7-stellige dokumentierte Werte, < 1e-9, wo die Dokumentation mehr Stellen gibt.

## Ergebnis

- **23/23 PASS.** P1 Konstanten exakt (γ_L = 1.86470107121, sinh 2η_t = 1.57388375840, x_t = 0.536278986183, H74 = 1.23855504248). P2 ε_b* = 1.6244387544037189413, symbolisch aus det = 0 (`sympy.solve`, m·√v/√(v+1)); Identität mit der geschlossenen Form exakt. P3 η_min(½) = 0.44068679, η_min(1) = 0.57310792. P4 Bare-Slope-Differenz 1.1045058492434585019, symbolisch differenziert, |diff| = 2.2e-20. P6 Leiter E_W′ = 2.31302058468 (ε = ½) bzw. 3.01121679318 (ε = 1); Eintrittspunkte η_e(8) = 0.603119862, η_e(9) = 0.678260741 (gegen k806 V0-2). P7 Variante-b E_int′/E_tot′ in beiden Konventionen auf ≤ 4.7e-8 reproduziert (Charakteristik + `nroots` statt `eigsy`; die 3×3-Maschine ist damit implementierungsunabhängig bestätigt). P8 Hierarchie H74 < ε_b* < γ_L exakt.
- **Berichtigung 1 (Gate-Lektüre):** Der k806-Kommentar „gate never open“ irreführt: `eta_entry` liefert −1 für x = ε(n + τ)/4 < 1, das Gate ist ab η = 0 offen (das k800-Gate ω·m > ε ist dann immer erfüllt). Die erste Auswertung ohne diese Gates ergab 8 FAILs (E_W′ 2.017/2.820); mit korrekter Arithmetik PASS. Die dokumentierten Werte von k806/k804 bleiben unverändert richtig.
- **Berichtigung 2 (P5-Zuordnung):** 0.30311485 ist E_int′ der 3×3-Maschine (k771-Konvention, ε = 1; dort P7b, PASS mit 3.9e-9), nicht die 2×2-Paarableitung. Die wahre Paarableitung ist ein **Neuwert: E_int′(ω = 1, ε = 1) = 0.1642440641** (symbolisch und zentrale Differenz stimmen auf 1.8e-11 überein; Konvergenz d = 1e-3 → 1e-5 bestätigt). Die Dokumentationslücke von k771, 0.303185 gegen 0.30311485, ist 7.0e-5 (Präzision der alten Notiz).
- **Lesung und Grenzen:** Die k800–k806-Konstanten sind implementierungsunabhängig bestätigt; kein Befund gegen die Maschinendefinitionen; die zwei Berichtigungen betreffen einen Kommentar und eine Zuordnung, keine Zahl. Die Wolfram-Memo („Merkmittel“) steht, bis ein funktionierender Wolfram-Client existiert (später eingeholt: check1, 6/6 PASS, tools/wolfram-mcp/).

## Buchführung

- Keine Vorhersage berührt, Register v5.12.0 unverändert.
- Seed-Liste unverändert: 6 Zahlen, 1 Bit, 8 Settings (maschineninterne Runde).
- OP1–OP5, C5, C6/T2 offen; OP1 offen (kein Befund gegen die Maschinendefinitionen).
- Sch.REG.chk(v5-r70) = (1, 1, 0) — Status erfasst; zweite Implementierung SymPy, später in Wolfram nachverifiziert (check1, 6/6 PASS); kein Datenvergleich.
- Guard-Bilanz: kein Guard verbraucht; R_glob^(v5-r70,+) = (0, 1, 1, 1, 1), Γ_guard = (1, 1, 1, 1, 1), β₄ = 1/256 unverbraucht.

## Guards

- Append-only: Diese Notiz schreibt keine frühere Notiz und keinen früheren Layer um; die Berichtigungen sind Lektüre-Korrekturen (Kommentar, Zuordnung), keine Zahlenänderungen.
- Quellen: llm/Uebergabe.md (Eintrag v5-r70), op_stelle-README (Nachtrag v5-r70), Vorab_k807 (Commit 8568fe3e), Protokoll run/k807_out.txt; Wolfram-Diagnose tools/wolfram-mcp/README.md.
- Keine Zahl übernommen, die nicht in Uebergabe, Vorab-Notiz oder Protokoll steht; keine neuen H-/k-/Punkt-Nummern. Der Neuwert E_int′(ω = 1, ε = 1) = 0.1642440641 ist k807-dokumentiert und kein Registerwert.
- Der Check ist nicht blind (alle Zielwerte vorab fixiert); die Toleranzkalibrierung steht in der Vorab-Notiz.
- Kein Vergleich mit Daten.
