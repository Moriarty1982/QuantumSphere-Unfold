# v5-r69 — Bombe als Waage Stufe 2 (k806, Punkt 123)

## Ergebnis in einem Satz

Die hydrostatische Waage auf der dokumentierten k771/k804-Maschine ist real — exakte Cap-Hierarchie H74 < ε_b* < γ_L, Druckrichtung E_tot′(η_t) > 0 gegen die H74-Freigabegrenze mit Kontakt, kaskadenweise asymptotische Stationarität B → 1.002–1.005, am Ziel aber B < 1 (Füllzustand, 6–7 % Rest) — und sie pinnt nichts: weder η noch h noch ε.

## Auftrag

Zweite Bombe-Runde (10.12.2026), Stufe 2 auf der dokumentierten Maschine: die hydrostatische Balance („P_Objekt − P_Cap = W_Halo“) und die Stationarität („Zufluss = Abfluss“), Lagrange am Cap statt eines inneren Extremums; die k771–k804-Monotonie wird nicht bekämpft, sondern als Druckrichtung gelesen. Vorab-Notiz (D1–D9) vor dem Lauf committed.

## Methode/Skripte

- Skript: `notes/research/op_stelle_aufbau_2026_12_09/k806_bombe_waage.py`, Protokoll `run/k806_out.txt`.
- Vorab-Notiz: `notes/research/op_stelle_aufbau_2026_12_09/Vorab_k806_bombe_waage.md` — Protokoll D1–D9, **vor** dem Lauf committed (Commit `f248f145`).
- Maschine unverändert: Leiter ω_n = 4/(n + τ₀/π) mit τ₀/π = −0.719562, k800-Gate, k771-Paarmaschine 2×2 geschlossen, Variante b 3×3 (v = 2·sinh 2η), n ≤ 120, η_max = 3, mpmath dps 30.
- L1 Cap-Hierarchie exakt; L2 Druckvektor in zwei nackten Konventionen (i) k804-as-coded: bare ½(1 + 1 + 2·sinh 2η), (ii) k771-faithful: bare ½(cosh 2η + 1 + √(2·sinh 2η)), Slope-Differenz exakt 1.1045058; Urteil über das Vorzeichen in beiden.
- L3 Sägezahn-Stationarität pro Kaskadenintervall mit B = Zufluss/|Abfluss| (Zufluss die steigende ∫E_W′ dη, Abfluss der fallende Schritt an der nächsten Eintrittsstelle) für ε ∈ {½, 1} über alle Intervalle bis η_max = 3.
- L4 Cap-Follower ε_eff = ½·sinh²(2η) zitiert (k774-F3 mit c = ½) mit einer numerischen Stichprobe.
- Kontrollen (V0, fünf Checks, kein FAIL): Paar (ω = 1) reproduziert k771 Variante a exakt (Differenz 0.0); η_e(8) = 0.60311986, η_e(9) = 0.67826074 (k804: 0.603120/0.678261); E_W′(η_t) = +2.3130206/+3.0112168 (k804: +2.313/+3.011); ε_b* analytisch = Bisektion (0.0); Bare-Slope-Differenz analytisch = numerisch (1.1e-10).

## Ergebnis

- **L1 (Cap-Hierarchie exakt):** ε_a* = cosh 2η_t = 1.8647010712 (= γ_L); ε_b* = √(2·sinh 2η_t·cosh²(2η_t)/(2·sinh 2η_t + 1)) = 1.6244387544 (dokumentierter Variant-b-Cap 1.62444 bestätigt, Differenz 1.2e-6); H74 = ½·sinh²(2η_t) = 1.2385550425; Hierarchie H74 < ε_b* < ε_a*, H74 bindet zuerst.
  **Berichtigung der k774-Prosa:** „≈ 1.247“ trifft keine der exakten Grenzen (nächste H74, Abstand 0.0084); die H74-Grenze kommt aus dem Vorhersageregister, nicht aus der Matrix-Indefinitheit.
