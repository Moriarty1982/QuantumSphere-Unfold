# Vorab-Notiz H344 (k571): Zwei Arme am Mittelpunkt vorbei – gibt der Bestand heute einen Ablenkwinkel, und welchen?

Stand 02.12.2026, vor der Rechnung. **Teilweise nicht blind** (siehe unten). Anlass: Idee (1) des Autors vom 26.11.2026 („zwei Strahlen gehen an
einem Mittelpunkt vorbei; ein Arm verhält sich wie die ART, der andere wie ihr quantenmechanisches Gegenstück“), wieder aufgenommen am 02.12.2026
(„gehe nochmal in diesen Test rein“), dazu der erinnerte „winzige Austauschterm im Vakuum, der praktisch nicht wechselwirkt“. Bezug: OP5 (Λ, Skala),
T13 (Sonden-Schließungssystem mit Einstein-Grenzfall). Nummern: H343 wird laut Projektchat gerade im Vorzeichen-Thread vergeben, daher **H344, k571**
(gegen `main`, alle Zweige und offene PRs geprüft: frei).

## Vorwissen geprüft
- **Einordnung Idee 1 (k353, 26.11.):** Ablenkwinkel trennt die Kandidaten: ART 4m/b, Newton (v = c) 2m/b, skalare Gravitation (Spur-Kopplung) 0.
  Damals zurückgestellt, weil „keine Kopplung an eine Metrik im Bestand“. Entscheidungskriterium dort: Modell muss für Licht 4m/b geben.
- **H147 (k330):** HS(0)-Linie = masseloser (Gram-Nullvektor), neutraler **Skalar**; Spin 2 nur antisymmetrisch im Ableitungskanal; c ∘ c koppelt
  gleich an alle vier Kopien; Kopplungsstärke, Newton-Konstante offen. Mischwinkel e₀/e₇ frei.
- **H159 (k350):** Schatten z = a·e^{iφ} + b·e^{−iφ}, μ = b/a; R μ = 0, M μ = β_sym², P μ = 1, T μ = 1/β_sym². Halbachsen a + b, a − b. Unter dem
  Tausch J sind alle Energiegrößen gerade, nur die Ladung ω(a² − b²) ist ungerade.
- **thm:hc-quasiconformal (v470/20):** μ = β_sym², K = (1 + μ)/(1 − μ) = γ_L.
- **H160/H163 (k351, k354):** Bahniteration; Schwarzschild-Variante unterscheidet sich von Newton nur durch stärkeren Einfang.
- **W1/W2 (v4.9.0-r81, r82; v4.10.0-r01, H90):** Einstein–Cartan-Wirkung (Autorentscheidung 4./5.11.), 16 Weyl-Zustände, Yang–Mills, Higgs-Dublett
  ohne nichtminimale Kopplung. Torsion algebraisch eliminiert ⇒ Kontaktterm −(3/16)κ j·j (nur wo Spin-Dichte ist). Einstein-Gleichung voll
  nichtlinear hergeleitet, Vorzeichen der Gravitationswirkung auf Autorentscheidung korrigiert (Anziehung). Kein Vakuumterm.
- **r06/r07:** Einstein-Gleichung aus relativer Entropie, für Maxwell frame-blind.
- **T13 / Gesamtbild:** Sonden-Schließungssystem = Gliederung, keine Theorie; aus Sonden allein rekonstruierte Geometrie wird flach (r69).
- **Frame_Planck_Austausch.md (01.12.):** H147 gibt keine Polmasse/Reichweite; braucht kanonischen Propagator und Materiekopplung.
- **H318:** Spiegel-Lesart = Minkowski-Zeit (Tiefen-Erzeuger null auf dem Lichtkegel); keine Kopplung an eine gekrümmte Metrik.
- Suche nach „Ablenk“, „deflection“, „PPN“, „Brans“, „Dilaton“, „light bending“ in `sources/research/parts/` und `notes/research/`: außer k353 kein
  Vorbefund, der einen Ablenkwinkel aus dem Bestand rechnet.

## Was sich seit dem 26.11. geändert hat
Die Begründung „keine Kopplung an eine Metrik“ war schon am 26.11. zu streng: W1/W2 enthalten seit r81 eine Kopplung (Einstein–Cartan), sie ist aber
**gesetzt** (Autorentscheidung), nicht aus der Sphaera hergeleitet. Der Test fragt deshalb getrennt: (i) was der Bestand mit dieser gesetzten
Kopplung rechnet, (ii) was ein zusätzlicher Skalar aus H147 beiträgt, (iii) ob die Zwei-Hälften-Lesart aus H159 eine eigene Aussage macht.

