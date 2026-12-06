# Vorab H487 · Warum ist die Summe der Zählung gleich 1?

Datum 06.12.2026 (01:10 MEZ), vor der Rechnung festgeschrieben. Rechnung k718 (Python, sympy/numpy/mpmath), Gegenprobe k718b (Wolfram,
exakt). Ordner `summe_eins_h487/`. Modell: Fable für Hypothese, Kriterium, Vorwissen und Urteil; Rechnung durch ein kleineres Modell.
Anlass: mögliche nächste Frage aus `tiefe_fluss_jb_h486/Ergebnis_H486.md`; der Autor hat sie auf der Karte gewählt („Warum Summe = 1? (H487)“).

**Blindheit: überwiegend nicht blind.** Beim Schreiben dieser Notiz sind auf Papier entstanden: (i) Σ_{k≥1} N·q^k = 1 ⇔ q = 1/(N + 1) ⇔
tanh η = N/(N + 2) mit q = e^{−2η}; für N = 2 also tanh η = ½. (ii) Für jede Einheit J mit J² = 1 ist ½ + J = (√3/2)·J·e^{ηJ} mit
η = ½ ln 3 (steht schon in H288), mit den Eigenwerten 3/2 und −½, Verhältnis der Beträge 1/3. (iii) Mit festem q = 1/3 ist
Σ_{k≥1} N·3^{−k} = N/2, also gleich 1 genau für N = 2. Blind sind K2 (Turm: welches J, auf welchen Zuständen), die Varianten in K3 und K4.

## Vorwissen geprüft
- **Zählregel** (r67.P, H47; `notes/research/v4_10_0_r63_r64/llm/Ergebnis_H47_Zaehlregel_beta_sym.md`): Σ_j 2·exp(−2πγ·a(j)) = 1, aus der
  Literatur übernommen (Meissner-Gleichung), als Postulat S2 geführt; kein Grund für „= 1“ im Bestand (k717 K4).
- **H288** (`eingabe_halb_h288/`): G = −L(e)·g, g = ½ + J mit J = L(e)⁻¹R(e); g = (√3/2)·J·exp(p₀J), p₀ = ½ ln 3; Gewichte ½ : 1 eindeutig
  in allen 28 nicht assoziativen Mustern (hergeleitet); Portgewichte 3/2 und −½; die glatte Fläche (k + 1)/2 mit Gewicht 2 gibt 1/γ = ½;
  gesetzt bleibt, dass die Wand zu M die Rapidität von G trägt.
- **H375**: Abklingraten Kern 3/2, Richtungen ½, Verhältnis 3 : 1 ⇒ ½ ln 3 über H275.
- **H387–H389** (`ein_kompensator_messung_h389/`): zwei Kompensatoren J_B und L8⁻¹R8; sie vertauschen und stimmen nur auf dem 45°-Strahl
  überein; der Bestand wählt den Kanal nicht.
- **H359, H415** (`hc_gewichte_h359/`, `s10_s2_kette_h415/`): S10 gibt die Gewichte (1 ± mz)/2 und die Bornsche Regel; mit S2 nur bei m = 0
  verträglich.
- **H316**: Nähe von Zählpostulat und ½ ln 3 nur bei Gewicht 2 und allen Spins. **H486**: e^{−2η} = 1/3 aus zwei abklingenden Zuständen je
  Spin; e^{sJ_B} = Schub R → M. **H472**: Spin 0 hat bei Casimir die Fläche 0.
- Aus Vorwissen (Literatur, hier nicht geprüft): In der Zählung der Schleifen-Quantengravitation ist „= 1“ der Pol der Summe über beliebig
  lange geordnete Folgen von Durchstoßpunkten, 1/(1 − f).
- Nicht gefunden: die Aussage „mit dem Verhältnis 1/3 aus G ist die Summe genau für Gewicht 2 gleich 1“.

## Hypothese
„Summe = 1“ ist keine eigene Setzung, sondern mit Gewicht 2 dieselbe Aussage wie die Eingabe ½ von G: Der Faktor je Grad ist das
Verhältnis 1/3 der zwei Eigenwerte von ½ + J (hergeleitet in H288), und mit diesem Faktor summieren sich die Gewichte q^k über alle Spins
genau dann zu 1, wenn es zwei Zustände je Spin gibt. Die Gewichte (1/3)^k sind dann eine Wahrscheinlichkeitsverteilung über (Spin, Seite):
auf jeder Stufe drei gleich gewichtete Ausgänge, „endet auf der einen Seite“, „endet auf der anderen“, „geht eine Stufe tiefer“. Zu prüfen
ist, ob das Verhältnis 1/3 an den P-Zuständen wirklich aus dem G des Bestands kommt (Kanal J_B gegen L⁻¹R) und ob die Normierung eine Regel
des Bestands ist.

