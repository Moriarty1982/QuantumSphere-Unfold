# Vorab-Notiz H634: Ist der Versatz des Im-Sektors gleich γ(½ ln 3)/6?

**Stand:** 22.12.2026, vor der Rechnung festgelegt. Wahl des Autors vom 22.12.2026 (Karte nach H633: „Versatz gleich
γ(½ ln 3)/6 prüfen“).
Nummern: H634, k909 (gegen main 3cde26b und offene PRs geprüft, keine offen), Runde voraussichtlich v5-r151.
Modell: Claude Fable 5.2 (Cloud-Thread) für Hypothese, Kriterien und Urteil; Bestandssuche durch einen Subagenten (Sonnet, nur
lesend); Rechnung, Gegenprobe und Notizen durch Subagenten (Sonnet) und Wolfram.

**Blindheit (offen gesagt):** überwiegend nicht blind. Die Nähe wurde in H633 nachträglich gesehen. Nicht blind: Teil a (aus
`k908_out.txt` Z. 56 folgt schon z = −5065 bei K = ⅔ exakt), Teil b (das ist E4 aus H492/H494, +0,75σ in m_τ), die Erwartung
zu Teil c (π/12 − 2/9 liegt elfmal näher an Z3, H494/H495) und Teil e (H632 d fand keine Stelle). Blind: die Zählung und das
Nullmodell in Teil c und die Zahlen des vollen Modells in Teil d.

**Ruhender Strang:** Der Strang φ ruht (Entscheidung des Autors vom 28.11.2026, r74: „φ offen“). Der Autor hat diesen Test mit
der Karte vom 22.12.2026 selbst gewählt; die Karte nannte den Bezug zum ruhenden Strang. Der Test leitet φ nicht her, er prüft
eine einzelne vorhandene Nähe.

## Frage

H633 fand nachträglich: Z3 = 0,0395773407 liegt 2,0·10⁻⁶ neben γ_W/6 = 0,0395793046 mit γ_W = γ_L(½ ln 3)·γ_T. Ist das mehr
als Zufall, und hält die Gleichung, wenn man die Genauigkeit von Z3 ernst nimmt?

## Vorwissen geprüft

- Z3 ist in k525 (`phi_from_masses`) mit K = ⅔ exakt nur aus m_e/m_μ bestimmt; Fehler 3,9·10⁻¹⁰. Die in H494/H633 benutzten
  σ_φ = 7,8·10⁻⁷ (m_τ-Fehler einer anderen Definition, k725) und 1,6·10⁻⁶ (Herkunft nicht gefunden) gehören nicht zu dieser
  Größe. Damit ist der Abstand 2,0·10⁻⁶ bei K = ⅔ etwa 5000σ (`k908_out.txt` Z. 56). Mangel von H633, dort nur als
  „σ-Wahl entscheidet mit“ vermerkt.
- Mit freiem r² ist „x = γ_W/6“ wörtlich H102 mit ½ ln 3 (E4): m_τ = 1776,997 MeV, +0,75σ; dann ist K ≠ ⅔.
- Nähere Nachbarn von Z3: π/12 − 2/9 (Abstand −1,75·10⁻⁷, H494/H495, bei K = ⅔ ebenfalls ausgeschlossen); γ_Z/6 (+1,15·10⁻⁵).
- Frühere Kataloge: H102 (154 Versuche), H494 (264 Versuche: γ = q·X und π/2 − 2qX, 11 q × 12 X). Lehren: Nullmodell ohne
  eingebaute Kopplungen (H616), nur Vorhersagen außerhalb der Anker blind (H617), ein σ vorab festlegen (H633).
- Werkzeug: `tools/krypto/krypto_scan.py chance`, Skill `chance-look-elsewhere` (alle Kandidaten mitzählen, erwartete Treffer
  ≳ 0,3 heißt „mit Zufall verträglich“, Schwelle 0,01).
- H632 d: keine Bestandsstelle liest Φ_e oder die Leptonmassen an der Wand.

## Aufbau (gesetzt)

