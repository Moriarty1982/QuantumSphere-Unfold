# Ergebnis H494 · Ohne Zählung sitzt H102 besser, aber der Bestand bindet den Fluss an keine der Zahlen

Datum 06.12.2026. Vorab `Vorab_H494.md` (Commit f95d925, vor der Rechnung, unverändert). Rechnung `k725_h102_ohne_zaehlung_h494.py` mit Ausgabe
`k725_out.txt` (Python, mpmath, 40 Stellen), Gegenprobe `k725b_gegenprobe.wl` mit Ausgabe `k725b_out.txt` (Wolfram Language über den
Wolfram-Evaluator, Lauf 2 nach Korrektur plus Zusatzlauf für φ_A), Fundstellen `k725_fundstellen.md`. Hypothese, Kriterien, Vorwissen und
Urteil: Fable. Rechnung, Gegenprobe, Fundstellen und Notizen: Sonnet-Subagent.

## Urteil: trägt teilweise
Nach der Vorab-Regel: G3 liegt in beiden Bestimmungen innerhalb 1σ, G2 liegt bei der Bestimmung (i) innerhalb 1σ (z = 0,75), und beide liegen näher
am Messwert als G1 (z = 2,27). K3 findet für keine der Bindungen eine Herleitung, also nicht „trägt“. G4 fällt aus (m_τ = 1635,79 MeV). Die Klausel
„widerlegt“ greift nicht: Es gibt zwei Scan-Treffer innerhalb 1σ, und beide sind derselbe Wert (G3); die Schwelle liegt bei sechs.
Zur Bestimmung (ii) ist zu sagen: Der Abstand von G2 zu (ii) beträgt 2,52σ mit der Unsicherheit 7,8·10⁻⁷ von φ und 1,23σ mit 1,6·10⁻⁶ (v5-r03).
Die Regelklausel „G2 oder G3“ ist durch G3 erfüllt; G2 allein erfüllte „beide Bestimmungen innerhalb 2σ“ nur mit der größeren Unsicherheit.

## Befunde
Kontrolle K0 bestanden: G1 gibt θ_e = 0,2222106, ρ² = 0,5000140 und m_τ = 1777,134 MeV (± 0,001); die Rückwärtszahl aus H492 wird reproduziert
(γ = 0,2374478 für m_τ = 1776,93 MeV; 1σ-Intervall [0,2374102; 0,2374853], 2σ-Intervall [0,2373726; 0,2375229]). Die Abbildung γ ↦ m_τ ist auf
[0,20; 0,28] monoton, es gibt keine Nebenlösung im Intervall.

| Teil | Befund | Status |
|---|---|---|
| K1, G1 (Register) | γ = 0,2375330, θ_e = 0,2222106, φ = π/12 − θ_e = 0,0395888, K_Koide − ⅔ = 9,3·10⁻⁶, m_τ = 1777,134 MeV, z = +2,27; Abstand zu (ii) 14,7σ (σ_φ = 7,8·10⁻⁷) beziehungsweise 7,2σ (1,6·10⁻⁶). | gerechnet |
| K1, G2 (E4) | γ = 0,2374758, θ_e = 0,2222201, φ = 0,0395793, K_Koide − ⅔ = 1,6·10⁻⁶, m_τ = 1776,9973 MeV, z = +0,75; Abstand zu (ii) 2,52σ beziehungsweise 1,23σ. | gerechnet |
| K1, G3 (Selbstbezug Φ_e = K) | γ = π/2 − 4/3 = 0,2374630, θ_e = 2/9, φ = π/12 − 2/9 = 0,0395772, K_Koide − ⅔ = −1,4·10⁻⁷, m_τ = 1776,9665 MeV, z = +0,41; Abstand zu (ii) −0,22σ beziehungsweise −0,11σ. | gerechnet |
| K1, G4 (Winkel der Tiefe) | γ = π/18 = 0,1745329, θ_e = 0,2327106, m_τ = 1635,79 MeV, z = −1568. | fällt aus |
| Bestimmung (i) | Aus m_τ = 1776,93 ± 0,09 MeV: γ_i = 0,2374478, σ_γ = 3,76·10⁻⁵. | gerechnet |
| Bestimmung (ii) | γ_ii = 6φ(Z3) = 0,2374640 mit Z3 = 0,0395773407 (σ_γ = 4,7·10⁻⁶ bei σ_φ = 7,8·10⁻⁷, 9,6·10⁻⁶ bei 1,6·10⁻⁶); Abstand zu (i) 0,43σ_i; m_τ bei γ_ii = 1776,9690 MeV. Z3 ist im Bestand bei exaktem K = ⅔ aus m_e/m_μ definiert (ρ² = ½, φ_A = 0,0395773407013) und geht nicht über m_τ ein. | nicht unabhängig von K = ⅔ |
| K2 | 264 Versuche, 226 mit positivem Wert (0,0212 bis 4,159); erwartet bei logarithmisch gleichverteilten Werten 0,016 Treffer in 1σ und 0,032 in 2σ. Treffer: 2 in 1σ, 2 in 2σ, beide derselbe Wert 0,2374630 (G3): einmal „π/2 − 2·1·K“, einmal „π/2 − 2·2·e^(−2η)“ (weil 2e^(−2η) = ⅔). Zu G1 und G2 kein Scan-Eintrag. | Zufallsmaß |
| K3 | Keine Herleitung der Bindung von Φ_e an γ_M, an K oder an γ(E4). Siehe „Was das heißt“ (5). | gesetzt oder nachträglich |
| K4 | G1 gegen G2: 0,1369 MeV, G1 gegen G3: 0,1676 MeV, G2 gegen G3: 0,0308 MeV. Für 3σ nötig σ(m_τ) ≤ 0,046, ≤ 0,056 und ≤ 0,010 MeV (heute 0,09; Faktoren 2,0, 1,6 und 8,8). Für 5σ: 0,027, 0,034 und 0,0062 MeV. | gerechnet |

