# Vorab-Notiz H547: Folgt Z2 (Kern bei 45°, K = ⅔) aus der Blattvertauschung der Wand-Überlagerung?

**Stand:** 11.12.2026, vor der Rechnung festgelegt. **Überwiegend nicht blind:** Die Algebra auf dem Kern (Teile a und b) steht nach einer
Überschlagsrechnung fest und wird unten als Erwartung genannt. Blind sind die Rechnung auf ganz 𝕊 (16×16), die Wirkung auf die Kopien (Teil d) und
die Auszählung, welche Zustandswirkung der Monodromie die Skripte der Wandkette tatsächlich benutzen (Teil c). Anlass: Auftrag des Autors vom
11.12.2026 („dann mach die jetzt“). Der Strang Z2 war am 03.12.2026 angehalten; dieser Test nimmt ihn nur für diese eine Frage auf.
Nummern: H547, k816 (gegen `origin/main` geprüft, keine offenen PRs; H546/k815 im selben Zug vergeben). Modell für Hypothese, Kriterium und Urteil:
Claude Fable 5.2 (Cloud-Thread); Ausführung der Rechnung: kleines Modell und Wolfram.

## Frage
Z2 der Seed-Liste: Der Kernzustand liegt bei 45°, gleichwertig K = ⅔. Nach H386 folgt das aus „Kern fest unter J_B“ (S1 auf dem Kern) und einem
gesetzten Vorzeichen β > 0; nach H387 bis H389 ist zusätzlich offen, welcher Kompensator im Kanal von 𝓗_C steht (J_B = L8·C, X = R8·C oder
J_L = L8⁻¹R8). Die Wandkette (k776, v5-r48) führt J_B als Decktransformation k = σ_x einer zweifachen Überlagerung, deren Verzweigungsort die Wand
u² = 0 ist, und k778/H539 führt die Monodromie als diag(+1, −1) auf B± = (CC ± AA)/√2. Geprüft wird: Ist „Kern bei 45°“ dieselbe Aussage wie
„der Kernstrahl ist unter der Monodromie eindeutig“, und legt der Bestand diese Forderung samt der Zustandswirkung der Monodromie fest?

## Vorwissen geprüft
- **H380, H386 (k614):** Kern 45° ⇔ fair unter Zeitumkehr; J_B = L8·C ist auf dem Kern σ_x, auf 𝕊 Involution 8 gegen 8, antilinear bezüglich
  i := L8, J_B G J_B⁻¹ = −G; K = ⅔ exakt bei 1 gegen 1; Vorzeichen β > 0 gesetzt; „Koide-Kern = fester Punkt von J_B“ ist Setzung (H319, T1).
- **H387 bis H392 (k615 bis k620):** Kompensator-Weggabel; Klein-Gruppe {1, J_B, X, J_L} mit X = R8·C, gemeinsamer Fixstrahl nur der 45°-Strahl
  (H389); der Bestand nennt keine Symmetrie, die den Kanal wählt (H390); Kern-Gruppe D4, nur 0° und 45° stationär (H392). Strang angehalten.
- **k776 bis k778, k781, k787 (v5-r48, v5-r51):** Wand = Verzweigungsort; Blattvertauschung als Konjugation mit k (k776 P2), als −j = k·j·k
  (k777 P6) und als Ad_d(π) mit d = exp(−θi/2) (k787 P1); Monodromie auf B± als diag(+1, −1) (k778 P8); Annahmen I1 (Blatt e₊ = CC, e₋ = AA) und
  I2 (Monodromie ist Blattvertauschung). k776 nennt die Zuordnung k ≙ J_B ausdrücklich „Zuordnung, keine Herleitung“. Keine dieser Runden nennt
  Z2, Koide oder OP3.
- **k783:** Die sechs (1,1)-Kopien liften einzeln, keine Kopienpaarung; Träger der Generationen ohne Anschluss.
- **H290, H237:** Kopien = reelle Formen von ℂ⁷ bei Phasen kπ/3; (F/√2)³ = −1 ⇔ Kern bei ±45°.
- **Suche** nach „Decktransformation“, „Blattvertauschung“, „Monodromie“ zusammen mit „Z2“, „K = ⅔“, „Koide“, „45°“ in `notes/research/` und
  `wiki/`: kein Test dieser Verbindung.
