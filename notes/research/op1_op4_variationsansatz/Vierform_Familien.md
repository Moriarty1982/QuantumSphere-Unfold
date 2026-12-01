# Vierform-Vermittlung und radiative Verschiebung des Familienwinkels

01.12.2026. Analytische Erkundung nach Rapiditaet_Familien.md. Wir prüfen, wie der positive Gramterm bei festem Fluss erzeugt werden kann und ob seine Baumordnungsrelation bereits durch den relativen Familienwinkel selbst radiativ verschoben wird. Der Versatzwert und die Feldausstattung bleiben gewählt.

## Ein Generator für das positive Quadrat

Der Gramterm aus dem vorherigen Modell ist C=R ξ²(y−X), mit R=|Χ|²|Φ|², ξ=U·V, X=1−1/ξ² und y dem normierten Familienüberlapp. Ein gewöhnlicher schwerer Skalar s mit positivem Massenquadrat und linearer reeller Quellenkopplung hat im statischen Potential M_s²s²/2+λ C s. Seine Elimination ergibt −λ² C²/(2M_s²). Dieses Vorzeichen würde das gewünschte Minimum nicht aus diesem Austausch liefern.

Ein Dreiform-Eichpotential A₃ in vier Raumzeitdimensionen besitzt die Vierform-Feldstärke dA₃. Wähle die duale Komponente f und eine Kopplung an C mit passender Paritätszuordnung. In der Signatur (+,−,−,−) verwenden wir

    L_f=f²/2+λ C f,   λ>0.

Die Feldgleichung ist ∂_μ(f+λ C)=0. Auf einem Gebiet ohne geladene Membranen ist q=f+λ C konstant. Bei festem q ist die richtige reduzierte Wirkungsdichte L_f−q f, ausgewertet bei f=q−λ C. Sie liefert

    W_q= (q−λ C)²/2.

Dies ist der bekannte Vierform-Mechanismus für positive quadratische Potentiale, hier mit einer zusammengesetzten Quelle. Die Referenz für den Mechanismus ist [Kaloper und Sorbo](https://arxiv.org/abs/0811.1989). Wir wählen λ=√κ/Λ². Für q=0 erhält man den vorher eingesetzten positiven Gramterm exakt auf Baumebene. Die Vierform hat keine lokale Ausbreitungsmode. Bei q≠0 und festgehaltenen übrigen Vakuumbedingungen liegt ein inneres Minimum bei y=X+q/(λRξ²), sofern der Wert in (0,1) liegt. Die Wahl der Quelle C und des Sektors q=0 ist zusätzliche Information. Die Drei-Form-Eichsymmetrie erlaubt auch andere skalare Quellen.

## Warum eine Vorzeichen-Symmetrie bei festem ξ nicht verfügbar ist

Bei festen ξ,R ist der Wertebereich von C das Intervall [−Rξ²X,Rξ²(1−X)]. Jede globale Transformation, die diese Größen erhält und C auf −C abbildet, müsste das Intervall auf sich abbilden. Das verlangt X=1/2. Dann realisiert eine Vierteldrehung eines der beiden Familienvektoren die Spiegelung y→1−y im reinen Skalarteil. Beim Registerwert X≈0,30185 hat das Intervall verschiedene Beträge an seinen Enden. Eine solche feste-ξ-Symmetrie steht zur Verfügung, wenn die Intervallbedingung erfüllt ist. Sie ergibt sich beim Registerwert nicht. Transformationen mit einer zusätzlichen Wirkung auf ξ oder R sind nicht Teil dieses Arguments.

## Die Winkelschleife im reduzierten Modell

Nun sei q=0, und die Radien und ξ seien fest. Diese Rechnung ist der entkoppelte Winkelgrenzfall, etwa unter einer entsprechenden Hierarchie der übrigen Massen. Die normierte relative Winkelkoordinate erfüllt y=cos² θ. Das Quadrat wird zum Potential W₀=K_θ(y−X)²/2, mit K_θ=λ²R²ξ⁴. Die effektive kinetische Norm ist F_θ²=f_e² f_ν²/(f_e²+f_ν²), nachdem der gemeinsame Familienwinkel abgetrennt ist. Die kanonische Winkelmasse lautet

    m²(y) = (K_θ/F_θ²)[−8y²+(6+4X)y−2X].

In einer Umgebung des inneren Minimums ist m²>0. Der Ein-Schleifen-Beitrag dieses reellen Skalars in MS-bar ist m⁴[ln(m²/μ²)−3/2]/(64π²), siehe [Martin, Ein-Schleifen-Potential](https://arxiv.org/abs/hep-ph/0111209). Am Baumminimum hat bereits der Koeffizient des Skalenlogarithmus eine nichtverschwindende Winkelableitung:

    d(m⁴)/dy bei y=X = 48 K_θ² X(1−X)(1−2X)/F_θ⁴.

Für X≈0,30185 ist sie positiv. Damit braucht diese reduzierte Theorie einen Ausgleich durch einen laufenden lokalen Term, wenn man das auf dieser Ordnung renormierte Potential skalenunabhängig formuliert. Die Dreiform-Eichsymmetrie allein schützt y=X nicht. Die Rechnung erfasst weder die Schleifen der übrigen Modellfelder noch eine Schwellenanpassung. Eine zusätzliche Symmetrie oder eine vollständige Theorie könnte weitere Beiträge mitbringen.

Im illustrativen Beispiel K_θ=0,01, F_θ²=1/2 und μ=m(X) beträgt die linearisierte Verschiebung +0,0002538577, wenn kein zusätzlicher endlicher Winkelterm am Matchingpunkt eingesetzt wird. Dieses Zahlenbeispiel hängt von der Renormierungsbedingung ab. Der nichtverschwindende Koeffizient des Logarithmus im reduzierten Winkelmodell ist der strukturelle Befund.

## Rechenkontrolle

Python wertet eine Flux-Verschiebung und die Ein-Schleifen-Winkelkraft aus, einschließlich zentraler Differenzenkontrolle des Potentials. Wolfram prüft den Quadratrest bei festem Fluss, das entgegengesetzte statische Austauschvorzeichen des gewöhnlichen Skalars, den Winkel-Hessian und die Ableitung des logarithmischen Terms exakt. Die Nullwerte sind symbolische Prüfresiduen. Der letzte Nullwert ist der Rückgabewert von Print. Keine Messdaten oder Quantenschaltung. OP1 und OP4 bleiben offen.
