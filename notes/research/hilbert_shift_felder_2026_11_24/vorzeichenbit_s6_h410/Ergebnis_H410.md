# H410 · Legt S6 das Vorzeichenbit der Ladungsachse (Rest von CT-003) fest? Ergebnis

03.12.2026. Die Vorab-Notiz `Vorab_H410.md` (6123dca) wurde vor der Rechnung committet.

Dateien:
- Katalog: `k638_katalog.md`.
- Rechnung: `k638_test_h410.py` → `k638_out.txt`.
- Wolfram-Gegenprobe: `k638b_gegenprobe.wl` → `k638b_out.txt`. Rechnet exakt für sign(c) = ±1, alle vier Ladungen und beide Lesarten. Rückgabewert Null; Warnungen `Symbol::undefined2` und `General::messages` ohne Folgen. Die Print-Zeilen sind von Hand übertragen.

Python und Wolfram stimmen in allen verglichenen Größen überein. Qiskit kam nicht zum Einsatz.

## Urteil: trägt teilweise

S6 legt den **Typ** der Ladung fest, das **Vorzeichenbit** aber nicht. Das Bit wird zu einer physikalischen Aussage: Liegt das geladene Lepton oder das Neutrino im Kern? Diese Frage entscheidet im Bestand nur eine ungeprüfte Lesart (H247). CT-003 bleibt mit diesem Inhalt.

**Was trägt:**
- **A (nicht blind, exakt):**
  - Alle vier Ladungen Q^{L/R}_{±e₈} vertauschen mit der Zeit-Einheit I = sign(c)·R(e₈). R(e₈) vertauscht auf ganz 𝕊 mit G, L(e₈), ψ, P₀, P₃, P₃̄ und su(3)_c.
  - Der Ein-Teilchen-Raum E₊ hat 8 komplexe Dimensionen: 1 im Kern, 1 in span{e₇, e₁₅}, 6 im farbigen Block.
  - Wegen Re Q = ½ ergeben beide Lesarten auf E₊ denselben Operator: äußeres i und i = I. Der Rest ist exakt 0.
- **Typ L durch S6 festgelegt (blind):**
  - Auf E₊ tragen nur Q^L_{±e₈} den Inhalt einer Generation, also ν (q = 0) und e⁺ (q = 1) je einmal, 3 × u (3, ⅔) und 3 × d̄ (3̄, ⅓). Das gilt für beide sign(c).
  - Q^R_{±e₈} setzt beide neutralen Zustände des Ein-Teilchen-Raums auf dieselbe Ladung (beide 0 oder beide 1). Damit fehlt dem Ein-Teilchen-Raum entweder ν oder e⁺.
  - **Der Typ L/R ist also unter S6 keine Konvention.** Das berichtigt die Lesart aus H406 und H409 („Typ offen, unbenutzt“ bzw. „Konvention“). Auf dem ganzen ℂ⊗𝕊 mit abstraktem i trennt kein Kriterium die Typen (r65.4(b)), auf dem physikalischen Ein-Teilchen-Raum schon.
  - Die Vorab-Analyse hatte das erwartet. Berichtigt ist nur ein Detail: Q^R gibt die gleiche Ladung auf den zwei neutralen Zuständen von E₊ (je nach Vorzeichen und sign(c) 0 oder 1), nicht „auf beiden Vektoren von H_n“.

**Was nicht trägt (ii):** Bei festem sign(c) tragen beide Ladungen Q^L_{+e₈} und Q^L_{−e₈} den Inhalt. Sie unterscheiden sich physikalisch:

| Ladung | sign(c) | ν | e⁺ | ψ auf N ∩ E₊ |
|---|---|---|---|---|
| Q^L_{+e₈} | + | Richtungen, \|G\| = ½, ψ = ω | Kern, \|G\| = 3/2, ψ = 1 | ω |
| Q^L_{−e₈} | + | Kern, \|G\| = 3/2, ψ = 1 | Richtungen, \|G\| = ½, ψ = ω | 1 |
| Q^L_{+e₈} | − | Kern, 3/2 | Richtungen, ½ | 1 |
| Q^L_{−e₈} | − | Richtungen, ½ | Kern, 3/2 | ω̄ |

