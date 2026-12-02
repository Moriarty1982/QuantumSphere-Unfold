# H370 · Verlangt die Zählregel den Kern als Feld zweiter Ordnung?

**02.12.2026 · Vorab 3c94654 · k598 (Wolfram), k598b (Python, von einem kleineren Modell ausgeführt) · teilweise nicht blind · Urteil: trägt teilweise.** Zählt man die Lösungen der flachen Gleichung so, wie die Zählregel zählt, nämlich nach dem Spin k/2 der Kernkomponente (H363, H364), dann ist die Zylinderfrequenz auf dem Kern ohne weitere Wahl ±(k+1). Die Zahl (k+1)² entsteht dann von selbst; es gilt also p₈² = 1. Das Gewicht 1 ist aber keine Eigenschaft des Kerns, jede Komponente hat es. Und die Lesart „Tiefe = ln r“ aus H368 bleibt gesetzt. Damit sitzt die Setzung p₈² = 1 jetzt in einer einzigen, klareren Form: Tiefe = ln r. Einschränkung: Bei k = 0 hat der Kern keinen abfallenden Partner, dort ist die Paarung einseitig.

## Ansatz

Lösungen von Dψ = 0 auf ℝ⁴ (Tripel T plus Tiefe e₈, Faser ℂ¹⁶). Wachsender Zweig: homogene Lösungen vom Grad n. Abfallender Zweig über die Kelvin-Transformation ψ̃ = x̸ψ / r^{2n+4}. Für beide Zweige die Kernkomponente C ψ und die Richtungskomponente A ψ: Grad, Harmonie, Rang. Alle 35 Tripel, n = 0…3.

## Befunde (Wolfram, Gegenprobe Python)

| Größe | Ergebnis |
|---|---|
| Lösungen je Grad n | 16, 48, 96, 160 (n = 0…3), für alle Tripel gleich. |
| Kern, wachsender Zweig (Grad n) | Rang 2, 8, 18, 32 = 2(n+1)²: füllt ganz C ⊗ Harm_n. |
| Kern, abfallender Zweig (Zähler vom Grad n+1) | Rang 8, 18, 32, 50 = 2(n+2)²: füllt ganz C ⊗ Harm_{n+1}. |
| Harmonie | Kern- und Richtungskomponenten beider Zweige sind harmonisch, in allen Fällen. |
| Kelvin-Kontrolle (Tripel {1,2,3}, n = 1) | Alle 48 abfallenden Lösungen erfüllen Dψ̃ = 0; 24 davon haben eine Kernkomponente, alle homogen vom Grad −4 = −(n+3). |
| Kerngrad m | bekommt 2(m+1)² wachsende Moden (aus n = m, Exponent r^m) und für m ≥ 1 ebenso viele abfallende (aus n = m − 1, Exponent r^{−m−2}). **Bei m = 0 gibt es nur die zwei wachsenden Moden (Konstanten 1, e₈); ein abfallender Partner r^{−2} bräuchte den Spinor-Grad −1 und fehlt.** |
| Gewicht | Exponenten m und −m−2 liegen symmetrisch um −1: Gewicht 1, Zylinderfrequenz ±(m+1). Nach Spinor-Grad n gezählt (r^n, r^{−n−3}): Gewicht 3/2. |

**Warum H368 etwas anderes gab.** H368 hat den Operator bei festem Spinor-Grad n auf den Kern komprimiert. Ein abfallender Spinor vom Grad n hat seine Kernkomponente aber auf Grad n+1. Bei festem n werden also zwei verschiedene Kerngrade vermischt, daher (n+1)² + 5/4. Ordnet man nach dem Grad der Kernkomponente, trennt sich das sauber, und der Kern sieht (m+1)².

## Urteil nach Vorab-Kriterien

- Kernkomponente auf beiden Zweigen: für jedes m ≥ 1 ja, sogar voll (ganz C ⊗ Harm_m). Bei m = 0 fehlt der abfallende Zweig (nachträglich bemerkt, beim Lesen der Ränge für H371).
- Zuordnung eindeutig (m aus n = m und n = m − 1): ja, für alle Tripel.
- Gewicht 1 für Kernmoden ohne Wahl: ja, sobald nach der Kernkomponente gezählt wird.
- Zählung nach der Kernkomponente aus dem Bestand: ja, die Zählregel benennt die Kern-Moden nach ihrem Spin k/2 (H363, H364).
- Aber: Das Gewicht 1 gilt für jede Komponente, auch für die Richtungen. Es zeichnet den Kern nicht aus. Und Tiefe = ln r (Zylinderbild aus H368) bleibt eine Setzung.

