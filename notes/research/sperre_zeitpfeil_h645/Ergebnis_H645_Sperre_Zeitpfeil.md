---
test: H645
blind: partial
not_blind: [Aussage und Beweisidee des Satzes (Kriterium a), Grobheit der Schranke]
---
# Ergebnis H645: Die Sperre der Rückwirkung a³ = λJ/t ist ein Satz

**24.12.2026.** Vorab `Vorab_H645_Sperre_Zeitpfeil.md` (Commit 0bb6d3a, vor Beweis und Rechnung). Beweis `Beweis_H645.md` (Commit c0e5c7b, danach Abschnitt „Nach dem Gegenlesen“).
Rechnung `k920_sperre_zeitpfeil.py` → `k920_out.txt` (Daten `k920_daten.json`); Wolfram `k920b_gegenprobe.wl` → `k920b_out.txt`; Nachtrag `k920c_nachtrag.py` → `k920c_out.txt` (nachträglich, ohne Vorab-Notiz).
Werkzeuge: Python (scipy, DOP853 in der Variablen θ), Wolfram (exakte Normen, NDSolve), C-Code für den Nachtrag; Qiskit nicht nötig. Modelle: Hypothese, Beweis, Urteil Claude Fable 5.2; Gegenleser zwei Opus-Instanzen; Rechnung Sonnet.

## Urteil: trägt teilweise nach Wortlaut der Vorab-Regel (a und b erfüllt, c nicht entschieden), in der Sache trägt der Satz
- **a erfüllt (nicht blind):** Der Satz ist bewiesen. Für i u′ = [M₀ + C·f(t)/(λJ)] u mit J(t₀) > 0 gilt für alle t: |ln J(t) − ln J(t₀)| ≤ λκB(t); die Lösung existiert für alle Zeiten, und J erreicht nie null. Für den Lauf: J(t) ≥ J(t₀)·e^{−2λκ/t₀}·(t₀/t)^{2λκ} mit κ = N²·2√(2/15)(2+√7), für **jedes** λ > 0. Zwei unabhängige Gegenleser (Modell-Instanzen) fanden keinen Fehler und keine Lücke; nur der Wortlaut der Bemerkungen wurde präzisiert. Kein Mensch hat den Beweis geprüft.
- **b erfüllt (blind in den Zahlen):** Saat 645, 112 Treffer, c = 1, bis t = 16: die Kernidentität ln J − ln J₀ = R − I gilt in 112 von 112 Läufen an allen fünf Zeitpunkten (größte Abweichung 1,5·10⁻¹⁰ absolut, 4,4·10⁻¹⁰ relativ), die Schranke in 112 von 112. Konstanten exakt (Wolfram) wie numerisch: ‖X_±½‖ = √(2/15), ‖X_±¼‖ = √(7/30)/2, κ/N² = 3,39277705283903. Wolfram: 11 von 11 Wertepaaren gleich.
- **c nicht erfüllt nach Wortlaut (beide Läufe unentschieden):** Die zwei Läufe der Saat 538 (Index 4 und 5, gemeinsames λ = 16,9977) erreichten im vorgeschriebenen Python-Lauf in 1800 s das Ende t = 32 nicht (bis t = 22,9 bzw. 22,5 bei rtol 10⁻⁹); keiner erreichte 10⁻¹⁰, das kleinste J war in beiden der Startwert. Nach der Regel zählt „beide unentschieden“ als nicht erfüllt.
  **Nachtrag k920c (nachträglich, ohne Vorab-Notiz):** dieselbe Rechnung als C-Code erreicht t = 32 in rund 100 s je Lauf: kein Lauf erreicht 10⁻¹⁰, das kleinste J ist der Startwert (1,4297·10⁻⁶ bzw. 1,4112·10⁻⁶), J(32) = 1,4914·10⁻⁶ bzw. 1,4725·10⁻⁶ (rtol 10⁻⁹; rtol 10⁻¹¹ auf 10⁻³ gleich).
