# Ergebnis H290 (k507): Die Kopien sind reelle Formen von ℂ⁷, und eine Formel trägt H237, H238, H241, H247 und H289. Der Versatz φ wird dadurch nicht einfacher

Stand 29.11.2026. Vorab-Notiz: `Vorab_H290_Komplexe_Sprache.md` (Commit 70fee28, vor der Rechnung). Anlass: Weggabel 2 aus H289, vom Autor
gewählt. Bezug: OP3. **Teil A war nicht blind** (Formel und Folgerungen standen auf Papier), **Teil B3 und Teil C waren blind**.
**Nachträglich** (Skript `k507c`, erst nach dem ersten Lauf gestellt) sind die Begründung für die leere Kandidatenmenge, die Grade 6 und 7
und der Vergleich mit anderen Kernwinkeln.

## Urteil
**Trägt teilweise** nach der vorab festgelegten Regel: K1 erfüllt, K2 erfüllt, K3 nicht erfüllt (kein Treffer; so erwartet).
- Die Sprache ℂ ⊕ ℂ⁷ fasst die Befunde zum Kopien-Kreis in **eine** Produktformel.
- Messbar (im Kern ablesbar) sind nur geschlossene Phasensummen, keine einzelne Brannen-Phase.
- Für φ liefert die Sprache keinen Wert. Die festgeschriebene Kandidatenmenge ist **leer**. φ bleibt Messzahl, OP3 bleibt offen, das
  Register bleibt unverändert.

## Befund

Schreibweise: Kern z = z₀ + z₁e₈ ↔ z₀ + i z₁ ∈ ℂ; Richtungen w = (a, b) ↔ a + i b ∈ ℂ⁷ = Im 𝕆 ⊗ ℂ; u_α(p) = e^{iα}p für reelles p;
h(w₁, w₂) = Σ w̄₁w₂; × das komplex-bilineare Kreuzprodukt von Im 𝕆; q(w) = w·w.

**A Eine Formel (K1, erfüllt; nicht blind, geprüft).**

  (z₁ + w₁)(z₂ + w₂) = [z₁z₂ − h(w₁, w₂)] + [z̄₁w₂ + z₂w₁ + conj(w₁ × w₂)]

- A1: gilt exakt für beliebige Elemente von 𝕊 (Wolfram symbolisch mit 32 freien Variablen, Rest 0; Python 2000 Zufallspaare, 7·10⁻¹⁵).
- A2 (H237/H138): Die reelle Form e^{iθ}ℝ⁷ (mit Kern) ist genau bei θ = kπ/3 abgeschlossen. Grund in der Formel: Das Kreuzprodukt
  trägt die Phase e^{−2iθ}, und e^{−2iθ} = ±e^{iθ} heißt e^{3iθ} = ±1. **Die drei Kopien sind die drei reellen Formen von ℂ⁷, die das
  konjugierte Kreuzprodukt erhält.**
- A3 (H238): Der Anteil außerhalb ist sin 3θ je Paar verschiedener Einheiten; Leck = 42 sin² 3θ (exakt).
- A4 (H241): Die Phase e^{2πi/3} auf ℂ⁷ bei festem Kern und die Konjugation (w ↦ w̄, z ↦ z̄) sind Automorphismen und erzeugen ein S₃
  (C W C = W⁻¹). Unter den Phasen e^{2πi/n}, n = 1 … 12, ist nur n = 3 ein Automorphismus.
- A5 (H247): G = −½L(e₈) − R(e₈) ist −i/2 auf ℂ⁷ und −3i/2 auf dem Kern. Der Spin-Lift ist die Phasendrehung der komplexen Sprache; die
  Ladungen ½ und 3/2 sind die Gewichte von w und von z.