- Gemeinsames Umdrehen von sign(c) und Achse lässt die Lage fest. Das ist die erwartete Konvention, siehe Vorab (3).
- Übrig bleibt **ein physikalisches Bit: Liegt e⁺ (das geladene Lepton) im Kern mit |G| = 3/2 und ν auf den Richtungen mit |G| = ½, oder umgekehrt?**
- Katalog (blind):
  - Im Bestand steht keine hergeleitete Zuordnung von ν oder e⁺ zu Kern oder Richtungen als Ein-Teilchen-Aussage. E₊ kommt im Bestand nicht vor.
  - Am nächsten kommt H247 (G-Ladungen 3 : 1 als „geladenes Lepton : Down-Quark“, Kern = G₂-Singulett). Das ist dort als Lesart markiert, „nicht geprüft, nicht gewertet“. Sie entspricht dem Fall „e⁺ im Kern“.
  - Die Massenwurzel der geladenen Leptonen im Kern (H379, H380, H384, H318) ist rückwärts bestimmt bzw. nachträglich gelesen und keine Zuordnung von Ladungen.
  - Kein durchsuchtes Ergebnis hängt ausdrücklich an der Wahl.

Nach dem Vorab-Kriterium ist das „trägt teilweise“: Zwei Ladungen tragen den Inhalt, und nur eine Lesart wählt zwischen ihnen. Zusätzlich hat sich der Typ als festgelegt erwiesen.

## Hergeleitet / gesetzt / nachträglich
- **Hergeleitet** (unter S6, Ladungserhaltung und N3):
  - Die Ladung ist vom Typ L. Das folgt aus dem Teilcheninhalt des Ein-Teilchen-Raums.
  - Die Achse ist ±e₈ (H409).
  - Das gemeinsame Umdrehen von sign(c) und Achsenvorzeichen ist Konvention.
- **Gesetzt (CT-003, neu gefasst):** „Das geladene Lepton (e⁺, q = 1) liegt im Kern span{1, e₈} (|G| = 3/2), das Neutrino auf den Richtungen e₇, e₁₅ (|G| = ½).“ Gleichwertig: Q^L_{+e₈} bei c > 0. Gestützt wird das nur durch die Lesart in H247. Die Gegenwahl ist mit dem Bestand ebenso verträglich.
- **Nachträglich:**
  - Das Bit hat jetzt einen physikalischen Inhalt. Das geladene Lepton läge dort, wo G den Betrag 3/2 hat (Ruhe-Rate des Kerns, H375), das Neutrino bei ½. Das passt qualitativ zu „geladene Leptonen schwer, Neutrinos leicht“, ist aber nicht gerechnet und kein Ergebnis.
  - In derselben Wahl liegt die ψ-Phase des Neutrinos: ω bei e⁺ im Kern, 1 bei ν im Kern.

## Berichtigung
- **H406:** Die Ergebnis-Notiz nennt den Typ L/R von Q_* auf 𝕊 „offen, unbenutzt“.
- **H409:** Die Ergebnis-Notiz nennt ihn „Konvention“.
- Beides gilt nur auf ℂ⊗𝕊 mit abstraktem i. Unter S6 (Ein-Teilchen-Raum E₊) ist der Typ L festgelegt.
- Die Urteile von H406 (S5 entfällt) und H409 bleiben davon unberührt. S5 betraf die Hand von D_θ relativ zur Ladung, nicht den Typ von Q_*, und der Typ L ist jetzt hergeleitet statt gesetzt.

## Seed-Liste
**Gleich: 7 Zahlen, 2 Bits, 9 strukturelle Setzungen.** CT-003 ist ein Gegenterm, kein Seed-Eintrag. Neu gefasst: „geladenes Lepton im Kern“. Kein neuer Eintrag entsteht, denn der Typ folgt aus S6.

## Grenzen
- Der Katalog ist gezielt durchsucht, nicht vollständig: Nicht Zeile für Zeile gelesen sind der Ordner `v5_r07_tiefe_wand_kern`, r14.4 im Wortlaut, H300 und r63.
- „Inhalt einer Generation“ ist nach Furey und N3 gelesen: ν und e⁺ je einmal im Ein-Teilchen-Raum.
- Ob „e⁺ im Kern“ aus der Massenwand von G (H375, v5-r07) folgt, ist nicht gerechnet. Dort ist der Kern ohne Teilchenetikett.

## Weggabel (für den Autor)
(a) **Anhalten und Runde v5-r13 bauen (Empfehlung):**
- Inhalt: H407 bis H410, die Berichtigung des H406-Vorzeichens und die Berichtigung „Typ L aus S6“. CT-003 wird im Register neu gefasst.
- Begründung: Der Strang ist bis auf ein benanntes physikalisches Bit abgearbeitet. Zuletzt kamen zweimal „trägt teilweise“ zur selben Voraussetzung (H409, H410). Nach AGENTS.md folgt jetzt eine Bilanz, und die gehört in die Runde.

(b) **„Geladenes Lepton im Kern“ aus der Massenwand prüfen:** Ein Test, ob die Bindung des Kerns an die Wand (H375) oder die Koide-Lage im Kern (H379/H380) die Zuordnung herleitet. Wenn ja, entfällt CT-003.

(c) Nächster Seed-Eintrag nach dem Muster von H404 bis H406.
