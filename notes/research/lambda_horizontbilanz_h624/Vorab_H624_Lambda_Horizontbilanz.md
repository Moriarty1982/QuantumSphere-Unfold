# Vorab-Notiz H624: Legt eine Horizontbilanz Λ > 0 und die Epoche Ω_M = β² fest?

**Stand:** 22.12.2026, vor der Rechnung festgelegt. Teilweise nicht blind: Teil a steht analytisch fest (Lehrbuch und Handrechnung vor
dieser Notiz), die Werte B1, B2 und B3 des Katalogs sind bekannt, die übrigen Katalogwerte, Teil c und Teil d sind blind. Wahl des Autors
auf der Entscheidungskarte vom 22.12.2026 („Λ aus einer Horizontbilanz“, Vorschlag T-b der Bestandsaufnahme „Blinder Fleck der OPs“ vom
21.12.2026). Nummern: H624, k899 (gegen main 530eae1 geprüft, keine offenen PRs); Runde voraussichtlich v5-r141 (v5-r140 = H622/H623).
Modell: Claude Fable 5.2 (Cloud-Thread) für Hypothese, Kriterien und Urteil.

## Frage

Das Register setzt Ω_M = β² mit der „Epoche heute“ (Seed-Liste P6, H96, H323 Ausweg a). Der Betrag von Λ ist Eingabe (r56). Die
Bestandsaufnahme vom 21.12.2026 nennt als nie geprüften Suchort den Fluss über einen Rand oder Horizont. Geprüft wird: Gibt eine Bilanz
an einem kosmologischen Horizont (Hubble-, Ereignis- oder Teilchenhorizont) (i) das Vorzeichen Λ > 0 und (ii) einen ausgezeichneten
Zeitpunkt mit Ω_M = β², ohne dass die Epoche gesetzt wird?

## Vorwissen geprüft

Suchbegriffe: Gibbons, Ereignishorizont, event horizon, Teilchenhorizont, apparent horizon, Integrationskonstante, unimodular, Koinzidenz,
„why now“, H96, H323, H124, I7, H516, H519, H523, H525, k251, k353.

- **r56 / H97 / H48:** Negativ-Schluss, der Betrag von Λ ist Eingabe. **H323:** Ω_M = β² gilt nur heute (Ausweg a), Strang „β_sym läuft“
  ist angehalten und wird hier nicht berührt (β bleibt fest).
- **H124 (k243, r57), Idee I7:** Attraktor-Route Ω_M → β²; Kaskade gibt β² nur für ε = 3 und passt schlecht zu den Daten. Zurückgestellt;
  kein Auslöser von I7 liegt vor. Dieser Test setzt keinen Attraktor an.
- **k251 (Erkundung):** Λ = 3Ω² als Drehrate der euklidischen Zeit (Gibbons–Hawking-Periode), die Skala bleibt frei. **k353:** 10¹²² =
  8π/3·(L/l_P)², ohne eigene Länge des Modells kein Kriterium.
- **H519:** S = A/4 gilt für beide Horizonte, zwei Horizonte trennen die Zählungen nicht. **H523/H525:** Schwarzschild–de Sitter mit
  μ ≈ ¾: kein Fixpunkt, im OP5-Lauf ist der Materieanteil am de-Sitter-Augenblick null.
- **H516, Punkt 48 (r34), H538 (r47):** der OP5-Sonden-Lauf hat bei t = ½ einen de-Sitter-Augenblick; J wechselt ohne gesetzte
  Rückwirkung das Vorzeichen, eine Expansion bis t → ∞ ist ausgeschlossen. Ein Ereignishorizont ist im Lauf damit nicht definiert.
- **H436–H445, H622:** lokale Lecks und der Abfluss über m² < 0 geben keine Skala.
- Nicht gefunden: eine Prüfung, ob eine Horizontbilanz in der Standardkosmologie einen Wert von Ω_M auszeichnet, und ob dieser β² ist.
- Gesamtbild: OP5 (T11/T12), Seed-Liste P6. Auslöser der zurückgestellten Ideen I1–I7: keiner trifft zu.