- A6 (H289/H139): x·y = 0 für Richtungen heißt h(x, y) = 0 und x × y = 0. Für alle 84 Basis-Nullteiler ist q = 0. Umgekehrt haben 200
  zufällige Nullvektoren q(w) = 0 jeweils einen vierdimensionalen Annihilator, 200 allgemeine w keinen.
- A7 (Beobachtung auf Papier, bestätigt; zählt nicht für das Urteil): Für F = z + u_δ(p) mit |z| = |p| = 1 ist
  (F/√2)³ = (cos 3κ − 3 cos κ)/(2√2) + (sin 3κ − sin κ)/(2√2)·e₈ + (cos 2κ/√2)·u_δ(p) mit dem Kernwinkel κ. **(F/√2)³ = −1 gilt für jedes δ
  genau dann, wenn der Kern bei ±45° steht.** Die Lage des Kerns, die H247 aus den Daten abliest (K = ⅔), ist gleichbedeutend damit, dass
  das Feld eine sechste Einheitswurzel ist. Das ist eine andere Schreibweise derselben Bedingung, keine Herleitung von K = ⅔.

**B Welche Phasen sind messbar? (K2, erfüllt)**
- B1 (nicht blind): Für ein einzelnes Feld F = z + u_δ(p) hängen der Kernanteil und der Koeffizient vor u_δ(p) in keinem Wort von δ ab
  (alle Wörter bis Grad 6, 20 Zufallsfelder; Wolfram symbolisch an fünf Wörtern). Eine einzelne Brannen-Phase ist algebraisch nicht
  sichtbar; sie dreht nur die Richtung mit.
- B2 (erwartet): Zwei Felder entlang verschiedener Einheiten geben in keinem Wort einen phasenabhängigen Kern.
- B3 (**blind**): Fourier-Zerlegung des Kernanteils aller Wörter für die Mengen S1 bis S5, mit und ohne den Buchstaben e₈.

| Menge | Grad bis | Wörter (ohne / mit e₈) | Phasen-Kombinationen im Kern |
|---|---|---|---|
| S1 = {e₁, e₂} | 4 | 100 / 468 | keine |
| S2 = {e₁, e₂, e₃} | 4 | 468 / 1424 | nur α₁ + α₂ + α₃ (12 / 132 Wörter) |
| S3 = {e₁, e₂, e₄} | 4 | 468 / 1424 | keine |
| S4 = {e₁, e₂, e₃, e₄} | 3 | 144 / 275 | nur α₁ + α₂ + α₃ |
| S5 = {e₁, e₂, e₄, e₇} | 3 | 144 / 275 | keine |

  Im festgeschriebenen Umfang kommt genau das Erwartete vor: die Summe über ein Quaternion-Tripel, sonst nichts.
- **Über die Vorab-Notiz hinaus (ein Grad höher, zählt nicht für K2):** S5 zeigt ab Grad 4 die Vierer-Kombinationen
  α₁ + α₂ − α₄ − α₇, α₁ − α₂ + α₄ − α₇ und α₁ − α₂ − α₄ + α₇ (je 40 Wörter; Wolfram: Kern von ((ab)c)d ist
  −cos(α + β − γ − η) + sin(α + β − γ − η)·e₈). **Die Erwartung „nur Tripel“ war unvollständig.** Die messbaren Phasen sind die Summen über
  geschlossene Produktketten: Tripel mit p_a × p_b ∥ p_c und Vierer mit (p_a × p_b) × p_c ∥ p_d. S2 zeigt bis Grad 5 weiter nur das
  Tripel (852 Wörter), S1 und S3 nichts.

**C Der Versatz φ (K3, nicht erfüllt; blind).**
Felder F_I = z + u_{π/12 − φ}(e₁), F_R = z + u_{π/6 − φ}(e₂), Kern z = (1 ± e₈)/√2 (Varianten V+, V−), alle 548 Wörter vom Grad 2 bis 5.
- Flachheit: Der Kernanteil hängt in keinem Wort von φ ab (2·10⁻¹⁵; Wolfram exakt bis Grad 3).
- Von 8768 Komponenten je Variante sind 2200 nicht konstant. **Jede enthält genau eine Harmonische** (1672-mal Ordnung 1, 528-mal
  Ordnung 2).
