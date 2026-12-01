# Ergebnis H320 (k544): Der Tiefen-Erzeuger der Feldgleichung ist unter dem Frame-Tausch J nicht ungerade; ein Halte-Fluss für M steht nicht in D_θ, und kein Gewicht des Bestands trifft 0,844

**Datum:** 2026-12-01. **Vorab:** `Vorab_H320_J_ungerader_Fluss.md` (Commit d77ce3a, vor der Rechnung).
**Urteil: widerlegt** (K1 erfüllt, K2 nicht, K3 nicht). Teil A war **nicht blind**, Teil B **blind**, in Teil C war die Liste vorab fest.
OP1 bleibt offen, das Register bleibt beim Zählpostulat.

## Werkzeuge und Prüfungen
- `k544_test_h320.py` → `k544_out.txt` (Python, numpy, sympy; Sedenionen-Produkt wie k542; sechs Winkel θ, sieben Basisrichtungen und
  20 Zufallsrichtungen). Keine Warnungen.
- `k544b_gegenprobe.wl` → `k544b_out.txt` (Wolfram Language, exakt, eigenes Cayley-Dickson-Produkt; Wirkung von J3 symbolisch für allgemeines
  p ∈ Im 𝕆 und θ). Alle gemeinsamen Aussagen stimmen. Meldungen (Symbol::undefined2, General::messages) stehen in der Ausgabedatei; kein
  Wert ist betroffen.
- Wahl der Werkzeuge: Wolfram für die Operator-Identitäten, Python für die Stichproben. Qiskit und HDL-Vergleich nicht einschlägig.
- Grenzen: vier vorab gewählte Fortsetzungen von J auf 𝕊; D_θ ohne Massenterm und ohne Kopplung; die Zuordnung der Mode zur Höhenlinie ist
  die Lesart aus H318.

## Ergebnis nach Teilen

| Teil | Befund | Kriterium | Entscheidung |
|---|---|---|---|
| A | J-ungerader Fluss a·V_i − c·V_j: fester Punkt t* = tanh(η_m/2) mit v_m = a/c = tanh η_m, unabhängig von der Tiefe. Lichtartige Mode (c = a): doppelter fester Punkt beim Lichtpunkt. M bei β_sym verlangt v_m ∈ [0,843767; 0,844352]. | Bericht | nicht blind |
| B1 | Von den vier Fortsetzungen erhält **nur J3** (Kern z ↦ i·z̄, Richtungen w ↦ i·w̄) die Algebra der Tiefen-Erzeuger. J1, J2, J4: Rest √7, Koeffizient ¾. | K1 | **erfüllt** (blind) |
| B1 | J3·L(e₈)·J3⁻¹ = −L(e₈); J3·L(e₈)L(u_θ)·J3⁻¹ = +L(e₈)L(u_{−θ}); J3·L(u_θ)·J3⁻¹ = −L(u_{−θ}) (symbolisch, allgemeines p und θ). | – | blind |
| B2 | Symbol a + b·L(u_θ) + c·L(e₈) ↦ a − b·L(u_{−θ}) − c·L(e₈): J3 bildet Lösungen von D_θ auf Lösungen von D_{−θ} ab, mit x_n ↦ −x_n und x₈ ↦ −x₈. | – | blind |
| B3 | Nach x₀ = it: antilinear (Bestand) bleibt der ganze Erzeuger fest (bis auf θ ↦ −θ); linear wechselt nur der Zeit-Anteil das Vorzeichen. In keinem Fall J-ungerade. | K2 | **nicht erfüllt** (blind) |
| C | 0 von 12 Kandidaten im Fenster; nächster √3/2 mit β = 1/√3, 38 Fensterbreiten daneben. Kontrolle: 0 Treffer in 13 verschobenen Zielen. | K3 | nicht erfüllt |

## Urteil nach den festen Kriterien
- **K1 erfüllt.** Die Fortsetzung in der Sprache ℂ ⊕ ℂ⁷ (H290) ist die einzige der vier, unter der die Feldgleichung ihre Form behält.
- **K2 nicht erfüllt.** Unter dieser Fortsetzung ist der Tiefen-Erzeuger gerade (antilinear, wie der Bestand J_B führt) oder gemischt
  (linear). Ein J-ungerader Erzeuger bräuchte die Einheit L(u) ohne den Faktor L(e₈); die kommt in D_θ nicht vor.
