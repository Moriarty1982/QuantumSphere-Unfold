# Ergebnis H358 (k586): Begründet der Bestand einen schiefen ersten Stoß bei sonst fairer Kette?

Datum: 2026-12-02. Vorab-Notiz `Vorab_H358_Erster_Stoss_Schief.md` (Commit 69ad8d5f), Vorab-Nachtrag zu Teil E
`Vorab_H358_Nachtrag_Seed.md` (Commit e2b98eaf, nach dem Lauf der Teile A bis D, vor der Rechnung zu Teil E).
Anlass: Weggabel 2 aus H356; Autor: „ja und dann schaust du gleich mal wie weit das von beta_sym entfernt ist“ und
„jetzt versuchst du mal, den seed so zu varieren, dass der als erstes beta_sym trifft“.

## Urteil: widerlegt (Teile B und C); Teil E: Anpassung ohne Kontrolle

Der Bestand begründet keinen schiefen ersten Stoß, und die Casimir-Regel ist auch nicht „schiefer erster Schritt, Rest
fair“. Der erste Term 0,549 erklärt sich ohne schiefen Stoß (Teil A). Der Seed lässt sich rückwärts so einstellen, dass
der erste Term β trifft; die dafür nötigen Parameter haben keine Lesart im Bestand, und die vorab festgelegte Kontrolle
wird nicht getroffen.

## Abstand des ersten Terms (nicht blind, nachträglich bemerkt; r67.4a, H271)

| Zahl | Wert | Lage im m_W-Fenster |
|---|---|---|
| erster Term p₁ = 2^(1−γ_L) | 0,5491607 | −1,47σ (H271; linear in β gerechnet −1,52σ) |
| β_sym (Register) | 0,5494056 | −0,13σ |
| ½ ln 3 | 0,5493061 | −0,68σ |

p₁ − β_sym = −0,000245 (−0,045 %), p₁ − ½ ln 3 = −0,000145. Keine Identität (r67.4a).

## Teile A bis D

**A (nicht blind, exakt).** In der Normierung c₁ = 1 ist der erste Term in beiden Fassungen 2^(1−γ), also ½ genau bei
γ = 2. Für die höheren Spins gilt c_k² − a_k² = (k − 1)(k + 3)/12 > 0 (k ≥ 2): Die Casimir-Fläche ist dort größer als die
glatte, der Schwanz der Summe bei γ = 2 nur 0,3693 statt ½ (Summe 0,8693). Damit die Summe 1 wird, muss γ auf
γ_L = 1,8647 sinken, und dabei steigt der erste Term auf 0,549. Der „schiefe erste Term“ ist die Rückwirkung der höheren
Spins über die Schlussbedingung, keine Eigenschaft des ersten Schritts.

**B (blind).** Modell „erster Schritt p₁, Rest fair“: Totalvariation 0,0169 gegen Schwelle 10⁻³, nicht erfüllt. Auch ein
frei angepasstes Verhältnis im Rest (r = 0,4625) erreicht nur 0,0011.

**C (blind).** Katalog von 13 Wahrscheinlichkeiten des Bestands für einen ersten Schritt: kein Identitätskandidat. Nach
β_sym (nicht blind, 4,5·10⁻⁴) ist der nächste Eintrag 1/γ_L mit 2,3 %; alle Kraus-Gewichte (1 + m z)/2 liegen 17 % und
mehr daneben. Zusammen mit H324 (erster Stoß aus HS(0) für jede Stärke exakt ½ : ½) gibt der Bestand keinen schiefen
ersten Stoß her.

**D (blind).** „Erster Term = β“ und die Zählregel schließen sich aus: An der selbstkonsistenten Lösung g = 1,864293
(Wert 0,5493155) ist die Summe 1,000428.

## Teil E: Seed rückwärts auf β (Anpassung; Parameter gesetzt)

