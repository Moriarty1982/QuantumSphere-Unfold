# Ergebnis H493 · Die lineare Fläche a = j ist die halbe einseitige Rate, als Fläche der gezählten Zustände aber nur eine Lesung

Datum 06.12.2026. Vorab `Vorab_H493.md` (Commit a58a3d8, vor der Rechnung, unverändert). Rechnung `k724_flaeche_rate_h493.py` mit Ausgabe
`k724_out.txt` (Python, sympy und mpmath, 40 Stellen), Gegenprobe `k724b_gegenprobe.wl` mit Ausgabe `k724b_out.txt` (Wolfram Language über den
Wolfram-Evaluator, ein Lauf; alle gemeinsamen Zahlen gleich, keine Abweichung), Fundstellen `k724_fundstellen.md`. Hypothese, Kriterien,
Vorwissen und Urteil: Fable. Rechnung, Gegenprobe, Fundstellen und Notizen: Sonnet-Subagent.

## Urteil: trägt teilweise
Nach der Vorab-Regel: K1 und K4 gelten exakt, und in K2 liegt nur „beide k“ im Fenster, die Zuordnung ist also eindeutig. Aber nach K3 ist die
Fläche der gezählten Zustände im Bestand der Casimir; eine einseitige Fläche steht nur als aufgezählte Lesung in H480 (Punkt 2) und als Setzung
„Rate k statt Casimir“ in H486 und H487. Damit ist „Exponent der Zählung = einseitige Rate“ die schon gezählte Setzung aus H486, und 4 ln 3 ist die
Stufe des Exponenten. Als Fläche gilt sie nur mit der Lesung „Fläche = vierfacher Exponent der Zählung“, die in (A) die Casimir-Fläche (C2) ersetzt.

## Befunde
Kontrolle K0 bestanden: Beide Exponenten k geben 2x/(1 − x) = 1, also x = 1/3, η = ½ ln 3 = 0,5493061443 und tanh η = ½ exakt. Die Registerregel
Σ 2^(1 − γ c_k) = 1 mit c_k = √(k(k + 2)/3) gibt γ_L = 1,8646997646 und β = 0,5494056410 (im Fenster [0,549074; 0,549784]), Direktsumme (2999 Terme)
und nsum gleich. Die Exponenten k + 1 geben x = ½, γ_L = 2 und β = 1/√3.

| Teil | Befund | Status |
|---|---|---|
| K1 | Für k = 1 bis 8 ist a_in(w = 0) = k und a_out(w = 2) = k, also ist die Rate k genau ein einseitiger Exponent nach H480 (innen bei w = 0, außen bei w = 2). a = j = k/2 ist die Hälfte davon. Die Casimir-Fläche √(a_in·a_out)/2 ist bei w = 0 und w = 2 gleich √(j(j + 1)) (symbolisch gleich, alle acht Werte); die glatte Fläche (a_in + a_out)/4 ist j + ½. | gilt exakt |
| K2 | Ein Gewicht, zwei Seiten, Summe über k von (x^(k + w) + x^(k + 2 − w)) = 1: w = 0 und w = 2 geben x = 0,4533977 (Wurzel von x³ + 2x − 1 = 0), η = 0,3954929, tanh η = 0,3760859; w = ½ und w = 3/2 geben η = 0,3570507, tanh η = 0,3426136; w = 1 gibt x = ½, η = ½ ln 2 = 0,3465736, tanh η = ⅓. Auf dem Raster w in Schritten von 1/200 liegt η zwischen 0,3465736 und 0,3954929, tanh η zwischen 0,3333333 und 0,3760859; kein Rasterpunkt und kein Durchgang liegt im Fenster. Nur „beide k“ (η = 0,5493061) liegt mit β = η im Fenster. | Zuordnung eindeutig |
| K3 | Als geführte Fläche ist die Fläche im Bestand überall der Casimir oder das Mittel beider Seiten (Register, H471, H472, H485, H480 Teil Casimir). Eine einseitige Fläche steht nur als Aufzählung der Lesungen in H480 (Punkt 2, dort ohne Fenstertreffer als Herleitung, Herleitung widerlegt) und als Setzung des Exponenten „Rate k statt Casimir“ in H486 und H487. | Fläche im Bestand: Casimir |
| K4 | Bekenstein–Hawking: Mit A_k = 4k ln 3 gilt Σ_k 2·e^(−A_k/4) = Σ 2/3^k = 1 exakt; kleinste Stufe 4 ln 3 = 4,3944492. T (ein Term, Gewicht 2) bleibt bei A_T = 4 ln 2 = 2,7725887. Bohr-Frequenzen ω_M = ln 3·T_H und ω_T = ln 2·T_H, ihr Verhältnis ist log₂ 3 = 1,5849625 exakt. | gilt exakt |
| K5 | Erkundung, nicht im Urteil. Höhenlinie t = tanh s, e^(2s) = (1 + t)/(1 − t): R gibt 1, M (t = ½) gibt 3, P hat einen Pol, T (t = 2, s = ½ ln 3 − iπ/2) gibt −3. Die Literaturbedingung e^(ω/T_H) = −(1 + 2 cos πj) gibt für Feldspin 0 und 2 den Wert −3, für Spin ½ und 3/2 den Wert −1, für Spin 1 den Wert +1 (Sonderfall, Realteil null). Die Kette trifft −3 bei Spin 0 und 2. Das Register gibt e^(2s_T) = −3,4385820 (und e^(2s_M) = +3,4385820, also genau das Negative): kein Treffer. | Beobachtung |
| K6 | Das Register v5.11.0 hat zu Flächenstufen nur die Zeile H105-area-steps (ΔA = 4 ln 2 l_P², das ist T). Keine Zeile zu M; im Block „not_registered“ steht nur die Alternativlesart β = ½ ln 3 für m_W (80,3572 GeV). Die Stufe 4 ln 3 für M steht nur in der Erkundung `op1_readout_frequency_2026_11_17` und in H492 K5. | keine Zeile zu M |

