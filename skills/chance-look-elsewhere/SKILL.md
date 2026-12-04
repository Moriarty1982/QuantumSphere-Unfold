---
name: chance-look-elsewhere
description: Schätze ab, ob ein Zahlentreffer oder Musterbefund mit Zufall verträglich ist, wenn mitgezählt wird, wie viele Lesarten, Konstanten, Paare oder Fenster durchsucht wurden.
---

# Zufall und Look-elsewhere

- Wann: Ein Wert trifft eine Messgröße oder ein Scan findet ein Muster, und vorher wurden mehrere Formen, Konstanten, Zählregel-Paare, Ziele oder Einstellungen probiert. Pflicht vor einer Aussage wie „bemerkenswerter Treffer“.
- Die Suche ehrlich zählen: alle Kandidaten, auch verworfene und widerlegte Tests, die Fensterbreite je Ziel und die Abhängigkeit zwischen Zielen (zwei Ziele um denselben Wert zählen fast als eines). Die Zählung vor der Rechnung in einer Methoden-Notiz festlegen.
- Teil A (belegte Einzelsuchen): je Treffer p = Anteil des Suchraums, der das Fenster trifft. `python3 tools/krypto/krypto_scan.py chance --p p1 p2 ... --observed k` gibt Σp und P(≥k) (Poisson-Binomial). Das ist eine Untergrenze, weil ungezählte Suchen fehlen.
- Teil B (fester Katalog): p eines einzelnen Kandidaten mit Zahl der gleichwertigen Kandidaten N verrechnen: `chance --p-single p --trials N` gibt Bonferroni N·p, Šidák 1−(1−p)^N und die erwartete Zahl gleich guter Treffer. Ab erwartet ≳ 0,3 gilt der Treffer als mit Zufall verträglich (Maßstab k235).
- Für Muster in Folgen das Nullmodell im Scan selbst verwenden (`report`, `p_global`), sonst Permutationen mit festem Seed.
- Fehlt ein Verfahren für die Zählung (z. B. abhängige Ziele, Gitter-Suchen, Trials-Faktor aus einer Simulation), es als Funktion in `tools/krypto/krypto_scan.py` oder als Methode unter `tools/krypto/methoden/` ergänzen, mit Test und Gegenprobe, und in `tools/krypto/METHODEN.md` eintragen (Regel dort).
- Ergebnis als Satz in die Notiz: „mit Zufall verträglich“ oder „unter Zufall unwahrscheinlich bei N gezählten Versuchen“. Die Abschätzung ist keine Herleitung; rückwärts bestimmte Größen bleiben „rückwärts bestimmt“.

Projektbeispiel: [Zufallsabschätzung k235](../../notes/research/chance_estimate_2026_11_18/README.md).
