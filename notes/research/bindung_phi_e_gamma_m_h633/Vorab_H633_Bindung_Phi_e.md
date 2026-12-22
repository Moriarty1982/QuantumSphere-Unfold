# Vorab-Notiz H633: Woher kommt die Bindung von Φ_e an γ_M (H102)?

**Stand:** 22.12.2026, vor der Rechnung festgelegt. Wahl des Autors vom 22.12.2026 (Karte nach H632: „Woher kommt die Bindung
von Φ_e an γ_M“).
Nummern: H633, k908 (gegen main 392962c und offene PRs geprüft, keine offen), Runde voraussichtlich v5-r150.
Modell: Claude Fable 5.2 (Cloud-Thread) für Hypothese, Kriterien und Urteil; Bestandssuche durch einen Subagenten (Sonnet, nur
lesend); Rechnung, Gegenprobe und Notizen durch Subagenten (Sonnet) und Wolfram.

**Blindheit (offen gesagt):** überwiegend nicht blind. Nicht blind: Teil a (Identität, Handrechnung unten), die Zahlen der
Lesart L1 (H102, H494: +2,27σ mit Zählwert, +0,75σ mit ½ ln 3, Abstand zu Z3 7,2σ bzw. 14,7σ), der Koide-Punkt und die
Erwartung zu Teil d (Vorwissen: „kein Mechanismus hergeleitet“, H494 „kein Grund im Bestand“). Blind: die Zahlen der Lesarten
L2 bis L4 in Teil b, die Zufallskontrolle in Teil c und die Einzelfunde der Zerlegung in Teil d.

**Abgrenzung:** Die Zählregel als Quelle von γ_M (OP1) und der Grund für ½ ln 3 sind nicht Gegenstand. CT-001 nennt die Suche
nach einem Mechanismus „angehalten, bis neue Daten zu H102 vorliegen“ (alte Notiz); der Autor hat die Frage mit der Karte vom
22.12.2026 selbst wieder aufgenommen. Die dort schon geprüften Deutungen (Holonomie, Sektorfläche, Nieh-Yan, bewachter Kern)
werden nicht wiederholt.

## Frage

H102 setzt Φ_e = 3θ_e = π/4 − γ_M/2 (Seed-Liste P8, „gesetzte Relation, im Scan gefunden“). Umgeschrieben heißt das: der
Versatz des Im-Sektors gegen den Baumwert π/12 ist x = γ_M/6. Die Seed-Liste führt denselben Versatz als Messzahl Z3
(φ = 0,0395773). Folgt x = γ_M/6 aus Stücken des Bestands, und an welcher Größe des Modells (ungestörte Form, Kern C, volle
Matrix) wäre die Relation zu lesen, damit sie mit Z3 verträglich ist?

## Vorwissen geprüft

- `predictions/Vorab_Notiz_H102_Tau_Masse_aus_gamma.md` Z. 5, 14: Relation aus einem Scan mit 154 Versuchen (0,34 zufällig
  erwartet), „kein Mechanismus hergeleitet“. Rechenweg k224/k525: θ_e = (π/4 − γ_M/2)/3, Brannen-Form, r² aus m_e/m_μ, m_τ folgt.
  Z3 geht in H102 nicht ein.
- H494 (Z. 47): „Kein Grund im Bestand“; H102 verlangt r² = 0,500014 und φ = 0,0395888 gegen Z3 (14,7σ bzw. 7,2σ je nach σ_φ).
  Selbstbezug Φ = ⅔ (H166a) +0,41σ, E4 (½ ln 3) +0,75σ, Register +2,27σ. H492: E1, E3, E5 fallen. H495, H166b, H166d widerlegt.
- CT-001 Schritte 1–5, `op3_flux_two_thirds_2026_11_13.md`, r14.5–14.7, r28 (bewachter Kern, „why ΔΦ = γ_M/2“ offen), H106–H108:
  keine Herleitung, jede Deutung braucht eine unbegründete Einheit.
- H247 (δ = θ/2 als Spinor-Drehung, 0 Treffer für φ), H221 (gemeinsame Drehung hält die Versätze gleich, Wert offen), H496
  (ρ² = 1 − κ²/3), H630/H631 (Versatz an C oder M nicht festgelegt; x_C = 0,0412296, Phase von M = 0,0395746, Fixpunkt
  x_S = 0,0413848), H632 (keine zwei γ_M).
- Lücke: Kein Test prüft, an welcher Größe H102 gelesen wird, und keiner vereint H102 mit dem vollen Modell (Z2, Z3, P).

## Aufbau (gesetzt, mit Herkunft)

γ-Werte: γ_Z = γ_L(β_Z)·γ_T = 0,2375330 (Zählwert, Register) und γ_W = γ_L(½ ln 3)·γ_T = 0,2374758 (E4, nicht registriert),
γ_T = ln 2/(π√3). Zielwert je γ: x_γ = γ/6.

Lesarten (an welcher Größe gilt „Versatz = γ/6“):
- **L1** ungestörte Brannen-Form, r² frei aus m_e/m_μ (H102 wörtlich).
- **L2** ungestörte Form mit K = ⅔ exakt (r² = ½, Z2): der Versatz ist dann Z3 selbst.
- **L3** Phase des Kerns C im vollen Modell (die Größe x_C aus H630/H631).
- **L4** Phase der vollen Matrix M = C + P (H630: 0,0395746 bei Z3).