## Hypothese H344
(a) Mit W1/W2 ist der Ablenkwinkel für beide Arme rechenbar und gleich 4m/b (Maxwell-Arm und Weyl-Arm gleich; der Torsions-Kontaktterm wirkt
außerhalb der Masse nicht). (b) Ein masseloser Skalar wie H147 mit Materiekopplung α lenkt Licht direkt nicht ab (Beitrag 0); er ändert nur die
Kepler-Masse, so dass der Winkel je gemessener Masse um den Faktor 1/(1 + α²) kleiner wird, PPN γ = (1 − α²)/(1 + α²); der Bestand legt α nicht fest.
(c) Zwei-Hälften-Lesart: Im schwachen Feld ist der Ablenkwinkel einer Sonde mit Geschwindigkeit v im PPN-Feld δ = (2m/b)(1/v² + γ); die drei
Kandidaten entsprechen γ = 1, 0, −1. Liest man den Zeitanteil als Kreisradius a und den Raumanteil als zweiten Kreisanteil b mit b/a = μ = v² (Frame der
Sonde), dann gilt δ ∝ (a + b)/a (große Halbachse) genau für die ART, δ ∝ a/a für Newton, δ ∝ (a − b)/a (kleine Halbachse) für die skalare Gravitation.

## Entscheidungskriterien (vor der Rechnung festgelegt)
- **K-a:** Numerische Ablenkung in Schwarzschild (Null- und zeitartige Geodäten) und im PPN-Feld bei m/b = 10⁻⁴, v ∈ {0,3; β_sym; 0,8; 1}:
  b·δ/(2m) stimmt mit 1/v² + γ auf < 2·10⁻³ relativ (Ordnung m/b und Integrationsfehler). Für Licht im W1-Feld (γ = 1) 4m/b ⇒ **(a) trägt**;
  ergibt sich 2m/b oder 0 ⇒ widerlegt. Ob der Wert hergeleitet oder gesetzt ist, wird getrennt beurteilt (erwartet: gesetzt über Einstein–Cartan).
- **K-b:** Skalar-Tensor-Rechnung (Einstein-Rahmen, Skalar mit Kopplung α an Spur, Maxwell konform): Lichtablenkung je Kepler-Masse =
  (4m/b)/(1 + α²) exakt in erster Ordnung, numerisch < 10⁻³. Grenze aus Cassini (γ − 1 = (2,1 ± 2,3)·10⁻⁵, Bertotti u. a. 2003) ⇒ α² < 1,2·10⁻⁵
  (2σ). Findet sich im Bestand ein Wert für α (H147, H159, W1/W2), wird er eingesetzt; sonst **(b) trägt teilweise** (Struktur richtig, keine Zahl).
- **K-c:** Die Zuordnung „Zeitanteil ↔ a, Raumanteil ↔ b, b/a = μ = v²“ reproduziert δ_ART(v), δ_Newton(v), δ_Nordström(v) für alle v exakt
  (symbolisch) ⇒ **Lesart konsistent**. Zusätzlich: Gibt eine andere natürliche Wahl (b²/a² = μ², Energieanteile) für massive Sonden ein von der ART
  abweichendes γ_eff, wird das festgehalten (für Licht v = 1 sind alle Potenzen gleich). **(c) trägt nur als Lesart**, solange der Bestand die
  Zuordnung nicht herleitet; leitet ein Baustein (J-Parität, Energie J-gerade) die Wahl der großen Halbachse her, wird das als Teilbefund gemeldet.

## Was nicht blind ist
K-a und K-b sind Lehrbuchphysik; die Ergebnisse stehen analytisch fest (Rechnung = Kontrolle). K-c ist im Kopf vor dem Aufschreiben gefunden
(große/kleine Halbachse ↔ ART/Nordström); die symbolische Prüfung ist eine Kontrolle, kein blinder Test. Blind offen ist nur: ob der Bestand α oder die
Zuordnung in K-c festlegt.

## Werkzeuge
Python (scipy, sympy): Geodäten-Integration im isotropen PPN-Feld und in Schwarzschild, Skalar-Tensor-Rechnung, Halbachsen-Tabelle (k571).
Wolfram Language (k571b): Ablenkintegral symbolisch in erster Ordnung für allgemeines γ und v, γ(α), Halbachsen-Identität exakt. Qiskit nicht
geeignet (keine Schaltung, kein Messablauf). Kein HDL/MMA-Vergleich (keine Änderung an RUN_TAPE).