- **Kandidaten im offenen Intervall (0, π/12): keine**, in beiden Varianten. Kein Kandidat im engen Fenster, keiner im weiten. λ = 0.
- Zur Einordnung: Alle Nullstellen und Extrema in [0, π/2) liegen bei π/12, π/8, π/6 und um π/4 verschoben bei π/3, 3π/8, 5π/12. Das
  sind die beiden Bäume, ihr Mittel π/8 (der Symmetriepunkt aus H225) und die Verschiebung durch den Kern bei 45°.
- Die Wolfram-Stichprobe (Wörter bis Grad 3, exakte Lösungen) gibt dieselben sechs Winkel und ebenfalls keinen Kandidaten.

**Nachträglich (k507c): warum die Menge leer ist.**
- Aus der Formel folgt: Die von z, u_α(e₁), u_β(e₂) erzeugten Elemente haben die Gestalt
  (Kernzahl) + c₁·e^{iα}e₁ + c₂·e^{iβ}e₂ + c₃·e^{−i(α+β)}e₃ mit komplexen c₁, c₂, c₃, **die nur vom Kern abhängen, nicht von α und β**.
  Geprüft bis Grad 7 (20132 Wörter je Variante): Abhängigkeit von φ unter 10⁻¹⁴, kein Anteil außerhalb e₁, e₂, e₃.
- Jede Richtung trägt also eine feste Phase. Nullstellen und Extrema liegen bei δ + arg c = k·90°. Ein Wert für φ könnte nur aus arg c
  kommen, also aus einer Zahl, die allein der Kern festlegt.
- Mit dem Kern bei 45° nimmt arg c bis Grad 7 nur Vielfache von 45° an. Die Kandidatenmenge bleibt auch bei Grad 6 und 7 leer.
- Zum Vergleich: Steht der Kern nicht bei 45° (κ = 30°, 40°, 60°), nimmt arg c 15 bis 18 verschiedene Werte an, und es entstehen
  Kandidaten (2 bis 3 im Intervall, keiner nahe x). Der Kern bei 45° ist genau die Lage, in der das Bild starr ist.

**Nicht blind, schon in der Vorab-Notiz (zählt nicht):** Die Schließbedingung aus H242 mit einer Kopie als dritter Richtung gibt
φ = π/8 − kπ/6, also wieder den Symmetriepunkt aus H225. In invarianter Form ist der Versatz die Phase 3φ = 6,803° zwischen Kern und
Richtung im Im-Sektor; mit δ_Im = 2/9 ist das π/4 − 2/3 (der bekannte Selbstbezug aus H166, keine neue Aussage).

## Hergeleitet, gesetzt, nachträglich
- **Hergeleitet (exakt, zwei Werkzeuge):** die Produktformel; A2 bis A6 als Folgerungen; A7 mit der Umkehrung; B1; die Flachheit des
  Kerns in Teil C; die Gestalt der erzeugten Elemente mit festen Phasen je Richtung.
- **Blind bestätigt:** B3 im festgeschriebenen Umfang; die leere Kandidatenmenge in C.
- **Gesetzt (unverändert übernommen):** die Bäume π/12 und π/6 mit gemeinsamem Versatz (H245, H273: der gemeinsame Versatz ist Setzung);
  der Kern bei 45° (H247: von den Daten verlangt); die Wahl der Felder entlang verschiedener Einheiten e₁, e₂.
- **Gemessene Eingabe:** φ = 0,0395773. Nichts in dieser Notiz ändert das.
- **Nachträglich:** die Vierer-Kombinationen (B3+), die Begründung über die festen Koeffizienten, die Grade 6 und 7, die Kernwinkel 30°,
  40°, 60°.

