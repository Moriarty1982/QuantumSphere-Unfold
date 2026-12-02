# Vorab-Notiz H358: Begründet der Bestand einen schiefen ersten Stoß bei sonst fairer Kette?

Datum: 2026-12-02. Nummern: H358, k586 (H357/k585 sind im Thread zum Ordnungs-Bit vergeben, PR #601; mit dem Thread abgestimmt).
Anlass: Weggabel 2 aus H356; Autor: „ja und dann schaust du gleich mal wie weit das von beta_sym entfernt ist“.

## Nicht blind: was vor dieser Notiz schon bekannt war

Die Nähe des ersten Terms p₁ = 2^(1−γ_L) = 0,5491607 zu β_sym = 0,5494056 wurde **nachträglich** bemerkt (r67.4a, k396,
Tabelle in H271; wieder in H356). Abstand −0,000245 (−0,045 %), Lage im m_W-Fenster −1,47σ (β_sym −0,13σ, ½ ln 3 −0,68σ).
r67.4a schließt die Identität aus: 2^(1−g) = √((g−1)/(g+1)) hat die Lösung g = 1,864293, nicht γ_L = 1,864700. Diese Nähe
zählt hier **nicht** als Stütze und nicht als Test. Vor dieser Notiz gerechnet (bei der Abstandsangabe für den Autor): der Wert an der
selbstkonsistenten Lösung ist 0,5493155.

## Vorwissen geprüft

- r67 Bemerkung r67.3/r67.4 (`notes/research/v4_10_0_r67_zaehlpostulat/rounds/v4100_r67_round.tex`): Gewichte bei Spin ½
  2^(1−γ_L) (Zählung) und 2β² (Überlapp); Beinahe-Treffer als Identität ausgeschlossen, nicht als Stütze verwendet.
- H271 (`beta_lorentz_h271/`): Fenster 1σ [0,549252; 0,549606], 2σ [0,549074; 0,549784]; 2^(1−γ_L) bei z = −1,47.
- H324 (`stoss_entscheidung_h324/`): erster Stoß aus HS(0) für **jede** Stärke m exakt ½ : ½; danach Gewichte (1 ± m z)/2.
- H345 (`zeit_feld_hc_h345/`): Kette = Mischung zweier Folgen mit (1 ± m)/2.
- H356 (`zaehlregel_hc_shift_h356/`): glatte Regel = faire Kette; Casimir-Regel weicht um TV = p₁ − ½ ab.
- H316 (`naehe_casimir_h316/`): Nähe Casimir–glatt hängt am Gewicht 2.
- Kein früherer Test prüft das Modell „erster Schritt schief, Rest fair“.

## Teile und Kriterien (vor der Rechnung festgelegt)

**Teil A (nicht blind, exakt).** In der Normierung c₁ = 1 (C3) ist der erste Term in beiden Fassungen 2^(1−γ); er ist ½
genau bei γ = 2. Behauptung: Mit a_k = (k+1)/2 (glatte Fläche in derselben Normierung, a₁ = 1)
ist c_k > a_k für alle k ≥ 2 (c_k² − a_k² symbolisch). Daraus: Bei gleichem γ ist der Casimir-Schwanz kleiner als der
glatte, also muss γ unter 2 sinken, und p₁ steigt über ½. Kriterium A: Vorzeichen symbolisch, γ_L < 2 als Folge.
Der „schiefe erste Term“ wäre dann keine Eigenschaft des ersten Schritts, sondern die Rückwirkung der höheren Spins.

**Teil B (blind).** Modell „schiefer erster Stoß, Rest fair“: q₁ = p₁, q_k = (1 − p₁)·2^(−(k−1)) für k ≥ 2, gegen die
Casimir-Verteilung p_k. Kriterium B: Totalvariation ≤ 10⁻³ ⇒ Modell trägt. Zusatz: dasselbe mit freiem Verhältnis r im Rest
(geometrisch), nur als Maßstab.

**Teil C (blind).** Liefert der Bestand eine Wahrscheinlichkeit für einen schiefen ersten Schritt, die p₁ trifft?
Fester Katalog (alle aus β_sym, γ_L des Registers; kein Messwert, kein φ): (1 + m z)/2 für m ∈ {β_sym, 2β/(1+β²), 1/γ_L}
und z ∈ {β_sym, 1/γ_L, 1}; dazu die Einzelwerte β_sym, 1/γ_L, 2β², 1 − β². Zusammen 9 + 4 = 13 Einträge.
Kriterium C: relativer Abstand zu p₁ ≤ 10⁻⁶ ⇒ Identitätskandidat. Zur Einordnung die Zufallsquote: Anteil der Einträge
mit relativem Abstand ≤ 4,5·10⁻⁴ (der bekannte Abstand zu β_sym), wobei β_sym selbst als nicht blind ausgenommen ist.

**Teil D (blind, eine Zahl).** Beide Bedingungen zugleich: Summe der Casimir-Regel bei der selbstkonsistenten Lösung
g = 1,864293. Kriterium D: |Summe − 1| ≤ 10⁻⁶ ⇒ verträglich; sonst schließen sich „erster Term = β“ und Zählregel aus.
(Erwartet: nicht verträglich, da r67.4a die Identität schon ausschließt; die Größe der Abweichung ist neu.)

## Urteil nach Regel

- trägt: B erfüllt und C liefert einen Identitätskandidaten.
- trägt teilweise: genau eines von B, C erfüllt.
- widerlegt: B und C nicht erfüllt (Teil A ist dann die Erklärung des ersten Terms ohne schiefen Stoß).

Erwartung: widerlegt. Register bleibt Zählpostulat, OP1 offen, unabhängig vom Ausgang.

## Werkzeugwahl

sympy/mpmath (A–D); Wolfram Language als Gegenprobe (Vorzeichen in A mit Reduce, Zahlen in B–D). Qiskit wird nicht
eingesetzt: keine Schaltung, die über H356 Teil A hinausgeht.