Zusätzlich aus K4: Die ersten Flächenstufen des Registers (Casimir, γ_M = 0,2375330) sind 5,1700455, 8,4426490, 11,5605733, 14,6230970 und so weiter,
mit fallenden Schritten 5,170, 3,273, 3,118, 3,063, 3,036, 3,021. Die äquidistanten Stufen 4k ln 3 haben den festen Schritt 4,3944492. Mit der
Fläche des Bestands (Casimir) wären die Stufen also nicht äquidistant.

## Was das heißt
1. **Die lineare Fläche a = j ist die halbe einseitige Rate k.** Der eine Zustand liest innen bei w = 0, sein Partner außen bei w = 2, beide mit
   Exponent k (K1, exakt). Die Fläche beider Zustände im Sinn des Bestands (Mittel beider Seiten, H471 und H480) ist aber weiter der Casimir
   √(j(j + 1)). Die Kette zählt also dieselben Zustände wie das Register, liest aber nur eine Seite.
2. **Die Zuordnung ist eindeutig.** Liest man das Paar als innen und außen bei demselben Gewicht (Exponenten k + w und k + 2 − w), liegt für kein
   w in [0, 2] etwas im Fenster (K2). Der Partner muss mit der Tiefen-Spiegelung w ↦ 2 − w genommen werden (H472).
3. **Für die Flächenstufe.** 4 ln 3 ist die Stufe des Exponenten der Zählung, und sie folgt aus den schon in H486 gezählten Setzungen (einseitige
   Rate, Summe 1, Intensität) ohne weitere Setzung. Als Fläche gilt sie nur mit der Lesung „Fläche = vierfacher Exponent der Zählung“ (Form der
   Zählregel r67.P, A = 4 mal Exponent), die in (A) C2 ersetzt. Mit der Fläche des Bestands (Casimir) wären die Stufen nicht äquidistant.
   Bekenstein–Hawking gilt mit A_k = 4k ln 3 exakt (schon r29).
4. **Folge für (A), bedingt auf diese Lesung.** Neben m_W hat (A) eine zweite eigene Aussage: äquidistante Flächenstufen 4 ln 3 in M und die
   Auslesefrequenz ω_M = ln 3·T_H (Register: kleinstes Quant 5,170, Schritte fallend), während T in beiden bei 4 ln 2 bleibt. Im Register
   v5.11.0 steht zu M keine solche Zeile (K6); messbar ist das heute nicht. Der Preis aus r29 (β² = 0,226 über die Registerbeziehung) entfällt in
   (A), weil dort „β = Tiefe“ diese Beziehung ersetzt (H492); H102 fällt dort aber (H492, E1).
