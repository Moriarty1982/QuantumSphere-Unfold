# Vorab-Notiz H312 (k536): Läuft es beim HC wirklich nur in eine Richtung, und läuft es über den Lichtanteil (s = 0)?

Stand 30.11.2026, vor der Rechnung. Anlass: Der Autor wählt aus der Weggabel von H311 die zweite Möglichkeit („prüfe ob das bei dem hc
wirklich nur in eine richtung läuft“) und gibt einen Kandidaten vor („die sache ist, der könnte über den lichtanteil laufen, also da wo s=0
ist“). Bezug: OP1; r70, k395, H275 bis H278, H285, H296, H297, H311. Nummern H312, k536 gegen `main`, offene Zweige und den offenen PR #528
geprüft (frei).

## Bilanz vor dieser Runde (Regel nach zwei „trägt teilweise“ in Folge: H288, H311)
- Gesetzt für die Lesart β = ½ ln 3: (S1) die Wand zu M trägt den Kopienwechsel (Rapidität von G), (S2) der Erzeuger führt nur in einer
  Richtung über den HC. Hergeleitet: die Zahl ½ (H288), die Zahl 2 (H311).
- Wohin die offene Wahl gewandert ist: von „u² = 0“ (sechs Namen, H276 bis H311) auf S2. Diese Runde prüft S2 und nichts anderes.
- Ist das Ziel selbst gesetzt? Ja (½ ln 3 ist nachträglich, H271). Entsteht die Frage nur in einer gewählten Zerlegung? Ja: nur in der
  Lesart ½ ln 3; das Zählpostulat kennt sie nicht. Die Weggabel lag dem Autor vor (Antwort auf H311); er hat S2 gewählt.

## Fragen
1. Läuft der Übergang über den HC in den Operationen des Bestands (HC als Messung, r70; Runde aus k395) in eine Richtung oder in beide?
2. Folgt die Einseitigkeit aus einem schwachen, wiederholten HC?
3. Kandidat des Autors: Der Erzeuger läuft über den Lichtanteil, also dort, wo s = 0 ist. Trägt das, und ist es mehr als eine siebte
   Umbenennung von u² = 0?

## Vorwissen geprüft
- **H277:** u = A n₊ + B n₋, n± = e∓ i e±, u² = −AB; B = Rückweg. G2 (Seitentausch) und G3 (Intensität) verlangen |A| = |B|. G5 (i):
  (X e₊)² = 0, nur als Ansatz. G5 (ii): Dephasierung friert ein (Zeno), kein linearer Fluss.
- **H278:** An einer Spiegelwand sind n± die Eigenrichtungen von G_j (∓½); exp(tG_j) skaliert B/A mit e^t, erhält u²; „Invariant sind nur
  die beiden Einbahn-Strahlen“. Offen blieb dort: eine Regel, nach der der Erzeuger Eigenrichtung sein muss.
- **H276/H285:** Frame-Leiter = Fluss der Spiegeleinheit j (Dehnung t ↦ λt auf der Höhenlinie, t = |B|/|E|; R 0, M β_sym, P 1, T 1/β_sym).
  Fluss von R aus: t′ = A + B t². Einbahn-Richtungen V_i ± V_k sind Eigenrichtungen der Dehnung.
- **H296:** Feldtensor = Erzeuger der Wandalgebra (i ↔ B, j und k ↔ E), u² = ¼(E² − B²) = ¼ Re s. „u² = 0“ = „erzeugt vom Feld des
  Lichtpunkts“ (fünfte Umbenennung, kein Grund). A4: Ein Schub lässt s fest; über s = 0 hinweg führt nur die Dualitätsdrehung.
- **H297/r83:** Achse „elektrisch/magnetisch dominant“ ist Konvention; Kompensator zeigt ½ : ½.
- **H311:** HC-Projektor ⇒ K = 2 im einseitigen Anteil; unscharfer HC: (iE)² = −pq; Runde mit HC-Stärke d: Grenzfall bei sin 2α = d/(2 − d),
  stetig κ = 2ω; beim scharfen HC Jordan-Block zum Eigenwert 0. Dort nicht untersucht: wohin der nilpotente Teil relativ zum HC zeigt und
  ob er von R aus „Verhältnis = Tiefe“ gibt.
