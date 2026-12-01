# Ergebnis H291 (k508): Messbar ist, was die 24 diagonalen Automorphismen fest lassen. Vierer-Summen tragen den Baum, nicht den Versatz φ

Stand 29.11.2026. Vorab-Notiz: `Vorab_H291_Vierer_Summen.md` (Commit d7c2cd8, vor der Rechnung). Anlass: Weggabel 3 aus H290, vom Autor
gewählt. Bezug: OP3, OP4. **Erkundung mit festen Fragen.**
- Nicht blind: A1 bis A4, B1 bis B3.
- Blind laut Vorab: A5, A6, B4, B5. **Einschränkung zu A6:** Beim Aufsetzen des Skripts, nach der Vorab-Notiz und vor dem ersten Lauf,
  zeigte sich auf Papier, dass A6 nicht gelten kann. Der Lauf hat das bestätigt. A6 war damit beim Rechnen nicht mehr blind.
- Nachträglich (Skript `k508c`): die richtige Regel für alle 127 Teilmengen, die Beispielwörter, die Brannen-Belegung auf einem Tripel,
  das keine Gerade ist.

## Urteil
**Widerlegt** nach der vorab festgelegten Regel: A6 fällt. Die Vermutung „Tripel und Vierer sind alles“ ist falsch.
- An ihre Stelle tritt ein vollständiger Satz (nachträglich, exakt): Messbar ist genau, was unter den 24 diagonalen Automorphismen von 𝕊
  unverändert bleibt, sobald drei Felder nicht auf einer Geraden liegen.
- K2 ist erfüllt, K3 nicht: Vierer-Summen sind vom Versatz φ unabhängig und geben am Registerpunkt nur Baumzahlen.
- φ bleibt Messzahl. Register unverändert. OP3 und OP4 bleiben offen.

## Befund

Felder w_a = u_{α_a}(e_a) entlang der sieben Einheiten von Im 𝕆. Jedes Wort ist ein Monom ± e^{i m·α} mal Kernzahl oder Richtung (folgt
aus der Produktformel von H290; geprüft an 2000 Zufallswörtern bis Grad 8, Abweichung 5·10⁻¹⁵). „Sichtbar“ heißt: m erscheint im Kern.
Geraden sind die sieben Quaternion-Tripel {a, b, a ⊕ b}.

**A Das Gitter.**
- A1 (nicht blind): Alle sichtbaren m liegen im Gitter Λ der sieben Geraden-Summen α_a + α_b + α_c.
- A2 (nicht blind): Eine Vierer-Summe ist die Differenz zweier Geraden-Summen durch einen gemeinsamen Punkt. Die gemeinsame Richtung
  fällt heraus. Es gibt 21: sieben Vierer-Mengen (die Komplemente der Geraden) mal drei Paarungen, eine je Punkt der Komplement-Geraden.
  Beispiel {4, 5, 6, 7}: α₄ + α₅ − α₆ − α₇ (Austausch von e₁), α₄ − α₅ + α₆ − α₇ (e₂), α₄ − α₅ − α₆ + α₇ (e₃).
- A3 (nicht blind): Unter der gemeinsamen Drehung aller Phasen haben Tripel die Ladung 3, Vierer die Ladung 0. Die Vierer erzeugen
  genau den Teil von Λ mit Ladung 0.
- A4 (nicht blind, geprüft): Es gibt genau 24 Umeichungen α_a → α_a + ψ_a, die alle Geraden-Summen fest lassen. Alle 24 sind
  Automorphismen von 𝕊 (Wolfram exakt). Die Gruppe ist ℤ₃ × (ℤ₂)³: die gemeinsame Phase 2π/3 (das ℤ₃ der Kopien, H241) und die
  Vorzeichenwechsel auf den Vierer-Mengen. Gegenproben: Phase π auf einem Feld und Phase π/3 auf allen sind keine Automorphismen.
- A5 (**blind, bestätigt**): ℤ⁷/Λ hat die Elementarteiler 1, 1, 1, 1, 2, 2, 6, Ordnung 24. Für die Vierer allein: (Σm = 0)/Λ₀ = (ℤ₂)³.
- Nachträglich: Λ = {m : m mod 2 liegt im Code der Geraden (16 Wörter, Gewichte 0, 3, 4, 7), Σm ≡ 0 mod 3}.

