# Vorab-Notiz H291 (k508): Vierer-Summen der Phasen. Welche Phasen sind überhaupt messbar, und was liest die Mischung davon?

Stand 29.11.2026, vor der Rechnung. Anlass: Weggabel 3 aus H290, vom Autor gewählt („3. versuchen“). **Erkundung mit festen Fragen, teils
blind.** Bezug: OP3, OP4; H241, H242, H243, H246, H247, H265, H269, H273, H290. Nummern H291 und k508 gegen `main` und die offenen Zweige
geprüft (frei).

## Frage
H290 (nachträglich): Im Kern erscheinen neben den Tripel-Summen α_a + α_b + α_c (Quaternion-Tripel) auch Vierer-Summen
α_a + α_b − α_c − α_d. Ein Vorbefund dazu fehlt.
1. Was ist die vollständige Liste der im Kern messbaren Phasen-Kombinationen, für alle sieben Richtungen und für jede Teilmenge?
2. Was unterscheidet Vierer von Tripeln?
3. Was heißt das für die Mischung: Können Vierer-Summen den Versatz φ, den Baum oder die Setzung „gemeinsamer Versatz“ (H273) festlegen?

## Vorwissen geprüft
- **H241/H242:** Produktregel u_α(p)·u_β(q) = −(p·q)[cos(β−α) + sin(β−α)e₈] + u_{−(α+β)}(p × q); Kernel-Tripel schließt bei Σα ≡ 0 (mod π);
  Brannen-Belegung θ_k = −δ + 2πk/3 hat Schlussrest |sin 3δ|.
- **H243/H246:** Klassen der Mischungsmatrizen nach ℤ₃-Ladung (Dirac j − i, Majorana i + j); die θ₁₃- und θ₁₂-Störungen sind rein
  ℤ₃-geladen, der Baum hat W₀ = 2/3. Diese Buchführung zählt Phasen-**Differenzen** zwischen Generationen in Einheiten 2π/3.
- **H265 T4:** C₀₁C₁₂C₂₀ ∝ e^{−3iδ}: Die Kernphase des Ladungssektors ist eine Tripel-Summe.
- **H269:** Kopien-Richtungen n_k als Quaternion-Tripel (gesetzt); Darstellungsbedingung 3δ ≡ ±90°.
- **H273:** Freie Sektoren driften zu den Bäumen; der gemeinsame Versatz ist Setzung.
- **H290:** Produktformel in ℂ ⊕ ℂ⁷; ein einzelnes Feld zeigt seine Phase nicht; Kandidatenmenge für φ leer.
- Kein Vorbefund zu Vierer-Summen (`git grep` nach „Vierer“, „α₁ + α₂ −“ in `notes/research/` und `analysis/`: nur H290).
- Zurückgestellte Ideen I1 bis I6: kein Auslöser berührt. QAM-Lese-Server nicht erreichbar.

## Aufbau der Rechnung
Felder w_a = u_{α_a}(e_a), a ∈ S ⊂ {1, …, 7}, mit freien Phasen. Aus der Produktformel von H290 folgt (auf Papier): Jedes Wort in
solchen Feldern ist ein einzelnes Monom ± e^{i m·α} mal Kernzahl oder mal Richtung e_c, mit ganzzahligem m ∈ ℤ^S. Regeln:
Richtung a mal Richtung b ≠ a gibt Richtung a ⊕ b mit −(m₁ + m₂); gleiche Richtung gibt Kern mit m₂ − m₁; Kern mal Richtung gibt
m₁ − m₀, Richtung mal Kern m₁ + m₀; Kern mal Kern m₀ + m₀′. Damit lässt sich die Menge der im Kern sichtbaren m exakt aufzählen.

## Teil A: das Gitter der messbaren Phasen
Nicht blind (auf Papier, die Rechnung prüft):
- A1: Alle sichtbaren m liegen im Gitter Λ, das die sieben Geraden-Summen χ_L (L Gerade der Fano-Ebene) erzeugen.
- A2: Eine Vierer-Summe ist die Differenz zweier Geraden-Summen durch einen gemeinsamen Punkt, χ_L − χ_L′. Es gibt 21: sieben
  Vierer-Mengen (Komplemente der Geraden) mal drei Paarungen. Die gemeinsame Richtung fällt heraus („Austausch“).
- A3: Tripel haben Ladung 3 unter der gemeinsamen Drehung aller Phasen, Vierer Ladung 0. Tripel sehen vom Kopien-Kreis das ℤ₃
  (H241), Vierer sehen ihn gar nicht.
- A4: Die Phasen-Umeichungen α_a → α_a + ψ_a, die alle Elemente von Λ fest lassen, sind genau die diagonalen Automorphismen von 𝕊.

