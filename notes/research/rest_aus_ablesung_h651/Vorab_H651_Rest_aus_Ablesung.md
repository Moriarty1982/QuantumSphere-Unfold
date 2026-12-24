# Vorab-Notiz H651 (k926): Folgt der Rest zwischen Zählwert und ½ ln 3 aus einer relationalen Ablesung am Rand?

**24.12.2026, vor jeder Rechnung festgeschrieben.** Wahl des Autors vom 24.12.2026 (Karte „OP1: Rest aus der Ablesung“).
Hypothese, Kriterien und Urteil: Claude Fable 5.2. Rechnung und Gegenprobe: kleineres Modell mit Python und Wolfram.
Geplante Runde v5-r168.

## Frage
Für β stehen zwei Zahlen im Bestand: der Zählwert β_sym = 0,5494056410 (Zählpostulat S2, Casimir-Fläche, Gewicht 2,
β = tanh(½ arcosh γ_L)) und die Alternativlesart ½ ln 3 = 0,5493061443 (zwei abklingende Zustände je Spin, einseitige
Rate k, β = Tiefe; H271, H486, H493). Der Rest ist 9,95·10⁻⁵ (relativ 1,81·10⁻⁴). Alle bisherigen Tests suchten den Grund
in der Algebra eines Punkts oder in der schwachen Form der Ablesung (jeder Frame hat seine eigene Zahl, β ist das
Verhältnis; H518–H522, H614–H617). Die starke Form wurde nie geprüft: beobachtbar ist nur eine Größe **zwischen** zwei
Ablesungen, und die Abbildung zwischen den Frames wirkt auf Zustände und ist nicht unitär (H121 schließt die unitäre
Fassung aus).

Der Bestand hat eine solche Abbildung: Der Fluss von J_B ist auf den Frame-Zuständen der Schub R → M und führt den
Zustand von R in cosh^k(s) mal den von M über (H486 K2), also nicht normerhaltend.

## Hypothese
Die Zählung an der Wand ist in der starken Form eine Zählung mit **relationalen Gewichten**: Jeder Spin k trägt das
Gewicht q^(p·e(k)), wobei q das normierte Übergangsgewicht zwischen den Frame-Zuständen zweier Ablesungen ist. Dann

1. hängen die Gewichte nur von der Relation der zwei Frames ab (geschlossene Form, Teil a),
2. liegt die so bestimmte Zahl bei einem der zwei Werte und trennt sie (Teil b), oder
3. der Rest ist ein relationaler Faktor je Spin (Teil c) oder der Unterschied „eine Seite gegen beide Seiten“ (Teil d).

## Festlegungen
Frame-Zustände wie in k717: F_k(t) = (x_e − t·x₀)^k auf der Kern-Ebene, t = tanh s auf der Höhenlinie; R: t = 0,
M: t = β, P: t = 1, T: t = 1/β. Zwei Formen auf Sym^k:
- **E** (Fischer-Produkt, drehinvariant): ⟨(a·x)^k, (b·x)^k⟩ = k!·(a·b)^k.
- **K** (Fischer-Produkt mit Metrik diag(1, −1), invariant unter dem Schub e^{sJ_B}).

Normiertes Übergangsgewicht je Einheit k: q = ⟨F(t₁), F(t₂)⟩² / (⟨F(t₁), F(t₁)⟩⟨F(t₂), F(t₂)⟩) bei k = 1.
Handrechnung: q_E = (1 + t₁t₂)²/((1 + t₁²)(1 + t₂²)) = cos²(θ₁ − θ₂) mit t = tan θ;
q_K = (1 − t₁²)(1 − t₂²)/(1 − t₁t₂)² = sech²(s₁ − s₂); für Spin k die k-te Potenz.

**Zehn Relationen** (q als Funktion von β):
Q1 q_E(R, M) = 1/(1 + β²); Q2 = 1 − Q1; Q3 q_E(M, T) = 4β²/(1 + β²)²; Q4 = 1 − Q3 = 1/γ_L²;
Q5 q_E(M, P) = (1 + β)²/(2(1 + β²)); Q6 = 1 − Q5; Q7 q_K(R, M) = 1 − β²; Q8 = β²;
Q9 sech² β und Q10 tanh² β (Lesart β = Tiefe, H276: der Abstand der Rapiditäten ist β selbst).
Die Gewichte zwischen M und seinem Spiegelbild (t, −t) sind in beiden Formen gleich Q4 und zählen nicht eigens.

