# Ergebnis H456 · Legt der Bestand die S8-Lesart und die Kopien-Zählung im Re-Sektor fest (und damit t, Bit B4)?

Datum 05.12.2026. Vorab: `Vorab_H456.md` (Commit 24a19f94, vor der Rechnung, unverändert). Rechnung `k686_s8_re_h456.py` → `k686_out.txt` (importiert k683 und k685 per exec ohne deren Ausgaben); exakte Gegenprobe
`k686b_gegenprobe.wl` → `k686b_out.txt` (Wolfram, zwei zustandslose Läufe unter 60 s; zwei verworfene Versuche sind in der Ausgabedatei ehrlich vermerkt: erster mit Symbol `P`, zweiter mit fest eingebauter Re-x-Menge im Im-Teil, dieser durch Lauf B ersetzt).
Python und Wolfram stimmen überein (Spektrum-Formel exakt, Im-Zeilen, Re-Klassentabelle für alle S8-Formen und Zählregeln, leichteste/schwerste Kopie je j, Massen bei 30° und 30° ± φ). Nicht in Wolfram wiederholt: Prüfgleichung, Bahn, Strom-Phasen aus den echten Kommutatoren (nur Python, k683-Maschinerie), s_Re = −1.

## Urteilsvorschlag (Regel der Vorab-Notiz): widerlegt

K1 ist im strengen Sinn nicht erfüllt, K2 nur mit einer benannten Übertragung, K3 und K4 nicht. B4 bleibt. Seed-Liste **gleich (6 Zahlen, 1 Bit, 9 Setzungen)**; nicht angefasst. Entscheidung beim Autor.
Kern in drei Sätzen:
1. Dieselbe Regel mit einem i gibt im Re-Sektor **nicht** „S8-Im“ (festes −1), sondern die Beziehung „Vorzeichen von x = Vorzeichen der Ablesung der Kopie 0 bezüglich I“ (= „S8-R“ aus H453, wenn die Masse tragende Kopie, der Strom, abgelesen wird). Aber diese Beziehung wählt in jeder Klasse j nur den **Zweig** (x = +θ_cF oder −θ_cF), nicht die Klasse: alle drei t bleiben (bei „leichteste Re-Kopie auf F′“). Die Einschränkung auf t ∈ {0, 2} in H455 entsteht erst durch die zusätzliche Forderung „Zweig +“ (einheitlicher Brannen-Versatz), die im Im-Sektor aus S8 folgt, im Re-Sektor aber nicht.
2. H174/H300/H430 lesen im Im-Sektor nach **Rang** (Elektron = leichtester Eigenvektor auf F′); der Kopien-Index 2 ist dort nur durch die Ankunfts-Reihenfolge der Kette dasselbe. Im Re-Sektor fallen Rang und Index nur in j = 2 (t = 1) zusammen. Die Rang-Lesart ist die Bestandslesart, ihre Übertragung auf die leichteste Re-Generation (H357: eindeutig, normale Ordnung) ist eine Analogie, nicht hergeleitet.
3. Prüfgleichung, Bahn und S3 sehen nur die Menge der drei Kopien und unterscheiden die Klassen j nicht.

## Urteil: widerlegt

Nach der Regel der Vorab-Notiz: K1 nicht erfüllt (die H325-Regel mit einem i ergibt die Beziehung „Vorzeichen von x = Vorzeichen der Ablesung von Kopie 0 bezüglich I“, also S8-R und nicht das feste −1; welches Objekt abgelesen wird, Strom oder Feld, legen S8, S6 und H325 nicht fest, und im Re-Sektor wählt die Beziehung nur den Zweig, nicht die Klasse). K2 erfüllt mit einer benannten Übertragung (H174/H300/H430 zählen nach Massenrang; dass die leichteste Re-Generation auf F′ liegt, ist Analogie). K3 und K4 nicht erfüllt: wörtlich bleiben t ∈ {0, 1, 2}, mit Zweig + (einheitlicher Brannen-Versatz) t ∈ {0, 2}.
Hergeleitet und neu: S8-Im (festes −1) ist **nicht** die Folge der Regel; der Bestand zählt nach Rang, nicht nach Index. Damit fällt die Lesart (Index, S8-Im), die in H453/H455 als einzige eindeutig t = 0 gab.
Hinweis an den Autor (kein Sonderfall nach Regel, weil K1 nicht gilt): Liest man das Feld (Wortlaut H325) und fordert Zweig +, folgt eindeutig t = 2 (Lage +88,87°, kein Z01) — eine Spannung zur gemessenen Lage. Mit dem Strom (C1) bleibt t ∈ {0, 2}.
Seed-Liste: **Zahl gleich (6 Zahlen, 1 Bit, 9 Setzungen).** B4 bleibt; wer die Lesart festlegt, tauscht B4 gegen neue Wahlen (Objekt der Ablesung, Zweig + im Re-Sektor, Rang-Übertragung).