**A6 Vollständigkeit je Teilmenge (blind laut Vorab; fällt).** Sichtbares Gitter K_S, exakt über alle Grade (Nebenklassen-Rechnung),
bestätigt durch Aufzählung bis Grad 5 bis 8:

| Teilmenge S | sichtbar (Basis) | sieht vom Kopien-Kreis | wie vermutet? |
|---|---|---|---|
| 1 Feld; 2 Felder | nichts | nichts | ja |
| 3 auf einer Geraden {1,2,3} | α₁ + α₂ + α₃ | ℤ₃ | ja |
| **3 nicht auf einer Geraden {1,2,4}** | 2(α₁ − α₂), 2(α₁ − α₄), 2(α₁ + α₂ + α₄); ab Grad 6 | ℤ₆ | **nein** (vermutet: nichts) |
| 4 = Komplement einer Geraden {1,2,4,7} | die drei Vierer (Grad 4), dazu 2(α_a − α_b) und Sechser (Grad 6) | ℤ₆ | **nein** |
| 4 mit einer Geraden {1,2,3,4} | Tripel, dazu z. B. α₁ − α₂ − α₃ − 2α₄ (Grad 5) | ℤ₃ | **nein** |
| 5 Felder | Rang 5, z. B. α₁ − 2α₂ − α₄ − α₅ (Grad 5) | ℤ₃ | **nein** |
| 6 Felder; 7 Felder | Geraden und Vierer erzeugen alles | ℤ₃ | ja |

**Die richtige Regel (nachträglich, exakt für alle 127 Teilmengen):**
- Enthält S drei Punkte, die nicht auf einer Geraden liegen (99 Teilmengen), dann ist K_S = Λ ∩ ℤ^S. Sichtbar ist dann **alles**, was die
  24 Automorphismen fest lassen und nur die vorhandenen Felder enthält.
- Liegt S auf einer Geraden (28 Teilmengen), dann ist nur die Tripel-Summe sichtbar (bei ein oder zwei Feldern nichts), obwohl Λ ∩ ℤ^S
  größer ist.
- Für ein Tripel, das keine Gerade ist, heißt das: Sichtbar sind die Phasen modulo π (als 2(α_a − α_b)) und die Gesamtladung modulo 6.
  Wörter (Wolfram symbolisch): w₁(w₄(w₂(w₁(w₂w₄)))) hat den Kern −cos 2(α₁ − α₂) + sin 2(α₁ − α₂)·e₈; w₁(w₂((w₁w₄)(w₂w₄))) hat den Kern
  cos 2(α₁ + α₂ + α₄) − sin 2(α₁ + α₂ + α₄)·e₈.
- Zwei Felder allein zeigen nichts; das dritte, nicht kollineare Feld wirkt als Vermittler, dessen eigene Phase herausfällt.

**B Die Mischung.** Generation k eines Sektors trägt θ_k = −δ + 2πk/3 (H242); δ_Im = π/12 − φ, δ_Re = π/6 − φ (H245).
- B1 (nicht blind): Ein Sektor auf einer Geraden zeigt nur Vielfache von 3δ (H265 T4). Kein Vierer.
- B4 (**blind, bestätigt**): Zwei Sektoren, echtes Produkt, Fourier-Zerlegung in (δ_Im, δ_Re).
  - Dieselbe Gerade (6 Zuordnungen, Grad bis 3): Moden (m_Im, m_Re) = (3, 0), (0, 3), (2, 1), (1, 2), (1, −1).
  - Zwei Geraden mit einem gemeinsamen Punkt (36 Zuordnungen, Grad bis 4): dieselben und (2, −2).
  - Ladungen nur 0 oder 3. Die Modenmenge hängt nicht davon ab, welche Generation auf welchem Punkt sitzt.
- B2/B5 (nicht blind, bestätigt): Am Registerpunkt ist die Phase des Kernanteils jedes Worts eine Baumzahl plus j·φ mit j ∈ {−3, 0, 3}.
  Die Baumzahl ist immer ein Vielfaches von π/12. Wörter mit Ladung 0 haben j = 0.
  **Vierer-Summen können φ nicht festlegen, und sie geben keinen Wert, den die Bäume nicht schon geben.**
- B3 (nicht blind, bestätigt): Der gemeinsame Versatz ist genau eine Phase e^{iφ} auf ganz ℂ⁷ bei festem Kern, angewandt auf die
  Baumfelder beider Sektoren. Diese Phase ist kein Automorphismus; ihr Leck nach H238 ist 42 sin² 3φ = 0,589.
  - Tripel-Summen am Registerpunkt: 3δ_Im = π/4 − 3φ = 38,20°, 3δ_Re = π/2 − 3φ = 83,20°.
  - Vierer zwischen den Sektoren: 3(δ_Re − δ_Im) = 45° ohne φ.
