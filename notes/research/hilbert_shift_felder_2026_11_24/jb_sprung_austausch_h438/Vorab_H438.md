# Vorab H438 · Der Sprung J_B als Austausch zwischen Materie-Frame und Dual-Frame

Datum 04.12.2026, vor der Rechnung. Anlass: Entscheidung des Autors vom 04.12.2026 (Karte nach H436, Option „J_B-Sprung als Austausch“).
Hypothese, Kriterium und Urteil schreibt das starke Modell, Rechnung und Gegenprobe das kleine. Nummern H438, k668 (gegen `origin/main` und offene
Zweige geprüft, mit dem Koordinator abgestimmt).

## Vorwissen geprüft
- **H436** (`leck_m_t_h436/`): Stetiges Leck M → T = Dualitätsdrehung R_α; erhält u, E × B und den Spannungstensor exakt, im Fluss unsichtbar, keine Skala.
  Nur der Sprung J_B (E ↔ B) kehrt E × B um, bei gleichem u (|ΔS|/u = b_3 = 0,844041). Auf M gilt J_B = (räumliche π-Drehung um E) ∘ D.
- **H297/r83** (`achse_konvention_h297/`): J_B tauscht M und T, P fest, R ↦ Gegenpol; Kompensator ½(1 + J_B) = J_B-gerader, gemeinsamer Teil von M und T.
- **H296** (A3, A4): Frames auf b_S; Schub von R mit Rapidität η gibt b_S = sech 2η, b_3 = tanh 2η; M → T nur über Dualitätsdrehung.
- **H344** (`gedankenexperiment_proben_2026_11_26/zwei_arme_ablenkung_h344/`): Zwei-Sonden-Bild; M-Sonde (v = β_sym) und T-Sonde (v = 1/β_sym) werden beide zur
  Masse hin abgelenkt, δ(v) = (2m/b)(1/v² + γ); T-Winkel = M-Winkel mit vertauschtem Zeit- und Raumanteil (μ ↔ 1/μ, H159, nachträglich).
- **H319** (Teil D): J-ungerade Flüsse halten M und T als Paar (M zieht an, T stößt ab), Gewicht = β umgeschrieben.
- **I8/H350/H351**: Austauschterm der zwei Arme (Casimir-Brücke) braucht eine nicht gesetzte Zahl für die Spaltbreite.
- **r56, H283**: keine Länge im Bestand; OP5 Negativ-Schluss.

## Hypothese H438
Der Sprung J_B zwischen einer M-Sonde und einer T-Sonde ist ein Austausch: Er erhält die Energie jeder Sonde, überträgt Impuls 2S von der einen auf die
andere (actio = reactio), ist für M nach Sprung und Rücksprung netto unsichtbar und gibt eine Kraft mit festem Vorzeichen (Anziehung oder Abstoßung)
und eine eigene Skala.

## Modell der Rechnung
Wie H436: homogene Felder, u = E² + B², β = β_sym = 0,5494056, x = β², γ_L = (1 + x)/(1 − x). Zusätzlich die **Kugel mit Vorzeichen des Flusses**:
(b_S, b_C, b_3) = (E² − B², 2E·B, 2 n̂·(E × B))/u mit fester Achse n̂ (Richtung von S in M), also b_3 mit Vorzeichen. Zerlegung nach J_B:
p = (E + B)/2 (J_B-gerade), q = (E − B)/2 (J_B-ungerade), E = p + q, B = p − q.

## Tests
- **T1 Zerlegung:** Symbolisch für allgemeine E, B: u, S, E² − B², E·B durch p, q ausdrücken (Erwartung: u ohne Kreuzterm, S nur Kreuzterm). Winkel ψ
  zwischen p und q an R, M, P, T, Gegenpol; Vergleich mit dem Frame-Winkel θ (tan(θ/2) = |B|/|E|). Wirkung von J_B, D, T (B ↦ −B), Parität und Schub
  längs S auf der Kugel mit Vorzeichen (welche Drehung, um welche Achse). Ist J_B dort eine Drehung um π um die b_C-Achse und damit stetig erreichbar?
  Welche Frames liegen auf dem stetigen Weg M → J_B(M) (beide Drehrichtungen)? Zerlegung J_B = (Umkehr der Geschwindigkeit von M gegen R) ∘ D prüfen.