- **r70/k395:** HC nicht selektiv (Ergebnis verworfen), b ↦ (b_C, 0). **H301:** Ein konstanter Erwartungswert hat kein Ruhesystem.
  **H64:** Lorentz-Kovarianz ist im Bestand für das OP5-Vergleichsmodell geprüft, nicht für die Wand.
- Suche nach „Ruhesystem des Erzeugers“, „Leiter-Kovarianz“, „Gegenwelle“, „reflexionsfrei“ unter `notes/research/` und im Wiki: kein Vorbefund.
- Zurückgestellte Ideen I1 bis I7: kein Auslöser trifft.

## Suchrichtung (rückwärts) und was vorab auf Papier feststeht (nicht blind)
Ziel: B = 0 in u = A n₊ + B n₋. Notwendig ist etwas, das n₊ und n₋ unterscheidet und nicht nur ihr Produkt AB misst.
- **Ordnungssatz:** X e₊ = e₋ X e₊ (Hinweg), e₊ X = e₊ X e₋ (Rückweg), e₊ X e₊ = 0, X e₊ + e₊ X = X für jede Einheit X, die mit j
  antikommutiert. Die Richtung ist die Reihenfolge von HC und Schritt. Die Umkehr der Reihenfolge (Reversion) tauscht n₊ und n₋.
- **Wörterbuch zum Kandidaten des Autors:** In der Spinorform aus H296 sind n₊ und n₋ die beiden Nullfelder (s = 0), die längs der
  HC-Achse in entgegengesetzte Richtungen laufen; jedes Feld mit E ⊥ B ist Summe aus beiden, und B/A ist die Amplitude der Gegenwelle.
  R ist die stehende Welle (beide gleich), P die reine laufende Welle. Der HC-Projektor ½(1 + j) ist der Projektor längs der Laufrichtung.
  Das allein ist H296 und H277 in einem Satz und **zählt nicht** als Befund.
- **Was der Kandidat darüber hinaus sagt:** Schübe längs der HC-Achse (die Frame-Leiter) skalieren die beiden Lichtanteile gegenläufig
  (Doppler), n± ↦ e^{∓2η} n±. Ein Erzeuger mit beiden Anteilen hat eine ausgezeichnete Sprosse η* mit |A| = |B| (sein „Ruhesystem“); ein
  reiner Lichtanteil hat keine. Einseitigkeit ⇔ der Erzeuger zeichnet keine Sprosse der Leiter aus. Prüfbar ist damit, ob der Bestand ein
  solches Prinzip enthält und ob es eine zweite, unabhängige Folge hat.
- **Schwacher HC, erwartet:** Der selektive schwache HC gibt den Erzeuger ω i − (κ/2) e₋; sein spurfreier Teil ist ω i + (κ/4) j, null bei
  κ = 4ω. Das ist eine Null-Einheit aus Verdrehung und der HC-Einheit j selbst, nicht n₊ (Verdrehung und k). Erwartung: Der Übergang läuft
  dort in beide Richtungen gleich stark, die Null kommt aus der einseitigen Dämpfung; von R aus ist das Verhältnis ωs/(1 + ωs), nicht s.

## Rechnung (k536 Python mit Qiskit-Kontrolle, k536b Wolfram exakt)
- **Teil A (nicht blind): Algebra.** Ordnungssatz; Reversion; Nullfelder in der Spinorform mit Laufrichtung (E × B) gegen die HC-Achse;
  Zerlegung der Frame-Zustände R, M, P, T in ihre zwei Lichtanteile.
- **Teil B (blind in Mustern und Zahlen): Leiter.** Wirkung von exp(η·ad j) auf u; Bahnen und Invarianten; Wirkung der diskreten Abbildungen
  t ↦ 1/t, −1/t, −t auf (A, B). Alle Muster mit zwei bis vier Wänden und äußerer Spiegelwand: Eigenzerlegung von ad_e (e äußere Einheit);
  sind die Eigenvektoren zu Eigenwerten ≠ 0 genau die Null-Elemente, die über den Projektor führen?
