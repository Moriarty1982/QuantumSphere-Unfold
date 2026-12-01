# Radiative Verschiebung der Lepton-Ausrichtung

30.11.2026. Analytische Erkundung nach Vermittlerskalar.md. Wir halten die Flavon-Hintergründe konstant und betrachten das Standardmodell mit einem aktiven schweren Majorana-Singulett in einem Skalenintervall oberhalb seiner Schwelle. Die Flavon-Ausdrücke werden als Hintergrundwerte effektiver Yukawa-Kopplungen eingesetzt. Diese Rechnung erfasst den universellen Beitrag dieses Sektors und keine Flavon-, Vermittler- oder Schwellenrechnung.

## Lauf der beiden Richtungen

In der rechts-links-Konvention von [Antusch et al., Anhang D.1, (D.33c,d,g)](https://arxiv.org/pdf/hep-ph/0501272#page=40) seien A=Y_e†Y_e und N=Y_ν†Y_ν auf dem gemeinsamen linksseitigen Familienraum. Setze τ=ln(μ/μ₀)/(16π²). Die beiden gemischten Beiträge sind

    dA/dτ |_gemischt = −3/2 {A,N},
    dN/dτ |_gemischt = −3/2 {A,N}.

Die übrigen Terme der betrachteten Beta-Funktionen vertauschen mit der jeweiligen Matrix und ändern ihre Eigenrichtungen an diesem Punkt nicht. Am Matchingpunkt sei A=diag(a_e,a_μ) mit 0≤a_e<a_μ, und N=nP₂ mit n>0. Reelle Familienebene wie zuvor. Der Überlapp der unteren geladenen und oberen neutralen Richtung ist x=tr(PₑP₂). Die Ableitung des geladenen Projektors hat den Nebendiagonaleintrag A′₁₂/(a_e−a_μ). Für den neutralen Projektor gilt P₂′=(N′−tr(N′)P₂)/n. Der Rang bleibt in diesem Fluss erhalten. Beide Ableitungen zusammen liefern

    dx/dτ = −3x(1−x) [(a_e−a_μ) + n(a_e+a_μ)/(a_e−a_μ)].

Der erste Summand kommt von der Drehung der neutralen Richtung, der zweite von der geladenen. Für a_e<a_μ, n>0 und 0<x<1 haben sie dasselbe Vorzeichen. Der Überlapp wächst beim Hochlaufen der Skala und sinkt beim Herunterlaufen. Die bei festen Flavon-Hintergründen am Matchingpunkt gewählte Identifikation x=β² läuft damit in diesem Sektor nicht als konstante Gleichung mit. Der Ausdruck benutzt die führende Seesaw-Eigenrichtung. Er ist kein Lauf über die Schwelle hinweg und keine Vorhersage des physikalischen Mischungswinkels bei einer Messenergie.

## Ein konkreter gemischter Beitrag zur potentiellen Energie

In der Konvention V_H=λ_H(H†H)² ist der reine Lepton-Yukawa-Beitrag zur Ein-Schleifen-Gleichung für λ_H gleich −2 tr(A²+N²) pro τ. Das ist (D.33g) mit λ_H=λ/4. An festen Eigenwerten hängt er nicht vom Winkel ab. Sein Lauf enthält jedoch

    d tr(A²+N²)/dτ |_gemischt = −6 tr(A²N+AN²).

Damit erzeugt die Iteration dieser Ein-Schleifen-Gleichungen den gemischten führenden Doppel-Logarithmus

    Δλ_H |_(τ², gemischt, Y⁶) = 6τ² tr(A²N+AN²).

Dies ist der winkelabhängige Anteil in reiner Yukawa-Ordnung sechs. Die weiteren Produkte aus separaten Spuren sind bei festgehaltenen Spektren winkelunabhängig. Explizite Zweischleifen-Beta-Funktionen können einfache Logarithmen liefern. Matchingterme und weitere dynamische Felder sind hier nicht bestimmt.

Für den Zweifamilienpunkt ist die Steigung dieser Spur nach x exakt n(a_e−a_μ)(a_e+a_μ+n). Sie ist negativ. Nach Einsetzen der Flavon- und Higgs-Hintergründe ist der Beitrag proportional zu (H†H)² und hängt vom relativen Flavon-Überlapp ab. Er erzeugt bei H†H>0 einen transversalen Gradienten an der früheren Achsenlösung. Der Term enthält insgesamt sechs Yukawa-Faktoren. Bei den hintergrundabhängigen Yukawa-Operatoren entspricht er daher nicht automatisch dem Koeffizienten der reinen Flavon-Quartikkopplung. Der berechnete Beitrag zeigt eine konkrete radiative Winkelabhängigkeit. Er bestimmt die gesamte Winkelenergie und die Netto-Verschiebung des Minimums nicht.

## Numerische Kontrolle

Für illustrative quadratische Yukawa-Eigenwerte (a_e,a_μ,n)=(0,0004; 0,0025; 0,01) und x=β_sym² ergibt sich dx/dτ≈0,01005809. Eine Dekade nach oben liefert linearisiert Δx≈1,4666·10⁻⁴. Der entsprechende Koeffizient von x im Doppel-Logarithmus von λ_H ist −3,45583·10⁻¹⁰. Diese Eingaben sind kein Lepton-Massenfit.

Python verwendet analytische Eigenprojektoren zweier leicht veränderter Matrizen zur Differenzenkontrolle. Wolfram prüft den Fluss und die gemischten Spuren exakt. Beim ersten symbolischen Lauf blieb vor der Expansion ein unersetztes r² aus der Nebendiagonale stehen. Im gespeicherten zweiten Lauf ist r²=x(1−x) angewandt und der Flussrest null. Nullreste sind algebraische Prüfresiduen. Der letzte Ausgabewert Null kommt von Print. Keine Quantenschaltung und keine QAM-Steuerung. OP1 und OP4 bleiben offen.
