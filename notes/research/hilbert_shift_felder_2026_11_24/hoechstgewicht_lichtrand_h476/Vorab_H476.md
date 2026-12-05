# Vorab H476 · Höchstgewicht je Grad als lichtartiger Rand der Ebene (1, J)

Datum 05.12.2026, vor der Rechnung festgeschrieben. Rechnung k706 (Python/sympy, numpy), Gegenprobe k706b (Wolfram). Ordner `hoechstgewicht_lichtrand_h476/`.
Modell: Opus. Auftrag des Autors: Karte nach H475, 16:09 MEZ „Höchstgewicht als Lichtrand prüfen“.

## Frage
Nach H475 trennt nur die Ladung: M zählt je Grad die Moden größter G-Ladung (C1). H471/H472: Koide K = ⅔ ⇔ der Vektor ist lichtartig in der Ebene
(1, J) ⇔ Kernprojektor P = (1 + J)/2. **Hypothese:** „Größte Ladung je Grad“ ist der lichtartige Rand derselben Ebene, und eine Regel des Bestands
schließt die zweite Randseite aus. Dann wäre C1 keine eigene Setzung, sondern dieselbe Lichtbedingung wie hinter Z2.

## Vorwissen geprüft
H363 (Kern-Moden = größte Ladung), H471 (K = ⅔ − N/(3·Spur²), N Minkowski-Norm in (1, J); K = ⅔ ⇔ lichtartig ⇔ Kernprojektor), H472 (w = 0 ⇔
Spin-0-Anteil = Kernprojektor, Lesart), H474 (Gewicht 2 konstant für alle Spins nur bei Kern-Dimension 2), H475 (keine Symmetrie, keine
Grundzustandsregel), H288 (G = −L(e)(½ + J)), H276/H277 (u² = 0 als Lichtbedingung der Wand, gesetzt; anderes Objekt).

## Aufbau
n = 4 und 8, Wandprodukt wie k704/k705, J = L(e)⁻¹R(e) (Kern J = +1, Richtungen J = −1). Auf H_k (harmonische Polynome Grad k) wirkt J als
Ableitung D_J f = ∇f·(Jx) mit Eigenwerten λ = (#Kern − #Richtung)-Faktoren. Ebene-Koordinaten einer Mode: (Spur, J-Anteil) = (k, λ),
Minkowski-Norm N = k² − λ². Lichtartig ⇔ λ = ±k.
- Rechnung 1: Zerlegung von H_k nach λ, dim je λ; Lage des Kern-Raums; Vergleich mit den Ladungsräumen |q| (G).
- Rechnung 2: Ausschlussregeln für die Richtungsseite λ = −k: (a) Kernprojektor P = (1+J)/2 statt (1−J)/2 (Koide-Seite, H471); (b) Gewicht konstant
  2 für alle k (Teil von S2, H474); (c) S6 / Vorzeichen der G-Ladung; (d) J_B (Frame-Tausch).
- Rechnung 3: Lesart-Zahl je Mode K(k, λ) = ⅔ − N/(3k²) wie in H471; prüfen, ob K = ⅔ genau den lichtartigen Rand gibt und ob die Ordnung nach
  K mit der Ordnung nach |q| je Grad übereinstimmt.

## Kriterien
- K1: Der lichtartige Rand λ = +k ist für alle geprüften k genau der Kern-Raum, und „größte |q| je Grad“ fällt mit λ = +k zusammen.
- K2: Eine Bestandsregel (a)–(d) schließt λ = −k ohne neue Wahl aus, in n = 4 und n = 8.
- K3: Die Mode-Größe K(k, λ) folgt aus derselben Formel wie Koide (H471) ohne neue Zuordnung, d. h. dieselbe Ebene (1, J) mit derselben Norm.

## Urteilsregel
- trägt: K1, K2 und K3 ⇒ C1 = Lichtbedingung von Z2 (Doppelzählung); Vorschlag an den Autor, C1 aus S2 zu streichen (Zahl der Einträge bleibt,
  S2 bleibt mit C2).
- trägt teilweise: K1 und K2, aber K3 nur als neue Zuordnung (Lesart) ⇒ C1 umbenannt in „Lichtrand“, nicht hergeleitet.
- widerlegt: K1 verletzt oder keine Regel schließt die Richtungsseite aus.
Erwartung (offen, teils nicht blind): K1 ist für λ = +k analytisch klar (nur Kernfaktoren); offen sind die Richtungsseite (n = 4 gleich groß wie der Kern,
n = 8 wächst mit k), ob (a) oder (b) ohne Wahl ausschließt und ob K3 mehr als eine Analogie ist.
Seed-Eintrag: S2 (C1); möglicher Zusammenhang mit Z2. Zahl sinkt nicht (S2 bleibt).
