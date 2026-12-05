# Ergebnis H449 · Spannung κ = 1 gegen κ = 2: Passen Prüfgleichung und Z01 im Re-Sektor zu derselben Lesart?

Datum 05.12.2026. Vorab: `Vorab_H449.md` (Commit 8f1f2e46, vor der Rechnung). Rechnung `k679_spannung_kappa_h449.py` → `k679_out.txt`,
Gegenprobe `k679b_gegenprobe.wl` → `k679b_out.txt` (Commit 9675ee14). Python und Wolfram stimmen überein (Kommutator-Phasen symbolisch, λ, Rest,
a(φ) und da/dx, Abstand zu Z01 auf 28 Stellen 0). Wolfram lief in zwei Blöcken; Block A ohne die für T1 nicht nötigen Definitionen (im Kopf vermerkt).
Einzige Warnungen `Symbol::undefined2`, `General::messages` (lokale Namen).

## Urteil: trägt teilweise (nach dem Wortlaut des Kriteriums); die Spannung ist aufgelöst

Es gibt nicht genau eine, sondern drei konsistente Lesarten. Sie unterscheiden sich nur im Richtungssatz (Gerade mit o = ±1, ohne Gerade), haben aber
dieselbe Reihenfolge (g), dieselbe Klasse (j = 0), dieselbe Phase (π/12) und dasselbe s_b = +1; kein Partner. Das Vorab-Kriterium nennt diesen Fall
„trägt teilweise“. **Die für B2 maßgeblichen Angaben sind eindeutig.** Seed-Liste gleich (7 Zahlen, 2 Bits, 9 Setzungen); ob B2 nun als hergeleitet zählt,
legt die Ergebnis-Notiz dem Autor vor (siehe „Was B2 jetzt ist“).

## Befunde

**T1 Kommutator-Abbildung** (72 Konfigurationen, 336 Geraden- und 1344 (N)-Fälle, 40320 Ströme): Der Strom [W_{k+1}, W_{k+2}] ist exakt ein Feld vom
Betrag 1 auf n'_k = n_{k+1} × n_{k+2} mit Phase −(φ_{k+1} + φ_{k+2}) = 2π(pos_k − 2j)/3 + 2 s_Re δ (Wolfram symbolisch). Also δ → 2δ mit umgekehrtem
Vorzeichen der δ-Verschiebung, Klasse j → j. **Die Umlaufrichtung bleibt** in dieser Konvention gleich; die in der Vorab-Notiz vermutete Umkehr gilt nur in
der Papierform „+Summe“ (H293). Diese Vermutung ist damit berichtigt.

**T2 Die Spannung war ein Artefakt.** Mit den echten Kommutator-Strömen sind Prüfgleichung an der Feldebene und an der Stromebene **dieselbe Gleichung**
(Y_(ab) = ½[W_a, W_b]; Differenz 0): Rest |cos 6δ|, λ = ∓2 sin 6δ, exakt nur bei δ = π/12 (36 von 72), nie bei π/6. In k676–k678 wurden Ebene und κ
unabhängig gewählt; daher die scheinbare Unverträglichkeit. Z01 trifft auf der Stromlage (Lage der echten Ströme) bei π/12 mit g und +G, auf der Feldlage bei
π/6 mit g⁻¹ und +G (dort ist die Prüfgleichung nicht lösbar). Mit g⁻¹ trifft π/12 Z01 nur unter −G.

**T3 Konsistente Lesarten unter S6, S8, H263:** drei, alle (δ = π/12, g, +G, j = 0), Lage der Ströme a(φ) = −31,1338° = Z01, da/dx = −½, **s_b = +1**
(sin δ_CP = −0,980). Kein exakter Partner, kein Toleranz-Partner. **g⁻¹ ist in keiner konsistenten Lesart** (1344/1344 und 336/336).

**T4 Gegen H325 und H446.** Die konsistente Lesart hat Re-Felder mit der Phase π/12 (Lesart C1, κ = 1 aus H433/H435), deren Ströme die Phase π/6 tragen.
Die Prüfgleichung hängt nicht an der Geraden: Richtungen auf einer Geraden und ohne Gerade sind gleichermaßen konsistent, nur σ unterscheidet sich (−1/+1),
wie die H293-Regel verlangt (C = +1). **H446 Befund 1 ist zu berichtigen:** Der Re-Sektor muss nicht auf einer Fano-Geraden liegen; das war eine Folge der
unabhängigen Wahl von Ebene und κ.

