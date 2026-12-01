# Voller bosonischer Ein-Schleifen-Beitrag zur Ausrichtung

01.12.2026. Fortsetzung von Vierform_Familien.md im Sektor q=0. Wir halten die Zwei-Vektor-Zwei-Flavon-Wirkung aus Rapiditaet_Familien.md fest. Die Vierform hat keine lokale Ausbreitungsmode und ist bereits eliminiert. Die Rechnung umfasst alle zehn lokalen bosonischen Fluktuationen dieser Wirkung, mit flacher festgehaltener Metrik. Standardmodell-, Lepton- und Gravitationsschleifen fehlen in diesem Geltungsbereich.

## Welche Ableitung den physikalischen Winkel verschiebt

Schreibe x=X=1−1/ξ² am Baumminimum, R=f_e² f_ν² und j=κ/Λ⁴. Der Zielunterschied ist ρ=y−X(ξ). Wir verwenden den kovarianten Hessian H des Potentials bezüglich der kanonisch normierten Tangentialfelder. Die verwendeten Hyperboloid-Karten haben am Ursprung verschwindende erste Ableitungen der Feldraummetrik. Das effektive Ein-Schleifen-Potential wird in der Konvention von [Martin](https://arxiv.org/abs/hep-ph/0111209) aus diesem Hessian berechnet.

Die Verschiebung der Baumstationarität ist δϕ=−H⁺∇V₁ in den Richtungen mit positiver Baumkrümmung. Die übrigen Richtungen liegen am Baumminimum auf Symmetrieorbits. Für den Überlapp ist nur die Projektion dρ·δϕ maßgeblich. Sei v_C=dC=Rξ² dρ am Baumminimum. Die vier Gradienten der Verschwindebedingungen sind unabhängig. Aus H=Σ k_i v_i v_iᵀ folgt v_Cᵀ H⁺v_i=δ_Ci/j. Der dazu duale Vektor variiert C bei fester Rapidität und festen Radien. Weil ∂C/∂y=Rξ², ergibt sich für jeden symmetrieinvarianten Potentialbeitrag \(\delta\rho=-\partial_y V_1/(jR^2\xi^4)\u005c), wobei die partielle Ableitung ξ und die Radien festhält. Die Projektion erlaubt trotzdem die Rückwirkung aller massiven Richtungen auf das Minimum. Sie ist eine Aussage über den Unterschied ρ, nicht über die Verschiebung der einzelnen Feldwerte.

## Logarithmischer Anteil und seine Auslöschung

Setze F=f_U⁻²+f_V⁻² und J=f_e⁻²+f_ν⁻². Der Koeffizient der expliziten logarithmischen Skalenabhängigkeit von δρ bei festgehaltenen Baumparametern ist G/(32π²), wobei

    G = ∂_y tr(H²)/(jR²ξ⁴)
      = −4 M⁴ x(1+5x) F² + [16 j R² x/(1−x)] P,
    P = −(1+5x)(1−x)² F² + 2(1−x)(1−6x) FJ + 3(1−2x) J².

Die radialen Eigenrichtungen haben in der gewichteten Spur keine erste Winkelableitung am Baumminimum. Die Formel folgt durch zweimaliges Differenzieren der vier Potenzialquadrate in den kanonischen Karten. Wolfram prüft den vollständigen allgemeinen Ausdruck mit symbolisch freien positiven Skalen. Python bildet den zehn-dimensionalen Hessian unabhängig und vergleicht seine Spurdifferenz mit G.

Für den Registerwert x≈0,3018465 und gleiche kinetische Skalen F=J ist G bei positiven Kopplungen strikt negativ. Die eingefrorene reine Winkelschleife aus Vierform_Familien.md hat unter dieser Konvention das umgekehrte Vorzeichen. Die gemischten Winkelmoden sind daher für die Richtung der Verschiebung wesentlich. Beim Registerwert und positiven Skalen ist eine Wahl G=0 nur für F/J<0,6262567413 möglich. Dann ist P>0, und ein passendes positives Verhältnis M⁴/j kann G auf null setzen.

## Der endliche Anteil bleibt bei dieser Wahl bestehen

Für die zwei positiven Winkelmassenquadrate m₋²<m₊² ergibt die Rechnung

    ∂_y(m₋²+m₊²)
      = jR² [−2(1+5x)F/(1−x) + 6(1−2x)J/(1−x)²].

Hier ist die Spur der positiven Winkelmassen gemeint. Die Spur des gesamten Hessians kann abseits des Minimums auch Ableitungen der dort masselosen Eigenwerte enthalten. Diese tragen nicht zum Ein-Schleifen-Gewicht m² ∂_y m² am Baumminimum bei.

Für 0<x<1/2 ist der Nullpunkt dieser Winkelmassenspur bei r_T=3(1−2x)/[(1+5x)(1−x)], mit r=F/J. Es gilt P(r_T)/J²=−3x(1−2x)/(1+5x)<0. Da P/J² nur eine positive Null besitzt und bei r=0 positiv ist, impliziert P>0 stets eine strikt positive Winkelmassenspur-Ableitung. Der gemischte Winkelblock hat zwei verschiedene Eigenwerte. Wenn G=0 eingestellt ist, gilt daher m₋² (m₋²)′=−m₊² (m₊²)′>0. Die beiden entgegengesetzten Gewichte multiplizieren verschiedene Massenlogarithmen. Folglich bleibt in dieser Konvention der endliche reine Bosonenbeitrag zu δρ positiv. Eine gleichzeitige Auslöschung des Logarithmus und des endlichen Beitrags durch Wahl nur dieser Baumkopplungen ergibt sich in dieser Modellfamilie bei 0<x<1/2 nicht.

Im Zahlenbeispiel f_U=f_V=√2, f_e=f_ν=1, j=0,01, λ_e=0,03 und λ_ν=0,02 ergibt M⁴≈0,028943618224 einen exakten logarithmischen Nullpunkt. Ohne zusätzlichen endlichen Gegenoperator bleibt δρ≈+7,25293·10⁻⁵. Dieser endliche Wert gehört zur angegebenen Potential- und Renormierungskonvention. Ein erlaubter lokaler Gegenoperator oder weitere dynamische Sektoren können ihn ändern. Die RGE-Abhängigkeit eines vollständig renormierten Ergebnisses kann ebenfalls nicht aus dieser Teilrechnung gelesen werden.

## Kontrolle

Python verwendet mpmath-Differentiation des vollen Potentials, Spurdifferenzen bei zwei Schrittweiten und die kanonischen Eigenprojektoren. Wolfram berechnet die zehn-dimensionalen analytischen Ableitungen separat, prüft G, die positive Massenspur, den Nullpunkt und die endlichen Beispielwerte. In einem ersten Kontrollausdruck wurde die gesamte Massenspur mit der positiven Spur verglichen. Die korrigierte Kontrolle projiziert auf den massiven Unterraum und hat exakten Nullrest. Symbolische Nullen sind Prüfreste. Das abschließende Null ist der Rückgabewert von Print. Keine Messdaten oder Quantenschaltung. OP1 und OP4 bleiben offen.
