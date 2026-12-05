# Vorab H454 (k684): Ist Z5 (a₀ = 30°) eine Zahl oder eine diskrete Wahl der Zuordnung Generation → Kopie?

**Datum:** 05.12.2026, vor der Rechnung festgeschrieben. **Auftrag:** Marc, Karte „Z5 selbst angehen (H454)“ nach H453.
**Seed-Liste:** Der Test könnte **Z5** senken (dann 6 Zahlen, 0 Bits, 9 Setzungen), wenn die Zuordnung aus dem Bestand folgt. Wahrscheinlicher
ist nach H453, dass Z5 keine stetige Zahl, sondern eine diskrete Wahl ist; dann wandert Z5 von den Zahlen zu den Bits (Zahl der Einträge gleich,
Art ändert sich: eine Zahl weniger, eine diskrete Wahl mehr). Er kann keine Zahl erhöhen.

## Ausgangslage
Z5: a₀ = 30°, gesetzt (H263), rückwärts −0,15 σ. H263: Wörterbuch „Kopie k ↔ Kante gegenüber Ort k“ gibt die Lage −30° − x/2 (Z01). H264 (Erkundung,
trägt unter „Kopie = Generation“): [u_a, u_b] liegt in der dritten Kopie, das ist H263. H258: alle 12 äquivarianten Zuordnungen liegen auf Vielfachen
von 30° (± x/2). H453: σ(g) = ε·g + t (Generation g → Kopie σ(g)) ist eindeutig die Klasse j; nur (t, ε) = (0, +) trifft Z01; die Bahn (H430) schließt
ε = − aus; t legt der Bestand im Re-Sektor nicht fest.

## Hypothese
Unter H264 und S₃-Äquivarianz (H258) ist a₀ keine stetige Eingabe: Die zulässigen Lagen bilden eine endliche Menge, und a₀ = 30° ist genau die Wahl
(t, ε) = (0, +). Z5 ist damit eine diskrete Wahl (nach Ausschluss von ε = − durch die Bahn: eine Wahl aus ℤ₃), keine Zahl.

## Vorwissen geprüft
- H258 (`kopien_freiheitsgrad_h258`), H261, H263 (`kopie_kante_h263`), H264 (`woerterbuch_g2_h264`), H347 (a₀ rückwärts 28,33° ± 11,38°),
  H430 (`versatz_woerterbuch_h430`), H450/H451 (Ebene, Versatz-Lesart), H453 (`klasse_j_ohne_z5_h453`).
- **Nicht blind:** K1 folgt weitgehend aus H258 (Geraden auf Vielfachen von 30°), K2 aus H453 Teil A. **Neu:** die vollständige Menge der zulässigen a₀
  unter H264 + Äquivarianz + Versatz-Lesart (Z4, S3) für alle (t, ε) und beide Kanten-Zuordnungen (Z01/Z11-Typ), und die Frage, ob eine stetige
  Abweichung von a₀ überhaupt mit dem Bestand verträglich ist (Kontrolle: Lage bei a₀ = 30° + η für kleines η, ist das noch eine äquivariante Kopplung?).

## Rechnung
- `k684_z5_h454.py` → `k684_out.txt` (Maschinerie aus k683/k680/k475/k525); `k684b_gegenprobe.wl` → `k684b_out.txt` (Wolfram, exakt).
- **A:** Für alle (t, ε) und die 12 Zuordnungen aus H258: Lage a(x) exakt, daraus a₀ = −a − edge·x/2; Menge der zulässigen a₀.
- **B:** Gibt es eine einparametrige Familie äquivarianter Kopplungen, die a₀ stetig verschiebt? (Dimension des Raums äquivarianter L je Zuordnung,
  wie H258 C1, und ob eine Mischung zweier Zuordnungen äquivariant bleibt.)
- **C:** Welche (t, ε) lässt die Bahn (H430) zu; welche treffen das Datenfenster (H347: a₀ = 28,33° ± 11,38°)?
- **D:** Kontrolle: (t, ε) = (0, +) reproduziert Z01 und H449.

## Kriterien (vor der Rechnung)
- **K1** Die zulässigen a₀ bilden eine endliche Menge (exakt), keine stetige Familie (B: je Zuordnung eindimensional, Mischungen nicht äquivariant).
- **K2** a₀ = 30° entspricht genau einer Wahl (t, ε) = (0, +).
- **K3** Der Bestand (ohne Z5) legt (t, ε) eindeutig fest.

## Urteil (Regel)
- **trägt:** K1–K3. Z5 folgt; Vorschlag an den Autor: Z5 streichen (6 Zahlen, 0 Bits, 9 Setzungen).
- **trägt teilweise:** K1 und K2, nicht K3. Z5 ist eine diskrete Wahl, keine Zahl; Vorschlag an den Autor: Z5 von den Zahlen zu den Bits verschieben
  (Zahl der Einträge gleich, 6 Zahlen, 1 diskrete Wahl, 9 Setzungen), mit Angabe, aus wie vielen Möglichkeiten gewählt wird und wie viele davon im
  Datenfenster liegen.
- **widerlegt:** K1 verletzt (a₀ stetig verschiebbar im Bestand). Dann bleibt Z5 eine Zahl.
- Weitgehend nicht blind; die Ergebnis-Notiz trennt Bekanntes und Neues.
