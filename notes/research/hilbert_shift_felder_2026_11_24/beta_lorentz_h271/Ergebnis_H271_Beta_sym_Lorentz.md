# Ergebnis H271 (k488): Fehlerkorridor von β_sym und β_sym als Lorentz-Bild von ½

**Datum:** 2026-11-29. **Vorab:** `Vorab_H271_Beta_sym_Lorentz.md` (Commit 66be8de, vor der Rechnung; Präzisierungen des Autors von 10:42/10:43
MEZ vor der Rechnung eingearbeitet). **Urteil: trägt teilweise** (nach den festen Kriterien: (a) und (c) erfüllt, (b) nicht). Kandidat L1 ist
**nicht blind** (vor der Notiz im Kopf überschlagen). OP1 bleibt offen.

## Werkzeuge und Prüfungen

- `k488_test_h271.py` (Python, mpmath 30 Stellen): Zählpostulat neu gelöst, m_W-Fenster, alle Kandidaten, Grammatik-Aufzählung; Ausgabe `k488_out.txt`.
- `k488b_gegenprobe.wl` (Wolfram Language, unabhängig): γ_L, β_sym, Fenster, ArcTanh[1/2] = Log[3]/2 exakt, m_W, Fixpunkte F1/F3, Zählsumme bei
  γ(ln 3/2), Dichte der kleinsten Grammatik; Ausgabe `k488b_out.txt`. Übereinstimmung in allen Zahlen. Warnungen (Symbol::undefined2 des
  Vorab-Prüfers, Infinity::indet) sind in der Ausgabe vermerkt; sie ändern keinen Wert.
- Qiskit nicht eingesetzt: keine Schaltung, keine Messsimulation, nur geschlossene Formeln.
- Grenzen: Messwert m_W PDG 2026 wie k358; die σ-Lagen sind Lagebeschreibungen, keine neue Prüfung einer Vorhersage. Die Zufallsbasis hängt von
  der Grammatik ab; deshalb sind sechs Grammatiken plus die Familie N angegeben.

## Teil A: Fehlerkorridor

m_W = m_Z γ_L/√(1+γ_L²) mit γ_L = (1+β²)/(1−β²); PDG 2026 80,3625 ± 0,0077 GeV:

- 1σ: β ∈ [0,549252; 0,549606]; 2σ: β ∈ [0,549074; 0,549784] (Breite 7,10·10⁻⁴; relativ −0,060 % / +0,069 % um β_sym).

| Kandidat | β | m_W [GeV] | z | 1σ | 2σ | Schritte |
|---|---|---|---|---|---|---|
| β_sym (Zählpostulat r67) | 0,5494056 | 80,36149 | −0,13 | ja | ja | 0 |
| 2^(1−γ_L) (k396, nachträglich) | 0,5491607 | 80,35085 | −1,47 | nein | ja | −4,3 |
| F1: Fixpunkt β = 2^(1−γ(β)) | 0,5493155 | 80,35757 | −0,62 | ja | ja | −1,6 |
| **L1: artanh(½) = ½ ln 3** (nicht blind) | 0,5493061 | 80,35717 | −0,68 | ja | ja | −1,7 |

Antwort auf die Frage des Autors: Der Korridor ist ±0,06 % breit (±6 Schritte von 5,74·10⁻⁵). 2^(1−γ_L) liegt darin, aber am Rand (1,5σ);
der selbstkonsistente Fixpunkt F1 und ½ ln 3 liegen beide im 1σ-Fenster, nur 9,3·10⁻⁶ voneinander entfernt (Zufall zweier nachträglicher Zahlen;
eine Identität besteht nicht, Wolfram: F1 − ½ ln 3 = 9,31·10⁻⁶).

## Teil B: Lorentz-Bilder von ½

| Nr. | Kandidat | β | z (m_W) | im Fenster |
|---|---|---|---|---|
| L1 | artanh ½ = ½ ln 3 | 0,549306 | −0,68 | **ja (1σ)** |
| L2 | tanh ½ | 0,462117 | −487 | nein |
| L3 | ½ ⊕ ½ | 0,8 | +1100 | nein |
| L4 | Halbboost tanh(½ artanh ½) | 0,267949 | −1460 | nein |
| L5 | γ(½) = 2/√3; 1/γ(½) = √3/2 | 1,1547; 0,8660 | – ; +1250 | nein |
| L6, L7 | 1/√3 (Doppelboost mit γ = 2; 1/Doppler) | 0,577350 | +152 | nein |
| L7 | Doppler(½) = √3 | 1,7321 | – | nein |
| L8 | arctan ½ (Dual-Frame) | 0,463648 | −479 | nein |
| F3 | β = 1/γ(β ⊕ β) | 0,543689 | −32 | nein |
| V1 | tanh(artanh ½ ± φ) | 0,52909; 0,46973 | −112; −445 | nein |
| V2 | (½ ± φ)/(1 ± φ/2) | 0,52911; 0,46972 | −112; −445 | nein |
| V3 | tanh(artanh ½ · γ_L^(±1)) | 0,77161; 0,28635 | +1010; −1380 | nein |

Frame-Liste: R gibt ½ selbst (m_W 78,19 GeV, weit außerhalb). M (Rapidität ↔ Geschwindigkeit, die Abbildung der Maske H45) gibt artanh ½ = L1,
Gegenrichtung tanh ½ = L2. T (z ↦ iz, Rapidität ↔ Winkel) gibt arctan ½ = 0,4636 bzw. tan ½ = 0,5463 (−0,0031, 54 Schritte, außerhalb).
P (v = 1) hat kein endliches Bild; die Zeitumkehr z ↦ z̄ lässt reelle Werte fest. Der Versatz φ als Zusatzboost (V1, V2) verfehlt deutlich.