Blind:
- **A5 (Smith-Form):** ℤ⁷/Λ. Erwartung: Ordnung 24, Gruppe ℤ₂ × ℤ₂ × ℤ₆ = ℤ₃ × (ℤ₂)³. Für die Vierer allein: (Σm = 0)/Λ₀ = (ℤ₂)³.
- **A6 (Vollständigkeit je Teilmenge, die eigentliche blinde Frage):** Für jede Teilmenge S (je ein Vertreter der Bahnen unter der
  Fano-Gruppe: Größe 1, 2, 3 Gerade, 3 keine Gerade, 4 Geraden-Komplement, 4 mit Gerade, 5, 6, 7) ist das Gitter der im Kern sichtbaren
  Kombinationen (Wörter bis Grad 8, für |S| ≥ 6 bis Grad 6) **gleich** dem Gitter Λ_S, das die Geraden-Summen mit L ⊂ S und die
  Vierer-Summen mit Vierer-Menge ⊂ S erzeugen. Also: Tripel und Vierer sind alles, es gibt keine unabhängigen Fünfer-, Sechser- oder
  Siebener-Summen. Hinweis: Λ ∩ ℤ^S ist im Allgemeinen größer (für |S| = 1 enthält es 6α₁, sichtbar ist nach H290 B1 nichts).
- A7 (Kontrolle): 2000 zufällige Wörter bis Grad 8 in allen sieben Feldern, echtes Sedenionen-Produkt gegen das vorhergesagte Monom.

## Teil B: die Mischung
Belegung (übernommen, gesetzt): Generation k eines Sektors s trägt die Phase θ_k^s = −δ_s + 2πk/3 (H242) auf einer Richtung n_k;
δ_Im = π/12 − φ, δ_Re = π/6 − φ (H245). Lagen: beide Sektoren auf derselben Geraden; auf zwei Geraden mit einem gemeinsamen Punkt
(alle Zuordnungen der Generationen zu den Punkten).

Nicht blind (auf Papier):
- B1: Ein Sektor allein auf einer Geraden: einzige Invariante ist die Tripel-Summe −3δ (H265 T4). Kein Vierer.
- B2: Jede Vierer-Summe (Ladung 0) ist vom gemeinsamen Versatz φ unabhängig. Ihre Werte am Registerpunkt sind Vielfache von π/12.
  Vierer-Summen können φ daher **nicht** festlegen. Tripel tragen 3φ.
- B3: „Gemeinsamer Versatz“ (H273) ist gleichbedeutend mit: Alle Vierer-Summen zwischen den Sektoren bleiben auf ihrem Baumwert; und mit:
  Der Versatz ist eine einzige gemeinsame Phase von ℂ⁷ gegen den Kern.

Blind:
- **B4:** Für jede Lage: Gitter der sichtbaren Kombinationen in (δ_Im, δ_Re), ausgezählt mit dem echten Produkt (Fourier-Zerlegung des
  Kernanteils, Wörter bis Grad 4, bei sechs Feldern auf einer Geraden bis Grad 3). Erwartung nach A6: erzeugt von 3δ_Im, 3δ_Re und, wenn
  zwei Felder dieselbe Richtung teilen, von δ_Re − δ_Im. Geprüft wird, ob eine Kombination vorkommt, die **nicht** Ladung 0 oder ein
  Vielfaches von 3 hat (dann wäre B2 falsch und die Sache neu zu bewerten).
- **B5:** Am Registerpunkt die Werte aller sichtbaren Vierer- und Zweier-Summen: Kommt ein Wert vor, der kein Vielfaches von π/12 ist?
  (Erwartung: nein.)

## Kriterien
- **K1 (Gitter):** A1 bis A5 gelten, A6 gilt für alle neun Vertreter, A7 ohne Abweichung.
- **K2 (Wörterbuch):** B1 bis B3 gelten, B4 zeigt nur Ladung 0 oder Vielfache von 3.
- **K3 (Neues für die Mischung):** Eine Vierer-Summe liefert eine Bedingung oder einen Wert, den Bäume und Tripel nicht schon geben
  (B5: ein Wert, der kein Vielfaches von π/12 ist, oder eine Bedingung an φ).
- **Urteil:** *trägt*: K1, K2, K3. *trägt teilweise*: K1 und K2 (vollständiges Bild der messbaren Phasen, aber nichts Neues für die
  Mischung). *widerlegt*: A6 fällt (es gibt weitere unabhängige Invarianten; dann Bericht, welche) oder B4 zeigt eine andere Ladung.
- **Erwartung:** *trägt teilweise*. K3 steht nach B2 praktisch fest (nicht blind): Vierer können φ nicht festlegen.

## Suchrichtung
Rückwärts: Um φ festzulegen, muss eine Größe Ladung ≠ 0 haben (sonst hebt sich φ weg). Ladung 3 haben die Tripel; die sind seit H242
bekannt und geben den Schlussrest |sin 3δ|. Vierer scheiden damit vorab aus. Die Erkundung klärt deshalb vor allem, **was** Vierer
tragen (den Baum und die Bindung der Sektoren), nicht φ.

## Werkzeugwahl
Python (numpy, ganzzahlige Gitterrechnung von Hand) für die Aufzählung und die Kontrolle mit dem echten Produkt. Wolfram Language
exakt: Smith-Normalform, unabhängige Aufzählung für die Vertreter mit Gittervergleich (Hermite-Normalform), symbolische Beispiele für
Tripel und Vierer, Automorphismen-Probe. Qiskit und HDL-Vergleich nicht einschlägig.

## Folge, vorab festgelegt
- φ bleibt in jedem Fall Messzahl; Register unverändert; keine Companion-Runde aus diesem Thread.
- H290 und H291 betreffen dieselbe offene Voraussetzung (φ, OP3). Endet H291 mit „trägt teilweise“, folgt in der Ergebnis-Notiz die
  Bilanz der Setzungen nach der Regel in `AGENTS.md`.
- Wiki und OP-Register nachziehen.
