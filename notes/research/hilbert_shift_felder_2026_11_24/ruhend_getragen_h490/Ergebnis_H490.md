# Ergebnis H490 · Die zwei getragenen Kern-Zustände sind das Gewicht-2-Paar aus H474; der Bezug der Zählung und die Wahl des Partners bleiben gesetzt

Datum 06.12.2026. Vorab `Vorab_H490.md` (Commit 1bcb38d, vor der Rechnung, unverändert). Rechnung `k721_ruhend_getragen_h490.py` →
`k721_out.txt` (Python, sympy exakt und numpy, 7 s), Gegenprobe `k721b_gegenprobe.wl` und `k721b_stueck_CD.wl` → `k721b_out.txt` (Wolfram,
exakt, über den Wolfram-Evaluator; alle gemeinsamen Aussagen gleich). Fundstellen zu K7 in `k721_k7_fundstellen.md`. Hypothese, Kriterium,
Vorwissen und Urteil: Fable. Rechnung, Gegenprobe und Fundstellen: Sonnet-Subagent.

## Urteil: trägt teilweise
K1, K2, K4 und K5 sind erfüllt. Der Partner in K3 ist nicht eindeutig, und nach K7 gibt der Bestand weder den ruhenden Zustand als Bezug
noch das Lesen der getragenen Zustände vor. Nach der Vorab-Regel ist das „trägt teilweise“. Exakt gilt: Die nach S6 zugelassene
Richtungs-Mode trägt genau den nach S6 zugelassenen Kern-Zustand und lässt den anderen ruhen; der Frame-Tausch J_B bildet dieses Tripel
auf das Tripel der anderen Frequenz ab. Die zwei getragenen Zustände sind w₀ und sein Konjugiertes, also das Paar aus H474.

## Befunde (n = 8 und n = 16)
| Teil | Befund | Status |
|---|---|---|
| K1 | J_B(N₊) = N₋, J_B(N₋) = N₊; J_B(1 − i e) = −i·(1 + i e), J_B(1 + i e) = i·(1 − i e); J_B² = 1. | erfüllt (nicht blind) |
| K2 | (J_B x)·(J_B v) = −i·J_B(x·v) und (J_B v)·(J_B x) = +i·J_B(v·x) für x in N₊ und jeden Kern-Vektor v, Rest 0 (n = 8 symbolisch, n = 16 festes x, je 200 Proben). J_B bildet „ruhend unter x“ auf „ruhend unter J_B x“ ab und „getragen“ auf „getragen“; jeder Kern-Eigenzustand wechselt dabei die Rolle (1 + i e ruht unter N₊ und wird unter N₋ getragen). | erfüllt (blind) |
| K3 | N₊ und N₋ vertauschen, mit dem Produkt verträglich und rollentreu sind unter den ℂ-linearen Abbildungen J_B, X = R(e)·C und C (dazu J_L antilinear). κ und κ·J_B vertauschen die Rollen innerhalb einer Mode und sind nur mit vertauschter Faktorfolge verträglich. | Partner nicht eindeutig (Grenze) |
| K4 | Für beide Vorzeichen von c: Die zugelassene Mode trägt den zugelassenen Kern-Zustand (|x·v|/|v| = √2) und lässt den nicht zugelassenen ruhen. Die nicht zugelassenen Moden lassen den zugelassenen Zustand ruhen. | erfüllt (blind) |
| K5 | (i) nur S6, eine Reihe: Summe ½; schließend erst q = ½, η = artanh ⅓ = 0,3466, außerhalb. (ii) S6 und Partner, zwei Reihen: Summe 1, η = ½ ln 3 = 0,5493061, im Fenster. (iii) ruhend und getragen mit 1 und 3^{−k}: divergiert. (iv) Register 0,5494056, im Fenster. | erfüllt |
| K6 | Ladungen der k-ten Potenzen: ruhend 3k/2, getragenes Bild k/2 (Beträge); J_B(w₀^k) = i^k·conj(w₀)^k wie in H474. | Kontrolle bestanden |
| K7 | Der Bestand zählt die zwei Zustände m = ±j mit gleichem Gewicht ab k ≥ 1 (r67.P, C1, gesetzt); die Normierung ist Postulat. Eine Stelle, die das Gewicht je Mitglied gegen einen ruhenden Bezug misst, gibt es nur in H487 bis H489. | nicht erfüllt |