| Variante | Eingriff nur am ersten Schritt | Ergebnis |
|---|---|---|
| V1 | Gewicht w₁, γ_L fest | w₁ = 2,000892; Summe schließt nicht (Defekt +0,000245) |
| V2 | Gewicht w₁, Schluss erhalten | γ = 1,865244 (+0,000544), β = 0,549526 (+0,55σ, im 1σ-Fenster), w₁ = 2,002086 |
| V3 | Fläche c₁′, Schluss erhalten | gleiche γ und β; c₁′ = 0,999194 |
| V4 | Rest fair (nicht blind, r67.4a) | γ = 1,864293, β = 0,5493155 (−0,64σ) |
| V5 | Schiefe des ersten HC-Schritts | m₁ = 0,09881, ε₁ = 0,04957 |

- **Kontrolle K-b (vorab, unbenutzt): nicht getroffen.** 1/⟨c⟩ gegen artanh(1/√3): Ausgang −5,0·10⁻⁴; V2 −1,6·10⁻⁴;
  V3 +1,3·10⁻⁴; V4 −2,3 %. Schwelle war 5·10⁻⁵.
- K-a (Lesart der Parameter): kein Treffer; die Abweichungen 0,0009, 0,0021, 0,0008 und m₁ = 0,099 passen zu keinem
  Katalogeintrag (nächster je 8 % bis 97 % daneben).
- K-c (schwach): β aus V2/V3 liegt im 1σ-Fenster. Das Register (−0,13σ) liegt näher an der Mitte; kein Gewinn.

**Nachträglich bemerkt, keine Stütze:** (1) V2 und V3 verkleinern den zweiten Beinahe-Treffer um den Faktor 3 bis 4 und
liegen auf verschiedenen Seiten der Null. Eine Mischung aus Gewicht und Fläche träfe ihn, hätte aber einen zweiten freien
Parameter. (2) Der Wert von V4, 0,5493155, liegt 9,3·10⁻⁶ über ½ ln 3 (relativ 1,7·10⁻⁵). V4 verfehlt aber die Kontrolle
K-b deutlich, und die Kette „Rest fair“ ist in Teil B widerlegt. Beides ist nicht vorab festgelegt und zählt nicht.

## Hergeleitet, gesetzt, nachträglich

- Hergeleitet (exakt): erster Term ½ ⇔ γ = 2; Casimir-Fläche größer als glatte ab Spin 1 ⇒ γ_L < 2 ⇒ p₁ > ½.
- Widerlegt (blind): Modell „schiefer erster Schritt, Rest fair“; ein Bestandswert für den schiefen Schritt; Verträglichkeit
  von „erster Term = β“ mit der Zählregel.
- Gesetzt (rückwärts bestimmt): alle Parameter in Teil E.
- Nachträglich: Nähe p₁ ≈ β_sym; die zwei Beobachtungen oben.

## Stand und Empfehlung

H355 und H356 trugen teilweise, H358 ist widerlegt; die Bilanz aus H356 gilt unverändert: Offen ist allein, warum
Casimir-Fläche statt glatter Fläche. Der erste Term enthält keine eigene Information; er ist die Zählregel selbst.
Empfehlung: Strang anhalten. Möglicher eigener Test, nur auf Wunsch: die Beobachtung (1) als Zwei-Zahlen-Frage vorab
festschreiben (ein Seed-Eingriff ohne freien Parameter, der beide Beinahe-Treffer zugleich schließt).

## Grenzen

Register unverändert (Zählpostulat, β_sym), OP1 offen. Kein Vergleich mit φ. Python (sympy, mpmath) und Wolfram Language
stimmen überein; Qiskit nicht eingesetzt (keine Schaltung über H356 hinaus). Wolfram ohne Warnungen.

H358, k586, k586b. Nächste freie Nummern in diesem Thread: H359, k587 sind dem δ_CP-Thread angeboten; vor Vergabe gegen
`main` und offene Zweige prüfen.
