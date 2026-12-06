# Vorab-Notiz H500 · Warum koppelt der Strom P additiv an den Massen-Operator? Was genau ist gesetzt?

**Stand:** 06.12.2026, vor der Rechnung festgelegt. Weitgehend nicht blind: K0 und K1 stehen analytisch fest (siehe unten). Blind sind K2 (Zahlen), K3
und K4. Anlass: Der Autor wählte am 06.12.2026 um 06:58 MEZ die Karte „Warum koppelt P additiv? (H500)“. Hypothese, Kriterien, Vorwissen und Urteil:
Fable. Rechnung, Gegenprobe und Notizen: kleines Modell. Skript `k731_additive_kopplung_h500.py` (Python, sympy exakt, mpmath, numpy; Bausteine aus
k525, k475, k729, k730), Gegenprobe `k731b_gegenprobe.wl` (Wolfram).

## Frage
H499: Dass das Register von der μ–τ-Spiegelsymmetrie abweicht (sin²θ₂₃ = 0,4945, δ_CP = 101,5°), liegt daran, dass P additiv im Massen-Operator steht.
Die Frage „warum additiv“ zerfällt in drei Teile, die getrennt geprüft werden:
(a) Warum linear in der Kopien-Amplitude (erste Ordnung)? (b) Warum nur in die Ströme (G_anti) und nicht auch in symmetrische Richtungen (G_sym)?
(c) Was legt die zweite Ordnung fest (ρ² = 1 − κ²/3)?

## Vorwissen geprüft
- H254, H258 (`k2_spinorfeld_h254`, `kopien_freiheitsgrad_h258`): P = λ·L(o − o_Baum) ist als lineare, S₃-äquivariante Kopplung der Kopien-Amplituden an
  die Kantenströme angesetzt; je Zuordnung ist der Raum der äquivarianten L in die Ströme eindimensional und umlauffrei (Schur). Gesetzt: Zuordnung,
  Vorzeichen, Bezug auf o_Baum („nur der Versatz koppelt“), Normierung. Ohne Abzug des Baums ist die Kopplung der K₂-Term und zerstört den Massenfit.
- H261: Stärke λ = 2/3 („Massen sehen den Überlapp, Ströme den Anteil“, gesetzt). H263, H264: Zuordnung Kopie ↔ Kante, Ströme als Kommutatoren (Lesart;
  „Herleitung aus der Feldgleichung fehlt“, H264 Grenzen).
- H450, H454: Für alle 12 Zuordnungen ist das Dublett in G_anti gleich span{E₁, E₂}; das Dublett kommt in der Strom-Darstellung einmal vor; keine
  Mischung zweier Zuordnungen ist äquivariant; B4 (t ∈ ℤ₃) bleibt gesetzt. Dort wurde nur der Zielraum der Ströme betrachtet, nicht ganz Herm(3).
- H430: Das Wörterbuch legt die ℤ₃-Klasse von δ_e fest. H437 (widerlegt): Die neutralen Felder sind nicht die Kantenströme des geladenen Sektors.
- H272 A1/A2: charakteristisches Polynom gerade in s; Spin-1-Form. H496: Seed-Fit, ρ² = 1 − κ²/3, 6 Lösungen am Zweig ρ = 1. H497: kein Wörterbuch für
  M auf der Algebra-Seite. H498: P ⊥ Kommutant, Drehungsform. H499: X = α(b·L) + β{n̂·L, b·L}, Strom-Drehungen μ–τ-symmetrisch.
- Daraus folgt schon (nicht blind): Die additive Form mit Seed-Fit hat nach Konstruktion exakt das Spektrum von C₀ (drei Eigenwerte, Spur 3 und zwei
  Massenverhältnisse gleich). Sie liegt also exakt auf der Bahn von C₀ unter unitärer Konjugation: M_A = W_A C₀ W_A†.
- Suche nach einer Herleitung der Kopplung aus der Feldgleichung (Stichworte „Kopplung“, „linear“, „aus der Feldgleichung“, „Feldregel“ zusammen mit
  „Kantenstrom“, „K₂“, „Störung“) in H205–H207, H246–H272, H293–H300, H421–H454: Das kleine Modell wiederholt die Suche und trägt Fundstellen in
  `k731_fundstellen.md` ein; beantwortet ein Fund die Frage schon, wird das vor der Rechnung gemeldet.
- Gesamtbild: Mischung der Leptonen (OP4), Koide (Z2, OP3). Zurückgestellte Ideen: kein Auslöser.