## Aufbau

Flache Friedmann-Kosmologie mit Staub und Λ > 0 (Strahlung vernachlässigt), Einheiten 8πG/3 = c = 1 und H_Λ = √(Λ/3) = 1. Mit
u = a/a_Λ (a_Λ: Gleichstand ρ_M = ρ_Λ) ist x := Ω_M(u) = 1/(1 + u³), H = (1 − x)^{−1/2}. Größen (alle nur Funktionen von x):
Alter t = (2/3) arsinh(u^{3/2}); Hubble-Radius R_H = 1/H (im flachen Fall der scheinbare Horizont); Ereignishorizont
R_E = u ∫_u^∞ du′/(u′² H); Teilchenhorizont R_P = u ∫_0^u du′/(u′² H); Entropien S_H = π R_H²/G, S_E = π R_E²/G; Gibbons–Hawking-Temperatur
T = 1/(2πR).

**Zielwert:** β² mit β_sym = 0,549405640974529, also β² = 0,301846558. Die Alternativen (½ ln 3)² = 0,301725 und β_S² = 0,301860 liegen
innerhalb 1,3·10⁻⁴ und werden mit ausgegeben. **Toleranz für einen Treffer:** |x* − β²| ≤ 5·10⁻⁴.

**Katalog der Horizont-Bedingungen (fest, vor der Rechnung):**

| Nr. | Bedingung | Lesart | vorab bekannt |
|---|---|---|---|
| B1 | ρ + 3p = 0 (q = 0); gleichwertig: dR_H/dt = 1 und dS_H/dt maximal | Hubble-Horizont läuft mit Lichtgeschwindigkeit | x = ⅔ (Hand) |
| B2 | ρ_M = ρ_Λ; gleichwertig S_H = ½ S_dS | halbe de-Sitter-Entropie | x = ½ |
| B3 | H·t = 1 | Alter = Hubble-Zeit | ≈ 0,263 (Lehrbuch) |
| B4 | R_P = R_E | vergangene = verbleibende konforme Zeit | blind |
| B5 | dS_E/dt maximal | größte Entropieproduktion am Ereignishorizont | blind |
| B6 | Materieenergie innerhalb R_E maximal (d(ρ_M R_E³)/dt = 0) | Abfluss über den Ereignishorizont setzt ein | blind |
| B7 | E_M(R_E) = T_E S_E, d. h. x H² R_E² = 1 | Gibbons–Hawking-Bilanz am Ereignishorizont | blind |
| B8 | E_M(R_P) = R_P/2, d. h. x H² R_P² = 1 | Materie im Teilchenhorizont erfüllt 2GM = R | blind |
| B9 | t = R_E | Alter = Lichtlaufzeit zum Ereignishorizont | blind |
| B10 | S_E = ½ S_dS (R_E² = ½) | halbe Endentropie am Ereignishorizont | blind |

Hat eine Bedingung keine Lösung in 0 < x < 1, zählt sie als „keine Lösung“ (kein Treffer). Mehrere Lösungen werden alle gezählt.

**Zufallskontrolle (Look-elsewhere):** Die Trefferwahrscheinlichkeit eines blinden Katalogwerts ist bei Gleichverteilung in (0, 1) die
Fensterbreite 10⁻³; über die sieben blinden Werte B4–B10 also p_global ≈ 0,007. Zusätzlich wird gezählt, wie viele Katalogwerte ein
zufälliges Ziel z ∈ [0,2; 0,4] (5000 Züge, Saat 624) innerhalb der Toleranz trifft.

Skript `k899_test_h624.py` (Python: sympy für Teil a, mpmath dps 30 für Quadraturen und Nullstellen), Ausgabe `k899_out.txt`. Gegenprobe
`k899b_gegenprobe.wl` (Wolfram: Teil a symbolisch, Katalogwerte unabhängig mit NIntegrate/FindRoot, WorkingPrecision 30), Ausgabe
`k899b_out.txt`. Qiskit: nicht geeignet (keine Schaltung). Vor dem Lauf freien Arbeitsspeicher prüfen.

