# Ergebnis H289 (k506): Die Leck-Scherung hat einen festen Aufbau, trägt eine Wandalgebra und erzeugt sl(7, ℂ). Die drei Kopien und die Wand zu M sieht sie nicht

Stand 29.11.2026. Vorab-Notiz: `Vorab_H289_Leck_Scherung.md` (Commit fd668ba, vor der Rechnung). Anlass: Weggabel 3 aus H287, vom Autor
gewählt. **Erkundung, teils blind.** Vor der Rechnung standen fest: gleiche Gewichte von Wirbel und Verzerrung (A4), M² als Scherung erster
Stufe (D1), f ≡ 0 (F1) und der konstante Assoziator (F2). Blind waren der sl(2)-Aufbau, die Lage der Blöcke, die Gruppe, die Stufen bei
drei und fünf Wänden, die Wandalgebra (E1), der Weg zum Nullteiler (E2) und D(φ). **Nachträglich** (Skript `k506c`, erst nach dem ersten
Lauf gestellt) sind die komplexe Struktur, sl(7, ℂ) und die Lage des Bildes von M².

## Urteil
**Trägt teilweise** nach der vorab festgelegten Regel: K1 erfüllt, K2 erfüllt mit E1, K3 nicht (E4 findet nichts), K4 nicht erfüllt.
- Die Leck-Scherung ist eine wohlbestimmte Struktur des Turms: ein exaktes sl(2)-Tripel mit festem Spin-Inhalt.
- Sie enthält Scherungen erster Stufe und mit ihnen die Wandalgebra (+, −), ohne dass eine Wand gespiegelt ist.
- Sie unterscheidet die drei Kopien nicht und misst nicht die Leck-Energie aus H238.
- Nichts im Bestand macht sie zur Wand zu M. Das Register bleibt beim Zählpostulat, OP1 bleibt offen.

## Befund

Normierung: N(x) = N(y) = 1. M = L_x L_y für x·y = 0. Alle Aussagen gelten für alle 336 Paare von Basis-Nullteilern, exakt (Wolfram), und
für 200 allgemeine Nullteiler-Paare (Python).

**A Aufbau der einzelnen Scherung (K1, erfüllt; blind).**
- Mᵀ = L_y L_x. Mit H = [M, Mᵀ] gilt [H, M] = 2M: (M, Mᵀ, H) ist ein sl(2)-Tripel. Die Singulärwerte von M sind viermal √2 und viermal 1.
- 𝕊 zerfällt in zweimal Spin 1 (6 Richtungen), viermal Spin ½ (8 Richtungen) und zweimal Spin 0 (Casimir 2, ¾, 0).
- **Der ruhende Rest (Spin 0) ist genau span{1, e₈}**, die Ebene der vierten Wand. Das ist derselbe Raum, der in H237 als gemeinsamer Kern
  aller 15 Richtungen und in H239 als „ungeschützt“ auftrat. Die Scherung bildet weder von dort noch dorthin ab.
- Der Spin-1-Teil trägt die Scherung zweiter Stufe (Fluss mit s²/2), der Spin-½-Teil eine Scherung erster Stufe (Fluss linear).
- Lage: Das Bild von M schneidet den Klartext-Block B_x (H240) in 6 und B_y in 2 Richtungen und jede der drei Kopien in 3. Das Bild von M²
  liegt in keinem Block und in keiner Kopie.
- Wie erwartet (nicht blind): tr(M²) = 0, also haben Wirbel und Verzerrung gleiches Gewicht, wie bei der Couette-Strömung in H286.

**B Gruppen.**
- Graph der 84 Basis-Nullteiler mit Kanten x·y = 0: jeder hat vier Partner, es gibt sieben Komponenten zu je zwölf (sechs Ebenen) und kein
  Dreieck. Jede Komponente gehört zu einer Einheit e_k von 𝕆 (k = 1 … 7): Ihre Ebenen (a, b) haben alle a ⊕ b = k + 8, und e_k, e_{k+8}
  fehlen. Das sind die sieben Box-Kites der Literatur (de Marrais); die Zuordnung war nicht blind, die Zählung ist nachgerechnet.
- Die von den Scherungen erzeugte Lie-Algebra hat die Dimension 96 (Python; Wolfram exakt mit den Schritten 18, 68, 96). Schon eine
  Komponente erzeugt alles. Die lineare Hülle der 336 Scherungen hat die Dimension 63; es sind 252 verschiedene Abbildungen.