- **Teil C (blind): der HC des Bestands als Operation.**
  C1 scharfer, nicht selektiver HC (k395): Gewicht von Hinweg und Rückweg je Runde (Kraus-Zerlegung der Runde nach e₋Ke₊ und e₊Ke₋) an den
  Fixpunkten von L0, L2, L3 und für den Zustand von M.
  C2 schwacher, wiederholter HC (Drehrate ω, Messrate κ; nicht selektiv und selektiv): Punkte mit nilpotentem Teil; Zerlegung des
  nilpotenten Teils nach (i, j, k); Ablesung von R aus bei der Tiefe ½ ln 3; Suche über κ/ω und den Anteil der Selektion nach einem Punkt,
  an dem der spurfreie Erzeuger ∝ n₊ ist.
  C3 der einzige einseitige Kanal, Sprungoperator X e₊ (HC, dann Schritt, nur auf einem Ausgang): Gesetz der Gewichte und der Amplituden
  längs der Tiefe; ist eine Ablesung linear?
- **Teil D (blind): Zahlen.** Ausgezeichnete Sprosse η* des Erzeugers für die Ränder des m_W-Fensters (B/A ∈ [−0,0042; +0,0086]) und für das
  Zählpostulat (+0,0018), verglichen mit den Sprossen von M und T; Energieanteil der Gegenwelle.
- **Teil E: Bestand.** Enthält der Bestand die Forderung „der Erzeuger der Wand zeichnet keine Sprosse aus“? Geprüft werden die angenommenen
  Postulate (Frame-Gleichberechtigung als Tausch, Zählregel) und die Abbildungen aus Teil B. Zweite Folge des Prinzips: Wenn es gilt, muss
  es auch für die anderen Erzeuger des Bestands an der Wand gelten (G selbst; der Kopienwechsel S(θ) aus H311 Teil D); das wird gerechnet.

## Entscheidungskriterien (fest)
- **K1 (Kandidat des Autors als Satz):** In allen Mustern aus Teil B sind die Einbahn-Erzeuger genau die Lichtanteile, und genau sie
  zeichnen keine Sprosse aus (Rest ≤ 10⁻¹²). Scheitert das in einem Muster, ist K1 nicht erfüllt.
- **K2 (Operationen des Bestands):** erfüllt, wenn C1 oder C2 in einem offenen Bereich der Parameter (kein eingestellter Punkt) einen
  Erzeuger ∝ n₊ gibt **und** die Ablesung von R aus linear in der Tiefe ist. Ein einzelner eingestellter Punkt zählt nicht.
- **K3 (Grund):** erfüllt, wenn der Bestand das Prinzip aus Teil E enthält oder es eine zweite, unabhängige Folge hat, die im Bestand
  nachprüfbar gilt. Gilt die zweite Folge nicht (G oder S(θ) zeichnen eine Sprosse aus), ist das Prinzip als allgemeine Regel widerlegt
  und bleibt eine Setzung nur für diese eine Wand.
- **Urteil:** *trägt*, wenn K1 und (K2 oder K3). *Trägt teilweise*, wenn K1 gilt und Frage 1 entschieden ist (Zahlen aus C1 bis C3),
  aber weder K2 noch K3. *Widerlegt*, wenn K1 scheitert, oder wenn alle Operationen des Bestands in beide Richtungen gleich stark laufen
  **und** das Prinzip aus Teil E an der zweiten Folge scheitert.
- **Was nicht zählt:** Das Wörterbuch „n± = Lichtanteile“ allein (H296 + H277); „kein Ruhesystem“ allein, solange es nur B = 0 neu sagt
  (das wäre der siebte Name); ein Zahlentreffer im Fenster ohne Herleitung; ein eingestellter Punkt.

## Erwartung (vor der Rechnung)
Trägt teilweise oder widerlegt. Erwartet: K1 gilt; der nicht selektive HC läuft in beide Richtungen, mit einem Verhältnis von Rückweg zu
Hinweg in der Größe von x (also nicht klein); der schwache HC gibt eine Null nur am eingestellten Punkt und nicht längs n₊; der Bestand
enthält das Prinzip nicht. Offen und blind: die Muster mit drei und vier Wänden, die Zahlen aus C1 und C3, ob G und S(θ) eine Sprosse
auszeichnen, und ob die Suche in C2 einen Punkt ∝ n₊ findet.

## Folge
Unabhängig vom Ausgang: Register bleibt beim Zählpostulat, OP1 bleibt offen, keine Companion-Runde aus diesem Thread. Kurzfassung
(`../null_fluss_h276/Kurzfassung_fuer_Artikel.md`) und Wiki bekommen einen Absatz. Kein Abgleich mit Messwerten außer dem festen
m_W-Fenster aus H271.