Das sind die beiden Bedingungen für „trägt teilweise“ in der Vorab-Notiz. Inhaltlich ist der Fortschritt: Die Zahl 1 ist kein freier Wert mehr, sondern das konforme Gewicht einer harmonischen Funktion in vier Dimensionen. Offen ist nur noch, ob die Tiefe wirklich der Logarithmus des Radius ist.

**Gesetzt:** Tiefe = ln r, d = 4 (drei Querrichtungen plus Tiefe). **Hergeleitet:** Kernkomponenten beider Zweige füllen C ⊗ Harm_m für m ≥ 1, Exponenten m und −m−2, Gewicht 1, Frequenz ±(k+1), damit (k+1)² auf dem Kern. Bei k = 0 ist nur der wachsende Zweig da; dort ist (k+1)² = 1 einseitig. **Nachträglich:** Erklärung, warum die Operator-Kompression in H368 5/4 zu viel zeigt (Mischung zweier Kerngrade bei festem n).

## Werkzeuge und Grenzen

Wolfram Language (MCP-Kernel 15.0.1), exakte Nullräume und Ränge, Kelvin-Lösungen symbolisch geprüft. Ein erster Lauf hatte zwei Fehler im Skript (Harmonie-Prüfung für Grad < 2, Stichprobe ohne Kernkomponente). Beide sind behoben; die abgelegte Ausgabe stammt aus dem korrigierten Lauf. Die Python-Gegenprobe (NumPy mit der Tabelle aus `qam/recipes/hs_tower.py`, Nullräume numerisch per SVD mit Lücke 2,0 zu null, Kelvin-Kontrolle mit Differenzenquotienten, relativer Rest 4·10⁻⁸) hat nach der Regel des Autors ein kleineres Modell geschrieben und ausgeführt. Grad n ≤ 3; die Aussagen über Exponenten und Gewicht gelten für jedes n (Kelvin-Transformation). Qiskit ist nicht geeignet. Ein HDL-Guard ist nicht beteiligt. Ausgaben: [Wolfram](k598_out.txt), [Python](k598b_out.txt).

## Seed-Bilanz

**Zahl gleich:** 7 Zahlen, 2 Bits, 11 Setzungen. Kein Eintrag fällt weg, denn Tiefe = ln r ist selbst gesetzt. Die Setzung in S2/C2 für (k+1)² heißt jetzt **„Tiefe = ln r“**. Das ist eine Umbenennung, aber eine, die drei frühere Fassungen zusammenführt: p₈² = 1 (H367), Kern als Feld zweiter Ordnung (H368) und Abzug von 5/4 bei d = 4 (H369) sind dieselbe Aussage. Z1 bleibt gesetzt, OP1 offen. Kein Parameter wurde an β angepasst.

## Bilanz H367–H370 und Weggabel

Die offene Wahl für (k+1)² ist gewandert von p₈² = 1 (H367) über „Gewicht 1 statt 3/2“ (H368, H369) zu „Tiefe = ln r“ (H370). Diesmal ist die Wahl nicht nur umbenannt, sondern auf eine geometrische Aussage zurückgeführt, die im Bestand schon Vorläufer hat: Tiefe = Geschwindigkeit bei u² = 0 (H276), Tiefen-Erzeuger als Produkt, null auf dem Lichtkegel (H318). Mögliche nächste Schritte: (a) prüfen, ob der Bestand die Tiefe als Logarithmus einer Skala festlegt (etwa über H276 und H318); (b) Strang ruhen lassen und H368–H370 in die Runde v5-r07 aufnehmen. Empfehlung: (a), weil der Strang erstmals auf eine einzige, prüfbare Aussage zuläuft.

[H368](../tiefe_radius_h368/Ergebnis_H368.md) · [H369](../gewicht_drei_halbe_h369/Ergebnis_H369.md) · [H364](../kern_moden_spin_h364/) · [H367](../querimpuls_kugelgrad_h367/Ergebnis_H367.md)