- **Gesamtbild:** berührt OP3 (Überlappung ½, Z2) und die Wandkette. **Zurückgestellte Ideen:** kein Auslöser trifft zu.

## Aufbau
Skript `k816_deck_kern_z2.py` (Python, numpy/sympy), Ausgabe `k816_out.txt`; Gegenprobe `k816b_gegenprobe.wl` (Wolfram, exakt),
Ausgabe `k816b_out.txt`. Sedenionen per Cayley–Dickson wie k617: L8, R8, C = diag(1⁸, −1⁸), J_B = L8·C, X = R8·C, J_L = L8⁻¹R8,
G = −½L8 − R8, Kern = span{e₀, e₈}, Kernwinkel t für den Strahl cos t·e₀ + sin t·e₈.

1. **Träger.** Geprüft wird, ob (i, j, k) = (L8, C, J_B) und (R8, C, X) auf ganz 𝕊 die Relationen der Wandalgebra erfüllen
   (i² = −1, j² = k² = 1, paarweise antivertauschend, k = ij bis auf Vorzeichen) und ob die Konjugation mit k die Blätter e± = ½(1 ± C) vertauscht.
   Gegenprobe: J_L erfüllt das nicht (auf dem Kern die Eins).
2. **Dualität.** Ad_d(θ) mit d = exp(−θ·L8/2): Wirkung auf C und J_B auf 𝕊; Wirkung von d(π/2) auf den Kernstrahl; Vergleich von d(θ) mit dem
   Fluss S(t) = exp(tG) auf dem Kern.
3. **Zwei Zustandswirkungen der Monodromie.** Auf Operatoren geben die Konjugation mit k und Ad_d(π) beide j ↦ −j. Auf Zuständen sind es
   verschiedene Abbildungen: (M_k) ψ ↦ kψ, also J_B; (M_i) ψ ↦ d(π)ψ, also −L8. Für beide: Ordnung, Wirkung auf k, invariante reelle Strahlen im
   Kern und auf 𝕊, Wert von K auf den invarianten Kernstrahlen (K aus dem Kernwinkel wie in k614).
4. **Lesart LK (benannt, nicht im Bestand):** e₀ ≙ Blatt CC, e₈ ≙ Blatt AA (Fortsetzung von I1 auf das Kern-Paar). Unter LK wird geprüft, ob
   B± genau die Kernstrahlen bei ±45° sind und ob M_k dort diag(+1, −1) ist (k778 P8).
5. **Auszählung im Bestand.** In den Skripten k776, k777, k778, k779, k781, k787, k788 wird je Stelle notiert, welche Zustandswirkung benutzt ist
   (M_k, M_i, nur Operator-Ebene). Ergebnis als Tabelle mit Datei und Zeile.
6. **Kopien.** Die reellen Formen von ℂ⁷ bei Phasen kπ/3 (H237/H290, komplexe Struktur L8 auf den Richtungen): Bild unter J_B, X, C und unter
   −L8; ist das Kopien-Tripel als Menge invariant?

Kontrollen V0 (Schranke 1e-12, sonst Abbruch): Konstruktion wie k617 (L8² = −1, [L8, R8] = 0, J_B² = J_L² = 1, Kernblöcke J_B = σ_x, J_L = 1,
C = σ_z); Eigenwertzahlen J_B 8 gegen 8, J_L 2 gegen 14; J_B G J_B⁻¹ = −G.

## Frame und Versatz
- Werkzeug: Pfad durch den Kern und Kernzustand (Matrixzeile `kern_pfad_e8`, Rechen-Frame M, Status offen) für die Kernseite; die Wandseite
  läuft in der Wandalgebra ohne Einheiten. Verglichen werden nur Operatoren und Strahlen im Kern, kein Messwert; K = ⅔ wird als Lage des
  Kernwinkels geführt, die Koide-Zahl der geladenen Leptonen wird nicht neu ausgewertet.