## Aufbau
Wie k729/k730 (C₀, P, X, M_D, M_A mit Seed-Fit, Mischung). Zerlegung von Herm(3) in Kommutant von C₀ (Zirkulanten, „ungeladen“) und Komplement G
(ℤ₃-geladen, dim 6 = G_anti ⊕ G_sym). Kopien-S₃ und Ortsgruppe mit Zuordnung Z01 wie k475 (H258).

## Hypothesen und Kriterien
- **K0 (Kontrolle, nicht blind):** Registerwerte, X und M_D aus k729/k730 reproduziert (Reste < 10⁻¹²). Scheitert K0, ist der Lauf ungültig.
- **K1 (nicht blind, exakt): Kennzeichnung der additiven Form.** (i) M_A ist isospektral zu C₀ (Rest der Eigenwerte < 10⁻³⁰ in mpmath). (ii) Der geladene
  Teil von M_A ist exakt P, der ungeladene Teil ist der Zirkulant mit (ρ, δ_e). (iii) Unter den Punkten der Bahn von C₀ mit geladenem Teil genau P
  gibt es am Zweig ρ(0) = 1 je ℤ₃-Klasse und Spiegelung genau einen (H496: 6). Damit lautet die additive Form: „M liegt auf der Bahn von C₀, und sein
  geladener Teil ist der Strom P.“
- **K2 (blind): zweite Ordnung.** W_A = e^{iX_A} (X_A senkrecht zum Kommutanten, Hauptzweig). Ausgegeben werden ‖X_A − X‖/κ², die Zerlegung von X_A in
  Vektor- und Tensorteil, der geladene Teil zweiter Ordnung von M_D (‖(M_D)_geladen − P‖/κ²) und der Unterschied der ungeladenen Teile von M_D und M_A
  (erwartet: dritte Ordnung). Kriterium: Die zwei Formen unterscheiden sich genau in „geladener Teil exakt P“ gegen „Erzeuger exakt X“, und der
  ungeladene Teil stimmt bis zur zweiten Ordnung überein (Verhältnis zu κ³ beschränkt bei κ, κ/2, κ/4).
- **K3 (blind): Lässt Schur nur die Ströme zu?** Für die Zuordnung Z01 (Kopien-S₃ ↔ Ortsgruppe wie H258): Dimension des Raums aller äquivarianten
  linearen Abbildungen vom Kopien-Dublett in das ganze spurfreie Herm(3), mit Zerlegung nach Zielraum (G_anti, G_sym, Zirkulanten). Kriterium: Ist die
  Dimension 1, folgt „nur Ströme“ aus der Symmetrie. Ist sie größer, ist „nur Ströme“ eine Wahl; dann wird für jede weitere Komponente berichtet, wie
  groß ihr Anteil (relativ zur Stromkomponente) höchstens sein darf, damit die Mischung im Fenster bleibt (je Größe höchstens 2σ von der Messung, δ_CP
  höchstens 5° vom Register), und wie sich die Massen (K der Eigenwerte bei ρ = 1) dabei ändern.
- **K4 (blind): Quelle im Bestand.** Textprüfung und, falls ein Kandidat gefunden wird, Nachrechnung: Gibt eine Notiz eine Herleitung aus der
  Feldgleichung oder aus dem Massen-Operator von H300 an für (a) die Linearität, (b) die Beschränkung auf Ströme, (c) die Bedingung „M auf der Bahn von
  C₀“ (gleichbedeutend mit Z2 und Z3 für die volle Matrix)?

## Urteil, vorab festgelegt
- **trägt:** K3 gibt Dimension 1 (nur Ströme aus der Symmetrie) und K4 findet eine Herleitung für (a) und (c).
- **trägt teilweise:** K1 und K2 erfüllt (die additive Form ist exakt gekennzeichnet) und genau eines von beiden: K3 Dimension 1 oder K4 mit Herleitung
  für mindestens einen der Punkte (a) bis (c).
- **widerlegt:** K3 gibt Dimension größer 1 und K4 findet keine Herleitung. Dann sind Linearität, „nur Ströme“ und „M auf der Bahn von C₀“ gesetzt
  (Teile der vorhandenen Setzungen Z2, Z3, Z4/H261, H258), und es gibt im Bestand keinen Grund für die additive Kopplung.
Sollte ein Fall auftreten, den die Regel nicht vorsieht, wird das offen gesagt und nach dem Sinn der Frage entschieden.

Was nicht folgt: Das Register bleibt unverändert. Der Test führt keine neue Kopplung ein.

## Seed-Liste
Stand 6 Zahlen, 1 Bit, 8 Setzungen. Der Test kann keinen Eintrag streichen. Er kann klären, zu welchen Einträgen die additive Kopplung gehört (Z2, Z3,
Z4, B4) und ob ein nicht geführter Eintrag dahintersteht.
