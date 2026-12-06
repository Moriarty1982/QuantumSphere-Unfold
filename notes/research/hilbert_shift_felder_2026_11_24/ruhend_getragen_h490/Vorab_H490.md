# Vorab-Notiz H490 · Ist das Paar „ruhend und getragen“ das Gewicht-2-Paar aus H474?

**Stand:** 06.12.2026, vor der Rechnung festgelegt. Teilweise nicht blind (je Kriterium vermerkt). Anlass: Der Autor wählte am 06.12.2026 um
02:02 MEZ auf der Entscheidungskarte nach H489 „Ruhend + getragen = Gewicht 2? (H490)“. Hypothese, Kriterien, Vorwissen und Urteil: Fable.
Rechnung und Gegenprobe: kleines Modell (Sonnet-Subagent), Python `k721_ruhend_getragen_h490.py` → `k721_out.txt`, Wolfram
`k721b_gegenprobe.wl` → `k721b_out.txt`.

## Frage
H489: Eine Richtungs-Mode x scharfer Frequenz (x in N₊ oder N₋) ist eine Einbahn; sie lässt einen Kern-Eigenzustand von G ruhen und trägt
den anderen in eine Richtung. H474: Gewicht 2 der Zählregel = die zwei harmonischen Kern-Moden w₀^k und conj(w₀)^k; S6 wählt eine, der
Frame-Tausch J_B (S1) gibt die zweite. Frage: Sind das dieselben zwei Zustände in derselben Rolle, und wie zählt man sie, damit die Summe
aus H487 (Σ 2·3^{−k} = 1) herauskommt?

## Hypothese
(a) J_B bildet N₊ auf N₋ ab und vertauscht ruhenden und getragenen Kern-Zustand. Die Einbahn zum anderen Frequenzvorzeichen ist also das
J_B-Bild der ersten, mit vertauschten Rollen.
(b) Gezählt werden die getragenen Zustände. Die nach S6 zugelassenen Moden (ein Frequenzvorzeichen) tragen genau den nach S6 zugelassenen
Kern-Zustand; ihre J_B-Partner tragen den Partner-Zustand. Das gezählte Paar ist damit genau das Paar aus H474, jedes Mitglied mit dem
Gewicht 3^{−k} gegen seinen ruhenden Bezug.
(c) Mit S6 allein (ohne J_B-Partner) gäbe es nur eine Reihe: Summe ½ bei Faktor 1/3, also keine geschlossene Zählung mit der Eingabe ½.

## Vorwissen geprüft
- H474 (`gewicht_zwei_s1_h474/`): J_B G J_B⁻¹ = −G; J_B w₀^k = i^k conj(w₀)^k; S6 wählt eine Mode; J_B paart jede Ladungsstufe.
- H489 (`einbahn_aus_s6_h489/`): N± = Eigenräume von G auf den Richtungen; N₊ lässt 1 + i e ruhen; Mode und getragener Zustand haben
  dasselbe Frequenzvorzeichen (nachträglich dort bemerkt); N₊·N₋ liegt im Kern.
- H488, H487 (`wand_kanal_h488/`, `summe_eins_h487/`): Gewichte (3/2)^k ruhend, (−½)^k getragen; Σ N·3^{−k} = N/2; N = 1 gibt ½.
- H481, H483 (`seitentausch_frametausch_h481/`, `fixpunkt_p_h483/`): Vierergruppe aus κ, J_B, κ·J_B; Kern-Paar fest unter κ·J_B.
- H389: Klein-Gruppe {1, J_B, X = R(e)·C, J_L}.
- H355, H363: Gewicht 2 = Zustände m = ±j; je Stufe zwei Moden größter Ladung.
Die Frage, ob die Rollen „ruhend/getragen“ zum Paar aus H474 passen, ist im Bestand nicht geprüft. Teil (a) ist nach J_B G J_B⁻¹ = −G für
die Räume nicht blind; die Verträglichkeit mit dem Produkt (K2) ist blind.

## Aufbau
Oktonionen (n = 8) und Sedenionen (n = 16) über ℂ wie in k720. J_B = L(e)·C, X = R(e)·C, C (Konjugation e ↦ −e wie in k715/k718),
κ (volle Konjugation), jeweils ℂ-linear fortgesetzt; zusätzlich die antilineare Fortsetzung (mit komplexer Konjugation der Koeffizienten).

