# H404 · Sind S6 („Fluss von G = Zeit“) und S7 („positive Frequenz“) eine einzige Wahl? Ergebnis

03.12.2026. Die Vorab-Notiz `Vorab_H404.md` (828d273) wurde vor der Rechnung committet.

Dateien:
- Katalog: `k632_katalog.md` (A: 19 Stellen der Kette S6/S7, B: 7 Stellen mit anderer Bedeutung, C: Wiedergaben, D: Tabelle).
- Rechnung: `k632_test_h404.py` → `k632_out.txt`.
- Wolfram-Gegenprobe: `k632b_gegenprobe.wl` → `k632b_out.txt`. Rückgabewert Null. Warnungen nur `Symbol::undefined2` und `General::messages`.

Python und Wolfram stimmen in allen gemeinsamen Größen überein. Qiskit wurde nicht verwendet.

## Urteil: trägt

S7 ist keine eigene Setzung. Unter S6 (die Zeitentwicklung ist der Fluss von c·G mit c ≠ 0) ist die Einheit, die „positive Frequenz“ festlegt, eindeutig. Sie dreht mit sign(c) mit. Alle drei Teile des Vorab-Kriteriums sind erfüllt:

- **A (nicht blind, exakt):** G hat auf 𝕊 und auf S keinen Nullraum. Die Eigenwerte von −G² sind 9/4 (Kern) und 1/4 (Richtungen).
  - Der Kommutant von G hat Dimension 100, also gl(1, ℂ) ⊕ gl(7, ℂ).
  - Jedes orthogonale J mit J² = −1 und [J, G] = 0 hat die Form J₀·K, mit K einer Involution je Eigenraum. Die Energie ist dann K·|G|.
  - Positiv ist sie genau für K = 1. Die Positive-Frequenz-Einheit ist also eindeutig: I = sign(c)·R(e₈) mit H = I·cG = |c||G| > 0, und G/|G| = −R(e₈) exakt.
  - Die Stichprobe (2000 zufällige J im Kommutanten) bestätigt das. Das Ergebnis ist in Lage N und Lage G gleich.
- **B (blind, Katalog):** Jede Stelle, die S7 auf eine Zeitentwicklung anwendet, meint den Fluss von c·G. Wo sie das Vorzeichen nennt, bindet sie es an den Zweig bzw. an c > 0. Ausdrücklich so steht es in H325 („im Spiegelzweig ist die positive Einheit −I“) und in H327 („positive Frequenz bei c > 0“). Die Stellen mit einem scheinbar eigenen Vorzeichen sind keine eigene Wahl:
  - **Feste Einheit I = +R(e₈) ohne Zweigangabe** (H326, H328, H329, H331, H340, H341): Diese Tests rechnen alle im Zweig c > 0 und übernehmen die Einheit aus H325. Für c < 0 wäre die Einheit −I (Rechnung C1: Abstand 4). Das ist eine Schreibweise unter c > 0, keine zweite Wahl.
  - **Vorzeichen in x₀ = ±it** (H318, H327): Das ist die Orientierung der Tiefe. Festgelegt ist nur das Produkt c · s (H327 Teil C, hier C3), und das gehört zu S6.
  - **J_c-Konvention in H401:** Sie gehört zur W-Ablesung mit L. Diese wird außerhalb der W-Kette nicht gebraucht (H403), und der Strang ist angehalten.
  - **Phasenrate c·sign(z)** (H343, H345 k572c): z ist keine Frequenzgröße. Im reellen Feld ist der Anteil positiver Frequenz exakt ½, unabhängig von z (C6).
  - **Andere Bedeutungen:** Konforme Zeit oder Minkowski-Zeit ohne G (B1–B3, B6), „imaginäre Zeit-Einheit it“ (B4) und „Zeiteinheit“ als Maßeinheit (B5) sind nicht S7.
- **C (blind, rechnend):**
  - Für die Lösungen f = S(c·t)·exp(−i·c·s·x₈·A₈)·F₀ ist der Anteil positiver ∂_t-Frequenz genau der Anteil I = +i mit I = sign(c)·R(e₈). Das gilt für alle vier Paare (c, s) mit Projektorabstand 0, exakt in Wolfram und per FFT.
  - Unterscheiden lassen sich die beiden Begriffe nur ohne S6, also bei ebenen Wellen, die nicht an S(c·t) gebunden sind. Dort tritt bei Ω > 0 sowohl I = +i als auch I = −i auf. Mit einer festen Einheit bei c < 0 oder mit L(e₈) als Einheit unterscheiden sie sich ebenfalls.
  - Genau das ist die Rolle von S6: Ohne S6 legt „positive Frequenz“ nichts fest, mit S6 ist sie die Spektralbedingung der Quantenmechanik.

Nach der Abgrenzung, die in der Vorab-Notiz vor der Rechnung festgelegt wurde, ist die Spektralbedingung (Energie ≥ 0, Konvention e^{−iΩt}) ein Axiom der Quantenmechanik und kein Eintrag der Liste. S7 folgt damit aus S6, und **die Zahl der strukturellen Setzungen sinkt von 11 auf 10**.

