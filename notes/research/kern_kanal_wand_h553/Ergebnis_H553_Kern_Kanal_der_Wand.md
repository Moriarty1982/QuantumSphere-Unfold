# Ergebnis H553 (k822): Der Kern-Kanal trägt nur den Nahtwinkel je Ringlänge; keine Aussage über β oder k

**Stand:** 11.12.2026. Vorab-Notiz `Vorab_H553_Kern_Kanal_der_Wand.md` (Commit cd678643, vor der Rechnung, unverändert). Rechnung
`k822_kern_kanal.py` → `k822_out.txt` (Python, numpy/scipy, 14 von 14 Kontrollen bestanden), Gegenprobe der Lücken-Identität und der Tabelle
`k822b_gegenprobe.wl` → `k822b_out.txt` (Wolfram, stimmt überein). Rechnung Claude Sonnet (Subagent); Hypothese, Kriterium, Gegenprobe und Urteil
Claude Fable 5.2. Freier Arbeitsspeicher 15 GB. Überwiegend nicht blind (Erwartung vorab notiert); blind waren die Impulsmenge des Kern-Kanals
auf dem Ring, die Gewichte, die Formen-Suche und das Schur-Komplement.

## Urteil: nur umbenannt (zählt als widerlegt)
H553a erfüllt, H553c und H553d nicht erfüllt. **H553b ist nach dem Wortlaut erfüllt, in der Sache nicht:** g_Kern/β_k nimmt zwei Werte an, je
nach Parität von k bei festem ε. Das ist die schon aus H545 bekannte Regel σ = ε·(−1)^k und keine Auswahl eines k. Die Vorab-Notiz hatte diese
Parität im Kriterium b übersehen (Mangel der Formulierung, offen gesagt); bei festem σ ist das Verhältnis exakt k-unabhängig, wie erwartet. Ich
werte b deshalb nicht als Auswahl und das Ganze nach der dritten Zeile der Urteilsregel. Wer streng nach Wortlaut urteilt, liest „trägt“ nur über
diese Parität; eine Aussage über k = 4 enthält auch das nicht.

## Ergebnis
**Teil a.** Der volle Ring-Operator (16 Komponenten, Galerkin im ψ-Rahmen, 32 Fälle, Mt = 40 und 60) hat genau die Zweige ±|p| (je sechsfach),
±(p + K), ±(p − K) mit K = 2 (Abweichung ≤ 6·10⁻¹⁴). Richtungs- und Kern-Zweige tragen dieselbe Impulsmenge p = (m + d/2)·β_k, d = 0 für
σ = ε(−1)^k = +1, d = 1 für σ = −1; die drei anderen Kombinationen verfehlen um ≥ 0,078. Die Kern-Ladung 3/2 verschiebt die Impulse nicht anders
als die Ladung ½. Die Kern-Zweige liegen je zur Hälfte auf dem Kern und auf H₋ (Gewicht 0,500000 / 0,500000), die Richtungs-Zweige ganz auf H₋.

**Teil b.** Mit der Schließgleichung K·L = 2πk + τ₀ gilt exakt p − K = (2π(m − k) − τ₀)/L (Wolfram, Rest 0). Kleinste Kern-Lücke:

| σ | g_Kern | g_Kern/β_k | g_Kern/g_Richt |
|---|---|---|---|
| +1 | \|τ₀\|/L | \|c\| = 0,359781101 | 0,359781101 |
| −1 | (π − \|τ₀\|)/L | ½ − \|c\| = 0,140218899 | 0,280437798 |

für alle k = 1 … 8 (c = τ₀/2π). Bei k = 4: g_Kern = 0,197670 (σ = +1, die Zahl 4β₀ − 2 aus H545) bzw. 0,077039 (σ = −1). Keine exakte Nullmode
für k ≤ 8; sie verlangte τ₀ ≡ 0 oder π (mod 2π), was die Irrationalität von c ausschließt.

**Teil c.** 44 Vergleiche mit der festen Formenliste, kein Treffer; bester relativer Abstand 7,9·10⁻² (g_Kern(4, +1)/β₄ gegen ⅓).

**Teil d.** Der Kern-Block CHC ist null. Alle 16 Eigenwerte der vollen Matrix haben Gewicht auf H₋, und das Schur-Komplement (H274) hat genau
diese 16 Lösungen (18 Fälle). Es zeigt den Kern-Kanal auf H₋, liefert aber nichts über das volle Spektrum hinaus.

## Lesart
- **Hergeleitet (exakt bzw. auf 10⁻¹³):** Spektrum des vollen Ring-Operators; die Kern-Lücke ist der Nahtwinkel je Ringlänge, |τ₀|/L, oder
  mit Halbverschiebung (π − |τ₀|)/L.
- **Nur umbenannt:** Der Kern-Kanal sieht die Schließgleichung ein zweites Mal. In H545 stand sie als Eindeutigkeit der Koeffizienten über die
  Naht, hier als Abstand der Kern-Zweige von null. β geht wieder nur über die Ringlänge 2π/β ein, k fällt aus jedem Verhältnis heraus.
- **Gesetzt bleibt:** Ringlänge, Rate K = 2, ε (H545b), Auswahl k = 4 (m_W-Fenster, rückwärts bestimmt), dazu die Restannahmen aus H548 bis H552.
- **Nachträglich (kein Befund):** Die Zahl |c| = 0,3598 ist als Verhältnis Kern-Lücke zu Richtungs-Lücke eine reine Größe des Rings. Sie ist
  keine Zahl des Registers; ein Vergleich mit anderen Größen des Bestands ist nicht gemacht.

## Kontrollen und Grenzen
V0: Clifford, J², Hermitizität, Projektoren, β₄; Spektrum der 16×16-Matrix an 27 Richtungen × 13 Impulsen (Rest 8,9·10⁻¹⁵); k814-Werte auf H₋
reproduziert (1,2·10⁻¹³). Das Galerkin-Spektrum hat zusätzliche Nullmoden am Rand des Fourier-Bandes (Zahl unabhängig von Mt, außerhalb des
Vergleichsfensters |E| < 5); sie sind als Trunkierungsrand gelesen, das ist nur über ihre Lage gestützt. Erster Lauf von Teil d brach an den Polen
der Schur-Inversion ab (CHC = 0) und wurde auf Eigenzerlegung umgestellt; kein Kriterium geändert. Teile a und d nur in Python. Frame und Versatz:
Wandeinheiten im Feldraum, keine Übersetzung nach M, das m_W-Fenster ging in kein Kriterium ein.

## Folgen
- **Seed-Liste:** Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen); nicht geändert. OP1 und OP2 offen.
- Der in H545 offen gelassene Punkt „Kern-Kanal“ ist damit erledigt: kein Anschluss für β, k oder D3.
- Noch nicht in einer Companion-Runde (v5-r80).