x_W = γ_W/6. Vergleichswerte: x_Z = γ_Z/6, x_9 = π/12 − 2/9, Z3. Maßgebliches σ je Größe **vorab festgelegt**:
- Größe G1 = Versatz der ungestörten Form mit K = ⅔ aus m_e/m_μ (das ist Z3): σ₁ = linear fortgepflanzter Fehler aus m_e, m_μ.
- Größe G2 = Versatz der ungestörten Form mit freiem r² aus allen drei Massen: σ₂ = linear fortgepflanzt (m_τ dominiert).
Katalog für Teil c: genau der aus `Vorab_H494` (11 Faktoren q, 12 Größen X, zwei Formen γ = q·X und γ = π/2 − 2qX; 264
Kandidaten), ergänzt um γ_L(β)·γ_T für β ∈ {β_Z, ½ ln 3, β_S}; je Kandidat x = γ/6. Doppelte Werte einmal zählen.

## Frame und Versatz

Alle Größen sind Phasen des Im-Sektors im Materie-Frame. γ_W setzt die Tiefe ½ ln 3 als β in γ_L ein („β = Tiefe“, gesetzt,
H276/H491). Keine weitere Abbildung.

## Kriterien

**a (K = ⅔ exakt, nicht blind).** z₁ = (Z3 − x_W)/σ₁. Erfüllt, wenn |z₁| ≤ 2. (Erwartung: etwa −5000, nicht erfüllt.)
Dazu ohne Kriterium: die Massenverhältnisse m_μ/m_e, m_τ/m_e, m_τ/m_μ aus x_W mit K = ⅔, je mit Zug und relativer Abweichung.

**b (freies r², nicht blind, kein Kriterium).** z₂ = (G2 − x_W)/σ₂ und m_τ; das ist E4 (Erwartung −0,75 bzw. +0,75σ). Zählt
nicht als erfüllt, weil es H102 mit einem nicht registrierten β ist und K = ⅔ aufgibt; berichtet wird das dazu nötige K − ⅔.

**c (Zufall, blind in der Zählung).** Fenster w = |x_W − Z3|. N = Zahl der Katalog-Kandidaten mit |x − Z3| ≤ w. Nullmodell:
20 000 Zielwerte gleichverteilt in [0,035; 0,045] (Saat 634), je die Zahl der Kandidaten im Fenster w; p = Anteil mit
mindestens einem Kandidaten im Fenster. Erfüllt, wenn x_W der nächste Kandidat am Ziel ist **und** p ≤ 0,01. Dasselbe wird
für G2 mit Fenster |x_W − G2| berichtet (kein Kriterium).

**d (volles Modell, blind).** Im vollen Modell M = C + P (Bau wie k525/k906, P mit derselben Zahl x, Z2 unverändert) wird die
eine Zahl x gesetzt und die Skala an m_τ gehängt; vorhergesagt werden m_μ/m_e und m_τ/m_μ. Für x ∈ {Z3, x_W, x_Z, x_9} je Zug
und relative Abweichung. Erfüllt, wenn mit x_W beide Verhältnisse innerhalb |z| ≤ 2 liegen. Zusätzlich berichtet: der Wert
x_M, bei dem das volle Modell m_μ/m_e genau trifft, mit Fehler, und sein Abstand zu x_W.

**e (Bestand, nicht blind).** Erfüllt, wenn eine Bestandsstelle den Versatz des Im-Sektors an der Wandtiefe liest. Übernahme
der Suche aus H632 d und H633 d mit gezielter Nachsuche („offset“ / „Versatz“ mit „wall“, „depth“, „Tiefe“, „ln 3“).

## Urteil nach Wortlaut

- **trägt:** (a oder d) erfüllt und c erfüllt.
- **trägt teilweise:** genau eines von „a oder d“ und c erfüllt, oder e erfüllt.
- **widerlegt:** a, c, d und e nicht erfüllt. (Dann ist die Nähe aus H633 bei ernst genommener Genauigkeit keine.)

Erwartung: widerlegt, mit offenem Ausgang nur in Teil d.

## Seed-Liste

Der Test könnte Z3 senken, wenn x = γ_W/6 trüge; dann stiege aber die Zahl der β-Werte (½ ln 3 als zweite Eingabe neben dem
Zählwert), außer H632 wäre überholt. Erwartung: Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen), Register v5.16.0 unverändert.

## Werkzeuge

Python (`k909_test_h634.py`, Ausgabe `k909_out.txt`; Modellfunktionen aus k525/k906/k908), `tools/krypto/krypto_scan.py chance`
für die Zählung, Wolfram Language als Gegenprobe (`k909b_gegenprobe.wl`, `k909b_out.txt`: a, b, d unabhängig, hohe Präzision;
Katalogwerte und N), `vergleich.json` mit höchstens 64 Dezimalwerten. Qiskit ist nicht geeignet. Messwerte wie in k525/k527,
nicht neu am Original geprüft.