**Zählgleichung:** Σ_{k ≥ 1} N·q^(p·e(k)) = 1 mit N ∈ {1, 2}, p ∈ {½ (Amplitude), 1 (Intensität)} und
e(k) ∈ {k, k + 1, k + 2, √(k(k + 2)), √(k(k + 2)/3)}. Das sind 10 · 2 · 2 · 5 = 200 Kombinationen. Jede gibt höchstens ein
q* in (0, 1) und daraus β in (0, 1) (sonst „keine Lösung“).

**Fenster und Treffer:** Fenster A = [0,549074; 0,549784] (2σ von m_W, k358). **Strenger Treffer:** |β − β_sym| ≤ 2·10⁻⁵
oder |β − ½ ln 3| ≤ 2·10⁻⁵ (ein Fünftel des Rests, trennt die zwei Werte). Zufallserwartung: lokale Dichte der 200 Werte
im Bereich [0,50; 0,60] mal Breite (Muster k797 W3); angegeben werden erwartete Zahl und Poisson-p.

## Kriterien
- **a (geschlossene Form, im Kern nicht blind).** Im Turm (n = 4, k ≤ 5; n = 8, k ≤ 3, Räume W_k und Frame-Zustände wie
  k717) gilt für die auf W_k eingeschränkten Formen E und K: das normierte Übergangsgewicht der Frame-Zustände ist
  q_E^k bzw. q_K^k, Rest ≤ 10⁻¹⁰, für die Paare (R, M), (M, T), (M, P). Blind ist, ob die Einschränkung der Formen des
  vollen Raums auf W_k diese Potenzform hat. Gilt sie nicht, wird die tatsächliche Abhängigkeit berichtet; a ist dann
  nicht erfüllt, b bis d werden mit den Formeln der Kern-Ebene trotzdem gerechnet.
- **b (Zahl aus der relationalen Zählung, Zahlen blind).** Erfüllt, wenn mindestens eine der 200 Kombinationen ein
  strenger Treffer ist und das Poisson-p dafür ≤ 0,01 ist. Nicht blind (Handrechnung): Q8 mit N = 2, p = 1, e = k gibt
  1/√3; Q9 mit N = 2, p = 1, e = k gibt cosh² β = 3, β = 1,146 (keine Lösung in (0, 1)); Q1 mit N = 2, p = 1, e = k
  gibt β² = 2 (keine Lösung). Kontrolle K0 (zählt nicht): q = e^(−2β), N = 2, p = 1, e = k gibt ½ ln 3; die
  Registerregel gibt β_sym.
- **c (Rest als relationaler Faktor, Erwartung negativ).** ρ₁* löst Σ_k 2·2^(−γ_W c_k)·ρ^k = 1 mit
  γ_W = cosh(2 artanh(½ ln 3)) und c_k = √(k(k + 2)/3) (der Faktor, der den Zählwert auf ½ ln 3 bringt);
  ρ₂* = e^(2(β_sym − ½ ln 3)) (der Faktor, der die Kette auf den Zählwert bringt). Erfüllt, wenn für ein Qi, ein
  p ∈ {½, 1}, ein Vorzeichen des Exponenten und β ∈ {β_sym, ½ ln 3} gilt |ln(Qi^(±p)) − ln ρ*| ≤ 0,05·|ln ρ*|
  (80 Vergleiche je ρ*). Handabschätzung: |ln ρ*| ist von der Ordnung 10⁻⁴, alle |ln Qi| sind größer als 0,2; erwartet
  wird kein Treffer.
- **d (eine Seite gegen beide Seiten, Zahlen blind).** Exponenten als Potenzmittel M_r(k, k + 2) der zwei Seiten
  (H480, H493) für r ∈ {−∞, −1, 0, 1, 2, +∞}. Zwei Abbildungen: (Z) c_k = M_r(k)/M_r(1), Σ 2^(1 − γ c_k) = 1,
  β = tanh(½ arcosh γ); (T) Σ 2·e^(−2η M_r(k)) = 1, β = η. Kontrollen: (Z, r = 0) = β_sym, (T, r = −∞) = ½ ln 3,
  (Z, r = −∞) = 0,4757041 (H492). Erfüllt, wenn einer der übrigen neun Werte ein strenger Treffer ist.
- **e (Bestand, blind).** Erfüllt, wenn eine Fundstelle (e1) ein Übergangsgewicht oder einen Überlapp zwischen
  Frame-Zuständen zweier Frames als Gewicht einer Zählung oder als Messgröße an der Wand führt, oder (e2) die
  Normierung „Summe = 1“ der Zählregel auf zwei Ablesungen bezieht. Bekannt und nicht ausreichend: Populationen
  0,7681 : 0,2319 des HC-Schritts (r70, H582), cosh^k(s) aus H486 K2, „Mittel beider Seiten“ aus H480.

