# Ergebnis H454 · Ist Z5 (a₀ = 30°) eine Zahl oder eine diskrete Wahl der Zuordnung Generation → Kopie?

Datum 05.12.2026. Vorab: `Vorab_H454.md` (Commit 9b02ba3c, vor der Rechnung, unverändert). Rechnung `k684_z5_h454.py` → `k684_out.txt` (importiert k475 und k683 ohne deren Ausgaben); exakte Gegenprobe
`k684b_gegenprobe.wl` → `k684b_out.txt` (Wolfram, zwei zustandslose Programme A und B mit eigenem Aufbau wie k475b, je unter 60 s; Warnungen `Symbol::undefined2` nur lokale Namen, `Solve::svars` erwartet, Lösungsraum eindimensional).
Python und Wolfram stimmen überein (Gerade, edge, a₀ der 12 Zuordnungen; dim 1; Mischungsreste 2/√3, 2, 4/√3). Nicht in Wolfram wiederholt: die Lagen a(φ) der sechs (t, ε) (nur Python, k683-Maschinerie; Wolfram prüft nur, dass die sechs Werte (a₀, edge) genau sechs der zwölf exakten Zuordnungen sind).

## Urteilsvorschlag (Regel der Vorab-Notiz): trägt teilweise

K1 erfüllt, K2 erfüllt (mit der Bahn aus H430), K3 nicht erfüllt. Z5 ist keine stetige Zahl, sondern eine diskrete Wahl; der Bestand ohne Z5 legt sie nicht fest.

## Urteil: trägt teilweise

Nach der Regel der Vorab-Notiz: K1 erfüllt (endlich viele zulässige a₀, je Zuordnung ein eindimensionaler Raum äquivarianter Kopplungen, keine stetige Mischung äquivariant), K2 erfüllt mit der Bahn aus H430 (ohne Bahn trifft a₀ = 30° auch (t, ε) = (1, −) = Z11; die Bahn ist Bestand und schließt ε = − aus), K3 nicht erfüllt (der Bestand lässt t ∈ ℤ₃ offen, wie H453).
Z5 ist damit keine Zahl, sondern eine diskrete Wahl aus 3 Möglichkeiten (a₀ = 30°, 150°, 270°), von denen 1 im rückwärts bestimmten Datenfenster liegt (nur Verträglichkeit, kein Test). Weitgehend nicht blind: dass a₀ ein Vielfaches von 30° ist, stand aus H258 fest; neu sind die Zählung und der Mischungstest.
Seed-Liste: **Zahl gleich (7 Zahlen, 0 Bits, 9 Setzungen).** Vorschlag an den Autor: Z5 von den Zahlen zu den Bits verschieben (6 Zahlen, 1 diskrete Wahl t ∈ ℤ₃, 9 Setzungen); Streichen ist nicht gedeckt. Die Streichungen von B1 und B2 hängen weiter an dieser Wahl (t = 0). Entscheidung des Autors 05.12.2026 (Karte „Ja, Z5 als Bit führen“): Z5 wird als Bit B4 geführt, Seed-Liste 6 Zahlen, 1 Bit, 9 Setzungen.

## Befunde (Zahlen)
**A · Zulässige Lagen.** Konvention: a(x) = −a₀ − edge·x/2, edge = +1 (Z01-Typ, da/dx = −½), edge = −1 (Z11-Typ, da/dx = +½); x = φ = 2,26761°.
- 12 Zuordnungen aus H258: a₀ (mod 180) ∈ {0, 30, 60, 90, 120, 150}, jede mit edge +1 und −1: **12 verschiedene (a₀, edge)**, a₀ jeweils exakt Vielfaches von 30° (Python 1,4·10⁻¹³; Wolfram exakt: Gerade θ und tan Lage = tan(θ ∓ y/2) symbolisch). Im Datenfenster (H347: a₀ ∈ [16,95°; 39,71°]) liegen **2 von 12**: Z01 (a₀ = 30°, edge +1, a = −31,1338°) und Z11 (a₀ = 30°, edge −1, a = −28,8662°); beide haben dasselbe a₀ = 30°, sie unterscheiden sich nur im Vorzeichen des x/2-Terms.
- 6 Zuordnungen (t, ε) aus H453 (σ(g) = εg + t, s_Re = +1): (0,+) a₀ = 30°, (1,+) 150°, (2,+) 270°, alle edge +1 (Z01, Z05, Z03); (0,−) 270°, (1,−) 30°, (2,−) 150°, alle edge −1 (Z07, Z11, Z09). Es sind genau die sechs H258-Zuordnungen mit antilinearer Spiegelung (s: K = True); die sechs mit K = False (Z00, Z02, Z04, Z06, Z08, Z10) sind keine Generationen-Permutationen. a₀ = 30° kommt zweimal vor: (0,+) [Z01 exakt, s_b = +1] und (1,−) [Z11].

**B · Stetigkeit.** (1) Dimension des Raums äquivarianter L je Zuordnung: **1 für alle 12** (Python SVD, Wolfram Solve); das Dublett kommt in der Strom-Darstellung einmal vor, L ist nur bis auf den Faktor λ frei; die Lage hängt von λ nicht ab (Skalen 0,25/1/4: Differenz 0). (2) Mischung L(η) = cos η·Lᵢ + sin η·Lⱼ: der Aequivarianzrest unter i ist sin η·res_i(Lⱼ) und res_i(Lⱼ) ≠ 0 für alle 66 Paare (exakt, Wolfram; kleinster Wert 2/√3 = 1,1547, sonst 2 und 4/√3); **0 von 66 Paaren** haben eine unter i oder j äquivariante Mischung für η ∈ (0°, 90°) (Python: 1°–89°, kleinster Rest 0,0202 bei η = 1°); keine zwei L sind parallel. (3) Z01 mit jeder der 11 anderen gemischt: die Lage läuft stetig (z. B. −31,13° → −26,13° bei η = 5° mit Z00), der Rest wächst linear in η (Rest/η = 1,15 bis 2,31); stetige Abweichungen von a₀ = 30° sind **nicht äquivariant**. (4) Die äquivarianten L bilden die Vereinigung von 12 Geraden; 12 verschiedene Lagen a(φ).

