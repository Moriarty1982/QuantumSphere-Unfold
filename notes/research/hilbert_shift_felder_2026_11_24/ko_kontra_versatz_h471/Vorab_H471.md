# Vorab H471 · Casimir- und glatte Fläche als ko-/kontravarianter Teil; Zählregeln in Koide

Datum 05.12.2026, vor der Rechnung festgeschrieben. Rechnung k701 (Python/sympy, exakt), Gegenprobe k701b (Wolfram), Koide-Teil k702
(Python) mit Gegenprobe k702b (Wolfram). Ordner `ko_kontra_versatz_h471/`. Modell: Opus (Fable nicht verfügbar).

Anlass, Autor 05.12.2026 15:30 MEZ: „könnte man das beides als tensor darstellen, jeweils als ko- bzw. contra varianten teil?“ und
15:32 MEZ: „versuch es mal, wenn das hält, hätten wir evtl. schon mal einen ansatz für einen shift“. Dazu 15:28 MEZ: „schaue dir mal an,
was passiert wenn man diese zählregeln einfach mal in unsere koide forschung einsetzt“ und 15:36 MEZ: „die formeln der zählregeln mal in
koide einsetzen und dabei bedenken welcher teil der formel in welchem frame rechnet, da dürften wir nämlich zwei frames in einem bruch haben“.

## Frage
Lesart: kovarianter Teil J_μ = j, kontravarianter J^μ = j + 1; dann J_μJ^μ = j(j+1) (Casimir-Fläche²), die glatte Fläche j + ½ ist die
Mitte (beide Teile fallen zusammen). Gleichwertig j(j+1) = (j+½)² − (½)². **Hypothese:** Der Bestand erzwingt diesen Versatz ½ zwischen
oberem und unterem Teil als Metrik; dann ist C2 (Casimir statt glatt) in S2 hergeleitet.

## Vorwissen geprüft
- H360 (`casimir_betrag_h360/`): Casimir = Minkowski-Betrag von g_j = ½ + (j+½)J in der Ebene (1, J), J = L(e₈)⁻¹R(e₈); glatt =
  J-Anteil; bei Spin ½ ist g das g der Feldgleichung (H288), für j > ½ ist g_j gesetzt; „M zählt den Betrag“ gesetzt. Die
  Minkowski-Lesart des Koordinators ist damit schon H360 Teil A. Neu prüfen nur: Woher kommen die beiden Teile im Bestand, und welche
  Bestandsoperation macht den Betrag (statt einer Komponente) zur einzigen zulässigen Größe?
- H365 (`dirac_laplace_frames_h365/`): Dirac-Familie D_a = 2σ·J_R + a auf S³ mit Zweigen k + a und −(k+2) + a; a = 0 flach, a = 1 kubisch
  (glatt), a = 3/2 Levi-Civita.
- H370, H371 (`kern_zweite_ordnung_h370/`, `tiefe_logarithmus_h371/`): Kernkomponenten haben Exponenten m und −m−2 (roh), ±(m+1) mit
  Gewicht 1, m + 3/2 und −m − ½ unter dem Feld selbst (Gewicht 3/2, Tiefen-sl(2) des Bestands).
- H372, H373 (`wand_kerntiefe_h372/`, `kern_kk2_zaehlregel_h373/`): Familie k(k+2) + c; c = 0 Casimir, c = 1 glatt.
- H288 (`eingabe_halb_h288/`): G = −L(e₈)(½ + J); die getauschte Hand gibt J·g = 1 + ½J (Komponenten vertauscht); H405: absolute Hand
  ist Konvention.
- H356, H380 (`zaehlregel_hc_shift_h356/`, `kern_hc_halb_h380/`): glatte Zählung = fairer HC (erster Term ½); K = ⅔ ⇔ Kern fair (½)
  unter C. H165/r67.4a: erster Term der Casimir-Zählung 2^(1−γ_L) = 0,549161 (Beinahe-Treffer zu β_sym).
