# Leptonwinkel über die Seesaw-Schwelle

30.11.2026. Fortsetzung von Yukawa_Lauf.md. Ein schweres Singulett, zwei reelle Familien, konstante Flavon-Hintergründe. Ein-Schleifen-Lauf in der jeweiligen Theorie mit Baumordnungs-Matching des Weinberg-Operators. Die Rechnung ist eine Erkundung mit bekannten Zielwerten und illustrativen Eingaben.

## Matching und exakte Relation unterhalb der Schwelle

In der rechts-links-Konvention von [Antusch et al., Gleichung (8) und Anhang D.1](https://arxiv.org/pdf/hep-ph/0501272) ist K_W(M_N)=2Y_νᵀ M_N⁻¹Y_ν am Baumordnungs-Matchingpunkt. Für ein reelles Singulett hat der Rang-eins-Operator dieselbe aktive Richtung wie der neutrale Projektor oberhalb. Der Überlapp x ist im Matching in dieser Ordnung stetig. Die Gesamtmasse und ein möglicher gemeinsamer Phasenfaktor spielen für den Projektor keine Rolle.

Mit τ=ln(μ/μ₀)/(16π²) lautet die Gleichung unterhalb der Schwelle

    K_W' = −3/2 (AᵀK_W + K_W A) + α K_W,   A=Y_e†Y_e.

Die Eigenbasis von A ist unterhalb der Schwelle fest, weil A'=3A²+C(τ)A auf dieser Ordnung gilt. In der Diagonalbasis von A und für einen Rang-eins-Operator K_W ∝ w wᵀ skaliert w_i proportional zu exp(−3/2∫a_i dτ) bis auf einen gemeinsamen Faktor. Daher gilt

    x' = −3(a_e−a_μ)x(1−x),
    (ln(a_e/a_μ))' = 3(a_e−a_μ),
    I = [x/(1−x)]·a_e/a_μ = konstant.

Die Invariante gilt bei positiven, nicht entarteten geladenen Yukawa-Eigenwerten. Im Quotienten verschwinden die universellen Ein-Schleifen-Terme, insbesondere die gemeinsamen Eich- und Spurterme. Für a_e<a_μ ist x' im Inneren positiv. Oberhalb der Schwelle ist der bereits berechnete Fluss im selben Bereich ebenfalls positiv. Beim Lauf nach unten tragen beide Beiträge also mit gleichem Vorzeichen zur Abnahme von x bei. Die Aussage gilt solange der Ordnungszweig und die verwendeten Laufgleichungen anwendbar sind. Endliches Schwellen-Matching auf Ein-Schleifen-Niveau wurde nicht einbezogen.

## Illustrative Integration und Umkehrung

Wie in Yukawa_Lauf.md seien die quadratischen Yukawa-Eigenwerte am oberen Startpunkt (a_e,a_μ,n)=(0,0004; 0,0025; 0,01). Wir wählen μ_H/M_N=100 und M_N/μ_L=10⁶, mit μ_L im Geltungsbereich der elektroschwachen effektiven Theorie. Die numerische Erkundung setzt Eich- und Quarkterme auf null. Oberhalb integriert sie die Ein-Schleifen-Gleichungen des Leptonsektors inklusive Selbst- und Spurtermen. Unterhalb entwickelt sie A und x direkt und kontrolliert x unabhängig über I.

| Punkt | Überlapp x |
|---|---:|
| oben, wie im früheren Referenzfall eingestellt | 0,301846513311 |
| an der Schwelle | 0,301553473633 |
| unten | 0,301437510581 |

Die Abnahmen betragen 2,93040·10⁻⁴ oberhalb und 1,15963·10⁻⁴ unterhalb. Soll unten wieder der Registerwert β_sym² herauskommen, muss oben x=0,302255830829 eingestellt werden. Mit den Parametern von Zwei_Flavons.md verschiebt sich der kalibrierte Kopplungswert g von 0,696490018213 auf 0,695361821605. Die Zahlen beziehen sich ausschließlich auf die angegebenen illustrativen Yukawa-Werte und Skalenintervalle. Eine präzise physikalische Aussage braucht endliches Schwellen-Matching, den vollen Lauf und eine Festlegung, auf welcher Skala der Companion-Zustand mit der Leptonobservable verknüpft wird.

## Kontrolle

Python verwendet RK4, vergleicht 200 gegen 400 Schritte je Intervall und prüft die untere Lösung über die Invariante. Wolfram prüft den Projektorfluss unterhalb, die Invariante, die Vorzeichen auf beiden Seiten, den Rang und die Richtungsstetigkeit beim skalaren Baum-Matching exakt. Symbolische Nullen sind Prüfreste. Das abschließende Null ist der Rückgabewert von Print. Keine Messdaten oder Quantenschaltung in der Rechnung. OP1 und OP4 bleiben offen.