## Kriterien
- **K1 (nicht blind):** J_B(N₊) = N₋ und J_B(1 − i e) ∝ 1 + i e. Erfüllt, wenn exakt.
- **K2 (blind):** Verträglichkeit mit dem Produkt. Für x in N₊ und Kern-Zustände v: Gilt (J_B x)·(J_B v) = c·J_B(x·v) mit einer festen Zahl
  c (oder mit vertauschter Reihenfolge der Faktoren)? Folgt daraus: ruhend unter x ⇒ J_B-Bild ruht unter J_B x? Erfüllt, wenn das
  Tripel (Mode, ruhend, getragen) für N₋ das J_B-Bild des Tripels für N₊ mit vertauschten Kern-Rollen ist (200 Zufallsproben und ein
  allgemeines Element exakt).
- **K3 (blind): Eindeutigkeit des Partners.** Dieselbe Prüfung für X, C, κ, κ·J_B, J_L und ihre antilinearen Fassungen: Welche vertauschen
  N₊ und N₋, welche vertauschen ruhend und getragen, welche sind mit dem Produkt verträglich? Vorab festgelegt: Leisten mehrere Abbildungen
  dasselbe, ist der Partner nicht eindeutig J_B, und das wird als Grenze vermerkt.
- **K4 (blind in der Zuordnung): Rollen und S6.** Mit I = sign(c)·R(e) nach S6: Welcher Kern-Zustand ist zugelassen, welche Richtungs-Moden
  sind zugelassen, und trägt die zugelassene Mode den zugelassenen Kern-Zustand (und lässt den nicht zugelassenen ruhen)? Erfüllt, wenn ja,
  für beide Vorzeichen von c.
- **K5 (Zählvarianten, vorab festgelegt, mit Faktor q = 1/3 aus der Eingabe ½):**
  (i) nur S6, eine Reihe getragener Zustände: Summe; und umgekehrt das q, das die Summe schließt (q = ½, tanh η = 1/3, η = 0,3466).
  (ii) S6 und J_B-Partner, zwei Reihen getragener Zustände: Summe; η.
  (iii) ruhend und getragen unter einem Vorzeichen, Gewichte 1 und 3^{−k} je Stufe: Summe (erwartet: divergiert).
  (iv) Register: N = 2 mit Casimir-Fläche, 0,5494056.
  Fenster [0,549074; 0,549784]. Erfüllt, wenn nur (ii) und (iv) im Fenster liegen.
- **K6 (Grad k):** Auf den k-ten Potenzen (k = 1 … 4, n = 8; k ≤ 3, n = 16): G-Ladung des getragenen Bildes (k/2) und des ruhenden
  Zustands (3k/2); J_B(w₀^k) ∝ conj(w₀)^k bleibt gültig (Kontrolle zu H474).
- **K7 (Textprüfung):** Führt der Bestand die zwei gezählten Zustände mit gleichem Gewicht (Register) und sagt er, gegen welchen Bezug ein
  Gewicht gemessen wird? Fundstellen in `k721_k7_fundstellen.md`.

## Entscheidungsregel, vorab festgelegt
- **trägt:** K1, K2, K4 und K5 erfüllt, der Partner in K3 ist eindeutig, und K7 zeigt, dass der Bestand den Bezug (ruhender Zustand) und
  das Lesen der getragenen Zustände vorgibt.
- **trägt teilweise:** K1, K2, K4, K5 erfüllt, aber der Bezug oder das Lesen der getragenen Zustände bleibt gesetzt, oder der Partner ist
  nicht eindeutig.
- **widerlegt:** K2 oder K4 scheitert (die Rollen passen nicht zum Paar aus H474), oder in K5 liegt (ii) nicht im Fenster.
Was nicht folgt: β = Tiefe, die Normierung und die Anwendung von S6 auf Wand-Erzeuger bleiben gesetzt (H276, H487, H489).

## Seed-Liste
Könnte keinen Eintrag direkt senken. Berührt S2 (Gewicht 2, C1), S1 und S6. Erwartung: Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen).
