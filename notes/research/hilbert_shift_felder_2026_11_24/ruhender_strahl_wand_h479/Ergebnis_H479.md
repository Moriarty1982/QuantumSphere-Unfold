# Ergebnis H479 · An der Wand zu M ruht genau der 45°-Strahl, aber nur in der Spiegel-Lesart

Datum 05.12.2026. Vorab `Vorab_H479.md` (Commit 3bf8672, vor der Rechnung, unverändert). Rechnung `k709_ruhender_strahl_h479.py` → `k709_out.txt`
(Python, numerisch), Gegenprobe `k709b_gegenprobe.wl` → `k709b_out.txt` (Wolfram, exakt, über den Wolfram-Evaluator ausgeführt; alle gemeinsamen
Aussagen gleich). Hypothese, Kriterium, Vorwissen und Urteil: Fable. Rechnung und Gegenprobe: Sonnet-Subagent.

## Urteil: trägt teilweise
K1, K2 und K4 sind erfüllt. In K3 ruht der Koide-Strahl unter der Spiegel-Lesart D1 (e₈ ↦ j), unter dem G-verträglichen Wörterbuch DW ruht
kein reeller Kern-Strahl. Die Kopplung von Z2 und u² = 0 gilt also exakt, hängt aber an einer Lesart.

## Befunde
| Teil | Befund | Status |
|---|---|---|
| K1 | det L_u = A²B². Der Wand-Erzeuger u = A n₊ + B n₋ hat genau dann ruhende Zustände, wenn AB = 0. Für B = 0 ruht span{e₋, n₊}, für A = 0 span{e₊, n₋}. | erfüllt (nicht blind) |
| K2 | L_u(x + y j) = 0 mit u = a i + b j + c k hat nur die Lösungen b = 0, c = ±a, y = ±x. Die einzigen Erzeuger mit einem ruhenden Strahl in der Kern-Ebene (1, j) sind ℝn₊ und ℝn₋, die ruhenden Strahlen sind e₋ (135°) und e₊ (45°). Kein Null-Element mit j-Anteil hat einen ruhenden Strahl in dieser Ebene, obwohl jedes Null-Element einen zweidimensionalen Ruheraum in der Algebra hat. | erfüllt (blind) |
| K3 D1 | Spiegel-Lesart (1 ↦ 1, e₈ ↦ j): v± ↦ √2·e±, Seitengewichte 1 : 0. Ruhende Winkel genau 45° und 135°. | Koide-Strahl ruht |
| K3 D2 | Homomorphismus (e₈ ↦ i): kein Kern-Strahl ruht (exakt). Seitengewichte ½ : ½. | keiner |
| K3 D3 | e₈ ↦ k (der zweite Spiegel): ruhende Winkel wieder 45° und 135°, mit den Null-Erzeugern i ± j. | Koide-Strahl ruht |
| K3 DW | G-verträglich (1 ∓ i·e₈ ↦ 2e±, also D1 mit komplexer Einheit am j-Anteil): Bild von v_κ ist e^{iκ}e₊ + e^{−iκ}e₋, Seitengewichte ½ : ½ für jeden reellen Winkel. Kein reeller Kern-Strahl ruht, auch nicht mit komplexen Null-Erzeugern. Es ruhen nur die komplexen Eigenvektoren 1 ∓ i·e₈ von G selbst. | keiner |
| K3 gesamt | Kein Wörterbuch gibt einen ruhenden reellen Strahl bei einem anderen Winkel als 45°/135°. | blind |
| K4 | Drei Wände, alle vier Muster mit äußerem Spiegel X: Spektrum von G_X wie in H278. Der Eigenraum −½ (Dimension 3, alle Elemente null) annulliert genau e₋, der Eigenraum +½ genau e₊. Umgekehrt ist {u ohne 1-Anteil : L_u e₋ = 0} genau der Eigenraum −½, entsprechend für e₊. | erfüllt (blind) |
| K5 | K(45°) = ⅔ exakt; ½ ln 3 = artanh ½ = 0,549306. Keine neue Zahl. | nicht blind |

