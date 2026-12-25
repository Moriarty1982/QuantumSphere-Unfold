# Vorab-Notiz H655 (k930): Gibt es eine Regel, die die Lepton-Sektoren den Faktoren der Stufe 5 zuordnet?

**Stand:** 25.12.2026, vor der Rechnung festgelegt. **Teilweise nicht blind** (Einzelheiten je Teil unten): Teil B und die
Vorhersagen zu C1, C3 und D folgen von Hand aus der Wirkung von Σ₅ (H649) und aus der Verdopplungsformel; die Rechnung prüft sie
exakt nach. Blind sind die Bestandssuche (Teil A) und die Zählung in D3. Wahl des Autors vom 25.12.2026, 02:55 UTC (Karte
„OP4: Regel Sektor zu Faktor“: im Bestand und im Turm eine Regel suchen, die die Lepton-Sektoren den Faktoren der Stufe 5 zuordnet,
Bit B4). Hypothese, Kriterien und Urteil: Claude Opus 5.5 (Modellweiche: Algebra und Kombinatorik). Vergeben: H655, k930, Runde
v5-r172 (geprüft gegen `origin/main` cce8b37 und den offenen Zweig `claude/project-thread-2qz5lb`, der H654, k929 und v5-r171 hält).

## Vorwissen geprüft

- **H649 (k924, v5-r166, direkter Vorgänger):** Auf Stufe 5 bilden die 9 oktonionischen Kopien das Gitter v = f_a ⊗ f_b
  (a Stufe-5-Faktor, b Stufe-4-Faktor), Σ₅ (Ordnung 36) wirkt als S₃ × S₃ getrennt, kein Tausch. Die sechs Alternativen von B4
  sind die sechs Transversalen, eine Bahn (Lesart L1: Sektoren = Tensorfaktoren). In L2 (Sektoren = Tupel-Komponenten z₊, z₋) ist
  die Sedenion-Zeile a = 0 die Eins (ε = +, t = 0), eine Tautologie der Lesart. Kriterium d: keine Fundstelle liest Faktoren oder
  Komponenten als Sektoren. Nachträglich: die Assoziator-Summe trennt Paar-in-Zeile von Paar-in-Spalte. Lehre: vorab prüfen, was
  die Einbettung der unteren Stufe in jeder Lesart schon ohne Rechnung festlegt. **Diese Rechnung wird nicht wiederholt**; k924
  wird nur für Kopien, Gitter und Σ₅ als Baustein geladen.
- **H546 (k815):** Umkehr der Faktor-Reihenfolge der Wandalgebra kehrt in E2 (H281) genau einen Sektor um; als Automorphismus
  wirkt die Umkehr auf beide Sektoren gemeinsam. Lesarten gesetzt.
- **H452–H467 (v5-r23 bis v5-r25):** B4 = Wahl eines relativen S₃-Elements (t ∈ ℤ₃, ε = ±) der Zuordnung Generation → Kopie;
  kein Sektor-Transport, keine Energie, keine Auswahlregel des Bestands legt es fest; die Bahn aus H430 schließt ε = − aus,
  t = 0 rückwärts bestimmt. H464: Wörterbuch Sektor ↔ Teilchen nicht ohne Wahl.
- **H170 (k365):** Re- und Im-Sektor sind Real- und Imaginärteil derselben Form G_i = −(s + iv)² bezüglich des äußeren i; c = 0
  σ-gerade, c = 1 σ-ungerade, in der Ebene (1, e₇) einer Kopie. Offen geblieben: warum der geladene Sektor den Imaginärteil liest.
- **H404:** Auf dem Ein-Teilchen-Raum ist das äußere i durch S6 an die Uhr gebunden: I = sign(c)·R(e₈), e₈ die Verdopplungseinheit
  der Sedenionen. **H583:** das äußere i ist kein Algebra-Element.
- **H637, H638, H640, H642:** Kopien = Idempotente der Richtungsalgebra, 9 oktonionische auf Stufe 5; Aut(A_m) ≅ G₂ × S₃^(m−3)
  (selbst bewiesen, Lean in H644). H637: „untere Hälfte ≙ E, obere ≙ B“ gesetzt.
- **H237/H138:** die drei Generationen als drei G₂-Kopien in den Sedenionen.
- Suche nach „Sektor“ zusammen mit „Faktor“, „Hälfte“, „Stufe 5“, „HS(5)“, „e₁₆“ in `notes/`, `wiki/`: außer H649 und H637 kein
  Vorbefund für eine Regel; die volle Suche ist Teil A.

## Aufbau (k930, `k930_regel_sektor_faktor.py`; Gegenprobe `k930b_gegenprobe.wl`)

