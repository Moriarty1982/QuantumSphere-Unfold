# Ergebnis H557 (k826): Die Wandkette legt nicht fest, ob die Umkehr des Drehsinns eine Umkehr der Reihenfolge ist

**Stand:** 11.12.2026. Vorab-Notiz `Vorab_H557_Drehsinn_Bit_und_Reihenfolge.md` (Commit ccb576a9, vor der Rechnung, unverändert).
Rechnung `k826_test_h557.py` → `k826_out.txt` (sympy exakt, 38 von 38 Kontrollen im Endlauf), Gegenprobe `k825b_k826b_gegenprobe.wl` →
`k825b_k826b_out.txt` (Wolfram, stimmt überein). Rechnung Claude Sonnet (Subagent); Hypothese, Kriterium, Gegenprobe und Urteil Claude
Fable 5.2. Freier Arbeitsspeicher 15,7 GB. Überwiegend nicht blind; blind waren die Wirkungen auf O2 für Ad(k), Ad(i), ψ̄ und auf dem
Paarraum.

## Urteil: widerlegt
Nach dem Wortlaut (alle Objekte O1 bis O4) ist Σ leer, H557a also nicht erfüllt. Beschränkt man auf die reellen Objekte (O1, O2, O3
reell), ist Σ = {Ad(j), Transposition} und enthält beide Arten; H557b ist nicht erfüllt. In keiner Lesart ist eine Art ausgezeichnet.

## Ergebnis
| Operation | Art | O1 d(sθ) | O2 u_eff(s) | O3 reell d ⊗ d | O3 Pfadmodell U_s | O4 V8 |
|---|---|---|---|---|---|---|
| Ad(i) | Automorphismus | fest | −u(−s) | fest | fest | fest |
| Ad(j) | Automorphismus | kehrt um | u(−s) | kehrt um | fest | fest |
| Ad(k) | Automorphismus | kehrt um | −u(s), Tiefe kehrt um | kehrt um | fest | fest |
| ψ̄ (F3) | Umkehr der Reihenfolge | kehrt um | −u(s), Tiefe kehrt um | kehrt um | nicht definiert | nicht definiert |
| Transposition (F4) | Umkehr der Reihenfolge | kehrt um | u(−s) | kehrt um | fest | fest |
| Inverse | Umkehr der Reihenfolge | kehrt um | Tiefe kehrt um | kehrt um | kehrt um | kehrt um |
| komplexe Konjugation | antilinear | fest | fest | fest | kehrt um | kehrt um |

- Die Wandlösung ψ_s geht nur unter Ad(j) wieder in eine Lösung der Wandgleichung der Familie −s über. Unter der Transposition stehen
  die Faktoren in vertauschter Reihenfolge; das Bild löst die Gleichung mit Rechtswirkung.
- Ad(k) und ψ̄ kehren Drehsinn und Tiefe zugleich um; der relative Sinn s bleibt.
- Paarraum: d ⊗ d lässt B₊ fest und dreht die Ebene (B₋, B′) um sθ, B′ = (e₁e₁ − e₂e₂)/√2. i ⊗ i, j ⊗ j, k ⊗ k wirken auf (B₊, B₋, B′)
  als diag(1, −1, −1), diag(1, −1, 1), diag(1, 1, −1).
- In E2 wirkt Ad(j) gemeinsam, die Transposition einseitig (H546 reproduziert).

## Lesart
- **Hergeleitet (exakt):** Auf den reellen Objekten der Kette kehren ein Automorphismus (Ad(j)) und eine Umkehr der Reihenfolge
  (Transposition) den Drehsinn gleich gut um. Die Kette entscheidet die in H546 offene Lesart nicht. Die Gleichsetzung „H540 = Teil
  ‚ein g‘ von B4“ bleibt an drei gesetzten Wahlen hängen (E2, Lesart, Paarung).
- **Nachträglich (kein Befund des Tests):** Das komplexe Pfadmodell aus k788 (Phase e^{isπf} auf B₋) wird von keiner reellen
  Operation der Wandalgebra umgekehrt, nur von der komplexen Konjugation und der Inversen. Der Grund: Im reellen Bild läuft die Umkehr
  über den Partner B′, den das Pfadmodell nicht enthält. Das Bit s der Ablesung V8 ist in diesem Modell ein Vorzeichen von i, also
  näher an einer Zeit- oder Orientierungsumkehr als an einem Sektortausch. Das stützt die Sedenion-Lesart aus H546 (gemeinsame
  Operation, nahe S6), ist aber eine Eigenschaft des gesetzten Minimalmodells.
- **Gesetzt bleibt:** Bit H540, E2, Pfadmodell k788.

## Kontrollen und Grenzen
Frame und Versatz: rahmenfreie Wandalgebra und Paarraum, kein Messwert. Grenzen: sieben Operationen; die Auswertung „auf allen Objekten“
verlangte eine Auslegung (O3 reell gegen Pfadmodell), deshalb sind beide Lesarten berichtet und das Urteil hängt nicht daran. Erster Lauf
hatte fünf Fehlmeldungen aus Fehlern in den Kontrollen des Skripts (Vergleich exp gegen cos/sin, Einordnung in E2); berichtigt, kein
Kriterium geändert.

## Folgen
- **Seed-Liste:** Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen); nicht geändert. OP1 und OP4 offen. Register v5.13.0 unverändert.
