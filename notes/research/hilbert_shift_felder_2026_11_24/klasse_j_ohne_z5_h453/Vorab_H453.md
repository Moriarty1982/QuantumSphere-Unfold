# Vorab H453 (k683): Folgt die Re-Klasse j = 0 ohne Z5 aus H264 und dem Wörterbuch aus H430?

**Datum:** 05.12.2026, vor der Rechnung festgeschrieben. **Auftrag:** Marc, Karte „Klasse j eigens prüfen (H453)“ nach H452.
**Seed-Liste:** Der Test kann keinen Eintrag senken (7 Zahlen, 0 Bits, 9 Setzungen). Er prüft, ob die Streichung von B2 an Z5 hängt: Bisher legt
Z5/H263 (Kopie k ↔ Kante gegenüber Ort k) die Re-Klasse j = 0 fest (H447, H449, H452). Fällt der Test „widerlegt“, bleibt B2 gestrichen (Z5 ist
ein Seed-Eintrag), aber die Abhängigkeit von Z5 wird offen vermerkt und dem Autor vorgelegt.

## Ausgangslage
H452: Die Ebenen-Zuordnung von C1 ist hergeleitet; unter Symmetrien bleiben im Re-Sektor drei Strom-Klassen j_eff = 0, 1, 2 (Z01 mit s_b = +1 nur
bei 0; 2 ist der Toleranz-Nachbar mit s_b = −1; 1 ohne Fit). H447 T3: j = Zuordnung Kopie ↔ Kante. H264: [u_a(p), u_b(q)] = 2u_c(p × q) − …e₈,
also liegt der Strom der Kante (a, b) in der dritten Kopie c; mit „Kopie k = Generation k“ ist das genau H263. H430: im Im-Sektor legt das
Wörterbuch (T ↔ g, Bahn τ = ψ∘g, Elektron auf der g-festen Richtung H174, Vorzeichen aus S8) die Z₃-Klasse fest, ohne Z5.

## Hypothese
Die Re-Klasse j ist der Versatz t ∈ ℤ₃ (und die Orientierung k ↦ ±k) der Zuordnung Generation → Kopie im Re-Sektor. H264 übersetzt t eindeutig
in j_eff. Das Wörterbuch aus H430, mit denselben Regeln auf den Re-Sektor angewandt, legt t fest, und zwar so, dass j_eff = 0 (Z01, s_b = +1).

## Vorwissen geprüft
- H263 (`kopie_kante_h263`), H264 (`woerterbuch_g2_h264`), H429/H430 (`versatz_woerterbuch_h430`), H300 (Bahn τ = ψ∘g), H174 (Elektron auf
  g-fester Richtung), H431/H432 (Bahn-Wörterbuch baut N̂ nicht; Re-Fluss lässt j frei), H447 (`reihenfolge_re_stroeme_h447`), H449, H452
  (`lesart_c1_begruenden_h452`).
- H431/H432 sprechen gegen die Hypothese: Dort ließ der Re-Fluss j frei, und ein Re-Sektor-Wörterbuch fehlte. **Nicht blind** ist die Zuordnung
  H264 → H263 bei t = 0 (H264 a). **Neu:** die Abbildung t ↦ j_eff für alle t und beide Orientierungen, und die Anwendung der H430-Regeln
  auf den Re-Sektor (welche Re-Generation auf der g-festen Richtung liegt, ist im Bestand nicht ausdrücklich gesagt und wird hier offen behandelt).

## Rechnung
- `k683_klasse_j_h453.py` → `k683_out.txt` (Maschinerie aus k682/k679/k660/k481 importiert); `k683b_gegenprobe.wl` → `k683b_out.txt` (Wolfram, exakt).
- **A:** Für t ∈ {0, 1, 2} und Orientierung ±: Kantenstrom (a, b) über H264 in die Kopie, daraus j_eff; Lage und s_b je Fall (wie k682 Teil C).
- **B:** H430-Regeln im Re-Sektor: Operator aus g bzw. τ = ψ∘g auf den Re-Feldern (Phase π/12, C1 aus H452), Spektrum gegen die Kopien;
  Bedingung „eine Re-Generation auf der g-festen Richtung“ für jede der drei Generationen durchgespielt; S8-Vorzeichen. Welche t bleiben?
- **C:** Variante „ein Versatz t für beide Sektoren“ (Zuordnung Generation → Kopie gehört den Generationen, nicht dem Sektor): t aus H430 (Im)
  in den Re-Sektor übertragen, j_eff und s_b.
- **D:** Kontrolle: t = 0, Orientierung + reproduziert H449/H452 (Z01, s_b = +1).

## Kriterien (vor der Rechnung)
- **K1** H264 bildet (t, Orientierung) eindeutig auf j_eff ab (exakt, Wolfram).
- **K2** Die H430-Regeln, auf den Re-Sektor angewandt, lassen genau ein t (ohne zusätzliche Wahl, insbesondere ohne festzulegen, welche
  Re-Generation auf der g-festen Richtung liegt; ist das nötig, gilt K2 als nicht erfüllt).
- **K3** Dieses t gibt j_eff = 0 (Z01, s_b = +1).

## Urteil (Regel)
- **trägt:** K1–K3. Die Re-Klasse folgt ohne Z5; die Streichung von B2 hängt dann nicht an Z5.
- **trägt teilweise:** K1 und K3 erfüllt, K2 nur mit einer benannten zusätzlichen Lesart (etwa Variante C oder eine festgelegte Re-Generation auf
  der g-festen Richtung), die j_eff = 0 gibt.
- **widerlegt:** K1 verletzt, oder die Bestandsregeln geben j_eff ≠ 0 bzw. kein eindeutiges t. Dann hängt die Streichung von B2 an Z5 (Seed-Eintrag);
  das wird vermerkt und dem Autor vorgelegt.
