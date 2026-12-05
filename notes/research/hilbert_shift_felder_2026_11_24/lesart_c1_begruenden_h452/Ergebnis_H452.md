# Ergebnis H452 · Folgt die Lesart C1 aus Prüfgleichung, S3 und H264?

Datum 05.12.2026. Vorab: `Vorab_H452.md` (Commit 9bb476fe, vor der Rechnung, unverändert). Rechnung `k682_c1_h452.py` → `k682_out.txt`, Gegenprobe
`k682b_gegenprobe.wl` → `k682b_out.txt`. Werkzeuge: Python (numerisch, echte Kommutatoren, Maschinerie aus k676/k679) und Wolfram Language (exakt für A,
symbolische Phasen der Stufen 1 und 2, exakte Bruchtabelle für B); beide stimmen überein. Grenzen: Wolfram prüft die Phasen nur auf der Richtung N und in
allgemeinen Phasen a, b, c; Rest, Lage, Z01, s_b und die 1344/336 Richtungssätze nur in Python. Wolfram lief in drei Blöcken unter 60 s (Kopf der out-Datei).

## Urteil: widerlegt (nach dem Wortlaut der Vorab-Regel, K4 verletzt)

K1, K2, K3 und K5 sind erfüllt, K4 nicht: Unter den Bestandssymmetrien bleiben im Re-Sektor drei Strom-Klassen j_eff = 0, 1, 2; nur j_eff = 0 trifft
Z01 mit s_b = +1, j_eff = 2 ist der bekannte Toleranz-Nachbar mit s_b = −1 (H435), j_eff = 1 hat keinen Fit. Die Vorab-Regel verlangte eine einzige Klasse
unter Symmetrien; das ist nicht erfüllt, also „widerlegt“. Weitgehend nicht blind.

**Nachträglich (nicht Teil der Kriterien):** j_eff ist die Klasse j aus H447 (Zuordnung Kopie ↔ Kante). Sie wird nicht durch eine Symmetrie, sondern durch
H263 (Seed Z5) auf j = 0 festgelegt (H447, H449). Mit Z5 bleibt genau j_eff = 0, also Z01 und s_b = +1, wie in H449. Der widerlegte Teil der Hypothese
ist damit nur die Formulierung von K4 („eine Klasse unter Symmetrien“); die Ebenen-Zuordnung von C1 (Im Feld, Re Strom) ist aus Prüfgleichung, S3 und H264
hergeleitet und ohne Schranke an die Kommutatorstufe eindeutig (geprüft bis Stufe 4). Die Streichung von B2 ruht damit auf S6, S8, Z5, Prüfgleichung, S3
und H264; der Vermerk „Lesart C1“ schrumpft auf „Prüfgleichung gilt für die Generationsfelder (Stufe 0)“, wie sie in H293 definiert ist. Ob die Streichung
so stehen bleibt, entscheidet der Autor.

## Kriterien
| | Ergebnis | Zahl |
|---|---|---|
| K1 | **erfüllt** | Rest = \|cos 6δ\|, λ = ±2 sin 6δ (Python 1e-14, Wolfram symbolisch). Exakt lösbar genau bei δ ∈ π/12 + (π/6)ℤ: 12 Stellen in [0, 2π) (Raster π/1200: 12 von 2400; Wolfram: 12, Gleichheit True); an allen 1344 N- und 336 Geradentripeln 16128/16128 bzw. 4032/4032 bei den Kandidaten, 0 von 40320 bei Nichtkandidaten. |
| K2 | **erfüllt** | Im-Sektor: Feld 1 Klasse (δ = π/12; 2 mit Vorzeichen ±), Strom 0, Strom des Stroms 0 (auch Stufen 3, 4: 0). Bsp.: Strom bei δ = π/24 gibt Rest 0,7071 (wie H435). |
| K3 | **erfüllt** | Re-Sektor: Feld 0 (δ = π/6: Rest 1), Strom 1 Klasse (δ = π/12 mod π/3; 2 mit ±), Strom des Stroms 0 (Stufen 3, 4: 0). Variante „streng“ (ohne Klassenwechsel j): dieselbe Tabelle (Im 1/0/0, Re 0/1/0). |
| K4 | **nicht erfüllt** (Wortlaut) | Die verträglichen Re-Klassen sind unter S1/S3 und der Gleichheit der Ströme nicht eine, sondern drei Strom-Klassen j_eff = 0, 1, 2 je (Reihenfolge, Richtungssatz). Z01 exakt trifft nur j_eff = 0 (Reihenfolge g, +G): 1 von 6 (3 j_eff × 2 Reihenfolgen); s_b = +1 dort. Modulo 120° (Kopienschritt in der Lage) liegen alle drei bei Z01 + 120°·k (Reihenfolge g: 3 von 3), aber s_b ist (+1, keiner, −1): j_eff = 2 gibt s_b = −1 im Toleranzband (Abw. 0,00096, sin δ_CP +0,982), j_eff = 1 passt nicht. Die Klasse j_eff ist also keine Symmetrie des Ergebnisses. |
| K5 | **erfüllt** (mit Bemerkung) | Die Eindeutigkeit von K2/K3 gilt ohne Schranke „höchstens eine Kommutatorstufe“: Stufen 0–4 geprüft (Im nur Stufe 0, Re nur Stufe 1), und zwar rechnerisch für alle l (Phase 2^l δ ≡ ±τ mod 2π/3 mit δ ∈ π/12 + (π/6)ℤ: Im nur l = 0, Re nur l = 1). Eingaben: Prüfgleichung auf den Feldern der Stufe 0, S3, H264 (Strom = ½[ , ]) und die Regel selbst. |