- **K3 nicht erfüllt.**
- **Widerlegt** nach der Vorab-Regel.

## Was die Rechnung zeigt
1. **J ist in der Feldgleichung eine Raumspiegelung mit θ ↦ −θ.** J3 kehrt die Tiefe x₈ und die Richtung x_n um und führt D_θ in D_{−θ}
   über. Das ist eine saubere Symmetrie der Gleichungsfamilie, aber nicht der Tausch t ↦ 1/t der Höhenlinie: Dort sind Drehung und Dehnung
   ungerade und der Schub gerade (H319); hier ist der Zeit-Anteil ungerade und der Raum-Anteil gerade.
2. **Das Halte-Bild und die Lesart aus H276 schließen sich aus** (Teil A). Soll M der feste Punkt eines J-ungeraden Flusses sein, muss die
   Mode zeitartig sein mit v_m = 0,8440; die Tiefe spielt dann keine Rolle. Die Lesart ½ ln 3 braucht dagegen eine lichtartige Mode
   (v_m = 1 auf ein halbes Prozent, H319) und die feste Tiefe ½ ln 3. Ein J-ungerader Fluss mit lichtartiger Mode hält nur den Lichtpunkt.
3. **Kein Gewicht.** 0,8440 = tanh 2ε ist β umgeschrieben; keine der zwölf Zahlen des Bestands kommt in die Nähe des Fensters.
4. **Nachträglich (zählt nicht):** θ ↦ −θ unter J heißt, dass der Tausch die zwei Händigkeiten der Familie D_θ vertauscht. Nur θ = 0 ist
   J-fest. Ob das mit dem Sektortausch (H273, H281) zusammenhängt, ist nicht geprüft.

## Hergeleitet, gesetzt, nachträglich

| Größe | Status |
|---|---|
| J3 erhält die Algebra der Tiefen-Erzeuger; J1, J2, J4 nicht | **hergeleitet** (blind, exakt) |
| J3: L(e₈) ungerade, L(e₈)L(u_θ) ↦ L(e₈)L(u_{−θ}), D_θ ↦ D_{−θ} mit Spiegelung von x_n und x₈ | **hergeleitet** (blind, exakt) |
| Tiefen-Erzeuger von D_θ nicht J-ungerade | **hergeleitet** (blind) |
| fester Punkt t* = tanh(η_m/2) eines J-ungeraden Flusses; lichtartig ⇒ Lichtpunkt | **hergeleitet** (nicht blind) |
| Auswahl der vier Fortsetzungen; Zuordnung Mode ↔ Höhenlinie | **gesetzt** (Wahl des Prüfers bzw. Lesart H318) |
| „M ist fester Punkt eines Flusses“ | **gesetzt** (Bild des Autors, H319); ohne Stütze in D_θ |

## Bilanz der Setzungen (Fortschreibung H311 bis H319)
- **Gesetzt war** in H319: ein J-ungerader Fluss mit Gewicht 1/0,8440 hält M.
- **Hergeleitet ist jetzt:** Die Feldgleichung enthält diesen Fluss nicht, und das Bild verträgt sich nicht mit der Lesart ½ ln 3.
- **Die offene Wahl** ist nicht gewandert, sie ist an dieser Stelle geschlossen: Der Strang „Halte-Gesetz aus D_θ“ hat keinen Kandidaten.
- **Ist das Ziel selbst gesetzt?** Ja (β_sym Postulat, ½ ln 3 nachträglich).
- **Entsteht die Frage nur in einer gewählten Zerlegung?** Zum Teil: „Halten“ setzt voraus, dass β_sym eine dynamische Größe ist. Im
  Bestand ist es eine Zählgröße (H319 Teil C).

## Festschreibung (unverändert)
Zählpostulat β = 0,5494056, m_W = 80,3615 GeV (Register). Lorentz-Lesart β = ½ ln 3, m_W = 80,3572 GeV (Alternativlesart).

## Nummern
H320, k544, k544b. Nächste freie Nummern in diesem Thread: H321, k545 (H322 und k550 ff. sind an den Thread „Zeitrichtung aus dem ersten
Stoß“ vergeben).