Zusätzlich: Exaktes Koide (ρ² = ½) aus m_e und m_μ gibt m_τ = 1776,9690 MeV. Die Abstände der vier Werte zum Messwert 1776,93 MeV sind 0,204 MeV
(G1), 0,067 MeV (G2), 0,037 MeV (G3) und −141,1 MeV (G4).

## Was das heißt
1. **Ohne Zählung sitzt H102 besser.** Der Selbstbezug Φ_e = K (G3, γ = π/2 − 4/3, θ_e = 2/9) gibt m_τ = 1776,9665 MeV (+0,41σ), E4 (G2)
   1776,9973 MeV (+0,75σ), das Register (G1) 1777,134 MeV (+2,27σ).
2. **Das ist nicht neu.** G3 steht seit H166a im Bestand (δ* = 2/9 − 1,751·10⁻⁷; H170 und k459 nennen m_τ = 1776,9665 MeV und „von den Daten nicht
   getrennt“). Die Vorab-Notiz hatte H166a und H170 unter „Vorwissen geprüft“ nicht genannt; das war eine Lücke der Vorwissen-Prüfung. Neu an H494 ist
   nur der Vergleich der drei Lesarten von H102 nebeneinander mit einem Zufallsmaß.
3. **Bestimmung (ii) ist nicht unabhängig.** Z3 = 0,0395773407 ist im Bestand bei exaktem K = ⅔ aus m_e/m_μ definiert und braucht m_τ nicht;
   γ = 6φ ist deshalb der Koide-Punkt (m_τ = 1776,9690 MeV). Die Vorab-Notiz hatte (ii) als zweite Bestimmung angesetzt; tatsächlich misst der
   Abstand zu (ii) nur den Abstand zum exakten Koide.
4. **Selbstbezug und exaktes Koide schließen sich bei Polmassen aus.** G3 verlangt K = ⅔ − 1,4·10⁻⁷, und bei exaktem K = ⅔ liegt δ* um 1,75·10⁻⁷ neben
   2/9; mit der Unsicherheit aus m_e/m_μ (nur 4·10⁻¹⁰) sind das etwa 438σ (H166a nennt 442σ). Mit Z2 (K = ⅔ exakt gesetzt) kann Φ_e = K also nicht
   zugleich exakt gelten; man müsste eine der beiden Aussagen aufgeben oder eine kleine Korrektur begründen.
5. **Kein Grund im Bestand.** Die Bindung an γ_M ist nachträglich: Ein Mechanismus fehlt, die Einheit ist offen, CT-002 ist ein Platzhalter
   (`op3_flux_two_thirds_2026_11_13.md`, Nachträge). Die Bindung an K ist gesetzt und nachträglich: H1 widerlegt sie als allgemeines Gesetz, sie gilt
   nur als Kalibrierung bei Polmassen; H379 und H386 betreffen K = ⅔ der Massen, nicht Φ_e = K. E4 hat keine Bindung an den Fluss (H492). φ bleibt
   Messzahl.
