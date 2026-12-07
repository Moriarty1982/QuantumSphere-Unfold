# Wortsuche: exakte Wörter aus Nullteiler-Vierteldrehungen

Such-Engine für Fragen der Art „Welches kürzeste Wort aus den 336 Nullteiler-Vierteldrehungen Q_L(ẑ)^{±1}, Q_R(ẑ)^{±1} der Sedenionen
ergibt die Matrix T?“. Entstanden aus der Erkundung „Frames im flachen Vier-Sektoren-Bild“
(`notes/research/erkundung_flache_frames_sonden_2026_12_06/`, Punkte 60–63 und 67). Nur `numpy` nötig.

## Aufbau

| Modul | Inhalt |
|---|---|
| `algebra.py` | Sedenionen-Tafel (Konvention der Erkundung), L/R ganzzahlig, 84 Nullteiler, 336 Erzeuger, Namen und Parser (`Q[L(e1-e10)]`, `Q⁻¹[R(e2+e9)]`), Ziele `W<k>` |
| `exakt.py` | exakte Arithmetik: Q = M0 + c·Mc + s·Ms mit Einträgen in Z[√2]/16, c = cos θ, s = sin θ, θ = π/√2. Prüfung Wort = Ziel an 2n + 1 rationalen Kreispunkten in Python-Ganzzahlen (Begründung im Modultext) |
| `modp.py` | dieselbe Rechnung modulo p (p < 2²⁴, √2 ∈ F_p) in float64/BLAS, exakt; zwei unabhängige Spezialisierungen |
| `symmetrie.py` | 2688 Automorphismen als vorzeichenbehaftete Permutationen, Wirkung auf Erzeuger, Stabilisator einer Zielmenge, Bahnvertreter der Wortanfänge (120 Paare für W8) |
| `suche.py` | vollständige Suche per Mitte-Treffen (Tabelle der Länge 3, Bitfeld + binäre Suche) für Zielmatrizen; Ebenen-Suche h(e_x ∧ e_y) = ± e_X ∧ e_Y |
| `woerter.py` | Kürzen: freie Kürzung mit Vertauschungen (Q_L(ẑ) und Q_R(ẑ) vertauschen), Gucklochkürzung gegen alle Wörter der Länge ≤ 2, jede Ersetzung exakt bestätigt |
| `bibliothek.py` | Eröffnungsbibliothek ganzzahliger Bausteine mit kürzestem bekanntem Wort: Vorlagen `kurz` (alle Wörter ≤ 4, vollständig) und `spiegel6` (gespiegelte Sechser-Wörter, 240 Werte); JSON |
| `zuege.py` | Züge aus Bausteinen: Produkt-Suche (bidirektionaler Dijkstra in der Gruppe der Vorzeichen-Permutationen), Konjugations-Suche W_K = h W_k h⁻¹ |
| `bewertung.py` | Bewertung (Protokoll) und Strahlsuche; zum späteren Ausbau, beweist keine Kürze |
| `wolfram.py` | Wolfram-Gegenprobe als `.wl`-Skript (MatrixExp, symbolisch) |

Jeder gemeldete Treffer ist exakt bestätigt. Die Suche modulo p verliert keine Treffer (eine wahre Gleichung gilt in jeder
Spezialisierung); zufällige Treffer modulo p werden durch die exakte Prüfung verworfen.

## Befehle (aus `tools/wortsuche`)

```
python -m wortsuche info
python -m wortsuche pruefe "Q[L(e1-e10)] Q[L(e1+e10)] Q[L(e2+e11)] Q[R(e2+e11)] Q[R(e1+e10)] Q[R(e1-e10)]" --ziel W9
python -m wortsuche suche --ziel W8 --min 1 --max 8 [--von 0 --bis 30] [--laut]     # Länge 8: ca. 10 min je Kern
python -m wortsuche kuerze --datei wort.txt --ziel W8
python -m wortsuche bibliothek --nach bibliothek.json [--vorlage kurz spiegel6]
python -m wortsuche konjugation --ziel-k 8 --bibliothek bibliothek.json --ebenen-laengen 6 --json w8.json
python -m wortsuche produkt --ziel W8 --bibliothek bibliothek.json --max-kosten 18
python -m wortsuche wolfram --wort "<Wort>" --ziel W8 --nach probe.wl
```

`--von/--bis` teilt die Bahnen der Anfangspaare auf (parallele Läufe, z. B. in mehreren Prozessen oder Actions-Jobs).

## Tests

`python -m unittest discover -s tests -v` (schnell, ca. 40 s): W9 bei Länge 6 gefunden, kein W8 bis Länge 6, W8 als Wort der Länge 18
(Punkt 63) exakt und auf 16 gekürzt, Relationen der Länge 2, Bibliothek speichern/laden, Wolfram-Skript.
Mit `WORTSUCHE_LANG=1` zusätzlich: kein W8 bis Länge 8 (Punkt 62) und 240 Sechser-Bausteine (Punkt 63). Workflow `wortsuche.yml`.

## Ausbau

- Länge 9 vollständig: 336-mal Länge 8 (ca. 50 h auf einem Kern), über `--von/--bis` auf Actions-Jobs verteilbar.
- Weitere Vorlagen für die Bibliothek (`Bibliothek.hinzu` nimmt jedes Wort, prüft exakt, behält das kürzeste).
- Eigene Bewertungen für die Strahlsuche (`bewertung.Bewertung`).
- Andere Erzeugermengen: `algebra.erzeuger()` und `exakt.teile()` austauschen (Form M0 + c·Mc + s·Ms mit einem gemeinsamen Winkel).
