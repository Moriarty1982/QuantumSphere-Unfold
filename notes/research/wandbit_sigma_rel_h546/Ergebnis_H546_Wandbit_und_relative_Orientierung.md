# Ergebnis H546 (k815): Das Wand-Bit H540 und die relative Orientierung der Lepton-Sektoren

**Stand:** 11.12.2026. Vorab-Notiz `Vorab_H546_Wandbit_und_relative_Orientierung.md` (Commit f375627, vor der Rechnung, unverändert).
Rechnung `k815_wandbit_sigma_rel.py` → `k815_out.txt` (Python), Gegenprobe `k815b_gegenprobe.wl` → `k815b_out.txt` (Wolfram, exakt, ein Lauf
über den Wolfram-Dienst; alle 96 Klassen, die Matrizen für E1 und E2 und die σ_rel-Werte stimmen überein). Rechnung von Claude Sonnet (Subagent),
Hypothese, Kriterium und Urteil von Claude Fable 5.2. Freier Arbeitsspeicher vor dem Lauf 15 GB. Kontrollen V0 bestanden (Reste ≤ 3,6·10⁻¹⁵).

## Urteil: trägt teilweise
Nach der Regel der Vorab-Notiz: H546a ist für die Einbettung E2 erfüllt, E2 bleibt aber benannte Setzung. **Die Erwartung der Vorab-Notiz
(„nie einseitig“) war falsch.** In E2 (Im-Sektor = Verdrehung, Re-Sektor = Spiegel, ψ = c_Im + c_Re·j) wirken die zwei Umkehrungen, die die
Reihenfolge der Faktoren umdrehen, auf genau einen Sektor: die Transposition F4 gibt c_Im ↦ c̄_Im, c_Re ↦ c_Re, die Konjugation F3 gibt
c_Im ↦ c̄_Im, c_Re ↦ −c_Re. Beide kehren σ_rel um. Die zwei Umkehrungen, die Automorphismen sind (F1 = Ad(j), F2 = Ad(k)), wirken in E2 auf beide
Sektoren gemeinsam und lassen σ_rel fest. Ob H540 und der Teil „ein g“ von B4 dasselbe Bit sind, hängt damit an drei Wahlen, die der Bestand
nicht trifft: an der Einbettung E2 (H281 legt keine fest), an der Lesart „s ↦ −s ist die Umkehr der Reihenfolge“ (F3/F4 statt F1/F2) und an der
Paarung der Werte (s = +1 mit σ_rel = +1). B4 wird nicht kleiner. Seed-Liste: **Zahl gleich (6 Zahlen, 1 Bit, 8 Setzungen).**

## Befunde
**Klassen über 16 Einbettungen × Operationen (blind; Python und Wolfram gleich).**

| Einbettungen | F1 Ad(j) | F2 Ad(k) | F3 ψ̄ | F4 Transp. | F5 skalar | Kontrolle Ad(i) |
|---|---|---|---|---|---|---|
| 8 vom Typ (1, Spiegeleinheit), darunter **E2** | G | G | **E** | **E** | T | L |
| 4 Projektor-Paare e±, darunter **E1** | G | S (beide antilinear) | O | O | T | S (linear) |
| 4 Projektor-Paare zu k | S (beide antilinear) | G | O | O | T | S (linear) |

T trivial, G gemeinsam antilinear, E einseitig, S Sektortausch, L beide linear mit Vorzeichen, O mischt Real- und Imaginärteile beider Sektoren
(keine Wirkung je Sektor; in der Vorab-Notiz nicht vorgesehen, hier eigens ausgewiesen). Klasse „führt heraus“ kommt nicht vor (alle Einbettungen
haben Rang 4). Trefferdichte der Klasse E: 16 von 64 Paaren aus Einbettung und echter Umkehr F1 bis F4 (25 %), 16 von 80 mit F5. Alle Treffer sind
F3 und F4 in den acht Einbettungen vom Typ „1 und eine Spiegeleinheit“. **E1 hat keine einseitige Wirkung.**

**Grund (nachträglich gelesen).** In E2 steht die Re-Amplitude links von j. Eine Umkehr der Reihenfolge schiebt sie auf die andere Seite von j und
konjugiert sie dabei ein zweites Mal; die zwei Konjugationen heben sich im Re-Sektor auf, im Im-Sektor bleibt eine. Der Überschlag vor der Rechnung
hatte nur Automorphismen bedacht.

**σ_rel (H546b).** Für alle Paare der Klassen T, G, L bleibt σ_rel fest, für alle 16 Paare der Klasse E wechselt es; geprüft über |w| und über den
Drehsinn der Phasen, 0 Abweichungen. Auch die Tausche S lassen σ_rel fest. Für Klasse O ist σ_rel nach der Operation nicht definiert.

**u² sieht σ_rel nicht.** In E2 ist u_k² = c_Im,k² + |c_Re|² + 2 Re(c_Im,k)·c_Re,k·j. Die Abstände der Kopien von der Wand sind für beide
Orientierungen als Menge gleich (Wolfram exakt). Die Forderung u² = 0 wählt σ_rel also nicht.

**Kontrolle auf den Sedenionen (Schritt 5, Felder aus k691, Import 23 s).** |W| = |⟨V_Re, G V_Im⟩|: bei σ_rel = +1 unverändert 1,5; nach
gemeinsamer Anwendung von C oder J_B 1,5; nach einseitiger 0. Bei σ_rel = −1 umgekehrt (0, gemeinsam 0, einseitig 1,5). Das ist der Stand aus H434
und H461.