## Was das heißt
1. **Ein Satz statt zwei, in der Spiegel-Lesart.** Liest man die Wand zu M wie in H276 als Spiegelwand mit der Kern-Ebene (1, j), dann gilt
   exakt: „Der Kern-Zustand ruht an der Wand“ (W′) ⇔ „der Zustand liegt bei 45° bzw. 135°“ (Z2) und „die Wand ist eine Einbahn“ (u² = 0), und
   die Einbahn zeigt von der anderen Seite weg (ruht e₊, ist u ∝ n₋; ruht e₋, ist u ∝ n₊). Umgekehrt legen Z2 und u² = 0 zusammen W′ nur bis
   auf diese Zuordnung fest (zwei von vier Kombinationen ruhen). Die Aussage gilt auch bei drei Wänden.
2. **Der Koide-Strahl ist dort eine reine Seite.** Unter D1 sind die Strahlen 45° und 135° genau die zwei Seiten e± der Wand, also die
   Eigenrichtungen von G_j (∓3/2). „Kern bei 45°“ heißt in dieser Lesart: Der Zustand steht ganz auf einer Seite der Wand.
3. **Die Lesart ist der Preis.** Das Wörterbuch, das mit G verträglich ist (Kern-Ladung ∓3/2 wird Seiten-Wert ∓3/2, H278; der Faktor i ist
   t = it aus H317), legt jeden reellen Kern-Strahl zu gleichen Teilen auf beide Seiten. Dort ruhen nur die komplexen Eigenvektoren von G, und
   der Koide-Strahl ist nicht ausgezeichnet. D1 und DW unterscheiden sich genau um die Viertelphase am e₈-Anteil. Die Kopplung ist damit
   gleichwertig mit der Wahl „die Wand liest e₈ reell als Spiegel“ (gesetzt in H276) statt „mit der Viertelphase“.
4. **Bezug zu H277.** Dort verlangte die Frame-Gleichberechtigung, als Tausch der Seiten gelesen, |A| = |B|. Das passt zu DW (Koide-Strahl auf
   beiden Seiten gleich). W′ gehört zu D1. Beide zugleich gehen nicht.

## Hergeleitet / gesetzt / nur umbenannt
- Hergeleitet (exakt, blind): ruhende Strahlen der Kern-Ebene der Wand nur bei ±45° und nur für Einbahn-Erzeuger (K2, K4); kein ruhender
  reeller Strahl bei einem anderen Winkel in irgendeinem der Wörterbücher; unter DW ruht keiner.
- Gesetzt: W′ selbst; die Spiegel-Lesart D1 (H276); die Wahl der Seite.
- Nur umbenannt: Z2 und u² = 0 zusammen als W′ (unter D1).

## Seed-Liste
Zahl der Einträge **gleich** (6 Zahlen, 1 Bit, 8 Setzungen). u² = 0 ist kein Eintrag; das Register nutzt weiter die Zählregel S2, und nach H372
gehen (k+1)² und u² = 0 nicht an derselben Wand. Vermerk bei Z2: unter der Spiegel-Lesart gleichwertig mit „der Kern-Zustand ist eine reine
Seite der Wand zu M“; zusammen mit u² = 0 ist das W′. Würde die Alternativlesart β = ½ ln 3 das Zählpostulat ersetzen (Entscheidung des Autors,
hier nicht vorgeschlagen), stünden für Z1 und Z2 dann W′, die Spiegel-Lesart und die Eingabe ½ (H288); das wäre keine kleinere Zahl.

## Grenzen
Die Wand-Algebra ist die aus H276–H278 (Wandprodukt mit Vorzeichen je Wand), nicht der Kernblock der Sedenionen. K4 nur für die vier Muster aus
H278. In `k709b_out.txt` sind die Blöcke für drei der vier Drei-Wand-Muster von Hand zusammengefasst (der Kernel gab sie vollständig zurück,
gleich gebaut wie das erste Muster); die Python-Ausgabe enthält alle vier vollständig. Ob W′ aus dem Bestand folgt, ist nicht geprüft.
Mögliche nächste Frage (nicht gerechnet): Zeichnet der Bestand zwischen D1 und DW eines aus, etwa über die Zeitumkehr C, die e₈ ↦ −e₈ und
damit die zwei Seiten tauscht?