**Familie N** (verschachtelte Boosts, „Lorentz-Faktor für unseren Lorentz-Faktor“): 584 Ausdrücke aus ½ mit bis zu drei Lorentz-Operationen,
244 verschiedene Werte, 17 in [0,5; 0,6]. Einziger Treffer im Fenster ist artanh ½ selbst (Tiefe 1); keine echte Verschachtelung (Tiefe 2 oder 3)
trifft, der nächste Wert 1/Doppler(1/Doppler(artanh ½)) = 0,54704 liegt 41 Schritte daneben.

## Zufallsbasis (A2)

| Grammatik | Werte | in [0,5; 0,6] | λ | p | Treffer im Fenster |
|---|---|---|---|---|---|
| Stufe a, Tiefe 1 (nur ½, 22 Operationen) | 20 | 5 | 0,035 | **0,035** | artanh ½ |
| Stufe a, Tiefe 2 | 344 | 36 | 0,26 | 0,23 | artanh ½ |
| Stufe b, Tiefe 1 (kleine Brüche) | 130 | 12 | 0,085 | 0,082 | artanh ½ |
| Stufe b, Tiefe 2 | 2115 | 161 | 1,14 | 0,68 | artanh ½ |
| Stufe c, Tiefe 1 (mit ln 2, ln 3, π, √, γ_L) | 284 | 30 | 0,21 | 0,19 | 2^(1−γ_L), artanh ½, 1/Doppler(1/γ_L)* |
| Stufe c, Tiefe 2 | 4798 | 413 | 2,93 | 0,95 | 5 Treffer |
| Familie N (Lorentz, Tiefe ≤ 3) | 244 | 17 | 0,12 | 0,11 | artanh ½ |

\* 1/Doppler(1/γ_L) = √((γ_L−1)/(γ_L+1)) ist β_sym per Definition (tautologisch, nicht gewertet).

Lesart: In der kleinsten Grammatik, die den Kandidaten enthält, ist p = 3,5 %; schon die nächstgrößeren geben 8 % bis 23 %. Der Treffer ist
selten, aber kein starkes Signal. Er ist zudem nachträglich (nicht blind).

## Urteil nach den festen Kriterien

- (a) L1 liegt im 2σ- und im 1σ-Fenster: **erfüllt**.
- (b) Die Abbildung artanh steht im Modell (Maske H45, β ↦ ε), aber dort wird β_sym als Geschwindigkeit hineingegeben und ε als Rapidität gelesen.
  Für L1 müsste die Rapidität von v = c/2 bei uns als Geschwindigkeit gelesen werden. Diese Lesart ist neu gesetzt: **nicht erfüllt**.
- (c) p = 0,035 < 0,05 in der kleinsten Grammatik: **erfüllt** (knapp; zweitkleinste 0,082).
- **trägt teilweise.** Keine weitere Lorentz-, Frame- oder Versatz-Lesart trifft.

## Hergeleitet, gesetzt, nachträglich

| Größe | Status |
|---|---|
| Fenster in β aus m_W, σ-Lagen, Zufallsbasis | gerechnet (fest nach Vorab) |
| γ_L = cosh 2η, also Lorentzfaktor des Doppelboosts β ⊕ β | identisch umgeformt (seit r67 im Postulat enthalten) |
| artanh ½ = ½ ln 3 liegt im 1σ-Fenster | **nachträglich** gefunden (nicht blind) |
| „Rapidität von c/2 im übergeordneten Frame wird bei uns als Geschwindigkeit gemessen“ | **gesetzt** (neue Lesart, nicht hergeleitet) |
| F1 ≈ L1 (9·10⁻⁶) | nachträglich, keine Identität |
| Zählpostulat und ½ ln 3 zugleich | **überbestimmt**: Abstand 9,95·10⁻⁵ (relativ 1,8·10⁻⁴); Zählsumme bei γ(½ ln 3) = 4,7·10⁻⁴ statt 0 |

## Festschreibung (kein Nachjustieren)

| Lesart | β | m_W [GeV] |
|---|---|---|
| Zählpostulat (registriert) | 0,5494056 | 80,3615 ± 0,0018 (m_Z) |
| F1 (Boot-Fixpunkt) | 0,5493155 | 80,3576 |
| L1 = ½ ln 3 | 0,5493061 | 80,3572 |

Unterschied Zählpostulat − L1: 4,3 MeV. Eine m_W-Messung mit etwa 1–2 MeV Gesamtunsicherheit (und m_Z-Fehler) trennt die beiden; F1 und L1 trennt
keine absehbare Messung (0,4 MeV). Das Register v5.7.0 bleibt beim Zählpostulat; L1 ist eine Alternativlesart, kein Ersatz.

## Was offen bleibt

- Warum eine Rapidität als Geschwindigkeit gemessen werden sollte. Ein Weg wäre eine Abbildung zwischen den Stufen, die η ↦ β (statt β ↦ η) ist;
  im Bestand gibt es sie nicht.
- Ob ½ ln 3 mit einer Änderung der Zählregel verträglich ist. Dann wäre γ_L = 1,864251 statt 1,864700; welche Fläche das gäbe, ist nicht gerechnet.
- Lesart e^(2β) = 3 (drei Kopien/Generationen, H237) ist nur als Wortspiel notiert, nicht geprüft.
- OP1 offen; Grund für die Casimir-Fläche weiterhin offen.

## Vergeben

H271, k488, k488b. Nächste freie Nummern: H272, k489 (vor Vergabe gegen `origin/main` prüfen).