5. **Beobachtung K5 (Erkundung, geht nicht ins Urteil).** Auf der Höhenlinie liegt der Dual-Frame T der Kette bei e^(2s) = −3 (M bei +3). Das ist
   der Wert der Monodromie-Bedingung e^(ω/T_H) = −(1 + 2 cos πj) für die stark gedämpften Quasinormalmoden des Schwarzschild-Lochs bei Feldspin 0
   und 2 (Motl, gr-qc/0212096; Motl und Neitzke, hep-th/0301173); das Register gibt −3,4386. Einordnung: Nicht blind, denn die 3 ist die bekannte
   Zahl der Kette, und dass ln 3 das Quasinormal-Quant ist, steht seit r29 im Bestand. Neu ist nur, dass das Vorzeichen (die Verschiebung um iπ/2,
   Viertelphase) dieselbe Stelle T trifft. Kein Beleg.

Das Register bleibt unverändert, OP1 bleibt offen.

## Hergeleitet / gesetzt / nur umbenannt / nachträglich
- Hergeleitet (exakt): K1, K2, K4 und die Werte ±3 auf der Höhenlinie.
- Gesetzt: die Setzungen der Kette (einseitige Rate, Summe 1, Intensität, β = Tiefe); die Lesung „Fläche = vierfacher Exponent der Zählung“.
- Nur umbenannt: die lineare Fläche a = j aus H492 (E1) als einseitige Rate.
- Nachträglich: die K5-Beobachtung (Lage von T bei −3 und ihr Vergleich mit der Quasinormal-Bedingung).
- Nicht blind (vorab bekannt): K1, K3, K4 und die Rolle der 3; blind waren K2 und die Lage von T in K5.

## Zufallscheck
K5 vergleicht fünf Spinwerte mit dem einen Kettenwert −3, also fünf Vergleiche, mit zwei Treffern (Spin 0 und 2, beide −3). Für das Register (−3,4386) gibt es fünf weitere Vergleiche ohne Treffer. Die 3 ist die bekannte Zahl der Kette, und −3 ist von +3 nur durch das Vorzeichen getrennt; die Zahl der unabhängigen Chancen ist daher klein. Kein Beleg.

## Seed-Liste
Zahl der Einträge **gleich** (6 Zahlen, 1 Bit, 8 Setzungen). Kein Eintrag fällt. Die einseitige Rate ist die schon in H486 gezählte Setzung; die Lesung „Fläche = vierfacher Exponent“ ersetzt C2 (Casimir-Fläche, S2) und spart keine Setzung.

## Grenzen
- Wolfram-Lauf: Meldungen Symbol::undefined2 (globales Symbol AT), NSum::precw und Infinity::indet bei den FindRoot-Probeschritten 1,8, 1,9 und 1,866…; sie blieben ohne Folgen, γ_L ist auf 30 Stellen gleich Python. Eine Nebenlösung wurde nicht gefunden.
- Beim Wert e^(2(½ ln 3 − iπ/2)) bleibt in Wolfram ein numerischer Nullrest (−3,0000000000000000000 + 0.·10⁻¹⁹ i), kein exakter. ArcTanh[2] wurde unausgewertet ausgegeben (als „I ArcTanh[2]“ im Nullrest-Term).
- `k724b_out.txt` wurde aus der Werkzeugausgabe des Evaluators übertragen (mehrzeilige Bruchdarstellungen zu Text umgeschrieben), nicht als Datei vom Kernel geschrieben.
- Im Python-Erstlauf stand eine schlampige Print-Zeile, die berichtigt wurde.
- K3 und K6 sind Textprüfungen (Fundstellen nur gelesen, keine Rechnung).
- Die Literaturformeln (Motl, gr-qc/0212096, Gl. (40) und (43); Motl und Neitzke, hep-th/0301173, Gl. (24), (36), (46), (48)) sind über eine Zusammenfassung des Abrufmodells belegt, nicht durch eigenes Gegenlesen des Volltexts; die Gleichungsnummern sind nicht gegen den Volltext geprüft. Für Spin 1 ist die Formel eine Ausnahme (dort Realteil null).

## Mögliche nächste Frage (nicht gerechnet)
Gibt der Bestand der Stelle T die Rolle der Quasinormalmoden, das heißt folgt die Leiter der gedämpften Moden (Imaginärteile 2π(n + ½)·T_H) aus den Abklingraten der Kette, oder ist −3 nur das Spiegelbild von +3?