## Urteil
- **trägt:** a erfüllt, dazu b, c oder d erfüllt, und e erfüllt für die Form des Treffers.
- **trägt teilweise:** a erfüllt und genau eines von beiden: ein strenger Treffer (b, c oder d) ohne Bestandsstelle,
  oder eine Bestandsstelle (e) ohne Treffer.
- **nur umbenannt:** a erfüllt, Treffer nur in den Kontrollen oder in Formen, die mit einer Kontrolle identisch sind.
- **widerlegt:** kein strenger Treffer und keine Bestandsstelle (auch wenn a erfüllt ist), oder a nicht erfüllt und
  kein Treffer.
Ein Treffer nur im Fenster A (nicht streng) wird berichtet und zählt nicht.

**Erwartung:** widerlegt. Die zwei Zahlen entstehen aus verschiedenen Funktionen (tanh(½ arcosh γ) gegen γ ln 2/2),
und kein Gewicht der Liste liegt nahe 1.

## Was auch bei „trägt“ gesetzt bliebe
Die Form der Zählung („Summe = 1“, S2), die Wahl von N, p, e(k) und des Frame-Paars, die Lesart β = Tiefe bei Q9, Q10.
Ein Treffer wäre rückwärts gefunden, solange e nicht erfüllt ist.

## Vorwissen geprüft
- H271, H316 (½ ln 3 nachträglich, Guards), H288, H589 (Wandtiefe artanh ½; β_sym ist nicht tanh der Tiefe).
- H480 (k710): Casimir = geometrisches, glatt = arithmetisches Mittel beider Seiten; einseitig j oder j + 1; kein
  Paar außer dem Register im Fenster; Treffer stetig bei w* = 1,0836 (kein Bestandsgewicht).
- H486 (k717): Schub e^{sJ_B} auf Frame-Zuständen, Faktor cosh^k(s), 24 Kombinationen (N, Amplitude/Intensität,
  Exponenten) mit q = e^(−2η): nur die Kette im Fenster. Dort war q immer die Abklingrate, nie ein Übergangsgewicht.
- H487, H490, H491 (nur m_W trennt die zwei Werte), H492 (keine Ergänzung stimmig; B1 in E4 um 4,72·10⁻⁴ verletzt),
  H493 (lineare Fläche = halbe einseitige Rate; Paar innen/außen bei gleichem Gewicht nie im Fenster).
- k396 (Erkundung): β als Erwartungswert; 1/γ und p₁ liegen glatt bei ½, p₊ = (1 + 1/γ)/2 = 0,7681.
- H518–H522, H614–H617 (schwache Form der Ablesung, alle ohne Treffer), H550 (Drehsinn als relatives Vorzeichen),
  H121 und Rovelli–Speziale-Notiz (kein frame-abhängiges Flächenquant unter unitären Abbildungen), H582, H579
  (Populationen des HC-Schritts), H623 ((β − ½)/Rest der Phasen, anderer „Rest“).
- `op1_readout_frequency_2026_11_17` (Dreyer, 4 ln 3), Suchorte-Notiz vom 21.12.2026 (T-d).
- Neu: Übergangsgewichte zwischen Frame-Zuständen als Gewichte der Zählung; der Rest als Faktor je Spin; die
  Potenzmittel-Familie zwischen einseitig und zweiseitig mit beiden Abbildungen.

## Frame und Werkzeuge
Rechen-Frame: Kern-Ebene mit Höhenlinie t (Konvention F; R, M, P, T als Punkte t = 0, β, 1, 1/β). Invariant unter dem
Schub ist nur die Form K; E ist frame-abhängig, das ist hier Absicht (nicht unitäre Fassung) und wird je Zeile genannt.
Übersetzt wird nichts in Messgrößen außer β selbst (Fenster A in β). Python (mpmath, numpy; Turm aus k717) für a bis d,
Wolfram als Gegenprobe für b, c, d (Wurzeln, 30 Stellen). Qiskit nicht nötig. Bestandssuche für e mit kleinem Modell.

## Seed-Liste
Bei „trägt“ beträfe der Test die Setzung S2 (Zählpostulat) bzw. die Wahl zwischen Zählwert und Alternativlesart; ein
Eintrag fiele nur, wenn die Form der Zählung aus dem Bestand folgte (e). Erwartet: Zahl gleich (6 Zahlen, 1 Bit,
8 Setzungen). Register v5.16.0 unverändert, OP1 bleibt offen.
