# v5-r148: Bauregel von P und die Zahl in N̂ (H631)

Runde ohne eigene Rechnung. H631 (k906) vom 22.12.2026 trägt teilweise nach Wortlaut der Vorab-Regel (a erfüllt, b erfüllt, d nicht erfüllt), in der Sache nur umbenannt. P und N̂ sind nach der Bauregel (H261/H451) exakt aus demselben Überlapp o(π/6 − x) gebaut; den Wert dieser Zahl legt die Regel nicht fest, und keine Bestandsstelle sagt, an welcher Größe des Im-Sektors er gelesen wird.

Testordner: [`../bauregel_p_nhat_h631/`](../bauregel_p_nhat_h631/README.md) (Vorab-Notiz Commit 197b18c, Rechnung Commit cf13b08, Ergebnis Commit 19fd58f, QAM-Akte mit MMA-Quittung `continue`). Rundentext: Label `sec:v5-r148-building-rule-p-nhat`, Teil v5-r148.1, angehängt an `sources/research/parts/v5-research-layers.tex`; Kopie in `rounds/v5_r148_round.tex`. Der Rundentext wurde nicht mit LaTeX gebaut.

| Teil | Inhalt | Urteil |
|---|---|---|
| a | ‖Δo‖ = √6·sin(x/2), P = P[o_ν − o_Baum] und N̂ = N̂[o_ν] mit demselben o_ν (nicht blind) | erfüllt |
| b | genau ein anziehender Fixpunkt von x ↦ x_C(x), gleich einer ohne Neutrino-Daten geführten Zahl (blind in Eindeutigkeit und Stabilität) | erfüllt (nur wegen b3, Mangel der Vorab-Notiz) |
| c | Daten: Abstand zwischen bester und schlechtester Ein-Zahl-Fassung mindestens 4 (nicht blind) | nicht erfüllt, entscheidet das Urteil nicht |
| d | Bestandsstelle, die festlegt, an welcher Im-Größe der Versatz gelesen wird | nicht erfüllt |

Folge aus a: Fassungen mit verschiedenen Zahlen in P und N̂ (H630 b1) sind keine Stellungen der Bauregel; die nachträgliche Beobachtung aus H630 (θ₁₃-Zug −0,06 in der gemischten Fassung) gehört zu keiner zulässigen Stellung. Fixpunkt x_S = 0,0413848 mit F′ = 0,0878, gleich der Selbstkonsistenz-Zahl aus H496. Ein-Zahl-Fassungen: χ² = 6,72 (x_A), 3,44 (x_C), 3,56 (x_S), 3,54 (M_Z). Rückwärts bestimmt: x* = 0,04106 [0,04025; 0,04187].

Grenzen: Die Bauregel selbst ist gesetzt; der Fit mit festem Startwert wechselt zwischen x = 0,1680 und 0,1685 den Ast (auf dem stetigen Ast gleicher Fixpunkt); im Wolfram-χ² stammen σ_x und die Messwerte aus Python; Messwerte nicht neu am Original geprüft; ob die Übertragung H45 in den Mischungswinkeln steckt, ist nicht geprüft; die Bestandssuche war gezielt, nicht vollständig.

Python (numpy, sympy, mpmath; 5 PASS, 1 FAIL) und Wolfram über MCP: 26 Vergleichswerte, größte relative Abweichung 7,1·10⁻⁸. Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.16.0 unverändert, OP1–OP5, C5, C6/T2 offen, Artikel nicht nachgezogen (Stand v5.16.0), keine Veröffentlichung.

Modell: Claude Fable 5.2 (Cloud-Thread) für Hypothese, Kriterien und Urteil; Bestandssuche, Rechnung, Gegenprobe und Buchführung Claude Sonnet 5.6 (Subagenten), Wolfram über MCP; Denktiefe nicht dokumentiert (`llm/Modell-Einsatz.md`).