- **Nachträglich:** Alle Scherungen vertauschen mit J: (a, b) ↦ (−b, a), der Vierteldrehung des Kreises aus H237. Auf den 14 Richtungen
  außerhalb von span{1, e₈} ist J² = −1, und dort ist L_{e₈} = −J, R_{e₈} = +J. Diese 14 Richtungen sind damit ℂ⁷ = Im 𝕆 ⊗ ℂ. Die
  Lie-Algebra ist komplex spurfrei und hat die Dimension von sl(7, ℂ), also ist sie **sl(7, ℂ)** (kompakter Teil su(7), Dimension 48;
  Killing-Form mit Signatur (48, 48)). g₂ ⊗ ℂ liegt darin; keine einzelne Scherung liegt in g₂ ⊗ ℂ oder in so(7, ℂ).
- In dieser Sprache sind die Nullteiler genau die Nullvektoren w·w = 0 der komplexen quadratischen Form (a ⊥ b, |a| = |b|; Moreno, H139).
  Der komplexe Jordan-Typ von M ist (3, 2, 2). Das Bild von M² ist die komplexe Gerade eines dritten Nullteilers w derselben Komponente mit
  w·y = 0; die Quelle ist die konjugierte Gerade.

**C Stufen (blind).**

| Wände | Muster | Paare e_a ± e_b mit x·y = 0 | Durchgang M = L_x L_y |
|---|---|---|---|
| 2 | mit Spiegel | 4 | M = 0 (assoziativ) |
| 3 | mit Spiegel (7 Muster) | 72 | 24-mal M = 0; 48-mal **Scherung erster Stufe** (Rang 2, M² = 0) |
| 3 | alle verdreht (𝕆) | 0 | keine Nullteiler |
| 4 | alle verdreht (𝕊) | 336 | immer Scherung zweiter Stufe (Rang 8, M³ = 0) |
| 5 | alle verdreht | 5040 | 3696-mal Scherung (M³ = 0, vier Typen); **1344-mal nicht nilpotent** |

- Bis vier Wände steigt der Exponent mit jeder Wand um eins (M = 0, M² = 0, M³ = 0). Bei fünf Wänden bleibt er bei 3 oder die Nilpotenz
  geht verloren. Bei HS(5) gibt es 588 Basis-Nullteiler mit Kernen der Dimension 4, 8 und 12; nicht nilpotent sind genau die Paare, an
  denen ein Nullteiler mit Kern 4 beteiligt ist, und ein Achtel der Paare mit Kern 12 auf beiden Seiten.
- Das sl(2)-Tripel schließt bei fünf Wänden nur noch für 1680 von 5040 Paaren.

**D Scherung erster Stufe (K2, erfüllt).**

| Kandidat | Ergebnis (alle 336) |
|---|---|
| D1 M² (doppelter Durchgang) | Rang 2, Quadrat 0: Scherung erster Stufe (stand vorab fest) |
| D2 L_x L_y L_x | Rang 4, nicht nilpotent |
| D3 M + Mᵀ | Rang 12, nicht nilpotent |
| D4 L_x L_y L_z | entfällt: es gibt kein Dreieck |
| D5a R_x R_y | Scherung zweiter Stufe wie M |
| D5b L_x L_y R_x R_y | Rang 2, Quadrat 0: Scherung erster Stufe (blind) |
| Bericht: Spin-½-Anteil von M | Rang 4, Quadrat 0, Singulärwert 1 |

**E Verbindung zur Wand.**
- E1 (blind, erfüllt): Für N = M² gilt N Nᵀ N = 4N. Mit n₊ = N/2, n₋ = Nᵀ/2 ist j = n₊n₋ − n₋n₊ symmetrisch mit j² = 1 (Spiegel),
  i = n₊ − n₋ antisymmetrisch mit i² = −1 (Verdrehung), k = n₊ + n₋ = ±j i. Das ist die Wandalgebra (+, −) aus H276/H277 auf vier
  Richtungen, mit der Scherung als Einbahn-Teil n₊ = ½(k + i). Dasselbe gilt für den Spin-½-Anteil von M auf acht Richtungen, dort ohne
  Umnormierung (Singulärwert 1).
- Einordnung: Sobald das sl(2)-Tripel schließt, folgt das zwangsläufig; jede sl(2, ℝ) mit Spin ½ ist die Wandalgebra. Neu ist, dass der
  Turm mit lauter Verdrehungen sie enthält, samt einem Spiegel-Element. Das Spiegel-Element ist hier ein Operator (ein Kommutator zweier
  Durchgänge), keine Wand mit g = +1. Die Spannung aus k452 (stabile Trennung wählt g = +1, Division wählt g = −1) löst das nicht.
