# H408 · Kann eine Ladung auf 𝕊 zugleich einer Kopie treu sein und mit der Uhr G vertauschen?

Frage: Gibt es einen Operator Q auf ℂ ⊗ 𝕊, der eine der drei Oktonion-Kopien 𝕆_k invariant lässt, dort gleich Q₈^(k) ist und mit der Uhr G (oder KGK) vertauscht? Erkundung `Erkundung_H408.md` (03.12.2026), **nicht blind**: Das Ergebnis stand beim Aufsetzen analytisch fest, die Rechnung bestätigt nur.
Satz: **Nein**, für jeden Operator, jede Kopie und beide Hände. G² trennt die Einheit 1 (−9/4) von den Richtungen (−1/4); Q₈^(k) mischt 1 und u_k (Mischung 1/2). Mit der Uhr verträglich ist nur die Achse e₈; vertauschen mit I = R(e₈) ist dagegen möglich (Kontrolle, Rest 0). Prüfzahlen: linearer Rest 2/√13 = 0.5547 (Rang 256 gegen 257) für G und KGK in allen Fällen. Kein Widerspruch zum Satz.
Seed-Liste gleich: 7 Zahlen, 2 Bits, 9 Setzungen. Die Achsenwahl (CT-003) ist kein Seed-Eintrag; unter S6 und Ladungserhaltung ist die Achse e₈ erzwungen (Weggabel a in der Notiz).
Python `k636_test_h408.py` → `k636_out.txt`, Wolfram `k636b_gegenprobe.wl` → `k636b_out.txt`. Qiskit nicht eingesetzt.
Weggabel (Autor): (a) CT-003 prüfen (Empfehlung), (b) Strang anhalten und H407, H408 mit der Berichtigung zu H406 als Runde v5-r13 einbauen, (c) nächster Seed-Eintrag.