## Befunde (Zahlen)
**A · S8 im Re-Sektor mit einem i** (Konfigurationen (s_Re, Reihenfolge, j), j = −t, δ₀ = π/12, eine Einheit I für Ablesung und Operator).
- A0 Im-Referenz: Kopien-Phasen −15°, 105°, 225°; Ablesung der Kopie 0 = −15° (c < 0: +15° bezüglich I, −15° bezüglich der Zeit-Einheit sign(c)·I, wie H427 T1). Von den 6 Spektrum-Lösungen x liegt der leichteste Eigenvektor bei x = 135° und 225° auf F′ (beide Kopie 2); S8 als Beziehung (S8a) wählt 225° (Zweig +). Mit dem Wert −1 (S8c) dieselbe Wahl. Im Im-Sektor sind Beziehung und Wert also nicht unterscheidbar, weil die Ablesung −15° ist.
- A1 Re-Ablesung der Kopie 0 (s_Re = +1, Reihenfolge g): Strom K₀ (Masse tragend, N2): +30°, +150°, −90° für j = 0, 1, 2; Feld W₀ (H325 Teil C, „Phase der Richtungen“): −15°, +105°, −135°. Der Wert „Ablesung negativ“ gilt für Strom nur in j = 2, für Feld in j = 0 und 2; er ist also selbst eine Klassenbedingung, keine Eigenschaft von i. S6 (s_Re = −1) spiegelt die Vorzeichen.
- A2 Als Zeilenmengen (je Konfiguration 6 x; leichteste auf F′: 3 von 6) sind S8a-Strom, S8a-Feld, S8b (x = +θ_cF) und S8c (S8-Im, −1) **paarweise verschieden**. Weder Strom noch Feld ist gleich S8-Im. S8a-Strom ist die H453-Lesart „S8-R“ (Rest 0 zur Definition dort); S8a-Feld ist eine dritte Lesart.
- A3 Zulässige Klassen j (Rang, s_Re = +1, Reihenfolge g): S8a-Strom alle Zweige j ∈ {0, 1, 2}, nur Zweig +: {0, 1}; S8a-Feld alle {0, 1, 2}, Zweig +: {1}; S8b {0, 1, 2}; S8c alle {0, 1, 2}, Zweig +: {} (H455: „Rang, S8-Im: keine Klasse“ gilt nur im Zweig +). Zweig je Klasse (Rang, S8a-Strom): j = 0 und 1 Zweig + (x = 150°), j = 2 Zweig − (x = 210°).
- Zweig + ⇔ einheitlicher Brannen-Versatz b_k − k (18 von 18 Zeilen). Die Bahn (C_τ(x − 120°) = C_g(x)) gilt für beide Zweige (Rest 10⁻¹⁶), schließt Zweig − also nicht aus.

**B · Zählregel.** Wortlaut: H174 „Elektron auf dem T-Eigenwert 1“, H300 „Elektron sitzt auf der g-festen Richtung“, H430 T1 „Elektron auf der g-festen Richtung (H174, H300)“; im Code `analyse()` ist das Elektron der Eigenvektor zum kleinsten |Eigenwert|, `sel_im` verlangt, dass dieser auf F liegt (eF = 1). Das ist eine Rang-Aussage; ein Kopien-Index kommt als Bedingung nicht vor. Im Im-Sektor: {x : leichtester auf F′} = {x : Kopie 2 auf F′} = {135°, 225°} (Rang und Index nicht unterscheidbar; Index 2 = leichteste folgt aus „Ankunft“, U₀ schwerste, H425/H426). Re (s_Re = +1, Reihenfolge g): leichteste Kopie 1, 0, 2 für j = 0, 1, 2; schwerste 0, 2, 1; „leichteste = Kopie 2“ nur in j = 2. Massenordnung (H357-Aussage, hier an den Kopien-Beträgen nachgesehen): m ∝ amp² bei 30°: 0,0505 / 1 / 4,949; bei 30° − φ: 0,0383 / 0,891 / 5,070; bei 30° + φ: 0,0634 / 1,115 / 4,822 (Im-Baum 0 / 0,402 / 5,598); die leichteste Kopie ist überall eindeutig. Alle drei Re-Kopien können je auf F′ liegen (je zwei x); die Regel wählt, das Spektrum nicht.

**C · Zulässige t ohne Z01, Datenfenster, s_b** (t = −j mod 3, Reihenfolge g; Reihenfolge g⁻¹ scheidet durch die Bahn aus, Rest 1,5–1,73).

| Lesart | alle Zweige | nur Zweig + |
|---|---|---|
| Rang + S8a-Strom (= „S8-R“) | t ∈ {0, 1, 2} | t ∈ {0, 2} |
| Rang + S8a-Feld | {0, 1, 2} | **t = 2** |
| Rang + S8b / S8c | {0, 1, 2} | {0, 1, 2} / keine |
| Index + S8a-Strom | {0, 1, 2} | t = 2 |
| Index + S8a-Feld | {0, 1, 2} | {0, 2} |
| Index + S8c (S8-Im) | {0, 1, 2} | t = 0 |