## Aufbau und Kriterien
Kern-Ebene, Sym^k (k = 1 … 8), Turm (n = 4, k ≤ 5; n = 8, k ≤ 3), Leitern S_k, W_k wie in k716/k717. u = x₀ + x_e, v = x₀ − x_e.
- **K1 (Identitäten, nicht blind):** (a) Σ_{k≥1} N·q^k = 1 ⇔ q = 1/(N + 1) ⇔ tanh η = N/(N + 2); dieselbe Bedingung als „Spin 0 (ein
  Zustand, Gewicht 1) trägt die Hälfte des Gesamtgewichts“, als „Verhältnis angeregt : Grundzustand = (1 − tanh η)/tanh η = 1“ und als Pol
  von 1/(1 − f). (b) ½ + J = (√3/2)·J·e^{ηJ} für J = Matrix von J_B; Eigenwerte auf u, v; Wirkung von Sym^k(½ + J_B) auf u^k, v^k und das
  Verhältnis der Beträge (erwartet 3^{−k}). (c) Σ_{k≥1} N·3^{−k} = N/2. (d) Selbstkonsistenz für allgemeines Gewicht a im Lift (a + J,
  tanh η = a) und N Zustände: N/(N + 2) = a; mit N = 2a + 1 nur a = ½. **Erfüllt**, wenn alles exakt gilt.
- **K2 (Turm, blind):** (a) J_R = L(e)⁻¹R(e): G = −L(e)(½ + J_R) (Rest); J_R auf Kern und Richtungen; J_B auf dem Kern; Kommutator; auf
  welchen Vektoren stimmen J_R und J_B überein (erwartet nur 1 + e, also u). (b) Substitution mit ½ + J_B auf W_k: Eigenwerte, Verhältnis
  an den P-Zuständen. (c) Substitution mit ½ + J_R auf S_k und auf den reinen Richtungs-Potenzen: Eigenwerte, Verhältnis Richtung : Kern
  je Grad. (d) G_B := −L(e)(½ + J_B) gegen G: Abstand, Spektrum. **Erfüllt**, wenn das Verhältnis 3^{−k} an den P-Zuständen aus dem G des
  Bestands (Kanal J_R) folgt, nicht nur aus der Ersetzung J_R → J_B.
- **K3 (Normierung wählt N, teils blind):** Mit q = 1/3: Summe über k ≥ 1 für N = 1, 2, 3, N = k + 1, N = 2⌈k/2⌉; mit Casimir-Exponent
  3^{−√(k(k+2))} und mit (k + 1); dazu für die Zählregel des Registers das Gewicht von Spin 0 gegen die Summe ab Spin ½. **Erfüllt**, wenn
  unter den vorab genannten Zählungen genau N = 2 mit dem Exponenten k die Summe 1 gibt.
- **K4 (Bestand, Fundstellen):** (a) Ist die Eingabe ½ hergeleitet, und was ist bei ihr gesetzt (H288, H345, H406)? (b) Führt der Bestand
  eine Normierung von Wahrscheinlichkeiten, die auf (Spin, Seite) anwendbar ist (S10, H359, H415), oder die Folgen-Lesart (Pol)? (c) Legt
  der Bestand den Kanal fest (H387–H389)? **Erfüllt**, wenn (a) bis (c) ohne neue Setzung auskommen.
- **K5 (Kontrolle):** N = 2 mit Casimir: β = 0,5494056; ½ ln 3 = artanh ½.

## Urteil, vorab festgelegt
- **trägt:** K1 bis K4 erfüllt. Dann folgt „Summe = 1 mit Gewicht 2“ aus der Eingabe ½ und einer Normierung des Bestands.
- **trägt teilweise:** K1 und K3 erfüllt, K2 oder K4 nicht. Dann gilt exakt „mit dem Faktor 1/3 ist die Summe genau für Gewicht 2 gleich
  1“, aber Faktor (Kanal, Wand trägt die Rapidität von G) oder Normierung bleiben gesetzt.
- **widerlegt:** K1 oder K3 verletzt.

## Seed-Liste
Stand 6 Zahlen, 1 Bit, 8 Setzungen. Senken könnte der Test den Teil „Gewicht 2“ von S2 nur bei „trägt“ und nur in der Alternativlesart
½ ln 3, die das Register nicht führt (Entscheidung des Autors, hier nicht vorgeschlagen). Sonst bleibt die Zahl gleich.

## Grenzen, vorab
Die Kette läuft in der Spiegel-Lesart mit der einseitigen Rate k (H486), nicht mit der Casimir-Fläche des Registers. ½ ln 3 ist seit H271
bekannt; ein Vergleich mit m_W ist kein Test. Flacher Raum, n = 4 und 8.
