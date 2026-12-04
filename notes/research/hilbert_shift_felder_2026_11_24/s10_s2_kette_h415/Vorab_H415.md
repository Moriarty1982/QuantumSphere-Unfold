# H415 · Sind S10 (Stromerhaltung beim Spalten) und S2 (Zählregel) verträglich, und folgt eine aus der anderen? Vorab

04.12.2026, vor jeder Rechnung festgeschrieben. Auftrag: Marc, „weiter“ auf die Weggabel nach H414 (Empfehlung (a): S11 anhalten, nächster Seed-Eintrag S10 gegen S2; Variante V4 aus `seed_ziel_erkundung/Katalog_Seed_Ziele.md`; Weggabel 2 aus H359).
Hypothese, Kriterium und Urteil schreibt das starke Modell. Katalog, Rechnung und Gegenprobe macht das kleine Modell.

## Ausgangslage
- **S2 (Zählregel):** Gewicht 2 je Spin, Casimir-Fläche, alle Spins. Sie liefert β_sym = 0,5494056 (Z1).
  - **H356:** Die glatte Fassung (Fläche j + ½) ist exakt die Kette des fairen HC. Der Term 2x^{k+1} ist die Wahrscheinlichkeit für k + 1 gleiche Ausgänge, und die Summe ist 1 genau bei x = ½.
  - **Schiefe Kette** mit a, b = (1 ± m)/2: Die Summe ist 4/(1 − m²) − 3 und damit nur bei m = 0 gleich 1.
  - Die Casimir-Fassung ist keine dieser Ketten (Totalvariation 0,049 zur fairen Kette).
- **S10 (H359):** Der Strom c·z bleibt beim Spalten im Mittel erhalten. Daraus folgen die Gewichte w± = (1 ± mz)/2, die Bornsche Regel und die Fassung „wie die Tiefe“.
  - Die Erhaltungssätze der Feldgleichung selbst geben ½ : ½, also den fairen HC.
  - Nachtrag H359: „Faire Kette (glatte Zählregel) gegen stromerhaltende Kette; beide zugleich nur bei z = 0.“
- **H345:** Die Kette aus dem reellen Feld ist exakt ein Gemisch zu gleichen Teilen aus zwei unabhängigen Folgen mit Trefferwahrscheinlichkeit (1 ± m)/2. z ist die Wahrscheinlichkeit des Zweigs und zugleich der Netto-Strom (H343).
- **H324, H359 D:** Der erste Stoß aus dem reellen Feld (HS(0)) ist für jede Stärke fair.
- **H358 (widerlegt):** Ein schiefer erster Stoß bei sonst fairer Kette ist nicht begründet.
- **H360:** Die Casimir-Fläche ist der invariante Betrag von ½ + (j + ½)J.

## Vorab-Analyse (nicht blind, auf Papier)
- S2 braucht eine Kette, die schließt (Summe 1). Unter den HC-Ketten schließt nur die faire (H356).
- S10 gibt zustandsabhängige Gewichte (1 ± mz)/2. Startet die Kette beim reellen Feld (z = 0), ist der erste Schritt fair. Danach hat jeder Zweig z ≠ 0, und die Folgeschritte sind schief. Das Gemisch aus H345 ist dann eine Mischung zweier schiefer Folgen.
- Für die Zählung „k + 1 gleiche Ausgänge“ gibt das Gemisch ½[a^{k+1} + b^{k+1}] · 2 = a^{k+1} + b^{k+1} mit a, b = (1 ± m)/2. Die Summe über k ≥ 1 ist genau die schiefe Kette aus H356 und schließt nur bei m = 0.
- **Folge, wenn das stimmt:** S10 und die geschlossene Kette von S2 sind bei m ≠ 0 unverträglich. Verträglich sind sie nur, wenn die Stärke des HC für die Zählung null ist oder die Zählung nur den ersten Schritt sieht.
- **Offen** (vor der Rechnung nicht klar):
  - welches m der Bestand für die Zählung von M verlangt (H345 nennt eine eigene Stärke für M);
  - ob „gleiche Ausgänge in Folge“ unter S10 die richtige Lesart der Zählkette ist;
  - ob eine andere stromerhaltende Lesart der Kette (Gewichte aus der Erwartung von z statt aus dem Zweig) schließt.
- **Erwartung:** eher „widerlegt“, also unverträglich außer bei m = 0, oder „trägt teilweise“, wenn S10 die Kettenform von S2 (Gewicht 2, geometrische Terme) bei m → 0 liefert. Das ist eine Erwartung, keine Rechnung.

## Hypothese
S10 und S2 sind verträglich, und eine von beiden folgt (ganz oder in einem benannten Teil) aus der anderen und den übrigen Einträgen. Kandidaten:
- **(K1) Kette aus S10:** Die stromerhaltende Kette ab dem reellen Feld (Gemisch aus H345, Gewichte (1 ± mz)/2) gibt die geschlossene Zählkette von S2 (glatt oder Casimir), für die Stärke m, die der Bestand für M festlegt.
- **(K2) Schluss erzwingt m:** Die Forderung von S2, dass die Kette schließt, legt unter S10 die Stärke fest (etwa m = 0 für die Zählung). S10 ist dann auf der Zählung leer, und die beiden Einträge gelten in getrennten Bereichen: Zählung und Messung.
- **(K3) S10 aus S2:** Die Zählregel (Gewicht 2 je Spin, Summe 1) zusammen mit den Erhaltungssätzen der Feldgleichung (H359 B) erzwingt die Stromerhaltung beim Spalten. Oder umgekehrt: S10 erzwingt Gewicht 2 je Spin (zwei Ausgänge) und die geometrische Form.
- **(K4) Andere stromerhaltende Lesart der Kette:** Gewichte aus der Erwartung ⟨z⟩ über die Zweige, oder Zählung über „Stromwechsel“ statt „gleiche Ausgänge“. Schließt eine davon, und liegt sie näher an der Casimir-Verteilung?