**C · Bahn und Datenfenster.** Bahn K_k = τᵏK₀ (H430, hier für alle sechs neu gerechnet): ε = +1 Rest 3·10⁻¹⁶ bis 7·10⁻¹⁶ (ja), ε = −1 Rest 1,5 bis 1,73 (nein). Zahlen:

| Auswahl | Möglichkeiten | im Datenfenster |
|---|---|---|
| H258-Zuordnungen | 12 (6 Werte a₀ mod 180 × edge ±) | 2 |
| (t, ε) aus H453 | 6 | 2 ((0,+) und (1,−)) |
| nach Bahn (ε = +) | 3 (t ∈ ℤ₃, a₀ = 30°, 150°, 270°) | 1 ((0,+)) |

**D · Kontrolle.** (0,+): a(φ) = −31,133807° = Z01(φ) (Differenz −8·10⁻¹⁴), a₀ = 30°, edge +1, j_eff = 0, s_b = +1 (wie H449/H452); die anderen fünf treffen Z01 nicht.

## Kriterien
- **K1 erfüllt.** Die zulässigen a₀ bilden eine endliche Menge: 6 Werte mod 180 (12 Paare mit edge), exakt Vielfache von 30°; je Zuordnung dim 1; 0 von 66 Mischungen äquivariant.
- **K2 erfüllt, mit der Bahn.** a₀ = 30° mit edge +1 entspricht genau (t, ε) = (0,+) (Z01). Ohne die Bahn gibt es zwei Treffer ((0,+) und (1,−) = Z11, edge −1); die Bahn (H430) schließt ε = −1 aus, so wie in der Hypothese vorgesehen. Schärfer als „genau eine von 6“ gilt das also nur mit der Bahn.
- **K3 nicht erfüllt.** Der Bestand (ohne Z5) schließt ε = −1 aus (Bahn), lässt aber t ∈ ℤ₃ offen: drei Zuordnungen mit a₀ = 30°, 150°, 270° bleiben (konsistent mit H453: im Re-Sektor legt der Bestand t nicht fest, 0 von 9 Varianten eindeutig). Dass nur t = 0 im Datenfenster liegt, ist eine Rückwärts-Lesart (H347), keine Herleitung.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet:** (1) Die zulässigen a₀ unter Äquivarianz sind eine endliche Menge (K1), a₀ ist nicht stetig verschiebbar. (2) Zuordnung ↔ (a₀, edge) ist injektiv; die sechs (t, ε) liegen in den zwölf H258-Zuordnungen. (3) a₀ = 30° trifft (0,+) und, ohne Bahn, (1,−). (4) Die Bahn lässt nur ε = +1 zu.
- **Gesetzt / offen benannt:** die Setzung (N1) σ(g) = εg + t aus k683; die Übertragung der Bahn auf die Strom-Kopien (N2, k683); die Wahl t ∈ ℤ₃ (Z5/H263 sagt t = 0); das Datenfenster aus H347 ist rückwärts bestimmt.
- **Nachträglich gefunden:** dass die sechs (t, ε) genau die sechs H258-Zuordnungen mit antilinearer Spiegelung sind, und das Muster a₀ = 30° + 120°·t' (ε = +) bzw. 270°, 30°, 150° (ε = −), wurde erst in der Auswertung bemerkt.
- **Nicht blind:** K1 folgt weitgehend aus H258 (Geraden auf Vielfachen von 30°, dim 1), K2 aus H453 Teil A, K3 aus H453 B. **Neu:** die vollständige Menge der (a₀, edge) für alle zwölf, der Mischungstest (0 von 66, exakt) und die Zählung nach Bahn und Fenster.
- Grenze: Lagen der (t, ε) nur Python (k683-Maschinerie); Wolfram prüft die zwölf Zuordnungen und den Mischungstest. Das Datenfenster ist ±11,38° breit (rückwärts), daher ist „1 von 3 im Fenster“ eine Verträglichkeit, kein Test.

## Heißt für Z5 in der Seed-Liste (Vorschlag an den Autor)
Z5 ist keine Zahl: a₀ ist nicht stetig, sondern eine diskrete Größe aus einer endlichen Menge. Vorschlag: **Z5 von den Zahlen zu den diskreten Wahlen verschieben** (Zahl der Einträge gleich: 6 Zahlen, 1 diskrete Wahl, 9 Setzungen; 0 Bits wären dann „0 Bits, 1 Wahl aus ℤ₃“). Angabe: gewählt wird t ∈ ℤ₃ (Zuordnung Generation → Kopie, σ(g) = g + t) nach Ausschluss von ε = −1 durch die Bahn; das sind **3 Möglichkeiten** (a₀ = 30°, 150°, 270°), davon **1 im Datenfenster** (log₂3 ≈ 1,58 Bit). Ohne Bahn: 6 Möglichkeiten (t, ε), 2 im Fenster; über alle H258-Zuordnungen: 12 Möglichkeiten, 2 im Fenster. Die Streichung von B2 (H453) hängt weiter an dieser Wahl (t = 0), nicht mehr an einer Zahl. Eine Streichung des Eintrags ist nicht gedeckt (K3 nicht erfüllt); die Seed-Liste ist nicht angefasst.