- H98: Zählregel nicht blind an m_W gewählt. Quellen (Nachbar-Thread): S2 = Meissner (2004) Gl. (7); T-Zählung nur Spin ½ ≙ ABCK.

## Teile
- **A (Herkunft der zwei Teile).** Für die Kern-Moden w₀^k (harmonisch in ℝ⁴) und ihren Kelvin-Partner r^(−2k−2)w₀^k: Exponentenpaar
  (k + w, −(k + 2 − w)) bei Gewicht w. Allgemein zeigen: Kontraktion −λ₊λ₋ = (k+1)² − (1−w)², halber Abstand (λ₊ − λ₋)/2 = k + 1
  unabhängig von w. In Spin-Einheiten (j = k/2, durch 2): J_μJ^μ = (j+½)² − ((1−w)/2)². Gewichte des Bestands einsetzen: w = 0
  (roh/flach, H365 a = 0), w = 1 (H370), w = 3/2 (Feld, H371). Für jedes w die Zählregel (Gewicht 2, alle Spins, Fläche
  √(J_μJ^μ), normiert am Spin ½) lösen und β angeben (w = 3/2 blind). Zusatz: Casimir der Howe-sl(2) {Δ, r², E + d/2} auf harmonischen
  Polynomen vom Grad k in ℝ^d, d = 4, 8, 16 (stimmt sie nur in d = 4 mit j(j+1) überein?).
- **B (welche Operation lässt was invariant).** In der Ebene (1, J) mit den Matrizen des Bestands (J = L(e₈)⁻¹R(e₈) auf 𝕆 bzw. 𝕊):
  (i) Schub g ↦ exp(pJ)g, (ii) Handtausch g ↦ J·g (Prüfung an G beider Hände, H288), (iii) Gewichtsverschiebung (Verschiebung des
  1-Anteils). Bestimmen, welche homogenen Funktionen f(a, b) vom Grad 1 unter (i)+(ii), (ii)+(iii), (i), (iii) invariant sind.
  Erwartung (nicht blind für (i)+(ii)): nur √|a² − b²|.
- **C (Koide, Erkundung mit vorab festgelegter Frame-Zuordnung, nicht blind: K = ⅔ und die Massen sind bekannt).** Schreibweise
  K = Σm/(Σ√m)² = (1 + R)/3 mit R = |Richtungsanteil|²/|Kernanteil|² der √m-Vektoren (Brannen: R = A²/2). Vorab festgelegte Zuordnung:
  **Zähler Σm = Gesamtzählung (alle Spins, M-Seite), Nenner (Σ√m)²/3 = Kernanteil = Anteil des Spin-½-Terms (T-Seite: T zählt nur
  Spin ½).** Damit K = 1/(3·p_½), p_½ = Anteil des ersten Terms der jeweiligen Zählung. Varianten, alle vorab:
  - C1 glatt in beiden: p_½ = ½ ⇒ K = ⅔ (**beim Entwurf schon im Kopf gesehen, nicht blind**; Verdacht: Umschreibung von H356 + H380).
  - C2 Casimir in beiden: p_½ = 2^(1−γ_L) (blind gerechnet, Erwartung ≈ 0,607).
  - C3 gemischt R = (1 − p^M)/p^T mit M Casimir, T glatt; C4 umgekehrt R = (1 − p^T)/p^M.
  - C5 Gewicht 2 als ℤ₃-Paar: Richtungsanteil = konjugiertes Paar (ω, ω̄) der Kopien wie m = ±j; prüfen, ob „Gewicht 2 je Spin“ dort
    R = 1 ohne weitere Wahl gibt.
  - C6 Brannen-Amplitude A² = Fläche²(j) für die Generationen als Triplett j = 1 (2j+1 = 3): Casimir A² = 2 ⇒ K = ⅔; glatt A² = 9/4 ⇒
    K = 17/24 (nicht blind, Zuordnung Generation ↔ Spin 1 gesetzt).
  - Neutrino-Kontrolle: K_ν aus dem Register (m = 0,379/8,81/50,11 meV) gegen alle Varianten; keine Variante wird nachträglich angepasst.
  Look-elsewhere: 6 Varianten × 2 Sektoren = 12 Vergleiche; ein Treffer zählt nur, wenn |ΔK| ≤ 3σ(K_e) bzw. im Fenster von K_ν.