## Vorwissen geprüft
- H356 (`zaehlregel_hc_shift_h356/`, k584): glatte Zählregel = faire HC-Kette, Summenformel der schiefen Kette, Casimir-Fassung keine Kette.
- H358 (`erster_stoss_schief_h358/`, k586): kein schiefer erster Stoß; Anpassung des Seeds ohne Kontrolle.
- H359 (`hc_gewichte_h359/`, k587): S10, Gewichte (1 ± mz)/2, Erhaltungssätze der Feldgleichung geben ½ : ½, Familie w(η), Weggabel 2.
- H360 (`casimir_betrag_h360/`, k588): Casimir = Betrag; H361–H364, H367–H370 (Zählregel, Hopf-Sphäre, Kern-Moden).
- H343 (`zeit_fliessen_h343/`, Strom c·z exakt erhalten unter dem Fluss), H345 (`zeit_feld_hc_h345/`, k572: Kette = Gemisch, Fassungen des HC), H324 (`stoss_entscheidung_h324/`, erster Stoß fair).
- H316, H355 (Zählpostulat), r67.3/r67.4a (Überlappform 2β^{2k}, erster Term), H271.
- H386 (⟨z, Cz⟩² als HC-Gewichtsdifferenz, Lesart von H359), H380 (Kern fair unter der Zeitumkehr).

## Test
- **A (nicht blind, exakt):**
  - Gemisch aus H345 mit Gewichten (1 ± m)/2 je Zweig: Wahrscheinlichkeit für k + 1 gleiche Ausgänge, Summe über k, Vergleich mit H356.
  - Bayessche Fortschreibung von z entlang eines Zweigs unter S10, und der Nachweis, dass sie dasselbe Gemisch gibt.
- **B (blind, Katalog):**
  - Welche Stärke m (bzw. κ, μ) der Bestand für die Zählung von M und für den HC je Stufe benutzt (H345, H356, H358, H359, r67).
  - Wo S10 und wo S2 benutzt werden: Messung, Bornsche Regel, Zählung, Register.
  - Ob irgendwo eine Regel steht, welche der beiden in welchem Bereich gilt.
- **C (blind, rechnend):**
  - (K1): Zählkette unter S10 für m aus dem Bestand und für m ∈ [0; 0,9]. Gesucht sind Summe, Verteilung p_k und Totalvariation zur glatten und zur Casimir-Verteilung (Casimir bei γ_L wie H356).
  - (K2): Die Menge der m, für die die S10-Kette schließt; ob der Bestand dort eine Stärke hat.
  - (K3): Ob aus „Summe = 1, Gewicht 2 je Spin“ und den 128 Erhaltungssätzen (H359 B) die Stromerhaltung beim Spalten folgt (Suche über die Familie w(η) aus H359 mit Parameter s), und umgekehrt, ob S10 die Zahl 2 je Spin oder die geometrische Form erzwingt.
  - (K4): Mindestens drei andere stromerhaltende Lesarten der Zählkette (vorab festgelegt: Gewichte aus ⟨z⟩; Zählung über Stromwechsel; Zählung über die Norm des Zweigs). Für jede: Summe, Schluss und Totalvariation zu glatt und Casimir.
- **D:** Tabelle Kandidat × (schließt? | bei welchem m | Abstand zu glatt / Casimir | folgt S2 aus S10? | folgt S10 aus S2?).

## Kriterium
- **trägt:** Eine der beiden Setzungen folgt ganz aus der anderen und den übrigen Einträgen, ohne neue Setzung. Etwa: S10 erzwingt die geschlossene Kette mit Gewicht 2 und Casimir-Fläche, oder S2 erzwingt die Stromerhaltung beim Spalten. Die Seed-Liste sinkt auf 8 Setzungen.
- **trägt teilweise:** Die beiden sind verträglich, und ein benannter Teil folgt, aber nicht der ganze Eintrag. Beispiele:
  - Gewicht 2 je Spin und die geometrische Form von S2 folgen aus S10 bei m → 0, die Casimir-Fläche bleibt.
  - Die Bereiche sind sauber getrennt (Zählung bei m = 0, Messung bei m ≠ 0), und diese Trennung folgt aus dem Bestand.
  
  Die Zahl bleibt gleich.
- **widerlegt:** Eine der folgenden Lagen tritt ein. Beide Einträge bleiben dann, und die Spannung wird benannt.
  - Für jede Stärke m ≠ 0, die der Bestand benutzt, schließt die S10-Kette nicht, und keine Lesart aus K4 schließt.
  - Eine Trennung der Bereiche folgt nicht aus dem Bestand; sie wäre eine neue Regel.

## Seed-Liste
Ziel sind S10 oder S2 (bei „trägt“ fällt einer weg: **7 Zahlen, 2 Bits, 8 Setzungen**). Erwartet: gleich, **7 Zahlen, 2 Bits, 9 Setzungen**. Bei „widerlegt“ mit nötiger Bereichsregel wäre das ein neuer Eintrag; das wird offen benannt und nicht übernommen.

## Werkzeuge
- Katalog `k643_katalog.md`.
- Python `k643_test_h415.py` → `k643_out.txt`.
- Wolfram-Gegenprobe `k643b_gegenprobe.wl` → `k643b_out.txt` (exakt: Gemisch, Summen, Schlussbedingung in m, die Lesarten aus K4).
- Qiskit für die Kette als Schaltung (k + 1 Schritte mit zustandsabhängiger Drehung, Vergleich mit H356), falls die Lesart aus K1 als Schaltung eindeutig ist; sonst begründet weglassen.
