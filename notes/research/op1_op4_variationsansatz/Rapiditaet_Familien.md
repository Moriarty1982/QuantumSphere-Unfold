# Kopplung der relativen Zeitrichtung an die Leptonfamilien

01.12.2026. Analytische Erkundung nach Zwei_Zeitfelder.md. Wir übernehmen die zwei unabhängigen zeitartigen Einheitsvektoren U,V, ihre gewählten Sigma-Modell-Kinetiken und das kalibrierte Minimum ξ*=U·V. Das Maxwell-Feld ist für die Auslese hier nicht erforderlich. Der Ansatz dient als explizites Zweifamilienmodell mit einem aus H9 rückwärts konstruierten Operator.

## Ein gemeinsames Vakuumpotential

Seien Χ und Φ zwei reelle, elektroschwach singuläre Skalardubletts mit kanonischen kinetischen Termen. Sie transformieren gleich unter einer orthogonalen Familiengruppe. Mit

    ξ = U·V,   X = 1−1/ξ²,
    R = |Χ|² |Φ|²,   y = (Χ·Φ)²/R

ist X das Quadrat des relativen Versatzes und y der normierte Familienüberlapp. Die Kombination

    C = ξ² (Χ·Φ)² − (ξ²−1)|Χ|²|Φ|²

ist Lorentz- und Familieninvariant und polynomiell in den Feldkomponenten. Sie ist äquivalent zu C=R ξ²(y−X), wo R>0 gilt. Wir wählen

    W = M⁴(ξ−ξ*)²/2
        + λ_e(|Χ|²−f_e²)²/4 + λ_ν(|Φ|²−f_ν²)²/4
        + κ C²/(2 Λ⁴).

Alle vier Koeffizienten sind positiv und f_e,f_ν>0. Die Dimensionen sind [Χ]=[Φ]=1, [U]=[V]=0, [C]=4. Der letzte Term ist die zusätzliche Kopplung. Seine Form mit verschwindendem Minimum bei y=X ist eine Modellwahl. Das Potential erzwingt am gemeinsamen Minimum ξ=ξ*, |Χ|=f_e, |Φ|=f_ν und y=X. Diese Bedingungen sind gleichzeitig erfüllbar, weil bei ξ*>1 der Zielwert streng zwischen null und eins liegt.

Die geladenen Diracspalten können wie in Zwei_Flavons.md entlang Χ und JΧ liegen, mit J der Vierteldrehung und dem zweiten rechten geladenen Feld in der Determinantendarstellung. Das neutrale Seesaw-Singulett koppelt proportional zu Φ. Unter der nichtentarteten Zuordnung der leichteren geladenen Richtung zu Χ und der massiven leichten Neutrinorichtung zur Spalte 2 ergibt sich in führender Seesaw-Ordnung

    |U_e2|² = (Χ·Φ)²/R = 1−1/ξ*² = β².

Die Gleichung benutzt die beiden Familienvektoren und den relativen Lorentzfaktor. Die zusätzliche Annahme eines quer präparierten elektromagnetischen Testfelds entfällt in diesem Ansatz. Der Wert von ξ* bleibt wie zuvor kalibriert. Die Einbettung in drei Familien und die genaue Normierung des vollen Seesaw-Blocks bleiben offen.

## Statische Krümmung und gemischte Moden

Am Minimum hat dC keine radiale Komponente. Seine Winkelvariation ist

    dC = R (−2 dξ/ξ + ξ² dy).

Die Normquadrate der beiden unabhängigen, kanonisch normierten Winkelkovektoren sind

    A = (ξ²−1)(1/f_U²+1/f_V²),
    B = 4 X(1−X)(1/f_e²+1/f_ν²).

Setze J₀=κ R²/Λ⁴. Der Hessian im gemischten Winkelblock ist

    [[M⁴ A + 4 J₀ A/ξ², −2 J₀ ξ √(AB)],
     [−2 J₀ ξ √(AB),      J₀ ξ⁴ B     ]].

Die Determinante ist M⁴ J₀ A ξ⁴ B>0 und die Spur ist positiv. Hinzu kommen zwei radiale Massenquadrate 2λ_e f_e² und 2λ_ν f_ν². Von den zehn realen Fluktuationen der zwei Einheitsvektoren und zwei Skalardubletts sind damit im gewählten nichtentarteten Zweig vier massiv und sechs masselos. Die kinetischen Terme liefern auf festem flachem Hintergrund für alle denselben Hauptlichtkegel. Im Beispiel mit allen genannten Skalen und κ gleich eins und dem Registerwert des Versatzes sind die beiden gemischten Massenquadrate ungefähr 0,477725448014 und 6,260544557815. Die masselosen Richtungen haben reguläre Raumgradiententerme.

## Welche Symmetrie die Beziehung schützt

Dieselbe Lorentz- und Familiengruppe erlaubt einen zusätzlichen Term ε(Χ·Φ)². Bei nichtverschwindenden Normen und innerer Winkelstationarität folgt mit diesem Zusatz exakt

    y−X = −ε Λ⁴/(κ R ξ⁴).

Hier werden R und ξ am jeweils verschobenen stationären Punkt ausgewertet. Für kleine ε ist die Ableitung am Beispielpunkt −0,48741829. Die Symmetrie allein verbietet den Zusatzterm also nicht. Der ursprüngliche Operator begründet die gemeinsame Auslese im gewählten Baumordnungsmodell. Eine native oder mikroskopische Begründung seiner Form, ein Schutz gegen erlaubte Terme und der Zusammenhang mit dem Skalenlauf sind weiterhin offen.

## Rechenkontrolle

Python wertet den gemischten Hessian und die Störantwort aus. Wolfram prüft den Gramterm, die Orthogonalitätsinvarianz einschließlich Spiegelungen, die Determinante, die exakte Winkelabweichung und die Beispielmassen. Die Nullwerte sind symbolische Prüfresiduen, der letzte Nullwert ist der Rückgabewert von Print. Keine Messdaten oder Quantenschaltung. OP1 und OP4 bleiben offen.
