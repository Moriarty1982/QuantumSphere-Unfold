# H431 · Legt das Bahn-Wörterbuch den Zweig B2 fest? Ergebnis

04.12.2026. Vorab: `Vorab_H431.md` (Commit 392c7dab). Rechnung `k661_b2_bahn_h431.py` → `k661_out.txt`, Gegenprobe `k661b_gegenprobe.wl` →
`k661b_out.txt` (Commit 8b42994a).

**Urteil: widerlegt.** Das Bahn-Wörterbuch baut N̂ nicht aus dem Feld. Aus g, ψ, τ und D entstehen nur Zirkulanten. N̂ braucht zusätzlich
eine Drehung mit einem Drehsinn, und dieser Drehsinn ist s_b selbst. Damit bleibt s_b frei, und B2 bleibt ein eigenes Bit. Seed-Liste gleich
(7 Zahlen, 2 Bits, 9 Setzungen).

## Was die Rechnung zeigt
- **T1 (negativ, exakt):** g, ψ, τ, D und i erzeugen nur span{1, T, T²}. N̂ hat davon den relativen Abstand 0,826 (auch am Baum, b = 0: 0,816).
  N̂ hat das Brannen-Spektrum zu δ_ν, ist aber nur unter A = −D·R invariant. Zerlegt ist N̂ = (1 + c) ⊕ [[1 − c, √2·b], [√2·b, 1]]. Der Weg vom
  Zirkulanten dorthin ist eine Drehung um φ(δ_ν) ≈ 11,94° mit b ∝ √(sin x·cos(π/6 − x)) ~ √x, also mit Verzweigungspunkt am Baum. Der Drehsinn
  dieser Drehung ist s_b. Eine Bauvorschrift dafür steht nicht im Bestand. Konjugation von N̂ wirkt nicht, weil N̂ reell ist.
- **T2:** Das globale Strom-Vorzeichen s dreht a um 180°, nie auf 180° − a. Die Spiegelfamilie 180° − a entsteht nur, wenn im Re-Sektor die
  Ortsreihenfolge (g ↔ g⁻¹) oder gleichwertig das Vorzeichen der Kettenphase umgedreht wird. Die Lage Z01 (−31,13°) verlangt den Halbwinkel
  (Phase +δ_ν/2). Wie die Phase im Re-Sektor an δ_ν hängt (Faktor ½, Vorzeichen), legt der Bestand nicht fest. Die Rechnung hat es nur abgetastet.
- **T3:** Basis (s_b = +1, Z01) gibt sin δ_CP = −0,97989 (258,49°), der B2-Zweig (−1, 180° − a) gibt +0,97989 (101,51°), beide bezüglich der
  Zeit-Einheit, mit gleichen Winkeln. Gemischte Paare (−1, Z01) und (+1, 180° − a) verfehlen die Winkel.
- **T4:**

| Wahl | Winkel passen | ist B2 |
|---|---|---|
| s_b → −1 allein | nein | nein |
| s → −s | nein | nein |
| N̂ konjugiert | ja | nein (wirkungslos) |
| K auf dem Ladungssektor (gegen S8) | ja | ja, verletzt aber S8 |
| g⁻¹ im Re-Sektor allein | nein | nein |
| g⁻¹ im Re-Sektor + Klasse j + s_b zusammen | ja | ja |

  B2 ist also die gemeinsame Umkehr von s_b, Ortsreihenfolge im Re-Sektor und Klasse. Keine Einzelwahl dreht B2. Die gemeinsame Umkehr ist mit
  dem Bestand verträglich, weil das Re-Sektor-Wörterbuch fehlt.
- Python und Wolfram stimmen in allen Identitäten und Zahlen. Basis und B2 sind auf 30 Stellen gleich bis auf J → −J. Zwei Wolfram-Vorläufe
  (FindRoot) sind gescheitert und vermerkt.

## Urteil nach der Vorab-Regel
In der festgelegten Reihenfolge geprüft. **widerlegt:** T1 ist negativ, N̂ lässt sich nicht über das Bahn-Wörterbuch aus dem Feld bauen, und
s_b bleibt frei. Außerdem ist die gemeinsame Umkehr (T4, letzte Zeile) verträglich.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet:** Das Bahn-Wörterbuch erzeugt nur Zirkulanten. N̂ = Zirkulant + Drehung φ(δ_ν) ~ √x, deren Drehsinn s_b ist. B2 = gemeinsame
  Umkehr von s_b, Ortsreihenfolge im Re-Sektor und Klasse.
- **Offen gefunden:** Für den Re-Sektor fehlt das Gegenstück zu H430. Wie die Phase der Neutrino-Kopien an δ_ν hängt (Halbwinkel und Vorzeichen)
  und welche Ortsreihenfolge dort gilt, steht nicht im Bestand.
- **Gesetzt bleibt:** B2.

## Seed-Liste
Gleich (7/2/9). B2 präziser: „H431: B2 = gemeinsame Umkehr von s_b (Drehsinn der Drehung φ(δ_ν) ~ √x von N̂ weg vom Zirkulanten),
Ortsreihenfolge im Re-Sektor und Z₃-Klasse; das Bahn-Wörterbuch baut N̂ nicht, ein Re-Sektor-Wörterbuch fehlt.“

## Offen und mögliche nächste Schritte
- Re-Sektor-Wörterbuch nach dem Muster von H430: Phase der Neutrino-Kopien gegen δ_ν (Halbwinkel, Vorzeichen) und Ortsreihenfolge aus der Bahn.
  Legt es Reihenfolge und Klasse fest, dann bleibt für s_b nur ein Wert, der zu den gemessenen Winkeln passt. Das Vorzeichen von δ_CP würde dann
  aus den Winkeln folgen.
- H418–H431 sind noch in keiner Companion-Runde (nächste v5-r19).
