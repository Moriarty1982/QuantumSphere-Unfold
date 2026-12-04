# Vorab H434 · Legt eine chirale Kopplung der Sektoren durch G die relative Orientierung B2 fest?

Datum 04.12.2026, vor der Rechnung. Auftrag: Marc, Karte „Chirale Kopplung der Sektoren (H434)“ nach H433.
Hypothese, Kriterium und Urteil schreibt das starke Modell, Rechnung und Gegenprobe das kleine. Nummern H434, k664 (gegen `origin/main` und
offene Zweige geprüft).

## Vorwissen geprüft
- H433 (`re_liest_im_baum_h433/`): B2 = relative Orientierung des Re-Sektors gegen den Im-Sektor. Der Partner entsteht nur durch Spiegelung
  eines Sektors allein: (g, s_Re = −1, j = 1) oder (g⁻¹, +, j = 2); der Spiegel beider Sektoren gibt die Basis zurück (= Symmetrie (c, δ) ↦ (−c, −δ), H426).
- H432 (`re_sektor_woerterbuch_h432/`): Der Fluss von G gibt im Re-Sektor die Reihenfolge g (Bahnrest von g⁻¹: 1,5), Kettenphase +δ_ν (Vorzeichen +).
- H427: Kettenbaum = Fluss von G vorwärts. H425: Zeitordnung aus S6, Lesart „Ankunft“. H426: δ_I = sign(c)·δ_R.
- H267 (`hand_feldgleichung_h267/`): G = −(3/2)L(e₈) auf dem Kern, +(1/2)L(e₈) auf den Richtungen, Linksmultiplikation (−3 : 1).
- H278 (`einbahn_g_h278/`): G unterscheidet die Seiten nur an einer Spiegelwand. H281 (`sektor_seite_h281/`): Sektoren als Seiten der Wand,
  Zuordnung 2 (Im = Dreh-Ebene, Re = Spiegel-Ebene).
- H424 (`hand_klammer_h424/`): Falle: Die Spiegelung K bildet beide Klassen auf sich ab, die Hand von G legte das Klammerungs-Bit nicht fest.
  Dieselbe Falle hier ausdrücklich prüfen.
- H428: B2 = R(0↔2)∘K, spektrum-invariant. Gemeinsame Hypothese 29.11.: G bricht Sektortausch und Seitentausch.

## Hypothese
G ist ein einziger Operator auf ℂ ⊕ ℂ⁷ mit einer Hand und S6 gibt eine einzige Zeitrichtung. Beide Sektoren werden vom selben Fluss exp(θG)
vorwärts erreicht. Der B2-Partner verlangt, dass ein Sektor allein rückwärts (−G bzw. θ → −θ) oder in umgekehrter Reihenfolge (g⁻¹) erreicht
wird. Dann schließt die gemeinsame Hand den Partner aus, und B2 folgt aus G und S6.

## Tests
- **T1 Zuordnung des Partners:** Für jede der 2 × 2 × 2 Vorzeichenwahlen (Flussrichtung Re, Flussrichtung Im, Reihenfolge g/g⁻¹) und j = 0, 1, 2 die
  Lage a, s_b und sin δ_CP mit den Registerwinkeln (Toleranz 0,01, Basis aus k662/k663). Tabelle: welche Kombinationen geben Basis, welche Partner.
- **T2 Gemeinsame Hand:** Nur Kombinationen zulassen, in denen beide Sektoren mit demselben Vorzeichen von G fließen und die Reihenfolge g aus H432
  gilt. Bleibt genau eine Orientierung (genau ein s_b)? Ausdrücklich prüfen, ob der Partner mit gleicher Hand über eine andere Klasse j oder die
  Konjugation K erreichbar ist (Falle H424, H427/k657c).
- **T3 Kopplungsterm:** Chirale Kopplung W = ⟨V_Re, G V_Im⟩ (dazu L(e₈) und R(e₈) als Vergleich) für Basis und Partner. Unterscheidet W die beiden
  Orientierungen (Vorzeichen, Betrag)? Wenn ja: welche Wahl wäre nötig, damit genau eine bevorzugt wird (Minimum vs. Maximum)?
- **T4 Gegenprobe Spiegel:** Unter dem gemeinsamen Spiegel beider Sektoren (H426) muss W in sich übergehen; unter Spiegel eines Sektors allein
  muss W wechseln, sonst sieht W die Orientierung nicht.
- Wolfram-Gegenprobe von T1/T2 (Lagen, Phasen) und T3 (W exakt).

## Kriterium
- **trägt:** T1 zeigt, dass jede Partner-Kombination entgegengesetzte Flussrichtung (oder g⁻¹) für einen Sektor verlangt, und T2 lässt mit gemeinsamer
  Hand und Reihenfolge g genau ein s_b übrig, ohne neue Lesart (nur G, S6, H432). Dann fällt B2 (Bits 2 → 1); s_b rückwärts aus den Winkeln
  bestimmt, Vorzeichen von δ_CP als Folgerung (nicht blind gegenüber Daten).
- **trägt teilweise:** Die Orientierungen unterscheiden sich nur in W (T3), und eine Orientierung wird erst mit einer neuen Wahl bevorzugt (etwa
  „W minimal“), oder die gemeinsame Flussrichtung beider Sektoren ist eine neue Lesart, die nicht aus S6 folgt. B2 auf diese Wahl verschoben. Netto 0.
- **widerlegt:** Der Partner ist mit gemeinsamer Hand und Reihenfolge g erreichbar (T2 lässt beide s_b), und W unterscheidet die Orientierungen nicht
  (T3/T4). B2 bleibt. Netto 0.

## Welcher Eintrag könnte sinken
B2 (Bits 2 → 1), nur beim Urteil „trägt“.

## Werkzeuge
Python `k664_chirale_kopplung_h434.py` → `k664_out.txt`; Wolfram `k664b_gegenprobe.wl` → `k664b_out.txt`. Qiskit nicht einschlägig.
