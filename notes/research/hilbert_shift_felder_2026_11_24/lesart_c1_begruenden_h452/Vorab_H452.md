# Vorab H452 (k682): Folgt die Lesart C1 (Re-Felder bei δ_ν/2, Ströme als Kommutatoren) aus Prüfgleichung, S3 und H264?

**Datum:** 05.12.2026, vor der Rechnung festgeschrieben. **Auftrag:** Marc, Karte „Lesart C1 begründen (H452)“ nach v5-r22.
**Seed-Liste:** C1 ist kein eigener Eintrag, sondern ein offener Vermerk bei der Streichung von B2 (H449, Entscheidung 05.12.2026). Der Test
kann die Zahl nicht senken (7 Zahlen, 0 Bits, 9 Setzungen bleiben); er kann den Vermerk C1 auflösen oder bestätigen, dass er eine eigene
Lesart bleibt. Er kann keine Zahl erhöhen. Fällt er „widerlegt“ aus, wird das dem Autor vorgelegt, weil die Streichung von B2 auf C1 ruht.

## Was C1 ist (Stand H449)
Im Re-Sektor sind die Felder bei der Phase π/12 (= δ_ν/2 am Baum), ihre echten Kommutator-Ströme bei π/6 (= Re-Baum aus S3). Im Im-Sektor
ist der Baumwert π/12 selbst die Feldphase (H293). H435: dieselbe Lesart in beiden Sektoren scheitert (Im als Strom: Rest 0,7071; Re als Feld: Z01
nicht getroffen). H449 T2: mit echten Kommutatoren ist die Prüfgleichung auf Feld- und Stromebene dieselbe, Rest |cos 6δ|, exakt nur bei
δ = π/12 (36 von 72 Fällen), nie bei π/6.

## Hypothese
C1 ist keine Wahl je Sektor, sondern folgt aus drei Bestandsstücken:
1. **Prüfgleichung in beiden Sektoren** (dieselbe Setzung wie hinter S4, bei der Streichung von B2 als Bestand gezählt),
2. **S3** (Baumwerte π/6 im Re-, π/12 im Im-Sektor),
3. **H264** (Strom = Kommutator der Felder, aus der Produktregel der G₂-Kopien unter „Kopie = Generation“; Grundlage von Z5/H263),
mit der einen, für beide Sektoren gleichen Regel „ein Baumwert ist die Phase der Felder oder ihrer Kommutator-Ströme“. Dann ist je Sektor genau
eine Ebene mit der Prüfgleichung verträglich: Im = Feld, Re = Strom. Die Ebenen-Zuordnung je Sektor (H435) wäre dann hergeleitet.

## Vorwissen geprüft
- H293 (`lage_generationen_h293`): Rest² = cos² 6δ, Darstellung genau bei δ = π/12 + nπ/6; Felder bei π/12 ↔ Ströme bei π/6.
- H435 (`lesart_c1_h435`): C1 umbenannt in „Re liest Strom, Im liest Feld“; gleiche Regel in beiden Sektoren bricht Im; zweiter Spin-Lift in keinem Sektor.
- H437: neutrale Felder sind nicht die Kantenströme des geladenen Sektors (Rest 1).
- H449 (`spannung_kappa_h449`): Feld- = Stromebene der Prüfgleichung; konsistente Lesart Re-Felder π/12, Ströme π/6.
- H264 (`woerterbuch_g2_h264`): [u_a, u_b] = 2u_c(p × q) − 2(p·q) sin(θ_b − θ_a) e₈; Strom = Kommutator.
- **Nicht blind:** K1 und die Im-Hälfte von K3 stehen in H293/H435/H449. **Neu:** die Frage als eine Regel für beide Sektoren über alle Ebenen
  (Feld, Strom, Strom des Stroms) mit vollständiger Aufzählung der Lösungsklassen, und die Prüfung, ob die Re-Lösung bis auf Bestandssymmetrien eindeutig ist.

## Rechnung
- `k682_c1_h452.py` (Python, Maschinerie aus H293/H449 importiert) → `k682_out.txt`; `k682b_gegenprobe.wl` (Wolfram, exakt) → `k682b_out.txt`.
- **A:** Lösungsmenge der Prüfgleichung für die Feldphase δ ∈ [0, 2π) exakt (erwartet π/12 + (π/6)ℤ); Lage der Richtungen wie in H449 (N und G).
- **B:** Je Sektor und Ebene ℓ ∈ {Feld, Strom, Strom des Stroms}: Feldphasen δ, deren Ebene-ℓ-Phase gleich dem Baumwert ist (Phase der Ebene ℓ
  = 2^ℓ·δ, modulo der Periode, die H293/H449 für die Ströme ausweisen; die Periode wird aus den echten Kommutatoren bestimmt, nicht angenommen);
  davon die Lösungen der Prüfgleichung. Ausgabe: Tabelle Sektor × Ebene → Anzahl verträglicher Klassen.
- **C:** Für die Re-Lösungen: Äquivalenz unter Bestandssymmetrien (Kopienschritt kπ/3 bzw. 2π/3, Vorzeichen, (c, δ) ↦ (−c, −δ)); trifft jede
  Klasse Z01 (−31,1338°) und s_b = +1 wie in H449?
- **D:** Kontrolle: H449-Konfiguration reproduziert (Rest bei x = φ 0,118, Lage −31,1338°).

## Kriterien (vor der Rechnung)
- **K1** Prüfgleichung exakt lösbar genau für δ ∈ π/12 + (π/6)ℤ (Wolfram symbolisch).
- **K2** Im-Sektor: genau die Ebene Feld verträglich (Strom und Strom des Stroms nicht).
- **K3** Re-Sektor: genau die Ebene Strom verträglich (Feld und Strom des Stroms nicht).
- **K4** Die verträglichen Re-Klassen sind unter Bestandssymmetrien eine einzige und geben Z01 mit s_b = +1.
- **K5** Die Regel „Baumwert = Phase von Feld oder Strom“ braucht keine weitere Eingabe außer Prüfgleichung, S3, H264 (am Text geprüft; insbesondere,
  ob „höchstens eine Kommutatorstufe“ zusätzlich gesetzt werden muss: falls K2/K3 schon ohne diese Schranke eindeutig sind, ist K5 erfüllt).

## Urteil (Regel)
- **trägt:** K1–K5 erfüllt. C1 ist aus Prüfgleichung, S3 und H264 hergeleitet; der Vermerk C1 bei der B2-Streichung entfällt.
- **trägt teilweise:** K1–K4 erfüllt, K5 nicht (eine zusätzliche Schranke oder Lesart nötig; sie wird benannt und ersetzt C1).
- **widerlegt:** K2, K3 oder K4 verletzt (in einem Sektor keine oder mehrere verträgliche Ebenen, oder Re-Klassen ohne Z01/mit s_b = −1). Dann wird
  dem Autor vorgelegt, ob die Streichung von B2 so stehen bleibt.
- Weitgehend nicht blind; die Ergebnis-Notiz sagt offen, was neu ist.