Grundlage wie k924: A₅ (32 Dimensionen) mit den Vorzeichen aus k915, die 9 oktonionischen Kopien O_v = span{1, u ⊗ e_i}
(u = f_a ⊗ f_b, f_0 = (1, 0), f_1 = (−½, √3/2), f_2 = (−½, −√3/2)), Σ₅ aus ψ₄, ε₄, ψ₅, ε₅. Block k = 2·(Bit a) + (Bit b) der
Basis e_{8k+i}. Das Gitter ℤ₃ × ℤ₃ der Kopien ist die affine Ebene AG(2, 3) mit vier Parallelklassen:
**R** (Zeilen, a fest), **S** (Spalten, b fest), **D** (z₋ fest, b − a fest), **A** (z₊ fest, a + b fest).

**Teil A (Bestandssuche, blind).** Suchbegriffe fest: „Sektor“/„sector“ zusammen (gleiche Zeile) mit „Faktor“, „factor“, „Hälfte“,
„half“, „Komponente“, „component“, „Stufe 5“, „HS(5)“, „level 5“, „e₁₆“, „e_16“, „Verdopplung“, „doubling“, „Zeile“, „Spalte“, „row“,
„column“; dazu „Re-Sektor“/„Im-Sektor“/„neutral“/„geladen“ mit „HS(“ und „Stufe“. Orte: `notes/`, `wiki/`, `sources/research/parts/`,
`formal/`. Jede Fundstelle wird eingeordnet: (i) gibt eine Regel Sektor ↔ Faktor, Klasse oder Hälfte auf Stufe 5 (oder eine, aus
der sie folgt), (ii) Lesart oder Setzung, (iii) anderes Thema. Ausgabe: Zahl der Zeilen je Begriff, Liste der Klassen (i) und (ii).

**Teil B (Raum der Regeln, exakt).** Eine *Lesart* ist ein Tripel (X_Re, X_Im, Y) verschiedener Parallelklassen mit einer Linie ℓ
in Y: die drei Generationen sind die drei Punkte von ℓ, der Re-Sektor liest ihre Linie in X_Re (ℤ₃-Index), der Im-Sektor die in
X_Im. Das relative Element ist die Abbildung Index_Re ↦ Index_Im längs ℓ (affin, x ↦ εx + t). 12 geordnete Sektorpaare, je 2
Klassen Y, je 3 Linien: 72 Lesarten.
- B1: Wirkung von Σ₅ auf den vier Klassen.
- B2: Bahnen von Σ₅ auf den 72 Lesarten; je Sektorpaar die Zerlegung der 6 Alternativen in Bahnen des Stabilisators.
- B3: Je Sektorpaar: die 6 Alternativen geben genau die 6 Elemente x ↦ ±x + t (Bijektion), wie bei B4.
- **Satz B (Handbeweis vorab):** Die Verschiebungen ψ₄, ψ₅ erhalten jede Klasse und wirken auf den drei Linien jeder Klasse
  transitiv. Darum legt keine unter Aut(A₅) = G₂ × Σ₅ invariante Regel die Linie ℓ innerhalb ihrer Klasse fest, in keiner Lesart:
  **t ist in jeder Lesart eine Wahl aus 3 gleichwertigen.**

**Teil C (Zeilen- und Spalten-Algebren).**
- C1: Die von der Spalte b = 0 erzeugte Algebra ist span{e₀..e₇, e₁₆..e₂₃}; die Abbildung e_i ↦ e_i (i < 8), e_{8+i} ↦ e_{16+i}
  von A₄ (= Zeile a = 0) auf sie ist ein Isomorphismus (alle 256 Basisprodukte). Gleiches für die anderen zwei Spalten (Bild unter
  ψ₅ bzw. explizit geprüft: 16-dimensional, abgeschlossen, Derivationen 14).
- C2: Derivationsalgebra von Zeilen- und Spalten-Algebra (Dimension), exakt.
- C3: Spalten sind keine Verdopplungs-Hälften: für keinen Basis-Kandidaten ℓ′ = ±e_k (k im Komplement der Spalte b = 0, 32
  Kandidaten) ist (x, y) ↦ x + y·ℓ′ ein Isomorphismus CD(Spalte) → A₅ (Zahl der verletzten Basisprodukte je Kandidat > 0).
  Allgemein (Handbeweis vorab): wäre A₅ für irgendein ℓ′ die Verdopplung über einer Spalte B′, so gäbe ein Isomorphismus A₄ → B′
  einen Automorphismus von A₅, der die Zeile A₄ auf B′ abbildet; das widerspricht H642/H649 (Σ₅ ohne Tausch). Kontrolle: für die
  Zeile a = 0 mit ℓ = e₁₆ ist die Zahl der Verletzungen 0.

**Teil D (Hälften-Lesarten, bezogen auf H170 und H404).**
- L3: Re-Sektor liest die erste, Im-Sektor die zweite Hälfte der letzten Verdopplung (Bit a). L3′: dasselbe für die Verdopplung mit
  e₈ (Bit b), Anschluss an I = sign(c)·R(e₈) aus H404.
- D1 (Handvorhersage, nicht blind): Wegen u = f_a ⊗ f_b ist die Projektion von O_(a,b) auf beide Hälften von Bit a proportional zu
  f_b (zweite Hälfte null für a = 0), auf beide Hälften von Bit b proportional zu f_a (zweite Hälfte null für b = 0). Beide Sektoren
  lesen also **denselben** Faktor; das relative Element ist für jedes zulässige Tripel die Eins (t = 0, ε = +). Das ist eine
  Tautologie der Tensorform und zählt nicht als Herleitung (Klausel unten).
- D2: R(e₈)² = −1 auf ganz A₅ (Nullrest); Bilder von e₈ unter Σ₅: wie viele verschiedene ±R(g e₈) es gibt (Vorhersage: 3, also
  ist die Wahl von e₈ eine Wahl aus 3, so groß wie t).
- D3 (blind): Zahl der zulässigen Generationstripel unter L3 bzw. L3′ (beide Hälften sehen drei verschiedene Kopien), ihre Bahnen
  unter Σ₅ und unter dem Stabilisator von R(e₈).

## Frame und Versatz

Reine Algebra der Kopien, kein Werkzeug der Frame-Werkzeug-Matrix mit Frame-Faktor; Rechen-Frame unerheblich (alle Größen sind
Frame-Invarianten der Algebra). Offene Wahl: die Lesart selbst (Teil B, D). Kein Vergleich mit Messwerten.

## Hypothesen und Kriterien

- **a (Teil B, nicht blind):** B1 Σ₅ hält R und S fest und vertauscht D mit A (ψ₄, ψ₅ halten alle vier, ε₄ und ε₅ tauschen D, A).
  B2: 12 Bahnen der Länge 6 auf den 72 Lesarten; für das Sektorpaar (R, S) und (S, R) bilden die 6 Alternativen eine Bahn des
  Stabilisators, für jedes andere Paar zwei Bahnen der Länge 3 (getrennt nach Y). B3 für alle 12 Paare. Erfüllt, wenn alles genau so.
- **b (Teil C, C1 und C3 nicht blind, C2 blind):** C1 Nullverletzung für alle drei Spalten, C2 Derivationen 14 für Zeile und Spalte,
  C3 jeder der 32 Kandidaten verletzt mindestens ein Produkt, die Kontrolle 0. Erfüllt, wenn alles genau so.
- **c (Regel wählt):** Eine Regel aus Teil A oder eine der Lesarten aus B/D legt t oder ε fest, **und** ihre Eingabe enthält keine Wahl,
  die mindestens so groß ist wie die festgelegte (eine Wahl aus 3 für t, aus 2 für ε). Tautologien, die vorab als solche benannt sind
  (L2 mit Sedenion-Zeile aus H649; L3/L3′ aus D1), zählen für c nicht, solange der Bestand die Lesart nicht ausspricht.
- **d (Bestand):** Teil A findet mindestens eine Fundstelle der Klasse (i).
- **Kontrolle:** Gitter, Kopien und Σ₅ wie in k924 (Ordnung 36, Tupel-Zuordnung (z₊, z₋) = (ω^{a+b}, ω^{b−a})).

## Urteil, vorab festgelegt

- **Trägt:** c und d erfüllt.
- **Trägt teilweise:** a und b erfüllt und genau eins von c, d.
- **Nur umbenannt:** c und d nicht erfüllt, aber der Raum der Regeln gibt B4 als Wahl derselben Größe wieder (6 Alternativen je
  Sektorpaar, t immer aus 3).
- **Widerlegt:** c und d nicht erfüllt und B3 scheitert (der Raum der Regeln gibt B4 nicht wieder).

**Erwartung:** nur umbenannt. Neu gegenüber H649 wären: Satz B für alle Lesarten (t nie durch eine invariante Regel), die Trennung
„ε nur in L1 gleichwertig, sonst durch die Klasse Y unterschieden“, und C: Zeilen und Spalten sind beide Sedenionen, aber nur die
Zeilen sind Verdopplungs-Hälften. Damit wählt die abstrakte Form von H237 („drei Generationen in einer Sedenionen-Algebra“) zwischen
Zeile und Spalte nicht; ε = + in L2 braucht „in einer Verdopplungs-Hälfte“.

## Folge, vorab festgelegt

- Bei „nur umbenannt“: B4 bleibt gesetzt, Seed-Liste gleich (6 Zahlen, 1 Bit, 8 Setzungen), OP4 offen. Vermerk bei B4 mit Satz B.
- Bei c: eigener Folgetest, ob die Regel mit dem Datenfenster (t = 0, ε = +) übereinstimmt, bevor B4 gesenkt wird; die Seed-Liste
  wird in diesem Test nicht verändert.
- Kein Register-Eintrag, keine Datenvorhersage. Keine Aussage über Massen oder Mischung. Stufe 6 nicht gerechnet.
