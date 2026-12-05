# Vorab H449 · Spannung κ = 1 gegen κ = 2: Passen Prüfgleichung und Z01 im Re-Sektor zu derselben Lesart?

Datum 05.12.2026, vor der Rechnung. Auftrag: Marc, Karte „Spannung κ = 1 gegen 2 klären“ nach H448.
Hypothese, Kriterium und Urteil schreibt das starke Modell, Rechnung und Gegenprobe das kleine. Nummern H449, k679 (gegen `origin/main` und alle Zweige geprüft).

## Vorwissen geprüft
- H448 (`h264_vorzeichen_re_h448/`, k678): An der Stromebene λ = 2 o s_Re sin 3δ, Rest |cos 3δ|; exakt lösbar nur κ = 2 (Phase δ_ν = π/6), nicht κ = 1
  (Rest 0,707). An der Feldebene lösbar κ = 1 bei x = 0 (δ = π/12, σ = −s_Re), nicht κ = 2 (Rest 1). Z01-Treffer dagegen: Stromebene κ = 1 (mit g),
  Feldebene κ = 2 (mit g⁻¹) unter +G (H446 T3, H447 T2).
- κ in k676–k678: κ = 2 heißt Phase π/6 − x, κ = 1 heißt (π/6 − x)/2 (H435: Faktor ½ in Z01 ist Feld gegen Strom).
- H293 (nachträglich): Felder bei π/12 ↔ Ströme bei π/6. Die Ströme [U_{k+1}, U_{k+2}] dreier Felder mit Phasen 2πk/3 ± δ tragen die Phasen
  (Summe der beiden anderen) = −2πk/3 ± 2δ: doppelte Phase und umgekehrte Umlaufrichtung (auf Papier, ungeprüft im Re-Sektor).
- H325 Teil A: Im-Baum θ = ±π/6 (δ = π/12), Re-Baum θ = ±π/3 (δ = π/6). H437: Ströme der geladenen Felder liegen auf einer Fano-Geraden.
- H446 Befund 1 („Re-Sektor an der Stromebene auf einer Geraden“) beruht auf der Prüfgleichung im Re-Sektor; H447/H448: B2 = Positionsreihenfolge
  der Re-Phasen relativ zur Ebene.

## Hypothese
Die Spannung entsteht, weil in k676–k678 „Ebene“ und „κ“ unabhängig gewählt wurden, obwohl Feld und Strom über den Kommutator verbunden sind
(Strom = doppelte Phase, umgekehrte Umlaufrichtung). Liest man den Re-Sektor als **Felder W_k und ihre Kommutator-Ströme [W_{k+1}, W_{k+2}]**, dann
gibt es genau eine Lesart, in der die Prüfgleichung (auf der passenden Ebene) und Z01 zugleich gelten. Weil der Kommutator die Umlaufrichtung umkehrt,
ist die Reihenfolge dann keine freie Wahl mehr, sondern durch die Ebene festgelegt, auf der die Prüfgleichung gilt.

## Tests
- **T1 Kommutator-Abbildung.** Für Re-Felder W_k = u(Phase_k, n_k) (Phase 2π(pos_k + j)/3 − s_Re·δ, δ = π/12 und π/6, Reihenfolge g/g⁻¹, Richtungen
  auf einer Fano-Geraden und ohne Gerade) die Ströme [W_{k+1}, W_{k+2}] bilden: Phasen, Betrag, Umlaufrichtung, Richtungen, Klasse j. Bestätigen oder
  widerlegen: doppelte Phase, umgekehrte Umlaufrichtung, j → ?
- **T2 Konsistente Lesarten.** Für alle Kombinationen (Feldphase δ ∈ {π/12, π/6} ggf. mit x, Reihenfolge, s_Re, j, Lage der Richtungen): Prüfgleichung auf
  Feld- und auf Stromebene (Form wie k678, Zuordnung H263) und Z01 (Lage aus Feldern bzw. aus den tatsächlichen Kommutator-Strömen, beide angeben).
  Welche Kombinationen erfüllen Prüfgleichung (auf mindestens einer Ebene, λ > 0 unter S6) **und** Z01 exakt (Wert und da/dx = −½)?
- **T3 Eindeutigkeit und s_b.** Wie viele konsistente Lesarten unter S6, S8, H263? Reihenfolge, Ebene der Prüfgleichung, s_b (exakt und Toleranz 0,01).
  Ist der Partner (s_b = −1) ausgeschlossen? Ist die Reihenfolge durch die Konsistenz erzwungen?
- **T4 Gegen H325 und H446.** Liegt die konsistente Lesart am Re-Baum (Feldphase π/6) oder am Im-Baum (π/12)? Sind die Richtungen auf einer Geraden
  (H446 Befund 1) oder nicht? Folgt der Befund aus H446, oder muss er berichtigt werden?
- **T5 Fallen.** (a) Ströme als Antikommutator oder mit Vorzeichen s_J (H448: unsichtbar in der Lage). (b) x ≠ 0: Rest bei x = φ wie im Im-Sektor
  (sin 6φ bzw. |cos 3δ|), getrennt melden. (c) Im-Sektor zur Kontrolle durch dieselbe Konsistenz-Prüfung (soll H293/H430 reproduzieren).
  (d) Robust über die 1344 (N)-Fälle.
- Wolfram-Gegenprobe von T1 (Phasen der Kommutatoren symbolisch) und T2 (Prüfgleichung, Lage für die konsistenten Lesarten).

## Kriterium
- **trägt:** T1 bestätigt die Kommutator-Abbildung; T2/T3 genau eine konsistente Lesart unter S6, S8, H263, mit erzwungener Reihenfolge und s_b = +1 bzw.
  genau einem s_b; Partner ausgeschlossen; keine neue Setzung außer der Prüfgleichung im Re-Sektor (dieselbe wie hinter S4; in der Ergebnis-Notiz offen
  ausweisen). Dann folgt B2 aus vorhandenen Einträgen: **Bits 2 → 1**. s_b rückwärts bestimmt; das Vorzeichen von δ_CP ist Folgerung, nicht blind.
- **trägt teilweise:** Eine konsistente Lesart existiert und löst die Spannung, aber die Reihenfolge bleibt frei oder braucht eine weitere Wahl; oder mehrere
  konsistente Lesarten mit gleichem s_b.
- **widerlegt:** Keine Lesart erfüllt Prüfgleichung und Z01 zugleich. Dann trägt die Prüfgleichung im Re-Sektor nicht, H446 Befund 1 ist zu berichtigen,
  und B2 beruht allein auf dem Z01-Fit.

## Welcher Eintrag könnte sinken
B2 (Bits 2 → 1), nur beim Urteil „trägt“.

## Was nicht blind ist
T1 (Phasen der Kommutatoren) ist auf Papier zu erwarten. Blind: welche Lesart T2 als konsistent ausweist, die erzwungene Reihenfolge, s_b.

## Werkzeuge
Python `k679_spannung_kappa_h449.py` → `k679_out.txt` (baut auf k678/k677/k676 auf); Wolfram `k679b_gegenprobe.wl` → `k679b_out.txt`.
Qiskit und HDL-Vergleich nicht einschlägig.