## Kontrollen
- Python (numpy) und Wolfram (exakt, eigenes Wandprodukt) stimmen in allen Teilen überein.
- Der Nullstellen-Sucher findet die sechs Winkel außerhalb des Intervalls; die leere Menge ist kein Ausfall der Suche.
- Gegenprobe zu A7: Bei Kernwinkel 30° ist |(F/√2)³ + 1| = 0,338.
- Gegenprobe zu A4: Die Phasen n ≠ 3 sind keine Automorphismen.

## Grenzen
- Teil C prüft Wörter in genau zwei Feldern entlang verschiedener Einheiten. Liegen beide Sektorfelder entlang **derselben** Einheit,
  steht im Kern die Differenz δ_R − δ_I = π/12, in der φ sich weghebt. Ein drittes Feld oder eine Kopie als Bezugsrichtung führt auf die
  Schließbedingung und damit auf π/8 (nicht blind).
- Summen von Wörtern mit Gewichten waren ausgeschlossen. Mit freien Gewichten lässt sich jeder Winkel einstellen (k459: nötiges
  Verhältnis −tan 6x); das wäre Anpassung.
- Die Aussage „arg c nur Vielfache von 45°“ ist bis Grad 7 beobachtet, nicht für alle Grade bewiesen.
- Die Sprache ordnet Bekanntes. Sie liefert keine Dynamik: Welche Phasensumme die Natur festlegt und warum, sagt sie nicht.

## Werkzeugwahl
Python (numpy) für die Aufzählung der Wörter, Fourier-Zerlegung und Kandidatensuche (`k507_test_h290.py`, `k507c_nachtrag.py`). Wolfram
Language exakt für A1 bis A7, B1 bis B3 an Beispielen und die Stichprobe zu C (`k507b_gegenprobe.wl`; Cloud-Kern, zwei Läufe; Warnungen
nur „Symbol::undefined2“ für lokale Namen, keine Rechenwarnung). Qiskit und HDL-Vergleich nicht einschlägig. QAM-Lese-Server nicht
erreichbar; keine gespeicherten Belege benutzt.

## Folge (wie vorab festgelegt)
- Kein Treffer: φ bleibt Messzahl, die Ruheregel des Autors gilt wieder. Register unverändert, OP3 offen, keine Companion-Runde aus
  diesem Thread.
- Für spätere Arbeit an φ gibt die Notiz eine notwendige Bedingung: Eine Größe, die φ festlegt, muss eine geschlossene Phasensumme sein
  (Tripel oder Vierer), und ihr Wert muss von etwas kommen, das nicht nur das Produkt und der Kern bei 45° ist. Das ist die Ruheregel
  in der neuen Sprache: Es fehlt eine Idee, die nicht nur von φ abhängt.

## Weggabel für den Autor
1. **φ ruhen lassen (Empfehlung).** Die Sprache als Ordnung behalten (sie verkürzt H237 bis H247 auf eine Formel) und bei Gelegenheit
   in den Companion aufnehmen.
2. **Die Formel als Companion-Runde.** Eine Runde, die nur Teil A enthält (Produktformel, Kopien als reelle Formen, S₃, Spin-Lift als
   Phase, Nullteiler als Nullvektoren, sechste Einheitswurzel), ohne Aussage zu φ. Braucht die Entscheidung des Autors.
3. **Vierer-Kombinationen.** Erkundung, ob die neu gesehenen Vierer-Summen in der Mischung (drei Generationen und eine Bezugsrichtung)
   eine Rolle haben. Das wäre ein neuer Strang ohne Vorbefund.

## Nummern
Vergeben: H290, k507 (k507, k507b, k507c). k507 war in H288/H289 für den Parallel-Thread vorgemerkt, wurde dort aber nicht benutzt.
Nächste frei nach diesem Thread: H291, k508 (vor Vergabe gegen `main` und offene Zweige prüfen).