- E2 (blind): Auf dem Weg von einer Kopie zum Nullteiler, x_t = (a, t b), y_t = (c, t d), ist die Assoziator-Abbildung T_t bei t = 0 eine
  reine Drehung. Exakt gilt −tr(T²) = 32 (1 − t²)² = 32 ‖x_t y_t‖² und q(t) = 2(1 − t²)²/(2 − t² + 2t⁴) ≥ 0 mit q′(1) = 0, q″(1) = 16/3.
  **Der Nullteiler ist kein Rand zwischen Drehung und Verzerrung; q berührt die Null nur.** Der Überschuss der Drehung über die Verzerrung
  ist das 32-Fache des Normquadrats des Produkts. Für 50 allgemeine Paare ergibt sich dieselbe Kurve. Das ist anders als bei K = 2
  (H280, H284, H286), wo u² das Vorzeichen wechselt.
- E3 (Bericht): Bei s = ½ ln 3 ist der lineare Eintrag des Flusses 1 · s = 0,549306 auf dem Spin-½-Teil und √2 · s = 0,776836 auf dem
  Spin-1-Teil, der quadratische 0,301737. Der erste Wert ist die Lesart aus H276 und liegt im Fenster. Nach der Vorab-Notiz zählt das nicht:
  Die Tiefe ist gesetzt, und „Verhältnis = Tiefe“ gilt für jede Scherung erster Stufe mit Singulärwert 1.
- E4 (Sichtung, keine Rechnung): Die Feldregel ψ′ = u w ψ hat ein Element als Erzeuger (k253, H275, H276). Die Wand zu M ist seit H276 als
  Zwei-Wand-Algebra (+, −) gesetzt. Keine Aussage des Bestands macht die Wand zu M zu einem Durchgang durch zwei auslöschende Wände, und der
  Bestand minimiert Lecks (H238). **Nicht erfüllt.**

**F Leck-Energie H238 und Scherung (K4, nicht erfüllt).**
- F1: Die ganze Kreisdrehung ψ_φ erhält x·y = 0 (wie erwartet, f ≡ 0). Blind: D(φ) ist identisch null. Es gilt sogar
  L_{ψx} L_{ψy} = M = ψ M ψ⁻¹ für jeden Winkel (Wolfram symbolisch). Die Scherung hängt von der gemeinsamen Phase des Paares nicht ab.
  Die vorab gesuchte Form c·sin²(3φ/2) tritt mit c = 0 auf; im gemeinten Sinn ist K4 verfehlt.
- F2: Die Assoziator-Energie auf dem Kreis der Richtungsräume ist konstant, A(θ) = 1344, und Σ tr(T²) = −1344 (wie erwartet). Die
  Leck-Energie 42 sin² 3θ ist als Kontrolle reproduziert.
- Also messen H238 und die Scherung verschiedene Dinge. H238 misst, ob ein Richtungsraum unter dem Produkt abgeschlossen ist; das hängt
  an der Lage auf dem Kreis und zeichnet die Kopien aus. Die Scherung misst die fehlende Assoziativität bei verschwindendem Produkt; sie
  ist längs des Kreises überall gleich. In der komplexen Sprache: Die Kopien sind reelle Formen e^{iθ}ℝ⁷ und hängen an der Phase, die
  Nullteiler und ihre Scherungen sind Phasen-blind.

## Antwort auf die Fragen des Auftrags
- **Struktur im Turm:** je Paar ein sl(2)-Tripel mit Spin-Inhalt 2 × 1 + 4 × ½ + 2 × 0; zusammen sl(7, ℂ) auf Im 𝕆 ⊗ ℂ; sieben Gruppen
  (Box-Kites), je eine zu jeder Einheit von 𝕆; der Kern span{1, e₈} bleibt unberührt.
- **Zusammenhang mit den G₂-Kopien und ℤ₃:** keiner im Sinn einer Auswahl. Die Scherungen vertauschen mit der ganzen Kreisdrehung, also
  auch mit dem ℤ₃ der Kopien.
- **Leck-Energie H238:** eine andere Größe.
- **Scherung erster Stufe:** ja, dreifach (M², L_x L_y R_x R_y, Spin-½-Anteil von M), und bei drei Wänden mit Spiegel ist schon M selbst
  eine.