**T5 Fallen.** (a) Strom-Vorzeichen s_J dreht λ und die Lage um 180°; Antikommutator Rest 1. (b) Bei x = φ Rest 0,118 (= |cos 6δ|, wie im Im-Sektor) für π/12,
0,972 für π/6. (c) Die Im-Kontrolle reproduziert H293 ((N) λ = +2, (G) −2, C = +1) und Z01 mit s_b = +1. (d) Robust über alle 1344 und 336 Fälle.
Variante „Re-Felder selbst als Ströme“ (k678-Lesart): eine Lesart (Gerade o = −1, π/6, g⁻¹, +G), s_b = +1; getrennt gezählt.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet:** (1) Feld- und Stromebene der Prüfgleichung sind eine Gleichung, sobald die Ströme die echten Kommutatoren sind; die κ-Spannung ist aufgelöst.
  (2) Unter S6, S8, H263 und der Prüfgleichung (dieselbe wie hinter S4) bleibt im Re-Sektor nur die Reihenfolge g; mit ihr Z01 und s_b = +1, ohne Partner.
  (3) Die Lage der Re-Richtungen (Gerade oder nicht) ist für B2 gleichgültig.
- **Berichtigt:** H446 Befund 1 (Gerade nicht erzwungen); die Vermutung „Kommutator kehrt den Umlauf um“ aus `Vorab_H449.md` (gilt nur in einer Konvention).
  H446 und die Vorab-Notiz bleiben unverändert (append-only).
- **Gesetzt bleibt:** S6, S8, H263 (Zuordnung Kopie ↔ Kante gegenüber, Seed Z5), die Prüfgleichung im Re-Sektor und die Lesart „Re-Sektor als Felder mit
  Kommutator-Strömen“ (C1, κ = 1). H264 („g-Folge“) wird für die Reihenfolge nicht mehr gebraucht.
- **Nachträglich:** Die Auswahl g gegen g⁻¹ geschieht über den Z01-Treffer, nicht über die Prüfgleichung (die ist bei π/12 für beide Reihenfolgen exakt).
  Z01 ist die Lage-Formel aus H263 mit a₀ = 30° (Seed Z5, gesetzt und rückwärts geprüft). Die Alternative g⁻¹ trifft unter +G und H263 überhaupt keinen
  Datenpunkt; der B2-Partner braucht g⁻¹ zusammen mit einer anderen Kopie-Kante-Zuordnung (H447 T3) oder −G.
- Nicht blind: T1 (auf Papier erwartet). s_b rückwärts aus den Winkeln bestimmt; das Vorzeichen von δ_CP ist Folgerung, nicht blind gegenüber den Daten.

## Was B2 jetzt ist
Der B2-Partner (s_b = −1, sin δ_CP ≈ +0,98) ist unter S6, S8 und H263 mit der Prüfgleichung nicht erreichbar. Er braucht entweder −G (gegen S6) oder eine
andere Zuordnung Kopie ↔ Kante als H263 (gegen Z5). B2 ist damit keine Wahl neben S6 und Z5/H263 mehr, sofern man (i) die Prüfgleichung im Re-Sektor als
dieselbe Setzung zählt, auf der S4 beruht, und (ii) die Lesart C1 (Re-Felder mit Phase δ_ν/2, Ströme als Kommutatoren) als Teil des Bestands nimmt. Beides
ist keine neue Zahl, aber jeweils eine Lesart. Ob B2 deshalb aus der Seed-Liste fällt (Bits 2 → 1), entscheidet der Autor; bis dahin bleibt die Liste gleich.

## Bilanz B2 nach H446–H449
| Test | Urteil | Hergeleitet | Offen danach |
|---|---|---|---|
| H446 | trägt teilweise (schwach) | B2 unabhängig von SÂ | Reihenfolge, Klasse; „Re auf Gerade“ (hier berichtigt) |
| H447 | trägt teilweise | j = Zuordnung Kopie ↔ Kante (j = 0 aus H263) | Reihenfolge |
| H448 | widerlegt | Strom-Vorzeichen aus der Prüfgleichung, unsichtbar | Positionsreihenfolge; Spannung κ |
| H449 | trägt teilweise | Spannung aufgelöst; mit Prüfgleichung + H263 + S6 nur g, s_b = +1 | Zählung von Prüfgleichung und C1 als Bestand (Entscheidung des Autors) |
