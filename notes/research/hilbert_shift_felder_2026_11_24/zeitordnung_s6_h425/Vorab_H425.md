# H425 · Legt die Zeitordnung aus S6 das Klammerungs-Bit fest? Vorab

04.12.2026, vor der Rechnung festgeschrieben. Auftrag: Marc wählt auf der Entscheidungskarte „Zeitordnung aus S6 prüfen (H425)“ (Weggabel nach
H424). Hypothese, Kriterium und Urteil schreibt das starke Modell, Rechnung und Gegenprobe das kleine. Nummern H425, k655 (gegen
`origin/main` und alle offenen Zweige geprüft).

## Ausgangslage
- H422: Massenordnung der Kopien, U₀ ist im Fenster (0°, 60°) die schwerste. Offen bleibt ein Bit. Die Klasse „links“
  ((U₀U₁)U₂ ≡ U₂(U₁U₀)) gibt K = ⅔ bei π/12, die Klasse „rechts“ (U₀(U₁U₂) ≡ (U₂U₁)U₀) bei π/4.
- H424: Die Hand von G legt das Bit nicht fest. Der Ableitungsdefekt von G bringt es als Schachtelungsrichtung zurück: Von der schwersten
  Generation aus nach innen geschachtelt ergibt π/12.
- S6 und H404: Die Zeitentwicklung ist der Fluss von c·G, c ≠ 0. Die Einheit für positive Frequenz ist I = sign(c)·R(e₈). Die Zeit-Einheit
  wirkt also durch Rechtsmultiplikation. H420 T2: G dreht jede Generationsebene mit der Frequenz ½, die Phase θ_k läuft unter exp(tG) gleichförmig.

## Idee
Die Phasen θ_k = 2πk/3 − δ sind Orte auf der Uhr von G. Die Zeitrichtung aus S6 gibt diesen drei Orten einen Umlaufsinn, also eine zyklische
Reihenfolge. Die Massenordnung gibt den Anfang (die schwerste Generation). Die Zeit-Einheit R(e₈) gibt die Seite, von der aus eine Generation
auf die nächste wirkt. Daraus entsteht eine Kette: Jede spätere Generation wirkt von rechts auf das bisherige Produkt, also ((U_a U_b) U_c).
Das ist die Linksklammerung.

## Vorab-Analyse (auf Papier, offen)
- Ob der Umlaufsinn der Zeit 0 → 1 → 2 oder 0 → 2 → 1 ist, hängt am Vorzeichen der Frequenz der Felder unter G. Laut H420 ist es −½ je Einheit θ,
  das Vorzeichen von c kommt dazu. Das ist auf Papier nicht sicher und wird gerechnet.
- Läuft die Zeit 0 → 2 → 1, entsteht das Wort (U₀U₂)U₁. Das liegt in keiner der beiden Klassen aus H422. Sein Kernwinkel steht in H420/H421
  (a = 300°, Kernwinkel 120° − δ, also K = ⅔ bei 75°, außerhalb des Baums).
- Wechselt sign(c), drehen Umlaufsinn und Zeit-Einheit gemeinsam. Offen ist, ob das Wort dabei gleich bleibt.

## Hypothese
S6 (Fluss von c·G und Einheit I = sign(c)·R(e₈)) und die Massenordnung legen zusammen genau ein Dreierprodukt fest: Start bei der schwersten
Generation, Reihenfolge im Umlaufsinn der Zeit, jede spätere Generation von rechts (Linksklammerung). Dieses Wort liegt in der Klasse „links“
und gibt K = ⅔ im Ordnungsfenster nur bei π/12, für beide Vorzeichen von c.

## Tests
Rahmen: Bausteine aus `k652_masse_generation_h422.py`, `k654_hand_klammer_h424.py`, `k650_vierter_bereich_h420.py`. Zeitfluss aus H404
(`s6_s7_eine_wahl_h404/`). Alle 1344 (N)-Fälle, Kontrolle (G).
- **T1 Umlaufsinn:** Unter exp(t·c·G) mit t > 0: In welcher Reihenfolge erreichen die drei Felder einen festen Bezugswinkel, und in welche
  Richtung wandert die Phase? Die Antwort wird je sign(c) gegeben, sowohl mit dem Ablesewinkel (cos, sin) als auch mit I aus H404.
- **T2 Kette:** Das Wort aus Start (schwerste), Umlaufsinn und Rechtswirkung (jede spätere von rechts) und als Gegenprobe die Linkswirkung
  (jede spätere von links, also Rechtsklammerung). Je sign(c): Welches Wort entsteht? Kernwinkel nach Transport mit n₃, Liste der δ in (0°, 60°)
  mit cos² = ½.
- **T3 Zeitgeordnetes Produkt (blind):** Felder zu ihren Uhrzeiten t_k (aus θ_k) als zeitabhängige Größen U(t_k) = exp(t_k·c·G)U_ref; Produkt in
  Zeitordnung (spätere rechts, wie die Einheit I). Gleiches Wort wie T2? Hängt es von der Wahl von U_ref ab?
- **T4 Fundstellen:** Steht im Bestand eine Regel „Wirkung der Zeit von rechts“ bzw. „Zeitordnung von Produkten“ (H343, H404, H325, H327)? Nur
  Zitate Datei:Zeile.
- **Gegenprobe Wolfram:** Umlaufsinn je sign(c) und Kernwinkel des T2-Worts symbolisch in δ (kanonischer Fall).

## Urteil (vor der Rechnung festgelegt, in dieser Reihenfolge geprüft)
- **trägt:** Alle folgenden Bedingungen gelten:
  - Für beide Vorzeichen von c ergibt sich dasselbe Wort, und es liegt in der Klasse „links“. K = ⅔ gilt im Fenster nur bei π/12.
  - Die benutzte Wirkungsseite (rechts) folgt aus I = sign(c)·R(e₈) mit Fundstelle.
  - Es wird keine weitere Wahl gebraucht.

  Dann ist das Klammerungs-Bit hergeleitet, und der Im-Baumwert folgt aus K = ⅔, der Massenordnung und S6. Die Zahl der Seed-Liste sinkt nicht
  (S3 enthält noch Re-Baum und Versatz), der Eintrag S3 wird enger gefasst.
- **trägt teilweise:** Das Wort liegt in der Klasse „links“, aber nur für ein Vorzeichen von c. Oder die Wirkungsseite steht nicht als Regel im
  Bestand (die Zeit-Einheit wirkt von rechts, eine Regel für Produkte fehlt). Netto 0.
- **widerlegt:** Der Umlaufsinn der Zeit gibt ein Wort außerhalb der Klasse „links“, etwa (U₀U₂)U₁ oder die Klasse „rechts“. Oder die Zeit
  ordnet die Generationen nicht (T1 ohne festen Umlaufsinn). Netto 0.

## Welcher Eintrag könnte sinken
S3 (Im-Baumwert, nur enger gefasst); keine Zahl.

## Vorwissen geprüft
H422, H424 (Bit, Schachtelungsrichtung), H421, H420 (Uhr auf R₄, Frequenz ½), S6, H343, H404 (I = sign(c)·R(e₈)), H325, H327 (positive Frequenz
im Zweig), H405 (Hand Konvention).

## Werkzeuge
Python `k655_zeitordnung_h425.py` → `k655_out.txt`; Wolfram `k655b_gegenprobe.wl` → `k655b_out.txt`. Qiskit ungeeignet.