## Frame und Versatz

Werkzeuge: Friedmann-Gleichungen, erster Hauptsatz am scheinbaren Horizont (Cai–Kim), Gibbons–Hawking-Temperatur und Flächenentropie.
Rechen-Frame: das mitbewegte Ruhesystem der Standardkosmologie. Die Zuordnung CMB-Ruhesystem ↔ R oder M ist im Bestand offen
(Frame-Werkzeug-Matrix); invariant ist Ω_M als Verhältnis zweier Dichten im selben System, übersetzt wird nichts. β² wird als reine Zahl
des Registers verglichen (P6). Die Laufzeit des OP5-Vergleichslaufs ist kein Frame-Zeitmaß und geht nur in Teil c ein.

## Hypothesen und Kriterien

- **H624a (nicht blind, exakt, zwei Werkzeuge):** (a1) Auf der Hubble-Kugel gilt E_M/(T_H S_H) = Ω_M und E_Λ/(T_H S_H) = Ω_Λ; eine
  Bilanz „E_M = β² T S“ ist also Ω_M = β² in anderer Schreibweise. (a2) Der erste Hauptsatz am scheinbaren Horizont, −dE = T dS mit
  S = A/4G, ist gleichwertig mit Ḣ = −4πG(ρ + p); die Integration gibt H² = 8πGρ/3 + C, also Λ = 3C als Integrationskonstante ohne
  festes Vorzeichen und ohne Wert. (a3) Mit Staub hat das Modell genau dann einen Ereignishorizont, wenn C > 0. Erfüllt, wenn alle drei
  Aussagen exakt gelten.
- **H624b (blind für B4–B10):** Mindestens eine Katalogbedingung hat eine Lösung mit |x* − β²| ≤ 5·10⁻⁴.
- **H624c (blind):** Eine Bestandsstelle trägt die Bilanz, d. h. sie definiert im Modell einen Horizont (Ereignis- oder scheinbarer
  Horizont) mit einer Fluss- oder Entropiebilanz, oder der OP5-Lauf mit der Rückwirkung aus H538 hat einen Ereignishorizont. Geprüft durch
  die Suche oben und eine Durchsicht von H516, H538, H519, H523, H525, k251.
- **H624d (blind, Rückwärtssuche, geht nicht in das Urteil ein):** Bei x = β² werden H·t, H·R_E, H·R_P, R_P/R_E, t/R_E, x H² R_E²,
  x H² R_P², R_E² ausgerechnet und gegen den festen Zahlenkatalog {½, ⅔, ¾, 1, 3/2, 2, 3, β, 1/β, β², γ_L, 1/γ_L, ½ ln 3, ln 3, √3/2,
  √3, 2/9, π/4} verglichen (relativer Abstand ≤ 10⁻³). Kontrolle: derselbe Vergleich bei 5000 zufälligen x ∈ [0,2; 0,4]. Ein Fund heißt
  „rückwärts bestimmt“ und wäre nur Anlass für einen neuen Test.

**Urteil nach Wortlaut:** trägt, wenn a, b und c erfüllt sind. Trägt teilweise, wenn a und b erfüllt sind, c nicht. Nur umbenannt, wenn b
nur über einen nicht blinden Wert erfüllt wäre. Widerlegt, wenn b nicht erfüllt ist; dann bleibt Λ > 0 an die gesetzte Forderung „es gibt
einen Ereignishorizont“ gebunden und die Epoche gesetzt.

**Erwartung (offen gesagt):** a erfüllt; b ungewiss (B4 liegt nach den bekannten heutigen Werten R_P ≈ 46, R_E ≈ 16,5 Milliarden Lichtjahre
bei größerem x als heute); c nicht erfüllt.

## Seed-Liste

Der Test könnte die Prämisse P6 („Epoche heute“) senken, falls eine Bilanz die Epoche auszeichnet und im Bestand steht. Kein gezählter
Eintrag (6 Zahlen, 1 Bit, 8 Setzungen) ist betroffen; die Zahl kann durch diesen Test nicht sinken, nur P6 schärfer werden.