- **d nicht erfüllt (Zusatz, ändert das Urteil nicht):** Mit Exponent p = ½ erreicht auf Saat 645 kein Lauf (0 von 112) die Schwelle 10⁻¹⁰. Die Vorhersage „mindestens ein Lauf“ war falsch. Der Exponent 1 ist auf diesen Daten nicht als Grenze belegt. (Ein Gegenleser fand in kleinen Zufallsbeispielen 4 von 4 Läufen mit p = ½, die 10⁻⁹ erreichen; das ist nicht der Sonden-Lauf.)

## Berichtigung zu H538 (Nebenbefund dort, Urteil von H538 bleibt)
Der Nebenbefund „mit gemeinsamem λ = 17 erreichen 2 Läufe 0“ war ein Fehler des steifen Lösers: beide Läufe starten mit J₀ ≈ 1,4·10⁻⁶ knapp über der Schwelle 10⁻⁶ und „erreichen“ sie bei t = 0,50014; sauber gerechnet (k920c) steigt J vom Start an. Das bestätigt die Einordnung aus Punkt 93 („Steifheit und Schwellenstarts“). Nach dem Satz hält die Sperre für jedes λ > 0; die 81 % aus H538 waren Numerik.

## Mangel der Vorab-Notiz
Kriterium c prüfte „erreicht 10⁻¹⁰ nicht“. Der Satz schließt nur J = 0 aus; J darf sehr klein werden (Zufallsbeispiel eines Gegenlesers: bis 10⁻⁵⁹, dann Umkehr). Ein Lauf unter 10⁻¹⁰ hätte den Satz nicht widerlegt. Kriterium c war ein Test der Vorhersage „die zwei Läufe kehren um“, nicht des Satzes. Künftig: Schwellen-Kriterien nicht als Prüfung einer Aussage „nie null“ ausgeben.

## Nachträglich bemerkt (kein Befund der Vorab-Regel)
- In allen 112 Läufen der Saat 645 (c = 1) und in den zwei Läufen der Saat 538 ist das kleinste J der Startwert: J fällt unter der Rückwirkung nie unter J(t₀). Der Satz erklärt das nicht (er erlaubt Abfall bis e^{−λκB}); |ln J − ln J₀| schöpft höchstens 3,4·10⁻³ der Schranke aus. Ob die Startauswahl (H > 0, ä > 0 bei t = ½) das erzwingt, ist nicht geprüft.
- Die Phase θ fällt aus der Kernidentität heraus, wenn man in u rechnet (A_d e^{idθ} = i Tr u†X_d u); Probe b prüft daher die Numerik einer Folge der Gleichung, nicht θ selbst.
- Für p > 1 gilt die Sperre ebenfalls (Beweis, Bemerkung).

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (bewiesen):** Unter der Rückwirkung g = f(t)/(λJ) erreicht J nie null, für jedes λ > 0, jede hermitesche M₀, C und jedes positive f ∈ C¹; dazu die explizite untere Schranke.
- **Gesetzt:** die Rückwirkung selbst (Ablesung a³ = J/t aus H516 als Gleichung), λ, die Klasse der Starts.
- **Nachträglich:** k920c; J ≥ J(t₀) in allen Läufen; die Berichtigung zu H538.
- **Nicht folgt:** dass J groß bleibt oder wächst, dass die Expansion anhält, ein Wert für Λ, ein Grund für die Rückwirkung. OP5 bleibt offen.

## Frame und Versatz
Rechen-Frame M (Sonden-Lauf), kein Transport, kein Datenvergleich. T-Lesart (J < 0): der Satz gilt für −C wörtlich; auf den Saaten gibt es dort keine Treffer.

## Grenzen
Schranke sehr grob; d nicht bestätigt; c nur über den Nachtrag entschieden (C-Code, bei t = 1 auf 10⁻⁷ relativ gleich mit Python); Gegenleser sind Modell-Instanzen.

## Seed-Liste
**Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen).** Kein Eintrag betroffen; die Rückwirkung bleibt eine Setzung des Sonden-Laufs.
