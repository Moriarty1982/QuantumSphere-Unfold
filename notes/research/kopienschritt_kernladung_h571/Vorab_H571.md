# Vorab H571 (k844): Gibt der Bestand den „Kopienschritt mit L8 allein“ her?

11.12.2026, vor der Rechnung. Auftrag des Autors („weiter“ nach Erkundung k842). Hypothese, Kriterium und Urteil: Fable 5.2.
Nummern H571/k844 nach Prüfung gegen `origin/main` (ae3ba9c7) und die offenen Zweige (k843 und v5-r83/r84 sind vergeben).

## Hypothese
k842 brauchte für die Deckung von Wort-Kreis und Feld-Kreis in der Lage (N) zwei Zutaten: eine gemeinsame Kernphase 3δ und einen
Kopienschritt, der mit −L8/2 statt mit G geführt wird. H571 behauptet: Der zweite Teil ist keine neue Setzung, sondern im Bestand festgelegt.
Genauer, in der Familie der Schritte T(a, b) = e^{a·L8 + b·R8} (alle vertauschen mit G):
(a) T wirkt auf den Richtungen als Phase a − b und im Kern als Drehung a + b. Mit der „Kernladung“ c = (a + b)/(a − b) schließt ein
    Kopienschritt (Feldphase 120°) Wörter und Felder der Lage (N) genau dann zugleich, wenn c·120° ≡ ±60° (mod 180°), für ganzes c also
    genau bei c ≢ 0 (mod 3). Es ist c(G) = 3, c(ψ) = 0, c(L8 allein) = 1, c(R8 allein) = −1.
(b) Der Bestand nennt einen Kopienschritt mit c ≢ 0 (mod 3), oder die von den Bestands-Operatoren erzeugte Gruppe enthält einen.
(c) In der Lage (G) decken sich die Kreise ohne 60°-Schritt: mit dem G-Transport und Biegungen nur aus {0, ±3δ, ±6δ} schließen alle
    Kernwörter und alle drei Felder zugleich. Dann wäre die Wahl des Kopienschritts an das Lage-Bit gebunden und keine eigene Setzung.

## Vorwissen geprüft
- k841, k842 (`kompensator_beine_k841/`, `kompensator_beine_biegen_k842/`): Kernblock, t_k = 2δ + 270° − 240°k, s_k = 3δ − 60°k.
- H291 (`vierer_summen_h291/`): sichtbar sind die Phasen modulo π als 2(α_a − α_b) (Ladung 0) und die Gesamtladung mod 6; φ nur in Ladung 3/6.
  H295 Z. 31: die Winkel 60°, 120° der (N)-Kernwörter sind 2(α_a − α_b). Die Marken sind also schon als Ladung-0-Größen bekannt.
- H391, H392 (`restgruppe_kopien_h391/`, `kernblock_z2_h392/`): U_{2π/3} = −ψ; im Kern wirkt die Kopien-ℤ₃ nur als ±1, Kern-Gruppe D4.
  Daraus folgt die Erwartung zu (b): nicht erfüllt (D4 enthält keine Drehung um 60°). Teil (b) ist damit **nicht blind**.
- H390 (`kanal_symmetrie_h390/`): einseitige Kanäle e^{αL8}, e^{αR8} brechen jede stetige Kandidaten-Symmetrie; der Bestand nennt keine Regel.
- H288, H295: G = −L8(½ + J); L8 = 2G = −R8 auf den Richtungen. H290: Produktformel in ℂ ⊕ ℂ⁷. H566: eine passende Trägheit müsste
  Kern und Richtungen mit gleicher Phase drehen (offene Spur; R8 allein tut das, wird hier nur vermerkt).
- H298, H416, H570: der Abschluss der Kernwörter wählt (G), gegen die Daten. Teil (c) prüft das für die Beine aus k842 neu.
- Automorphismen von 𝕊 lassen den Kern bis aufs Vorzeichen fest (H300: ψ, g, τ). Ein Schritt mit Kern-Drehung 60° ist kein Automorphismus.

## Frames und Werkzeuge
Reelle Matrizen auf 𝕊 = ℝ¹⁶ (Konstruktion wie k840–k842), frame-unabhängig; J_B ist der Frame-Tausch M ↔ T (Konvention F), kein Vergleich
über Frames, keine Lehrbuchformel. Python k844 (Hauptrechnung), Wolfram exakt k844b (Gegenprobe zu a). Qiskit nicht nötig.

## Teile
- **A (nicht blind, exakt):** Wirkung von T(a, b) auf Richtungen und Kern; Ladungen von G, ψ, L8, R8; Abschluss 414/414 und 3/3 für
  c ∈ {−3, …, 6} und c = ½, am Baum und am gemessenen δ, mit gemeinsamer Biegung 3δ. Erwartung: zu genau bei c ≢ 0 (mod 3) bzw. c = ½.
- **B (nicht blind nach H392):** Liste 𝓑 = {ψ, g, τ = ψg, e^{(2π/3)G}, C16, J_B, X, J_L, L8, R8}; alle Produkte bis Länge 3. Gezählt wird,
  wie viele die drei Felder der Lage (N) zyklisch vertauschen (bis aufs Vorzeichen) und dabei den Kernstrahl um ±60° (mod 180°) drehen.
  Dazu Textsuche im Bestand nach einem einseitigen Kopienschritt (Begriffe: einseitig, L(e₈) allein, Linksmultiplikation, sechste Einheitswurzel).
- **C (blind):** Lage (G), Felder (e1, e2, e1e2): Stellungen t_k der Feld-Beine, ihre Kernstrahlen, Zahl der geschlossenen Kernwörter
  (Grad 2–6) ohne Biegung, und die kleinste Menge von Biegungen, die alle Wörter und Felder schließt.

## Kriterium und Urteil (vorab)
- (a) erfüllt, wenn die Abschlusszahlen für alle geprüften c der Regel folgen (Rest exakt 0 in Wolfram).
- (b) erfüllt, wenn mindestens ein Produkt aus 𝓑 beide Bedingungen erfüllt oder eine Bestandsstelle den einseitigen Schritt als Kopienschritt nennt.
- (c) erfüllt, wenn in (G) alle Wörter und Felder mit Biegungen nur aus {0, ±3δ, ±6δ} (mod 180°) schließen, am Baum und am gemessenen δ.
- **trägt:** (a) und (b). **trägt teilweise:** (a) und (c), (b) nicht. **nur umbenannt:** nur (a). **widerlegt:** (a) nicht erfüllt.

## Seed-Liste
Stand 6 Zahlen, 1 Bit, 8 Setzungen. Der Test kann keinen Eintrag direkt senken. Er entscheidet, ob die Deckung aus k842 eine Zutat weniger
braucht (dann bliebe nur die Kernphase 3δ, die an Z2 hängt). Erwartung: Zahl gleich.