## Was das heißt
1. **Ein Bild für Gewicht 2, S6 und die Einbahn.** Je Frequenzvorzeichen gibt es eine Reihe: Einbahn-Moden, ein ruhender Kern-Zustand als
   Bezug, ein getragener Kern-Zustand mit dem Gewicht 3^{−k}. S6 lässt eine Reihe zu, der Frame-Tausch (S1) gibt die zweite. Die zwei
   getragenen Zustände sind die zwei Kern-Moden aus H474 (m = ±j). „Gewicht 2“ heißt dann „zwei Reihen“.
2. **Der getragene Zustand ist der zugelassene.** Die in H489 nachträglich bemerkte Vorzeichenfrage löst sich so: Die zugelassene Mode
   lässt den nicht zugelassenen Kern-Zustand ruhen und trägt den zugelassenen. Gezählt wird, was durch die Wand geht.
3. **Ohne den Partner schließt die Zählung nicht.** Mit S6 allein gibt der Faktor 1/3 die Summe ½. Die Summe 1 braucht beide Reihen; das
   ist dieselbe Aussage wie in H487 („Summe = 1“ ⇔ „Gewicht 2“), jetzt mit der Lesart „S6 und S1 zusammen“.
4. **Was offen bleibt.** Den Frequenzwechsel leisten auch X = R(e)·C und C; dass es der Frame-Tausch J_B ist, kommt aus S1 und nicht aus
   der Rechnung. Der ruhende Zustand als Bezug mit Gewicht 1 und das Lesen der getragenen Zustände stehen nicht im Bestand.

## Hergeleitet / gesetzt / nur umbenannt / nachträglich
- Hergeleitet (exakt): J_B vertauscht N₊ und N₋ und ist mit dem Produkt bis auf ∓i verträglich; Tripel (Mode, ruhend, getragen) der
  einen Frequenz ist das J_B-Bild des anderen; die zugelassene Mode trägt den zugelassenen Kern-Zustand; Summen ½, 1, divergent.
- Gesetzt: der ruhende Zustand als Bezug und das Zählen der getragenen Zustände; die Wahl von J_B unter den drei Abbildungen; S6 für
  Wand-Erzeuger (H489); Normierung (H487); β = Tiefe (H276).
- Nur umbenannt: „Gewicht 2“ als „zwei Reihen, eine je Frequenzvorzeichen“.
- Nachträglich: die Faktoren ∓i je nach Faktorfolge; dass κ und κ·J_B die Rollen innerhalb einer Mode vertauschen.

## Seed-Liste
Zahl der Einträge **gleich** (6 Zahlen, 1 Bit, 8 Setzungen). Kein Eintrag folgt aus den übrigen. Vermerk bei S2: In der Kette H485 bis
H490 liest sich S2 als „S6 und S1 an einer Einbahn-Wand, gezählt wird der getragene Zustand gegen den ruhenden, Summe 1“; eigene
Setzungen darin sind der Bezug, die Normierung und β = Tiefe. Das Register bleibt bei S2 mit Casimir-Fläche.

## Grenzen
Nur 𝕆 und 𝕊 über ℂ. K3 und K6 für n = 16 und die Zufallsproben stehen nur in Python; Wolfram prüfte K2 für n = 16 an einem festen x. Die
Wolfram-Gegenprobe lief im Evaluator in sechs getrennten Läufen über zwei Dateien; die Ausgabe ist aus den Rückgabetexten übertragen. Ein
erster Wolfram-Lauf war unbrauchbar (geschütztes Symbol `Re` als Variablenname, leere Nullräume) und gilt nicht; berichtigt und neu
gerechnet. Im Python-Skript war die Beschriftung zu J_B² zuerst falsch (−1 statt +1) und ist berichtigt. K7 ist eine Textprüfung mit 12
Fundstellen.

## Mögliche nächste Frage (nicht gerechnet)
Die Kette H485 bis H490 gibt ½ ln 3, das Register rechnet mit der Casimir-Fläche und 0,5494056. Beide liegen im Fenster von m_W. Zu prüfen
wäre, welche Messgröße außer m_W die beiden trennt und wie genau sie gemessen sein müsste.