- **Verbindung zur Wand:** der Form nach ja (Wandalgebra (+, −) mit Einbahn-Teil), dem Bestand nach nein. Der Nullteiler ist außerdem
  kein Stabilitätsrand wie K = 2.

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (Python und Wolfram exakt):** sl(2)-Tripel und Spin-Inhalt; Spin 0 = span{1, e₈}; sieben Komponenten ohne Dreieck; Stufen
  bei zwei bis fünf Wänden; die Kandidatenliste D; Wandalgebra aus M² (E1); q(t) und −tr(T²) = 32 ‖x y‖²; Phasen-Invarianz der Scherung;
  konstanter Assoziator auf dem Kreis.
- **Gesetzt:** Normierung N = 1; das euklidische Skalarprodukt (über Mᵀ); die Auswahl der Basis-Nullteiler als Stichprobe (allgemeine
  Paare nur numerisch, 200); die Tiefe ½ ln 3 in E3; jede Lesart eines Durchgangs als Erzeuger einer Feldregel.
- **Nachträglich (k506c):** komplexe Struktur J, sl(7, ℂ), Nullteiler als Nullvektoren, Lage von Bild(M²), Einordnung der Fälle bei
  HS(5), Wandalgebra bei drei Wänden. Der Vergleich des Jordan-Typs (3, 2, 2) mit der Bahn zur kurzen Wurzel von g₂ stammt aus der
  Literatur und ist nicht gerechnet.
- **Nicht blind:** A4, D1, F1 (f ≡ 0), F2, die Box-Kites.

## Weggabel für den Autor
Keine Fortsetzung ändert das Register.
1. **Hier anhalten** (Empfehlung). Der Befund steht als Mathematik des Turms; ein Anschluss an die Wand zu M fehlt, und der Bestand
   meidet Lecks.
2. **Die komplexe Sprache nutzen.** ℂ⁷ = Im 𝕆 ⊗ ℂ mit den Kopien als reelle Formen e^{iθ}ℝ⁷ fasst H237, H238 und H241 in ein Bild
   (Phase = Lage auf dem Kreis, ℤ₃ = dritte Einheitswurzeln, Nullteiler = Nullvektoren). Zu fragen wäre, ob die Brannen-Phasen und der
   Versatz φ dort eine einfachere Form bekommen. Das wäre ein eigener Test mit Vorab-Notiz und berührt OP3, nicht OP1.
3. **HS(5) ansehen.** Dort geht die Scherung für 1344 Paare verloren. Zu fragen wäre, ob die Grenze mit den 9 oktonionischen und 6
   nicht alternativen Kopien aus H139 zusammenfällt.

## Look-elsewhere
Liste D: fünf Einträge und ein Bericht; zwei Treffer, einer davon vorab sicher. E3 liefert drei Zahlen, eine im Fenster; sie zählt nach
der Vorab-Notiz nicht. Keine Normierung wurde nachträglich geändert.

## Folge (wie vorab festgelegt)
Register bleibt beim Zählpostulat. OP1 bleibt offen. Keine Companion-Runde aus diesem Thread. Wiki und OP-Register sind nachgezogen.

## Werkzeuge und Grenzen
- Python (numpy): `k506_erkundung_h289.py` → `k506_out.txt` (etwa eine Minute), Nachtrag `k506c_nachtrag.py` → `k506c_out.txt`.
- Wolfram Language exakt, eigener Aufbau des Wandprodukts: `k506b_gegenprobe.wl` → `k506b_out.txt` (zwei Aufrufe im Cloud-Kern; Warnungen
  nur zu lokalen Namen). Alle gemeinsamen Zahlen stimmen überein, darunter die Dimension 96 und die Zählung bei HS(5).
- Vor dem abgelegten Python-Lauf berichtigt: ein Hilfsaufruf der Singulärwertzerlegung (Abbruch, kein Ergebnis betroffen); die Prüfzeile
  zu K4 (sie meldete „erfüllt“ bei c = 0 und verlangt jetzt c > 0); eine Berichtszeile in B3. Die Rechnungen selbst blieben gleich.
- Qiskit und HDL-Vergleich sind nicht einschlägig. Der QAM-Lese-Server war nicht erreichbar; es wurden keine gespeicherten Belege benutzt.
- Grenzen: Teile A, B, D, E für allgemeine Nullteiler nur numerisch; HS(5) nur Basis-Nullteiler e_a ± e_b; die Gleichheit mit sl(7, ℂ)
  folgt aus Enthaltensein und Dimension; E4 ist eine Sichtung.

Vergeben: H289, k506 (k506, k506b, k506c). k505 gehört zu H288 (Parallel-Thread). Nächste frei nach diesem Thread: H290, k507
(vor Vergabe gegen `main` und offene Zweige prüfen).