## Berichtigung zur Vorab-Notiz
Die Vorab-Notiz schreibt J₊ = sign(c)·G/|G| mit dem Kriterium „−J·G ≥ 0“. Das ist das Negative der Konvention des Bestands. Der Bestand nutzt G = −I·H, e^{−iΩt} und H = I·G > 0 (H325), also I = +R(e₈) = −G/|G| bei c > 0.

Beide Strukturen sind eindeutig und zueinander das Negative. Der Unterschied ist das Vorzeichen der Fourier-Konvention, nicht der Mathematik. Am Urteil ändert das nichts, weil das Kriterium die Eindeutigkeit verlangt, nicht ein bestimmtes Vorzeichen. Gültig ist ab hier die Konvention des Bestands: I = sign(c)·R(e₈).

## Hergeleitet / gesetzt / nachträglich
- **Hergeleitet:**
  - Die Positive-Frequenz-Einheit von c·G auf 𝕊 ist eindeutig, nämlich I = sign(c)·R(e₈) (exakt, mit Strukturbeweis).
  - Positive ∂_t-Frequenz und I = +i fallen auf der ganzen Lösungsfamilie des Flusses zusammen.
  - Kein Gebrauch von S7 im Bestand trägt ein Vorzeichen, das nicht an sign(c) bzw. am Zweig hängt.
- **Gesetzt (bleibt):**
  - S6, neu gefasst: „c ≠ 0, und die Zeitentwicklung ist der Fluss von c·G“.
  - Das Vorzeichen von c ist an die Orientierung der Tiefe gebunden (H327) und für sich nicht beobachtbar (H325: sin δ_CP < 0 relativ zur Zeit-Einheit in beiden Zweigen).
  - Die Spektralbedingung der Quantenmechanik gilt als Axiom, nicht als Eintrag.
- **Nachträglich:**
  - Im Bestand gibt es zwei i: das der Ladung (abstrakt, außerhalb von 𝕊, H343) und die Zeit-Einheit R(e₈) in 𝕊. S7 ist deshalb als Wahl des Teilraums der Komplexifizierung zu lesen, auf dem das abstrakte i gleich I ist. Das ist die übliche Konstruktion des Ein-Teilchen-Raums. Die Gleichsetzung „Ladungs-i = I“ als Operator auf 𝕊 trägt der Bestand nicht (H343), und S7 braucht sie nicht.
  - Die Spannung aus H401 heißt jetzt: Die W-Ablesung mit L hat bezüglich der Zeit aus S6 auf den Richtungen negative Frequenz. Sie steht also gegen S6 selbst, nicht gegen einen eigenen Eintrag S7. Für die Zählung ändert das nichts, denn W ist angehalten und wird außerhalb der Kette nicht gebraucht (H403).
  - ±L(e₈) liegt im Kommutanten von G, ist aber nicht die Polar-Einheit. Die Energie hat dort gemischte Vorzeichen (Kern ±3/2, Richtungen ∓½). Das ist der H401-Befund als Fall der Eindeutigkeit.

## Seed-Liste
**Gesunken: 7 Zahlen, 2 Bits, 10 strukturelle Setzungen** (vorher 11).
- **S7 („positive Frequenz“) entfällt.** Er geht in S6 auf, neu: „c ≠ 0, und die Zeitentwicklung ist der Fluss von c·G; positive Frequenz bezüglich dieser Zeit (Spektralbedingung der Quantenmechanik) legt i = sign(c)·R(e₈) fest, H404“.
- **Die Nummern bleiben stehen,** damit Verweise gültig bleiben. S7 wird als „entfallen (H404)“ geführt.
- **Verweise auf S7** in H325, H343 und H401 lesen sich ab jetzt als S6.

## Grenzen
- **Teil A ist nicht blind.** Die Eindeutigkeit der Polar-Einheit ist Lehrbuch, und H325 hatte sie auf 𝕊 schon gerechnet. Neu sind nur der Strukturbeweis über den Kommutanten und die Abhängigkeit von sign(c).
- **Teil C** rechnet die homogene Familie in x₁…x₇, nicht die volle Feldgleichung mit x_i-Abhängigkeit.
- **Katalog:** Gelesen wurde nur das Repo, nicht Issues, die QAM-Datenbank oder den lokalen Ordner. Umschreibungen wie „Energie ≥ 0“ sind nur zum Teil erfasst.
- **Abgrenzung:** Das Urteil hängt an der vorab festgelegten Abgrenzung „Spektralbedingung = Axiom der Quantenmechanik, kein Eintrag“. Wer sie als Modellsetzung zählt, bekommt „trägt teilweise“: S7 wäre dann zu „Spektralbedingung“ umbenannt, und die Zahl bliebe gleich.

## Weggabel (für den Autor)
(a) **Die Senkung festschreiben** (Empfehlung): S6/S7 in der Seed-Liste zusammenlegen, wie oben beschrieben. H404 kommt in die nächste Runde v5-r12.
(b) Die Abgrenzung anders ziehen und die Spektralbedingung als Eintrag zählen. Dann ist S7 umbenannt, und die Zahl bleibt 11.

Als nächster Kandidat nach demselben Muster bietet sich S5 gegen S6 an (Hand L gegen die Uhr R). Nach H404 ist das genau die verbleibende Spannung aus H401.