- **T2 Austausch zweier Sonden:** Sonde A im Zustand M, Sonde B im Zustand J_B(M) (Fall 1) bzw. D(M) (Fall 2). Gemeinsamer Sprung J_B auf beiden:
  Energie und Feldimpuls je Sonde vorher/nachher, Summe; Impulsübertrag A → B. Sprung mit Rücksprung: Nettoimpuls je Sonde. Verweilanteil f im
  gesprungenen Zustand: was sieht M im Mittel (E-Anteil, Kraft auf ruhende Ladung) in Ordnung f?
- **T3 Vorzeichen der Kraft:** Hängt das Vorzeichen des Impulsübertrags (Anziehung/Abstoßung längs der Verbindungslinie) an einer Größe des Bestands
  oder an der freien Lage von S zur Verbindungslinie? Alle Lagen der Verbindungslinie zu S (Winkel 0 bis π) durchrechnen.
- **T4 Skala:** Impuls je Sprung in Einheiten von u/c; Rate Γ; Reichweite. Dimensionszählung wie H436 T4(d).
- **T5 Zwei-Sonden-Bild:** Bildet J_B die Ablenkung der M-Sonde auf die der T-Sonde ab (δ(β) ↔ δ(1/β), H344 Teil D)? Verhältnis δ_M/δ_T.

## Kriterien
- **K1 Platz:** J_B ist aus Bestandsoperationen zusammengesetzt oder stetig erreichbar, ohne neues Feld.
- **K2 Austausch:** Beim gemeinsamen Sprung bleiben Energie je Sonde und Gesamtimpuls erhalten, der Impulsübertrag ist entgegengesetzt gleich (A gibt, B nimmt),
  und nach Sprung und Rücksprung ist der Nettoimpuls je Sonde null.
- **K3 Vorzeichen:** Die Kraft hat ein vom Bestand festgelegtes Vorzeichen (ohne neue Lagewahl).
- **K4 Skala:** Eine dimensionsbehaftete Größe (Rate, Reichweite, Kraftgesetz) folgt ohne neue Zahl.

## Urteil (Regel vor der Rechnung)
- **trägt:** K1 bis K4 erfüllt.
- **trägt teilweise:** K1 und K2 erfüllt und genau eines von K3, K4 (oder eines nur mit einer neuen, benannten Setzung).
- **widerlegt:** K1 oder K2 verfehlt, oder K3 und K4 beide verfehlt.

## Erwartung vor der Rechnung (teilweise nicht blind)
Nicht blind: Die Zerlegung u = 2(|p|² + |q|²), S = −2 p × q ist eine Zeile Algebra; dass J_B das Vorzeichen von q umkehrt, folgt aus der Definition.
Vermutet, nicht gerechnet: J_B ist auf der Kugel mit Vorzeichen eine π-Drehung um die b_C-Achse, der stetige Weg läuft durch R oder den Gegenpol (S = 0),
und der Impulsübertrag ist die Umkehr der Geschwindigkeit von M gegen R (kinematisch). Erwartet: K1 und K2 erfüllt, K3 offen (Lage von S zur
Verbindungslinie frei), K4 verfehlt (alles ∝ u, Rate frei). Erwartetes Urteil: widerlegt oder trägt teilweise. Blind sind T2 (Fall 2, Verweilanteil),
T3 und T5.

## Seed-Liste
Kein Eintrag kann sinken; Ziel (Kraft und Skala für OP5) steht nicht auf der Liste. Ein festes Vorzeichen aus dem Bestand würde kein Bit hinzufügen;
braucht die Kraft eine Lagewahl oder eine Rate, stiege die Liste um ein Bit bzw. eine Zahl (dann nicht übernommen).