Für L2 bis L4 wird der Wert der Größe am Datenpunkt (drei gemessene Leptonmassen, Definitionen aus k525/k905/k906) mit Fehler
bestimmt und mit x_γ verglichen. σ der Größe: aus den Massenfehlern linear fortgepflanzt; zusätzlich die zwei Bestandswerte
σ_φ aus H494 berichtet. Maßgeblich für die Kriterien ist das **größere** σ.

## Frame und Versatz

Alle Größen sind Phasen des Im-Sektors (geladene Leptonen) im Materie-Frame; γ_M ist die Zählgröße von M, γ_T die von T,
γ_L ihr Verhältnis. Die Relation vergleicht eine Zählgröße mit einem Winkel der Generationsebene; diese Gleichsetzung
(Einheit, CT-001) ist gerade der Gegenstand. Keine weitere Frame-Abbildung. L2 bis L4 sind verschiedene Größen und werden
nicht gegeneinander verrechnet, nur je für sich mit x_γ verglichen.

## Kriterien

**a (Identität, nicht blind).** Φ_e = π/4 − γ/2 mit Φ_e = 3θ_e ist gleichwertig mit θ_e = π/12 − γ/6, also Versatz x = γ/6;
mit γ_Z: 0,0395888, mit γ_W: 0,0395793; Z3 = 0,0395773 entspricht γ* = 6·Z3 = 0,237464 (Koide-Punkt). Erfüllt, wenn exakt in
zwei Werkzeugen und die m_τ-Züge aus H102/H494 reproduziert sind.

**b (Lesart, blind für L2–L4).** Für jede Lesart und beide γ der Zug z = (Größe am Datenpunkt − x_γ)/σ. Erfüllt, wenn es eine
Lesart gibt, bei der der **Zählwert** γ_Z innerhalb |z| ≤ 2 liegt. Mit γ_W allein gilt b als „nur mit E4“ (berichtet, zählt
nicht als erfüllt, weil E4 nicht registriert ist und die Zählgleichung verletzt).

**c (Zufallskontrolle zu b).** Symmetrien ausgenommen: Die vier Lesarten und zwei γ sind acht Vergleiche. Nullmodell: 20 000
Zielwerte x gleichverteilt in [0,035; 0,045] (Saat 633); Anteil p der Zielwerte, die bei mindestens einer Lesart |z| ≤ 2
erreichen. Erfüllt, wenn b erfüllt ist und p ≤ 0,05. (Zeilenzahl vorab gezählt: acht Vergleiche, Schwelle erreichbar, solange
die vier Größen zusammen weniger als 5 % des Intervalls decken; sonst gilt c als nicht entscheidbar und wird so berichtet.)

**d (Zerlegung im Bestand).** x = γ_M/6 zerfällt in vier Stücke: (d1) Faktor ⅓ (Φ = 3θ, drei Kopien), (d2) Faktor ½
(Halbwinkel, Spinor), (d3) der Winkel γ_M selbst als Drehung oder Öffnungswinkel im Im-Sektor, (d4) Vorzeichen und Baumwert
π/4 (r² = ½). Erfüllt, wenn für **jedes** Stück eine Bestandsstelle es als hergeleitet (nicht „gesetzt“, „eingeordnet“ oder
„Lesart“) führt und die Stellen dieselbe Größe meinen. Gezielte Suche in notes/research, den Schichtdateien und CT-001;
Fundstellen wörtlich mit Datei und Zeile in `k908_bestand.txt`, je Stück mit Einstufung hergeleitet / gesetzt / fehlt.

**e (rückwärts, kein Kriterium).** Für jede Lesart der Faktor f* = Größe/γ_Z und der Wert γ* = 6·Größe, den die Daten
verlangen, mit Fehler; Abstand zu ⅙ bzw. zu γ_Z, γ_W in σ. Als „rückwärts bestimmt“ gekennzeichnet.

## Urteil nach Wortlaut

- **trägt:** d erfüllt und b mit c erfüllt. (Dann wäre Z3 aus γ_M hergeleitet.)
- **trägt teilweise:** genau eines von d und „b mit c“ erfüllt, oder d für mindestens drei der vier Stücke erfüllt.
- **nur umbenannt:** a erfüllt, b nur mit E4 oder nur für L1/L2 innerhalb |z| ≤ 2, d für höchstens zwei Stücke erfüllt.
- **widerlegt:** b für keine Lesart und kein γ innerhalb |z| ≤ 2 und d für höchstens zwei Stücke erfüllt.

Erwartung (offen gesagt): d1 und d2 stehen im Bestand als Form (H247), d3 fehlt; L1/L2 mit γ_Z liegen außerhalb, mit γ_W am
Rand. Ausgang von L3/L4 unbekannt.

## Seed-Liste

Der Test könnte **Z3** (Messzahl φ) senken: bei „trägt“ folgte φ = γ_M/6 aus S2 und den Stücken d1–d4, P8 wäre hergeleitet.
Ohne Herleitung bleibt die Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen); P8 bleibt ungezählte gesetzte Relation. Der Test kann
die Zahl nicht erhöhen. Register v5.16.0 bleibt unverändert.

## Werkzeuge

Python (`k908_test_h633.py`, Ausgabe `k908_out.txt`; Modellfunktionen aus k525/k905/k906 übernommen), Wolfram Language als
Gegenprobe (`k908b_gegenprobe.wl`, `k908b_out.txt`: Identität exakt, die vier Größen am Datenpunkt und alle Züge unabhängig
neu, hohe Präzision), `vergleich.json` mit höchstens 64 Dezimalwerten. Qiskit ist nicht geeignet (keine Schaltung).
Messwerte der Leptonmassen wie in k525/k527 (Stand 30.11.2026), nicht neu am Original geprüft.