**Nebenfrage H546c: erfüllt.** Auf dem Kern mit (i, j, k) = (L8, C, J_B) ist d(θ) = exp(−θ·L8/2) = S(θ/3) (Rest 0), und
Ad_d(θ): C ↦ cos θ·C − sin θ·J_B. Die Umkehr θ ↦ −θ entsteht gleich gut durch G ↦ −G bei festem Umlaufsinn und durch ℓ ↦ −ℓ bei fester Hand;
der Kern trennt die zwei nicht. Als Konjugation leisten das C und J_B (C·d(θ)·C = d(−θ), ebenso J_B, auch auf ganz 𝕊). Beide sind auf den Feldern
gemeinsame Operationen (Klasse G). Auf ganz 𝕊 ist d(θ) kein einzelner Fluss S(t) (Kern S(θ/3), Richtungen anders gewichtet).

## Was das für OP4 heißt
- Auf der Seite der Sedenionen ist die Umkehr des Wand-Drehsinns eine gemeinsame Operation beider Sektoren (C oder J_B, gleichwertig die
  gemeinsame Hand von G gegen den Umlaufsinn). So gelesen ist H540 ein anderes Bit als σ_rel und liegt näher an S6 (gemeinsame Hand, Zeitrichtung).
- In der 2×2-Wandalgebra gibt es mit E2 und der Umkehr der Reihenfolge genau die einseitige Wirkung, die σ_rel umkehrt. So gelesen wären H540
  und „ein g“ ein Bit.
- Die zwei Lesarten widersprechen sich nicht in den Zahlen, sie benutzen verschiedene Wörterbücher. Der Bestand entscheidet nicht zwischen ihnen.
  k787 nennt die konjugierte Familie „entgegengesetzte Sektorfolge“; ob das die Umkehr der Reihenfolge (Anti-Automorphismus) oder die Umkehr des
  Drehsinns bei fester Reihenfolge (Automorphismus) meint, ist dort nicht festgelegt, weil beide dieselben Zahlen τ₀ ↦ −τ₀ geben.
- t ∈ ℤ₃ und φ sind vom Test nicht berührt. OP4 bleibt offen.

## Hergeleitet, gesetzt, nachträglich, nicht blind
| Aussage | Status |
|---|---|
| Klassen aller 96 Paare; einseitige Wirkung genau bei F3, F4 in den acht Einbettungen vom Typ (1, Spiegeleinheit) | hergeleitet (blind, exakt) |
| σ_rel wechselt genau bei Klasse E | hergeleitet (exakt) |
| u² sieht σ_rel nicht | hergeleitet; vorab erwartet (nicht blind) |
| d(θ) = S(θ/3) auf dem Kern; Umkehr durch C, J_B; Hand und Umlaufsinn nicht trennbar | hergeleitet (H546c) |
| Erwartung „nie einseitig“ | **falsch**, durch die Rechnung berichtigt |
| Einbettung E2 | gesetzt (H281, nicht festgelegt) |
| s ↦ −s als Umkehr der Reihenfolge (F3/F4) statt als Automorphismus (F1/F2) | gesetzt (benannte Lesart, neu) |
| Paarung s = +1 mit σ_rel = +1 | gesetzt (nicht geprüft) |
| Grund „Re-Amplitude links von j“ | nachträglich |

**Grenzen:** Liste der Umkehrungen F1 bis F5 vorab gewählt, andere Realisierungen nicht geprüft. Trefferdichte 25 %: Eine einseitige Wirkung ist
unter den geprüften Paaren nicht selten, der Treffer in E2 für sich kein Hinweis. Vorzeichenkonvention: Das Skript übernimmt k498 mit k = j·i
(dort i·j = −k); die Vorab-Notiz schrieb „ij = k“. Für die Klassen ohne Einfluss. In `k815b_out.txt` sind die u²-Zeilen aus der Bruchdarstellung
des Dienstes von Hand in Text übertragen. Ein erster Kontroll-Lauf brach an einem falsch angesetzten V0-Test ab ((ψ_φ)² statt (i + j)²); der Test
wurde berichtigt, Kriterien und Schranke blieben.

## Folgen
- **Seed-Liste:** Zahl gleich. Vermerk-Vorschlag bei B4: „H546: In der Einbettung E2 aus H281 kehrt die Umkehr der Faktor-Reihenfolge der
  Wandalgebra σ_rel um; als Automorphismus oder auf den Sedenionen (C, J_B) wirkt die Umkehr des Wand-Drehsinns gemeinsam. Gleichsetzung von H540
  mit ‚ein g‘ nur unter E2 und der Lesart ‚Umkehr der Reihenfolge‘, beides gesetzt.“ Die Datei `Seed_Liste.md` wird nicht geändert.
- Register v5.13.0 unverändert. OP4 offen. Noch nicht in einer Companion-Runde (nächste Runde v5-r79).
- **Möglicher Folgetest (nicht begonnen):** Legt k787/k788 fest, ob die konjugierte Familie die Reihenfolge umkehrt? Prüfbar an der
  Phasengeschichte U_s(f) für Teildurchgänge: Ein Anti-Automorphismus kehrt die Reihenfolge zweier Teildurchgänge um, ein Automorphismus nicht.
