# Vorab H475 · Warum zählt M nur die Kern-Moden?

Datum 05.12.2026, vor der Rechnung festgeschrieben. Rechnung k705 (Python/sympy, numpy), Gegenprobe k705b (Wolfram). Ordner `nur_kern_zaehlt_h475/`.
Modell: Opus. Auftrag des Autors: Karte nach H474, 16:02 MEZ „‚Nur der Kern zählt‘ prüfen“.

## Frage
Nach H474 ist die Zahl 2 hergeleitet (harmonische Moden des 2-dimensionalen Kerns; S6 wählt eine, J_B die zweite). Gesetzt bleibt der Rest von C1:
M zählt nur Moden, die allein vom Kern span{1, e} abhängen. **Hypothese:** Eine Symmetrie- oder Grundzustandsregel des Bestands wählt unter den
harmonischen Polynomen jeder Stufe genau diese zwei Moden aus.

## Vorwissen geprüft
H363 (`gewicht_zwei_g_h363/`: Kern-Moden = Moden größter G-Ladung, unabhängig von der Hand), H364 (Spin k/2), H474 (`gewicht_zwei_s1_h474/`: J_B kehrt G
um und paart jede Ladungsstufe), H389 (Klein-Gruppe J_B, J_L = L(e)⁻¹R(e), X), H380 (Zeitumkehr C), H237 (Kern = gemeinsamer fester Raum der drei
G₂-Kopien).

## Aufbau
Dimension n = 4 und 8, Wandprodukt wie k591/k704 (alle Wände −1), äußere Einheit e, Kern span{1, e}. Raum H_k = harmonische homogene Polynome vom
Grad k (n = 4: k ≤ 4; n = 8: k ≤ 3). Bedingungen als lineare Nebenbedingungen auf H_k (reell):
- c2: f∘J_L = f; c3: f∘J_B = f (und Variante = −f); c7: f∘C = f (Zeitumkehr C = diag(1^(n/2), −1^(n/2)));
- c4: Invarianz unter dem Stabilisator des Kerns in Der(Algebra) (Ableitungen D mit D·1 = D·e = 0; n = 4: so(2), n = 8: su(3)), als ∇f·(Dx) = 0;
- c1 (Kontrolle, bekannt): f liegt in der Summe der G-Eigenräume mit |Ladung| = 3k/2;
- c9 (Grundzustandsregel, neu): je G-Ladung q nur die Moden kleinsten Grades (kleinster Spin), die q tragen.
Für alle Teilmengen von {c2, c3, c4, c7} wird dim(H_k ∩ Bedingungen) je k bestimmt; gesucht: genau 2 für alle k ≥ 1 und Gleichheit mit
span(Re, Im w₀^k).

## Kriterien
- K1: Eine Teilmenge der Symmetriebedingungen {c2, c3, c4, c7} gibt für alle geprüften k genau den Kern-Raum.
- K2: c9 gibt genau die Kern-Moden (je Ladung q = 3m/2 die Stufe k = m), ohne c1 vorauszusetzen.
- K3 (Kontrolle): c1 gibt den Kern-Raum (H363 bestätigt).
## Urteilsregel
- trägt: K1 mit Bedingungen, die schon Zählregeln des Bestands sind (S1 = J_B, Zeitumkehr C, Kern-Stabilisator) ⇒ C1 hergeleitet; Vorschlag an den
  Autor, C1 aus S2 zu streichen (Zahl der Einträge bleibt, S2 bleibt mit C2 und Leiter).
- trägt teilweise: K1 nicht, aber K2 (Grundzustand je Ladung) gibt den Kern, als neue, benannte Lesart.
- widerlegt: weder K1 noch K2.
Erwartung (offen): Symmetrien lassen Funktionen von (x₀, x_e, ρ²) zu (ρ = Betrag der Richtungen), also mehr als 2 Moden ab k = 2; c9 dürfte den Kern geben
(Ladung je Grad ist auf dem Kern am größten), das wäre aber nahe an c1 (Umbenennung prüfen).
Seed-Eintrag: S2 (C1). Zahl sinkt nicht (S2 bleibt).
