# Bilanz der Setzungen H348–H353 (Zwei-Sonden-Bild) und Erkundung k581 (nachträglich)

Stand 02.12.2026. Anlass: Regel „nach zwei Runden in Folge mit ‚trägt teilweise‘ zur selben offenen Voraussetzung vor der nächsten Runde Bilanz ziehen“
(H352, H353 zu β_sym); Autor 10:15 MEZ: „festhalten, dann schaust du nach und lass uns sehen ob wir einen grund finden können“.

## 1. Bilanz: was gesetzt, was hergeleitet, wohin die offene Wahl gewandert ist

| Test | Urteil | hergeleitet | gesetzt | offene Wahl danach |
|---|---|---|---|---|
| H348 | trägt teilweise | EC-Linie: Keil 8πGμ/c², Zeitsprung 8πG s/c³ | J = s, Gleichsetzung mit Ganghöhe | L = 2√π ℓ_P, K = 2 folgt nicht |
| H349 | trägt teilweise | Naht C¹ nicht C², J = Dualitätsdrehung (Spinorband) | Klebung der Enden | K·S = π/2 + nπ, K = 2 folgt nicht |
| H350 | widerlegt | Planck-Spalt + Masse aus M zu stark | Spalt = ℓ_P, Yukawa-Austausch | Spalt frei |
| H351 | trägt | nötiger Spalt elektroschwach | ω aus H301 (m_gap = m_H) | Faktor 2–80 frei |
| Bilder | Erkundung | Einlaufwinkel ∓arctan(3/√2), Knick 129,5°, Spiegelung glatt | Streckung, Biegung, Hals | Klebung frei |
| H352 | trägt teilweise | (1,1)-Kurven, Verschlingung ±1, Flasche unmöglich | Verdrehung 230,48° | Hopf-Schicht frei |
| H353 | trägt teilweise | Ganghöhe = π/β ⇔ β = ½ ln 3; Linie schichtblind | Clifford-Zuordnung | Schicht (= β) frei |

**Weg der offenen Wahl:** β_sym → Hopf-Schicht χ (sin χ = β) → Dicke des Rings r/R → Streckung der Sphäre (≈ π/β) → (bei Streckung = Ganghöhe) K = 2 und
Tiefe ½ ln 3 → die zwei alten Setzungen u² = 0 (H277) und Wand zu M trägt die Rapidität von G (H288). Die Frage entsteht nicht nur in der gewählten Zerlegung
(sie steht schon im Companion: β_sym = sin(θ_H/2)), aber jeder Weg dieses Strangs endet bei denselben zwei Setzungen. Ziel β_sym selbst ist Messzahl (über
das Zählpostulat), nicht gesetzt. Keine stillschweigend gewählte Weggabel gefunden; die Verdrehung (w = 0 oder 1) war offen gewählt.

## 2. Rückwärtssuche nach einem Grund (Erkundung k581, NACHTRÄGLICH)
Ziel: eine Regel, die die Dicke des Rings festlegt. Notwendige Bedingung: dimensionslos, aus Größen des Bestands. Kandidat, der sich beim Nachsehen ergab
(erst nach Sicht der Zahl formuliert, daher **nicht als Befund**):

- (i) Schlauchradius = 1 Wandeinheit, Ring = Hopf-Schicht mit r/R = β ⇒ Umfang 2π/β;
- (ii) Spiegelrichtung dreht mit Rate K = 2 rad je Einheit (H280);
- (iii) die auf einem Umlauf aufgesammelte Drehung 4π/β ist gleich der Schließdrehung der Lichtlinie plus volle Drehungen.

Ergebnis: Es gibt genau eine Lösung im Fenster, unabhängig davon, wie man w zählt: **Gesamtdrehung 4π/β = 8π − 2 arctan(3/√2)**, also
1/β = 2 − arctan(3/√2)/(2π), **β = 0,5494175**. Das ist β_sym (0,5494056) + 2,2·10⁻⁵ relativ, im m_W-Fenster [0,54907; 0,54978]; ½ ln 3 = 0,5493061
liegt auf der anderen Seite. Zufallskontrolle derselben Formelfamilie mit zufälligem Einlaufwinkel: 0,95 % Treffer. Die wirkliche Suchbreite ist größer
(Familie nach Sicht gewählt, n frei, Hals vernachlässigt).

**Was fehlt, damit daraus ein Test wird:** ein Grund für (i) Einheit Schlauchradius = Wandeinheit, (ii) dass die Kräuselung längs des Rings läuft, (iii) die
Zahl 4 der vollen Umläufe (8π = zweimal die Spinor-Doppeldeckung? vier Umläufe?) und das Vorzeichen von 2 arctan(3/√2). Erst wenn diese vorab
festgelegt sind, kann ein Test mit einer zweiten, nicht benutzten Größe gegen den Kandidaten laufen. Register unverändert (Zählpostulat).

Dateien: `k581_erkundung_drehung_ring.py`, `k581_out.txt`.

## Nachtrag (09.12.2026): die drei fehlenden Stuecke sind geliefert (k789)

Die Wandkette (k782-k787, Runden v5-r48 bis v5-r51) hat die drei oben genannten fehlenden Stuecke abgeleitet: (i) r = 1 aus Ganghoehe + Tiefe + Minimalitaet (k784, Gitter k785; bedingt durch "Schlauch = Wandregion"), (ii) Kraeuselung und Monodromie als dieselbe Operator-Familie (k787 P1), (iii) die Zahl 4 als Blatt-Zeile n = 2k = 8 (k782/k784/k785) und das Vorzeichen als das Bit (k787, H540 registriert in k788). k789 weist exakt, dass die k581-Gesamtdrehung 4*pi/beta = 8*pi - 2*a und die Anker-Identitaet 8*pi/beta - 2*tau_0 - 16*pi = 0 EINE Gleichung sind (beta = -2*pi/(a - 4*pi) in beiden Formen), und dass beide k581-Tabellenwerte (0.549417509; 0.4587386) die beiden Familienwerte der Wandkette sind. Kein blinder Upgrade (Fenster = 2-sigma-m_W-Datenfenster, k358; Formel nach Sicht der Zahl); H354 (Linienbahn) bleibt widerlegt; H271/H316-Guards weiter. Skript: `../../op1_topologie_pruefung_2026_12_09/k789_k581_rueckholung.py`, Ausgabe `run/k789_out.txt`; Rundenkontext Punkt 107 (v5-r53), README-Nachtrag in `../../op1_topologie_pruefung_2026_12_09/README.md`.