Prüfgleichung (H449/H452): Rest bei x = 0 ≈ 10⁻¹⁵, bei x = φ 0,118453 für **alle** j gleich; Bahn für alle j gleich (Rest ≤ 7·10⁻¹⁶); S3 (Beträge der Kopien bei 30° und 30° ± φ) permutiert nur. Keine dieser Regeln unterscheidet die Klassen. Zur Einordnung, nicht zur Auswahl: t = 0 hat Z01 (a(φ) = −31,1338°, s_b = +1), t = 1 a = −151,13° (s_b = −1), t = 2 a = +88,87° (kein Z01). Für s_Re = −1 (Spiegel) wird die Menge (Rang, S8a-Strom, Zweig +) zu t ∈ {0, 1}.

**D · Kontrolle.** H455-Tabelle reproduziert (4 von 4 Lesarten: Index/S8-Im t = 0; Index/S8-R t = 2; Rang/S8-R t ∈ {0, 2}; Rang/S8-Im keine); H453 Ca: S8-Im j = 0, S8-R j = 1.

## Kriterien
- **K1 nicht erfüllt (im strengen Sinn).** Teilbefund positiv: S8-Im (fester Wert −1) ist nicht die Folge der Regel; die Folge ist die Beziehung (S8-R). Aber (i) das Objekt der Ablesung (Strom oder Feld) legen S8, S6 und H325 nicht fest und führt zu verschiedenen Klassenmengen (Zweig +: {0, 2} gegen {2}); der Strom folgt nur aus C1/N2 (H453), (ii) die Beziehung S8a wählt in Re den Zweig, nicht die Klasse; „Zweig +“ ist eine weitere Forderung (S8b / einheitlicher Versatz), die in Im aus S8a folgt und in Re nicht.
- **K2 erfüllt mit benannter Übertragung.** Rang ist die wörtliche Bestandslesart (Index nur durch die Kette im Im-Sektor); H357 gibt eine eindeutige leichteste Re-Kopie. Dass die leichteste Re-Generation auf F′ liegt, ist die Analogie (N-Rang), H174 spricht nur vom geladenen Lepton.
- **K3 nicht erfüllt.** Wörtlich (Rang, S8a) bleiben alle drei t; mit Zweig + zwei (Strom) bzw. eines (Feld, t = 2). Prüfgleichung, Bahn, S3 schließen keines aus.
- **K4 nicht erfüllt.** Es gibt kein eindeutiges t (Strom); t = 0 ist in {0, 2} enthalten. Im Feld-Zweig-+-Fall wäre t = 2 eindeutig: kein Sonderfall, weil K1 für das Feld-Objekt nicht gilt (Masse trägt der Strom, C1), aber als Befund an den Autor: wer die Ablesung auf das Feld legt, erhält eine Spannung zu Z01 statt t = 0.

## Hergeleitet, gesetzt, nachträglich, nicht blind
- **Hergeleitet:** S8-Im (−1) ist kein Folge-Wert (Zeilenmengen verschieden; „Ablesung negativ“ ist Klassenbedingung). S8a wählt Zweig, nicht Klasse. Zweig + ⇔ einheitlicher Versatz. Rang und Index fallen im Re-Sektor nur in j = 2 zusammen. Prüfgleichung, Bahn, S3 sind j-blind (Python; Winkel- und Rangtabelle in Wolfram exakt).
- **Gesetzt / benannt:** N2/C1 (Strom als Masse tragende Kopie, aus H453); (N-Rang) Übertragung „leichteste Re-Generation auf F′“; „Zweig +“ (S8b) als eigene Forderung im Re-Sektor; Objektwahl Feld statt Strom als Alternative.
- **Nachträglich gefunden:** dass S8a in Re den Zweig statt der Klasse wählt und dass H455-Zeile „Rang/S8-Im: keine Klasse“ nur im Zweig + gilt; dass das Feld-Objekt mit Zweig + t = 2 eindeutig gibt.
- **Nicht blind:** teilweise (H455-Tabelle bekannt); neu sind die Formen S8a/b/c, das Objekt, die Zweig-Befunde und die Rang-Index-Lage.
- **Grenzen:** Das Re-Spektrum 1 + √2 cos θ ist die Übertragung der Im-Formel, nicht an Daten geprüft. Die Matrix-Seite (Vorzeichen von δ_ν im Modell k525, H245/H357) ist nicht einbezogen. Das H325-Bild „Re-Baum als Feld bei δ = π/6“ ist ein anderes Sektor-Modell als k683 und nicht gerechnet. Strom-Phasen aus den echten Kommutatoren nur Python.

## Seed-Liste
**Gleich: 6 Zahlen, 1 Bit (B4), 9 Setzungen.** B4 wird nicht gestrichen. Wer die Lesart festlegt, setzt dort neu: Objekt der Ablesung (Strom/Feld), „Zweig +“ im Re-Sektor und (N-Rang); das tauscht B4 gegen diese Wahlen und senkt die Liste nicht (Umbenennen zählt nicht). Möglichkeiten für t: 3 (wörtlich), 2 bzw. 1 mit benannten Zusatzwahlen. `Seed_Liste.md`, Wiki und PRs sind nicht angefasst.