6. **Trennung.** G1 gegen G3 liegen 0,168 MeV, G1 gegen G2 0,137 MeV und G2 gegen G3 0,031 MeV auseinander; für 3σ nötig sind σ(m_τ) ≤ 0,056,
   0,046 und 0,010 MeV (heute 0,09). Die BESIII-Erwartung von 2018 (Gesamtunsicherheit unter 0,1 MeV, Statistik unter 0,045 MeV) liegt in der
   Größenordnung von G1 gegen G2 und G3, nicht von G2 gegen G3. H102 selbst (G1) bleibt, wie am 13.11.2026 festgeschrieben, ein Test gegen künftige
   Daten; der bessere Sitz von G2 und G3 ist nachträglich und kein Beleg.

Das Register bleibt unverändert.

## Hergeleitet / gesetzt / nur umbenannt / nachträglich
- Hergeleitet (Rechnung): die Tabelle K1, die Abstände, die Trennung K4 und die Unvereinbarkeit von Selbstbezug und exaktem Koide (4).
- Gesetzt: alle drei Bindungen (an γ_M aus der Zählung, an K, an E4).
- Nur umbenannt: G3 ist der H166a-Selbstbezug in der H102-Formel.
- Nachträglich: der bessere Sitz von G2 und G3 gegen G1.
- Nicht blind (vorab bekannt): G1, G2, G3 grob; blind waren G4, die genauen z-Werte von G3, Bestimmung (ii) und K2.

## Zufallscheck
264 Versuche, 2 Treffer in 1σ (ein Wert, G3, einmal über K und einmal über 2e^(−2η) = ⅔), erwartet 0,016. Das ist aber nicht blind: G3 ist Brannens
bekannter Wert, und der Eintrag K war im Scan gesetzt. Zählt nicht als Bestätigung.

## Seed-Liste
Zahl der Einträge **gleich** (6 Zahlen, 1 Bit, 8 Setzungen). Z3 (φ) bleibt Messzahl, weil keine Bindung hergeleitet ist. Kein Eintrag fällt.

## Grenzen
- Wolfram-Erstlauf fehlerhaft: Das Suchintervall für ρ² ({0,49; 0,52}) schnitt die Lösung von G4 (ρ² = 0,4875) ab, und φ_A lief mit FindRoot auf einen
  falschen Zweig (−1,9385, dann 0,0117994). Beides wurde berichtigt (ρ² in [0,30; 0,80], fA[t_?NumericQ]); beide Läufe sind in `k725b_out.txt`
  dokumentiert. Die Zahlen von G1 bis G3 und des Scans waren in beiden Läufen gleich.
- Warnungen im Wolfram-Lauf: NSum::nsnum und Infinity::indet beim Aufsummieren von γ_L bei k = 1500 (Ergebnis trotzdem gleich Python bis 20 Stellen),
  Symbol::undefined2 im Erstlauf (Symbole G1 bis G4, danach als gG1 bis gG4 umbenannt), General::messages.
- Zusätzliche Python-Zeilen (H158d-Lesart C, Abstand H166a, Parametrisierung D), die nicht in der Vorab-Notiz standen; sie ändern kein Kriterium.
- Herkunft der Unsicherheit 1,6·10⁻⁶ (v5-r03) nicht gefunden; 7,8·10⁻⁷ stammt aus r73 und H158d.
- BESIII-Erwartung von 2018 (Proceedings arXiv:1812.10056) und Belle-II-Ziel (Physics Book) sind ungeprüft; der Stand nach 2018 ist nicht geprüft.
- PDG 2026 aus einer abgerufenen Kopie (Abruf 05.12.2026, Seite nur zum Teil gelesen); der Wert 1776,93 ± 0,09 MeV ist gleich dem Bestand.
- K3 ist eine Textprüfung (Fundstellen nur gelesen).

## Mögliche nächste Frage (nicht gerechnet)
Kann der Abstand 1,75·10⁻⁷ zwischen δ* und 2/9 aus einer bekannten Korrektur kommen (zum Beispiel dem Unterschied zwischen Polmasse und einer
anderen Massendefinition oder der Maske ε), sodass Φ_e = K und K = ⅔ doch zusammen gelten?