- Nachträglich: Auf einem Tripel, das keine Gerade ist, zeigt die Brannen-Belegung nur 6δ (ab Grad 6), nicht 3δ. An den Bäumen ist
  6δ = 90° (Im) und 180° (Re); auf einer Geraden 3δ = 45° und 90°.

## Was das für die Mischung heißt
- **Vierer tragen den Baum und die Bindung der Sektoren.** Alles, was Ladung 0 hat, ist gegen den gemeinsamen Versatz blind. Die Setzung
  „gemeinsamer Versatz“ (H273) lässt sich jetzt so sagen: Alle Summen mit Ladung 0 zwischen den Sektoren bleiben auf ihrem Baumwert,
  oder gleichwertig: Der Versatz ist eine einzige Phase von ℂ⁷ gegen den Kern. Das ist eine Umformulierung, keine Begründung.
- **φ steht nur in Summen mit Ladung 3 oder 6**, als 3φ oder 6φ. Das ist der Schlussrest aus H242 und das Leck aus H238 in anderer
  Schreibweise.
- **Die Buchführung nach ℤ₃-Klassen aus H243/H246** zählt Differenzen von Generationsphasen. In dieser Sprache sind das Summen mit
  Ladung 0; ihr Wert ist ein Vielfaches von 2π/3. Das passt zusammen, bringt aber nichts Neues.
- **Die Mischung des Modells liest mehr, als im Kern messbar ist.** Die neutrale Form N̂(δ_ν) aus H173 hängt von δ_ν mit den Ordnungen 1
  und 2 ab (c ∝ sin(δ_ν + π/6), b² ∝ cos δ_ν cos(δ_ν + π/3)), nicht nur von 3δ_ν. Solche Größen sind Projektionen auf eine feste Kopie
  (Kopien-Amplituden cos(δ + 2πk/3)). Sie brauchen die Kopie als Bezugsrichtung und sind keine Invarianten der 24 Automorphismen.
  Das ist die Stelle, an der die Setzungen von H173 („Ein-Feld-Form“, N̂ reell) in die Mischung eingehen.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt, zwei Werkzeuge):** Λ, die 21 Vierer als Tripel-Differenzen, die 24 Automorphismen, die Smith-Form, die Regel für
  K_S über alle Grade, die Unabhängigkeit aller Summen mit Ladung 0 von φ, der gemeinsame Versatz als eine Phase von ℂ⁷.
- **Blind bestätigt:** A5, B4. **Blind laut Vorab, gefallen:** A6 (vor dem Lauf auf Papier erkannt).
- **Gesetzt (übernommen):** Brannen-Belegung θ_k = −δ + 2πk/3 (H242), Bäume und gemeinsamer Versatz (H245, H273), Felder entlang von
  Basis-Einheiten.
- **Gemessene Eingabe:** φ = 0,0395773.
- **Nachträglich:** die Regel K_S = Λ ∩ ℤ^S, die Beschreibung von Λ über den Code, die Beispielwörter, 6δ auf dem nicht kollinearen Tripel,
  die Lesart zur Mischung.

## Kontrollen und Grenzen
- Python und Wolfram stimmen überein (Smith-Form, 24 Automorphismen, Gitter für {1,2,4}, vier Wörter symbolisch).
- Berichtigung zur Vorab-Notiz: Dort steht, es gebe keinen Vorbefund zu „Vierer“. H142/H143 behandeln „Vierer-Relationen“ von vier Kopien
  in HS(5); das ist ein anderer Gegenstand (Kopien-Auswahlen, keine Phasensummen).
- Die Felder liegen entlang von Basis-Einheiten. Für allgemeine Richtungen ist ein Wort kein Monom mehr; das Gitter beschreibt dann die
  Moden nur noch für jede Wahl von Basis-Komponenten einzeln.
- Die Aufzählung nach Graden reicht bis 5 bis 8; die Regel für K_S stützt sich auf das Nebenklassen-Argument, nicht auf die Aufzählung.
- Kein Vergleich mit Messdaten in dieser Notiz.