Weitere Zahlen. **Turm (B1):** echte Kommutatoren, Betrag 1 und Rest 0 auf n'_k = n_{k+1}×n_{k+2}/|·| in allen 1680 Richtungssätzen, Stufen 0–3; Phase p_{l+1,k} = −(Summe der
beiden anderen), Steigung (−2)^l (0..4: −1, 2, −4, 8, −16), symbolisch in Wolfram für l = 1, 2. **Periode (B2)** aus den Kommutatoren: mit Klassenwechsel (2π/3)/2^l
(π/1,5; π/3; π/6; π/12; π/24), streng 2π/2^l. **C:** 432 Konfigurationen (δ0 = mπ/12, m ungerade, δ(x) = δ0 − x/2, ± s_Re, 2 Reihenfolgen, j = 0..2, 3 Richtungssätze), Prüfgleichung
exakt in 432/432; Z01 (Lage S) exakt in 36 (g/+G und g⁻¹/−G, je 18), alle mit s_b = +1 und sin δ_CP −0,98 und alle mit j_eff = 0; Richtungssatz (N, Gerade o = ±1) ohne Einfluss;
Lage F: 0 Treffer. S6 (+G) lässt die g⁻¹/−G-Hälfte weg. **D (Kontrolle H449):** reproduziert: Rest bei x = φ 0,118453 = |cos 6δ(φ)|, Lage −31,13381° = Z01(φ), da/dx = −½, s_b = +1,
Prüfgleichung exakt in 36 von 72 (alle bei π/12, keine bei π/6), Feld- = Stromebene (Differenz 0).

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet:** (1) Die Stufe-l-Phase der echten Kommutatoren ist (−2)^l δ (symbolisch l = 1, 2; numerisch l ≤ 4); (2) die Prüfgleichung auf den Feldern lässt nur δ ∈ π/12 + (π/6)ℤ zu;
  (3) daraus folgt für jeden Baumwert die Stufe: Im π/12 → l = 0, Re π/6 → l = 1, nie eine andere (auch ohne Schranke an die Stufenzahl). Die Ebenen-Zuordnung je Sektor (Im Feld, Re Strom) ist damit
  eine Folge, keine Wahl, **unter der Regel**.
- **Gesetzt bleibt:** (a) die Regel „Baumwert = Phase von Feld oder Kommutator-Strom“ mit der Prüfgleichung **auf der Stufe 0** (Felder als U) in beiden Sektoren; Wendet man die Prüfgleichung auf das
  Objekt an, das den Baumwert trägt, so ist sie im Re-Sektor nicht lösbar (B4: Rest 1 bei π/6); die Stufe-0-Lesart ist Teil von C1, nicht von der Prüfgleichung erzwungen (sie ist die Lesart, nach der die
  Prüfgleichung eine Relation „Felder → Ströme“ ist, vgl. H264). (b) S3 (Baumwerte), H264, Z5 (Lage-Formel mit a0 = 30°, rückwärts geprüft), S6, S8, H263; (c) die Klasse j_eff (siehe K4).
- **Nachträglich:** Reihenfolge g gegen g⁻¹ und die Klasse j_eff = 0 werden über Z01 ausgewählt (wie in H449), nicht über Prüfgleichung oder Regel. Der j_eff = 2-Nachbar (s_b = −1, Abw. 0,00096) ist der aus H435 bekannte B2-Partner im Toleranzband.
- **Nicht blind:** A, K2, K3 und die Im-Hälfte waren aus H293/H435/H449 und einer Zeile Arithmetik (Phase 2^l δ gegen π/12 + (π/6)ℤ) vorhersehbar; neu sind die Aufzählung über alle Stufen und Richtungssätze,
  die Messung der Periode aus den Kommutatoren, die Prüfung auf Eindeutigkeit ohne Stufenschranke und die Einordnung der Klassen j_eff (K4), die die Vorab-Notiz unter „Bestandssymmetrien“ zusammenfasste.

## Urteilsvorschlag (Regel der Vorab-Notiz)
Nach dem Wortlaut: **widerlegt**, weil K4 verletzt ist (Re-Klassen ohne Z01 bzw. mit s_b = −1 bleiben bestehen: j_eff = 1, 2). Einordnung zur Entscheidung des Autors: K1, K2, K3, K5 tragen. Verletzt ist nur die in der Vorab-Notiz
angenommene Gleichheit der Klassen j unter „Kopienschritt“; das Ergebnis ist hier nicht invariant unter j_eff (s_b +1 / keiner / −1). Das ist dieselbe offene Klasse j, die schon in H447/H449 (j = 0 aus H263/Z5) und r22 stand, kein neuer Befund
gegen die Ebenen-Zuordnung. Wäre K4 nur auf die Ebenen-Zuordnung gerichtet, wäre das Urteil „trägt teilweise“ (K1–K3 und K5 erfüllt, K4 offen auf die Klasse j). Welche Lesart gilt, entscheidet der Autor.
Seed-Liste unverändert (7 Zahlen, 0 Bits, 9 Setzungen); nicht angefasst.

## Heißt für den Vermerk C1 bei der B2-Streichung
Die **Ebenen-Zuordnung** von C1 (Re-Felder bei π/12, Ströme als Kommutatoren bei π/6) folgt aus Prüfgleichung auf Stufe 0, S3 und H264 und ist keine eigene Wahl mehr; der Vermerk C1 schrumpft auf die Stufe-0-Lesart der Prüfgleichung und die **Klasse j_eff (Z5/H263)**, die den Partner s_b = −1 (j_eff = 2) trennt. Nach dem Wortlaut der Vorab-Regel (widerlegt) ist dem Autor vorzulegen, ob die Streichung von B2 so stehen bleibt.