- J_B ist vom Typ Zeitumkehr (antilinear bezüglich L8, z ↦ i·z̄ auf dem Kern), −L8 ist die Viertelphase (z ↦ −iz). Die zwei werden getrennt
  geführt; genau ihr Unterschied ist Gegenstand von Teil c.
- Die Paarzustände CC, AA aus k778 leben im Paarraum der Dephasierungs-Notiz, nicht im Kern; verbunden werden sie nur über die benannte Lesart LK.

## Hypothesen und Kriterien
- **H547a (Träger; nicht blind auf dem Kern, blind auf 𝕊).** **Erfüllt**, wenn beide Tripel aus Schritt 1 die Relationen auf ganz 𝕊 exakt
  erfüllen, die Konjugation mit J_B und mit X die Blätter vertauscht und J_L es nicht tut.
- **H547b (Gleichwertigkeit; nicht blind).** Erwartung: Unter M_k sind die invarianten reellen Kernstrahlen genau ±45°, beide mit K = ⅔; unter
  LK sind das B+ und B−. **Erfüllt**, wenn das exakt gilt. Dann ist Z2 gleichwertig mit „der Kernstrahl ist unter der Monodromie M_k eindeutig“.
- **H547c (legt der Bestand das fest? entscheidend, teils blind).** Zwei Prüfungen. (c1) Zustandswirkung: **eindeutig**, wenn die Auszählung aus
  Schritt 5 an allen Stellen dieselbe Zustandswirkung zeigt und die andere durch eine Bestandsaussage ausgeschlossen ist; sonst **nicht
  eindeutig**. Erwartung: M_i (aus k787 P1, d(π) = −L8) hat im Kern keinen invarianten reellen Strahl und Ordnung 4, steht also gegen M_k.
  (c2) Forderung: Gibt es eine Bestandsaussage, die Eindeutigkeit des Kernstrahls unter der Monodromie verlangt? Vorab festgelegte Kandidaten:
  k776 P5 (alle Frames deck-fest), I2, H319/T1 (Setzung). Gegenkandidat: H539 führt B− (Eigenwert −1) als physikalischen Zustand, und unter LK
  sind auch e₀ und e₈ zulässige Paarzustände. (c2) gilt als **erfüllt**, wenn ein Kandidat die Forderung für den Kern trägt, ohne selbst
  Setzung oder Zuordnung zu sein.
- **H547d (Reichweite; blind).** **Besteht**, wenn dieselbe Forderung auf den Richtungen nichts Falsches verlangt: Das Kopien-Tripel muss unter
  der Zustandswirkung als Menge invariant sein oder die Forderung muss sich aus einem Bestandsgrund auf den Kern beschränken. Erwartung offen.
- **Urteilsregel.** **Trägt** (Z2 fiele): a, b, c1 eindeutig, c2 erfüllt, d besteht, und LK folgt aus dem Bestand. **Trägt teilweise:** a und b
  erfüllt, und die Wandkette legt wenigstens eines neu fest, was bisher offen war (zum Beispiel den Kanal in der Klein-Gruppe aus H389 oder das
  Vorzeichen β aus H386), unter einer benannten Lesart. **Nur umbenannt** (zählt nach Wortlaut als widerlegt): a und b erfüllt, aber c1 nicht
  eindeutig oder c2 nicht erfüllt, und nichts bisher Offenes wird entschieden; dann ist „Kern monodromie-eindeutig“ ein neuer Name für T1.
  **Widerlegt:** a oder b nicht erfüllt.

## Folge
- **Seed-Liste:** Der Test könnte Z2 senken (bei „trägt“: 5 Zahlen). Bei jedem anderen Urteil bleibt die Zahl gleich (6 Zahlen, 1 Bit,
  8 Setzungen); die Lesart LK würde bei „trägt teilweise“ als benannte Lesart an der Z2-Zeile vermerkt, nicht als neuer Eintrag gezählt.
  Die Ergebnis-Notiz sagt, ob die Zahl gesunken, gleich oder gestiegen ist.
- Register v5.13.0 wird nicht berührt. OP3 bleibt in jedem Fall offen (Träger der Generationen und Kerngröße sind nicht Gegenstand).