## Kriterien
- K1 (A): Die Bestandsgewichte w sind exakt angegeben; Casimir ⇔ w ∈ {0, 2}. Erfüllt für „trägt“ nur, wenn der Bestand selbst w = 0
  (oder 2) für die Zählung festlegt.
- K2 (B): Casimir ist die einzige Fläche vom Grad 1, die unter Schub und Handtausch invariant ist, UND beide Operationen sind
  Bestandsaussagen, die für die Zählung von M gelten müssen (nicht nur Lesart).
- K3 (B): Der Handtausch des Bestands wirkt auf g wirklich als g ↦ J·g (Matrixprobe, Rest < 10⁻¹²).
## Urteilsregel
- trägt: K1 oder (K2 und K3) ohne neue Lesart ⇒ C2 aus S2 hergeleitet (S2 verengt; die Zahl der Einträge bleibt 8, weil C1, Gewicht 2
  und die Leiter in S2 bleiben).
- trägt teilweise: K3 erfüllt und die Eindeutigkeit aus B gilt, aber mindestens eine Invarianz (z. B. „Zählung von M schubinvariant“) oder
  g_j für j > ½ bleibt Lesart; oder K1 nur mit einem gesetzten Gewicht.
- widerlegt: K3 verletzt, oder B lässt weitere invariante Flächen zu, oder das Bestandsgewicht ist 3/2 (Versatz ¼) und B trägt nicht.
- Teil C geht nicht ins Urteil ein (Erkundung). Ein Treffer in C1/C6 wird als nicht blind gemeldet; blinde Varianten nur C2–C4 und die
  Neutrino-Kontrolle.
Seed-Eintrag, den der Test berührt: S2 (Teil C2 = Casimir-Fläche); Zahl sinkt nicht, auch bei „trägt“ (S2 bleibt mit C1, Gewicht 2,
Leiter). Teil C berührt Z2 (K = ⅔): fällt nur, wenn K aus S2/S1 ohne neue Wahl folgt (dann Vorschlag an den Autor).

## Nachtrag 05.12.2026, vor der Rechnung (Autor 15:37 MEZ: „unser neuer tensor muss ja beide teile gleichzeitig tragen“)
- **K4 (Kernfrage Koide):** Ein gemischter Tensor T^μ_ν zerfällt in Spur und spurfreien Teil; Σm misst beide, (Σ√m)² nur die Spur;
  K = ⅔ ⇔ R = 1 (Spur = Rest, 45°, Inhalt von Z2). Geprüft wird: Erzwingt der Versatz ½ zwischen oberem und unterem Teil (Casimir) in der
  Zuordnung aus C (Spur ↔ Spin-½-Term/T, Ganzes ↔ alle Spins/M) R = 1? Rechnerisch: R_Cas = (1 − p_½^Cas)/p_½^Cas gegen 1 (Schranke 10⁻⁶);
  zusätzlich, ob ein gemischter 2×2-Tensor aus dem Paar (j, j+1) bzw. (½, j+½) für alle j oder nur bei einem j Spur² = Rest² hat.
  Gelingt K4 ohne neue Wahl, hängen S2 und Z2 an derselben Stelle (Vorschlag an den Autor). Misslingt K4 oder gelingt es nur mit der
  glatten Fläche (Versatz 0), ist es Z2 umbenannt (H356 + H380). K4 geht als eigenes Teilurteil in die Ergebnis-Notiz ein.
