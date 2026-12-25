---
test: H656
blind: partial
not_blind: [Teile A und B (Bahnen und Stabilisator-Dimensionen von Hand aus r83.1 und der Wirkung von SO(3, ℂ) vorab angesagt und so eingetroffen), Lehrbuchwerte der Kopplungen aus Vorwissen]
---
# Ergebnis H656 (k931): Die vier Frames und die vier Quadranten der Zustandsscheibe tragen die vier Grundkräfte nicht

**Stand:** 25.12.2026. Vorab-Notiz `Vorab_H656_Quadranten_Grundkraefte.md` (Commit 0a0f6e7a, vor der Rechnung, unverändert).
Rechnung `k931_quadranten_grundkraefte.py` → `k931_out.txt`, `k931_daten.json` (Python, numpy, unter 1 s). Gegenprobe
`k931b_gegenprobe.wl` → `k931b_out.txt` (Wolfram, exakt in rationalem β; Teile A, B und die beste Kopplungs-Zuordnung). Nachtrag
`k931c_nachtrag_stabilisator_P.py` → `k931c_out.txt` (nach der Rechnung, nicht Teil des Urteils). Frage des Autors vom 25.12.2026,
04:35 UTC. Hypothese und Kriterien: Claude Opus 5.5; die Sitzung lief ab der Rechnung auf Claude Fable 5.2 (Rechnung, Gegenprobe,
Urteil nach dem vorab festgelegten Wortlaut). Kein Mensch hat geprüft.

## Urteil

Urteil: **widerlegt** nach Wortlaut der Vorab-Regel, in beiden Lesarten (Kriterium a nicht erfüllt; b, c, d ebenfalls nicht).
Die Handvorhersagen der Vorab-Notiz trafen alle zu.

Der Kern: Der Bestand macht die vier Objekte durch seine eigenen Symmetrien gleich. Vier Kräfte, die durch keine Symmetrie
verbunden sind, lassen sich an ihnen nur mit einer neuen Setzung je Objekt ablesen.

## Kontrollen

- Schub R → M (Rapidität artanh β_sym) erhält s exakt (Rest 0) und gibt die Scheibenkoordinaten von M (Rest 2·10⁻¹⁶; Wolfram: exakt
  gleich). J_B(M) hat dieselben (b_S, b_C, b_3) wie T (Rest 0; Wolfram: exakt gleich).
- Stabilisator von (1, 0, 0) in so(3, ℝ): 1. 200 zufällige Elemente von SO(3, ℂ) erhalten s der Quadrantenpunkte auf 1,3·10⁻¹².
- Erster Lauf: die Ausgabe `k931_out.txt` war vollständig, das Skript brach danach beim Schreiben von `k931_daten.json` ab
  (Zahlentyp); behoben, zweiter Lauf mit identischen Zahlen.
- Frame und Versatz: Teile A, B, D benutzen nur Invarianten und Gruppenwirkungen; die Übersetzung u ↦ γ_L·u nach M ändert das Urteil
  nicht. Teil C vergleicht reine Zahlen je Beobachter; auch dort ändert die Übersetzung nichts am Befund (Abstand 85 in ln).
- Python und Wolfram stimmen in allen verglichenen Zahlen überein (`vergleich.json`).

## Ergebnis

| Teil | Messwert | Kriterium | Entscheidung |
| --- | --- | --- | --- |
| A, L1 (Frames R, M, P, T) | Bahnen: 3 unter Lorentz (R und M sind ein Zustand), 2 mit J_B, T, D (M und T getauscht), 2 mit voller Dualitätsdrehung | 4 Bahnen unter G₁ | a nicht erfüllt |
| A, L2 (Quadranten) | 4 Klassen unter Lorentz, 1 Bahn mit J_B, T, D (Kleinsche Vierergruppe wirkt einfach transitiv) | 4 Bahnen unter G₁ | a nicht erfüllt |
| B, L1 | Stabilisator-Dimension in so(3, ℂ) ⊕ u(1): R 2, M 2, T 2, P 3 (ohne Dualität überall 2) | paarweise verschieden, enthält 1, 3, 8 | b nicht erfüllt |
| B, L2 | 2, 2, 2, 2 | wie oben | b nicht erfüllt |
| C, L1 | beste von 192 Kombinationen: größte Abweichung 85,10 in ln (Faktor 10³⁷); mit freiem Vorfaktor 41,48 (Faktor 10¹⁸) | ≤ ln 2 = 0,69 ohne Vorfaktor | c nicht erfüllt |
| D | lichtartig: L1 eines (P), L2 keines | 3 (masselose Träger) oder 2 (unendliche Reichweite) | d nicht erfüllt |

## Warum es scheitert

1. **Die Frames sind keine vier verschiedenen Dinge.** R und M sind derselbe Feldzustand, gesehen von zwei Beobachtern (r83.1 c);
   eine Kraft ändert sich nicht durch einen Schub. M und T tauscht die Dualität J_B, und die ist im Bestand eine Symmetrie, unter der
   auch die Gravitation gleich bleibt (r07). Es bleiben zwei Klassen: s ≠ 0 und s = 0.
2. **Die Quadranten sind eine einzige Bahn.** Zeitumkehr T, Dualität J_B und Vierteldrehung D führen jeden Quadranten in jeden
   anderen. Jede Größe, die der Bestand einem Quadranten gibt, gibt er allen.
3. **Die Symmetrien sind zu klein und zu gleich.** U(1), SU(2), SU(3) haben die Dimensionen 1, 3, 8; die Scheibe hat überall 2 und am
   Lichtpunkt 3. Die ganze Scheibe ist der Zustandsraum *eines* Feldes vom Typ Maxwell, also höchstens einer Kraft.
4. **Die Stärken liegen 37 Zehnerpotenzen auseinander**, die Größen der Frames (b_S, b_3, Energieanteil, β) weniger als eine.
   Größen, die bei einem Frame null sind (b_S bei P, b_3 und |B|/|E| bei R), scheiden ganz aus.

## Nachtrag nach der Rechnung (nicht Teil des Urteils)

Die dreidimensionale Stabilisator-Algebra des Lichtpunkts ist auflösbar (abgeleitete Algebra Dimension 2, dann 0; Killing-Form Rang 1),
vom Typ e(2) wie die kleine Gruppe masseloser Teilchen, nicht su(2) (`k931c_out.txt`). Die Zahl 3 bei P ist also auch keine Spur
der schwachen Kraft. Nachträglich, nur Python, ohne Gegenprobe.

## Seed-Liste

Zahl der Einträge **gleich**. Kein Eintrag fällt, keiner kommt dazu.

## Lesart

- Die Frames und die Scheibe bleiben, was sie im Bestand sind: Zustände und Beobachter eines Maxwell-Feldes. Die drei Eichkräfte
  sitzen im Bestand in den Algebra-Faktoren ℂ ⊗ ℍ ⊗ 𝕆 (T7, konstruiert unter benannten Wahlen); die Gravitation hat dort keinen Faktor.
- Nicht geprüft: die Lesart „vier Stufen ℝ, ℂ, ℍ, 𝕆 = vier Kräfte“. Für ℂ, ℍ, 𝕆 ist das die bekannte Zuordnung aus T7; offen wäre
  allein, ob ℝ (HS(0)) die Gravitation tragen kann. Das wäre ein eigener Test mit eigener Vorab-Notiz und berührt den ruhenden
  Strang Graviton.
- Kein Register ändert sich. OP1–OP5, C5 und C6/T2 bleiben offen; die Stränge W und Graviton bleiben ruhend.
