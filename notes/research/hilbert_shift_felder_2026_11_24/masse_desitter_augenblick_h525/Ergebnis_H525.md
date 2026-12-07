# Ergebnis H525 (k757): Definiert der OP5-Lauf am de-Sitter-Augenblick eine Masse? Urteil: widerlegt

Stand 07.12.2026. Vorab-Notiz `Vorab_H525.md` (vor der Rechnung committet, 390d2b71). Rechnung `k757_masse_desitter.py` → `k757_out.txt`
(Python: sympy exakt, scipy numerisch), Gegenprobe `k757b_gegenprobe.wl` → `k757b_out.txt` (Wolfram, exakt und NDSolve). Beide Rechnungen
stimmen in allen gezeigten Stellen überein. Alles betrifft nur den OP5-Vergleichslauf, nicht das QSC-Modell; OP5 bleibt offen.

## Urteil
**Widerlegt.** Der Lauf definiert am de-Sitter-Augenblick keine Masse: Der Materieanteil der Zerlegung Staub + Λ ist dort exakt null (K1).
Keine Größe des Laufs gibt den nötigen Anteil f = 0,28871 (K2), und wo er im Verlauf oder auf der Kurve Ḣ = 0 angenommen wird, ist der
Punkt durch nichts ausgezeichnet (K3, K4: 0 Treffer). μ ≈ ¾ bleibt rückwärts bestimmt.

**Seed-Liste:** gleich (6 Zahlen, 1 Bit, 8 Setzungen). Z1 und S2 unberührt. Register v5.11.0 unverändert, OP1 und OP5 offen.

## K1: Materieanteil null (exakt, nicht blind)
Am Original bei t = ½: J, J′, J″ = 1/12, 1/3, 1; H = 2/3; Ḣ = 0; Ω_m = −2Ḣ/(3H²) = 0. Am de-Sitter-Augenblick ist der Lauf reines Λ.

## K2: Größen am Original (nicht blind)
| Größe | f | μ = (3√3/2)·f |
|---|---|---|
| Besetzung der zweiten Mode in u₁ | 1/3 | 0,866 |
| dieselbe über beide Spalten | 1/6 | 0,433 |
| J | 1/12 | 0,217 |
| Energieanteil des Terms M | 1/2 | 1,299 |
| Ω_m (K1) | 0 | 0 |

Nötig wäre f zwischen 0,28860 und 0,28883.

## K3: Zeit im Original (blind, 0 Treffer)
- Ausgezeichnete Zeiten: w_eff = −⅓ bei t = 0,506924; w_eff = 0 bei t = 0,510801; Ende der Expansion (H = 0, Maximum von a) bei t = 0,886815.
- μ₁ = 0,75009 bei t* = 0,502870 (Ω_m = 0,2887, w_eff = −0,711); μ₂ = 0,75009 bei t* = 0,503621 (Ω_m = 0,3612) und t* = 0,509563
  (Ω_m = 0,8962). Keine dieser Zeiten fällt mit einer ausgezeichneten zusammen (nächster Abstand relativ 2,4·10⁻³ zwischen 0,509563 und
  0,510801, Schwelle 10⁻³).
- Der de-Sitter-Augenblick ist sehr kurz: Ω_m steigt von 0 bei t = 0,50 auf 0,93 bei t = 0,51 und 1,70 bei t = 0,52. Jeder Wert zwischen
  0 und 1 wird innerhalb von 0,011 Zeiteinheiten durchlaufen; dass 0,2887 vorkommt, sagt nichts.

## K4: Kurve Ḣ = 0 der Familie (blind, 0 Treffer)
- Längs tan 2χ = 2 sin φ/cos²φ haben H und E kein Extremum; H = 0 liegt bei φ = 0,8524π; das Original bei φ = ¾π.
- f = 0,28871 wird von der Besetzung bei φ = 0,2199π und 0,7801π angenommen, vom Energieanteil bei 0,1806π und 0,8194π; J und die
  Besetzung über beide Spalten erreichen den Wert nicht (höchstens ¼). Kein Punkt ist ausgezeichnet.

## Nachträglich gesehen (zählt nicht)
- Am Original ist E = u₁†(M + C/t³)u₁ = 4/3 = 3H², und beide Terme tragen je 2/3. Längs der Kurve Ḣ = 0 gilt das nicht allgemein
  (E = 1,42 bzw. 1,55 an den Punkten oben); es folgt aus den rationalen Werten des gewählten Datums (Punkt 48), nicht aus dem Lauf.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (zwei Rechnungen):** Ω_m = 0 am de-Sitter-Augenblick; die Werte in K2; die Zeiten in K3; die Punkte in K4.
- **Gesetzt (Vorab-Notiz):** Lesart „Anteil in der Hubble-Kugel“ (μ = (3√3/2)·f), die Liste der Größen, die ausgezeichneten Punkte, die Schwelle.
- **Gesetzt im Lauf selbst (Punkt 48):** das Anfangsdatum; der de-Sitter-Augenblick ist eine Wahl der OP5-Notiz, keine Struktur.
- **Grenzen:** Die Kopplung κ ist im Bestand nicht festgelegt; eine Masse in absoluten Einheiten gibt der Lauf deshalb in keinem Fall.
  Geprüft ist nur die Drei-Moden-Familie.

## Bilanz des Strangs μ ≈ ¾ (H519 Teil B, k754, H523, H525)
Die Gleichheit bei μ = ¾ ist exakt widerlegt (k754), der Zufallscheck entscheidet nicht (k754), der Bestand liefert die Masse weder über
Ω_m (H523) noch aus dem Lauf (H525), und eine Zuordnung Horizonte ↔ Frames fehlt (H523). Offen ist kein weiterer Kandidat.

## Berichtigungen
Keine.