## Bilanz der Setzungen (nach `AGENTS.md`; H290 und H291 zur selben offenen Voraussetzung φ)
| Runde | gesetzt | hergeleitet | wohin die offene Wahl gewandert ist |
|---|---|---|---|
| H290 | Bäume π/12, π/6; gemeinsamer Versatz; Kern bei 45°; zwei Felder entlang verschiedener Einheiten | Produktformel; einzelne Phase unsichtbar; Kandidatenmenge für φ leer | φ bleibt Messzahl; eine Größe, die φ festlegt, muss geschlossene Phasensumme sein |
| H291 | dieselben; Brannen-Belegung auf Geraden | vollständige Liste der messbaren Summen; Ladung 0 ist φ-blind | φ bleibt Messzahl; nur Summen mit Ladung 3 oder 6 tragen φ, als Schlussrest (H242) und Leck (H238) |

- **Ist das Ziel selbst eine gesetzte Eingabe?** Ja, zum Teil. φ ist gemessen (aus den Massen der geladenen Leptonen), aber „ein φ für
  beide Sektoren“ ist Setzung (H273), und die Bäume sind Ränder von Gültigkeitsbereichen (H245), keine Lösungen einer Gleichung.
- **Entsteht die Frage nur in einer gewählten Zerlegung?** Ja, zum Teil. „Versatz gegen den Baum“ setzt den Baum als Bezug. In
  invarianter Form bleibt eine Zahl: die Tripel-Summe 3δ_Im = 38,20° (oder 3δ_Re = 83,20°). Die Algebra kennt für sie nur die
  ausgezeichneten Werte k·30° (Schluss, Darstellungsbedingung H269, Kern bei 45° als 3δ = 45° gelesen). 38,20° ist keiner davon.
- **Wohin ist die Wahl gewandert?** Nirgendwohin. Beide Runden haben den Ort eingegrenzt, an dem φ stehen kann, und keine Größe gefunden,
  die ihn festlegt. Seit H225 lautet der Befund gleich: Symmetrie und Abschluss geben Symmetriepunkte (π/8, k·π/6), nie 0,0396.
- **Stillschweigende Weggabelung:** In H290 und H291 stehen die Generationen auf einem Quaternion-Tripel (H269, gesetzt). Auf einem
  Tripel, das keine Gerade ist, wäre 6δ statt 3δ sichtbar, und die Darstellungsbedingung aus H269 hätte keinen Sinn (der Kommutator
  verlässt das Tripel). Diese Wahl liegt beim Autor; ein Grund für die eine oder andere Lage ist nicht gerechnet.

## Werkzeugwahl
Python (numpy; ganzzahlige Hermite- und Smith-Form von Hand) für Gitter, Aufzählung und die Fourier-Zerlegung mit dem echten Produkt
(`k508_erkundung_h291.py`, `k508c_nachtrag.py`). Wolfram Language exakt für Smith-Form, Automorphismen, Gittervergleich und vier Wörter
symbolisch (`k508b_gegenprobe.wl`; Cloud-Kern; Warnung nur „Symbol::undefined2“ für einen lokalen Namen). Qiskit und HDL-Vergleich nicht
einschlägig. QAM-Lese-Server nicht erreichbar; keine gespeicherten Belege benutzt.

## Folge (wie vorab festgelegt)
φ bleibt Messzahl, die Ruheregel gilt wieder. Register unverändert, OP3 und OP4 offen, keine Companion-Runde aus diesem Thread.

## Weggabel für den Autor
1. **φ ruhen lassen (Empfehlung).** Zwei Runden haben den Ort von φ eingegrenzt und nichts gefunden, das ihn festlegt. Der Satz
   „messbar = invariant unter den 24 Automorphismen“ bleibt als Werkzeug.
2. **Produktformel und Messbarkeits-Satz als Companion-Runde.** H290 Teil A und H291 Teil A zusammen, ohne Aussage zu φ. Braucht die
   Entscheidung des Autors.
3. **Lage der Generationen prüfen.** Quaternion-Tripel (H269) gegen ein Tripel, das keine Gerade ist: Was ändert sich an T1 bis T3 aus
   H269 und am Vorzeichenbit SÂ? Das wäre ein Test zu OP4, nicht zu φ.

## Nummern
Vergeben: H291, k508 (k508, k508b, k508c). H292 und k509 folgende gehören dem Thread „Kern um 45° gestreut prüfen“. Nächste freie
Nummern vor Vergabe gegen `main` und offene Zweige prüfen.
