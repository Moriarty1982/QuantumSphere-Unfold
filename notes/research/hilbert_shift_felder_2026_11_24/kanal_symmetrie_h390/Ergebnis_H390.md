# H390 · Wählt eine Symmetrie der Feldwirkung den Kanal des Kompensator-Felds 𝓗_C in der Klein-Gruppe {J_B, X, J_L}? Ergebnis

03.12.2026. Vorab `Vorab_H390.md` (a9b885c). Katalog `k618_katalog.md`, Hauptrechnung k618 (Python, `k618_test_h390.py` → `k618_out.txt`), Gegenprobe
k618b (Wolfram exakt, über den Wolfram-Evaluator in drei Teilen, `k618b_out.txt`). Katalog und Rechnung von einem kleinen Modell, Hypothese, Kriterium und
Urteil vom starken Modell. Python und Wolfram stimmen überein.

**Urteil: widerlegt** (nach Vorab-Kriterium). Der Bestand nennt für die Feldwirkung S keine Symmetrie, die einseitige Kanäle (J_B, X) von dem zweiseitigen
Kanal (J_L) trennt, und keine Transformationsregel für 𝓗_C. Die einzige ausdrücklich bewiesene Invarianz (`thm:gauge-invariance`, f ↦ Jf, diskret,
antiunitär, für die Dichte 𝓛 und ohne 𝓗_C) lassen alle Kanäle gleich zu. Die Rechnung zeigt aber eine scharfe Bedingung: **Jeder einseitige Kanal
bricht jede stetige Kandidaten-Symmetrie** (Fluss e^{tG}, Phasen e^{αL8}, e^{αR8}), der zweiseitige ist unter allen invariant. Seed-Liste: **gleich**.

## B1 · Katalog (blind)
- `thm:variational-form` (`v470/10_sphaera_and_physics.tex:2200`) nennt keine Symmetrie; Bemerkung Z. 2230 beansprucht weder Einstein-Gleichungen noch
  SM-Lagrangian. Kein Noether-Satz, keine Zeitverschiebung oder globale Phase als Symmetrie von S.
- `thm:gauge-invariance` (Z. 1654): f ↦ Jf (J antiunitär, J² = 1) für 𝓛 = 𝓛_kin − 𝓛_HC − 𝓛_frame; diskret, 𝓗_C als Matrixfeld kommt nicht vor.
- 𝒟_μ = ∂_μ + i𝒜_μ + κ𝓗_C n_μ + η(1 − P̂)n_μ (Z. 2058) heißt „covariant“, ohne Transformationsregel für 𝒜, Ψ oder 𝓗_C.
- Globale Phase e^{iθ}: „global phase, the same on all charge sectors“ (Z. 536, v490:4908), Invarianz der Wirkung nicht behauptet. r63.3/r63.5
  (v4100:8295, 8321): Flachheit der Kernphase hängt an einer *angenommenen* geeichten U(1).
- Zeit: C G C = −G („G covariant under time reversal“, v5-layers:1316); Feldregel „singles out no time reversal“ (v5-layers:2838).
- Transformation von 𝓗_C: nicht angegeben (Kovarianz unter gemeinsamer Konjugation von 𝓜₁₆ und P̂ folgt aus der Form, steht aber nicht im Text).

## B2 · Rechnung (blind; 𝕊 und Kern gleich)
| Kanal | e^{tG} | e^{αL8} | e^{αR8} | C | J_B, X, J_L |
|---|---|---|---|---|---|
| J_B, X, ½(1 + J_B), ½(1 + X) | gebrochen (M ↦ M e^{2tG} usw.) | gebrochen | gebrochen | kovariant (J ↦ −J) | invariant |
| J_L, ½(1 + J_L) | invariant | invariant | invariant | invariant | invariant |
- J_B und X antikommutieren mit G, L8, R8; J_L kommutiert mit allen. Kein Erzeuger a·L8 + b·R8 (G liegt darin) lässt J_B fest.
- Kern: e^{tG} dreht um −3t/2, e^{αL8} und e^{αR8} um +α. Entlang des Flusses ab 45°: ⟨z, J_B z⟩ = cos 3t; die J_B-Quartik ist nur bei t = kπ/3
  invariant (diskrete Untergruppe), ⟨J_L⟩ = 1 konstant.

## C · Zusammenführung
Welcher Kanal erlaubt ist, hängt allein an einer Zusatzannahme, die der Bestand nicht trifft:
- **Ist S unter dem Fluss e^{tG} (oder der Phase e^{αL8}) invariant und 𝓗_C nicht mittransformiert**, ist nur J_L erlaubt: flach, der Kompensator
  scheidet als Quelle von Z2 aus.
- **Transformiert 𝓗_C mit**, bleibt ein einseitiger Kanal erlaubt; die Lage bei 45° ist dann eine spontane Wahl auf einer Bahn (Goldstone-artig), nicht fest.
- **Bricht S die stetige Symmetrie ausdrücklich** bis auf die diskrete Untergruppe t = kπ/3, ist der einseitige Kanal erlaubt und 45° ein festes Minimum.
Damit ist Z2 über den Kompensator gleichwertig mit „die Kernphase hat keine stetige Symmetrie, nur die diskrete Restgruppe der Ordnung 6 des Flusses“.

## Hergeleitet / gesetzt / nachträglich
| Aussage | Status |
|---|---|
| Bestand nennt keine trennende Symmetrie von S, keine Transformationsregel von 𝓗_C | hergeleitet (Katalog, blind) |
| Einseitige Kanäle brechen jede stetige Kandidaten-Symmetrie, J_L ist unter allen invariant | hergeleitet (exakt, blind) |
| J_B-Quartik nur unter t = kπ/3 des Flusses invariant | hergeleitet (exakt) |
| Z2 via Kompensator ⇔ Kernphase ohne stetige Symmetrie (Rest der Ordnung 6) | Umformulierung, nachträglich |
| Nähe zu den Kopien bei kπ/3 (H237/H290) | nachträglich bemerkt, nicht geprüft |

## Bilanz H386–H390 (zur offenen Voraussetzung „Vorzeichen β / Kanal“)
H386: Z2 = S1 + Vorzeichen β. H387: β ⇔ Kompensator-Kanal J_B (+ λ_H > 0, α₀ > g). H388: Bestand benutzt zwei Kompensatoren, entscheidet nicht. H389: beide
gehören zu einer Klein-Gruppe, gleich nur am Koide-Punkt. H390: der Kanal ist eine Symmetrie-Frage (stetige Phase gebrochen oder nicht), die der Bestand
nicht stellt. Die offene Wahl ist ein Bit geblieben und fünfmal umbenannt worden; der Wert ⅔ ist seit H386 nicht mehr angepasst. Das Ziel K = ⅔ ist
gemessen, nicht gesetzt.

## Folgen
- **Seed-Liste:** Zahl gleich. Z2-Zeile: „über den Kompensator ⇔ Kernphase ohne stetige Symmetrie (nur Restgruppe t = kπ/3 des Flusses); Bestand nennt keine
  Symmetrie von S (H390)“.
- **Weggabel bei Marc:** (a) Strang Z2 anhalten, H382–H390 als Runde v5-r10 einbauen (Empfehlung); (b) prüfen, ob die Restgruppe kπ/3 mit den Kopien
  (H237, ℤ₃/ℤ₆) zusammenfällt; (c) zurück zu OP5.