- **L2 (Druckvektor; Berichtigung der k804-Konvention):** E_tot′(η_t): (i) k804-as-coded E_int′ −1.045627/−0.801391, E_tot′ +1.2673936/+2.2098258 (dokumentierte Werte reproduziert); (ii) k771-faithful E_int′ +0.0588789/+0.3031149, E_tot′ +2.3718995/+3.3143316. Das Vorzeichenurteil ist in beiden Konventionen robust (korrigiert sogar größer). Richtung: E_tot′ > 0 zeigt zu kleinerem η, zur H74-Freigabegrenze η_min(ε) = ½·asinh(√(2ε)) (Abstände 0.17684321 und 0.044422083); die Konfiguration liegt dagegen (Kontakt).
- **L3 (Sägezahn-Stationarität):** ε = ½: B von 0.8676 (n = 9) über das Intervall am Ziel (n = 15: B = 0.9438) bis 1.0023 (n ≥ 61), Mittel 0.9913. ε = 1: B von 0.8203 (n = 5) über das Intervall am Ziel (n = 8: B = 0.9267) bis 1.0051 (n ≈ 47–61), Mittel 0.99693. Die Kaskade ist eine asymptotisch stationäre Welle (B → 1.002–1.005 nach ca. 15–20 Intervallen), aber am Ziel deckt der Zufluss die Abflüsse nur zu 92.7 % (ε = 1) bzw. 94.4 % (ε = ½): der Halo ist am Ziel noch im Füllzustand (konsistent mit k804, E_W fällt noch bis η ≈ 1.5–2.5; Füllgrad (1 − B) ≈ 6–7 %).
- **L4 (Cap-Follower):** dokumentiert minimumfrei; der Kontakt pinnt η nicht; die Komposite entlang des Followers ist kaskadenzackig und verlässt den positiv definiten Bereich bei η ≈ 0.71–0.75 — keine Minimum-Aussage.
- **Lesung und Grenzen:** Die Waage ist real (Druckrichtung, Kontakt, exakte Hierarchie, asymptotische Stationarität) und pinnt nichts: ε bleibt das offene Datum (nahe OP1). Stufe 3 wäre die Bestimmung von ε selbst (N_gate-Zählung gegen die I4-Leiter x·u = u_R) oder das Ruhen → v5-r72.
- **Zwei Berichtigungen der Runde:** (1) Das k804-E_tot′ ist konventionsgebunden (bare-Abzug ½(1 + 1 + 2·sinh 2η) statt k771-faithful; Differenz exakt 1.1045058), Vorzeichenurteil robust. (2) Die k774-Prosa 1.247 trifft keine exakte Grenze.

## Buchführung

- Keine Vorhersage berührt, Register v5.12.0 unverändert.
- Seed-Liste unverändert: 6 Zahlen, 1 Bit, 8 Settings (maschineninterne Runde).
- OP1–OP5, C5, C6/T2 offen; OP1 offen (ε bleibt das offene Datum).
- Sch.REG.chk(v5-r69) = (1, 1, 0) — Status erfasst; Maschinenkonstanten später in SymPy (k807) und Wolfram (check1–check3) gegenverifiziert; kein Datenvergleich.
- Guard-Bilanz: kein Guard verbraucht; R_glob^(v5-r69,+) = (0, 1, 1, 1, 1), Γ_guard = (1, 1, 1, 1, 1), β₄ = 1/256 unverbraucht.

## Guards

- Append-only: Diese Notiz schreibt keine frühere Notiz und keinen früheren Layer um; die zwei Berichtigungen betreffen eine Konventions-Lektüre und eine Prosa-Zahl, keine dokumentierte Zahl der Register.
- Quellen: llm/Uebergabe.md (Eintrag v5-r69), op_stelle-README (Nachtrag v5-r69), Vorab_k806 (Commit f248f145), Protokoll run/k806_out.txt.
- Keine Zahl übernommen, die nicht in Uebergabe, Vorab-Notiz oder Protokoll steht; keine neuen H-/k-/Punkt-Nummern.
- Die Stationarität ist eine Sägezahn-Lektüre pro Intervall (kein Kontinuum-Balance); L4 zitiert die dokumentierte Minimum-Freiheit des Followers mit einer Stichprobe.
- Kein Vergleich mit Daten.
