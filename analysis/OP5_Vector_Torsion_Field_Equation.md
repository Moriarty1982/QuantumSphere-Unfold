# OP5-Erkundung zur Verbindungsgleichung der kovarianten Sonden-Koframe

03.12.2026. Die Rückwärtssuche beginnt bei einer beschleunigten FLRW-Metrik und fragt, welche Verbindung sie mit der Sonden-Auslese verträglich macht und welche Quelle diese Verbindung in einer deklarierten Wirkung braucht. Das ist eine analytische Erkundung des Wirkungsansatzes. Die Hintergrundparameter des in r80 abgeschlossenen Vergleichsmodells gehen nirgends ein.

Vorwissen: `OP5_Connection_Reaction_Followthrough.md` liefert die volle Multiplikatorvariation nach der unabhängigen Lorentz-Verbindung. `OP5_Dirac_Spin_Connection_Symmetry_Test.md` bestimmt die axiale Indexsymmetrie der minimalen Dirac-Quelle. `OP5_Torsionful_Geometric_Witness.md` belegt die Integrabilitätsidentität und eine flache Metrik mit Torsion vom Vektortyp. `OP5_Spin_Connection_Compatibility.md` behandelt die homothetische Geometrie und den Widerspruch bei einem unverändert konservierten einzelnen Dirac-Strom. Hier ist $X^a=j_S^a/2$ als ausgewählte Kreuzbilineare der Sonden vorgesehen.

## Geometrische Folgerung

Die gesetzte Auslese ist $e^a=D X^a$. Die reelle Koframe sei invertibel, die unabhängige Verbindung Lorentz-kompatibel. In Raumzeitindizes, mit $X^\nu=e_a{}^\nu X^a$, folgt $\nabla^\Gamma_\mu X^\nu=\delta^\nu_\mu$. Ferner gilt $T^a=R^a{}_bX^b$ und wegen $R_{ab}=-R_{ba}$ auch $X_aT^a=0$.

Bei total antisymmetrischer Torsion ist daher $\iota_X T=0$. Der zugehörige Kontorsionsterm $K(Y,X)$ verschwindet, also $\nabla^g X=\mathrm{id}$, wobei $\nabla^g$ die Levi-Civita-Verbindung bezeichnet. Kommutieren der Ableitungen liefert $R^g(Y,Z)X=0$ und damit $\operatorname{Ric}^g(X,\cdot)=0$. Ein Einstein-Vakuum $\operatorname{Ric}^g=\Lambda_{\rm geom}g$ mit $\Lambda_{\rm geom}\ne0$ würde $X=0$ auf dem gesamten Gebiet verlangen und damit der Koframe-Bedingung widersprechen. Auch ein von null verschiedener lichtartiger Vektor hat eine von null verschiedene metrisch duale 1-Form. Für eine FLRW-Metrik $g=dt^2-a(t)^2\gamma_k$ gilt $\operatorname{Ric}^g_{tt}=-3\ddot a/a$, $\operatorname{Ric}^g_{ti}=0$. Auf einem Intervall mit $\ddot a\ne0$ müsste $X^t=0$ gelten. Wegen $\Gamma(g)^t_{t\mu}=0$ widerspricht das $\nabla^g_tX^t=1$. Dieser Zweig erzwingt somit $\ddot a=0$ auch ohne eine vorab gewählte zeitartige Orientierung von $X$.

## Erforderliche Verbindung und ihre Quelle

Für die zur FLRW-Symmetrie ausgerichtete Wahl $X=t\partial_t$ nach Wahl des Zeitursprungs folgt diese Normierung aus $d(X^2)=2X^\flat$. Die Zeitvariable ist Eigenzeit, das Gebiet liegt bei $t\ne0$. Mit Signatur $+---$, Ableitungsindex $\mu$ und Kontorsion vom Vektortyp

\[
K^\rho{}_{\mu\nu}=\delta^\rho_\mu V_\nu-g_{\mu\nu}V^\rho,
\qquad V=V_t(t)\,dt
\]

hat die räumliche Komponente von $\nabla^\Gamma X$ den Faktor $t(H+V_t)$, mit $H=\dot a/a$. Die zeitliche Komponente ist eins. Daher gilt zwingend

\[
V_t=\frac1t-H.
\]

Dies gilt insbesondere für konstantes $H\ne0$. Der reine Vektortyp kann dann die Koframe-Bedingung erfüllen. Als zusätzliche geometrische Kontrolle setze $B^\nu{}_\mu=K^\nu{}_{\mu\rho}X^\rho$ und $b=\mathrm{tr} B$. Aus $d(X^2)=2X^\flat$ folgt, dass $\nabla^g X=I-B$ metrisch selbstadjungiert ist und $\nabla^g_X X=X$. Die Divergenz der letzten Identität ergibt in der verwendeten Ricci-Konvention

\[
\operatorname{Ric}^g(X,X)=X(b)+b-\mathrm{tr}(B^2).
\]

Zur dynamischen Prüfung wähle für diese Erkundung $S_{\rm grav}=+\int d^4x\,e R(\Gamma)/(2\kappa)$, $e=|\det e^a{}_\mu|$, mit $R_{\sigma\nu}=R^\rho{}_{\sigma\rho\nu}$ und $R^\rho{}_{\sigma\mu\nu}=\partial_\mu\Gamma^\rho{}_{\nu\sigma}-\partial_\nu\Gamma^\rho{}_{\mu\sigma}+\cdots$. Der explizite Wirkungskoeffizient fixiert das Vorzeichen der folgenden Reaktion. Hinzu kommen minimal und reell symmetrisierte Dirac-Terme sowie die Zwangswirkung $\int d^4x\,\lambda_a{}^\mu(e^a{}_\mu-D_\mu X^a)$. Schreibe $L_\rho{}^\mu=e^a{}_\rho\lambda_a{}^\mu/e$. Die Variation nach dem Vektoranteil erfolgt bei fester Koframe und festem $X^a$. Der Dirac-Verbindungsterm ist vollständig antisymmetrisch und hat in dieser Variation null Projektion.

Für die hier verwendete Vektorkontorsion liefert Einsetzen in die Ricci-Kontraktion $R(\Gamma)=R(g)-6\nabla^g_\mu V^\mu-6V_\mu V^\mu$. Die drei Beiträge zur projizierten Euler-Gleichung sind somit der gravitative Term, die verschwindende minimale Dirac-Projektion und die Multiplikatorreaktion:

\[
\frac{6}{\kappa}V^\nu=L_\rho{}^\nu X^\rho-(\operatorname{tr}L)X^\nu.
\]

Bei isotropem $L^\mu{}_{\nu}\$ mit räumlichem Diagonaleintrag $L_s$ (je Richtung) wird seine zeitliche rechte Seite zu $-3tL_s$. Die von der Koframe verlangte **Feldgleichung für die räumliche Reaktion** lautet in dieser Konvention daher

\[
L_s=-\frac{2}{\kappa t}\left(\frac1t-H\right).
\]

## Räumliche Koframe-Gleichung auf dem flachen FLRW-Zweig

Für $e^0=N\,dt$, $e^i=a\,dx^i$, $X^a=(X^0,0,0,0)$ und den reinen Vektoranteil setze $\omega^i{}_0=b_0\,dx^i$, mit unabhängigem $b_0(t)$. Der Skalar lautet $R(\Gamma)=-6[\dot b_0/(Na)+b_0^2/a^2]$. Pro mitbewegtem Volumen ist der für die $a$- und $b_0$-Variation relevante Teil der Wirkungsdichte

\[
-\frac3\kappa(a^2\dot b_0+Na b_0^2)-Na^3\rho_{\rm vac}
+3r(a-b_0 X^0)+\mathcal L_{\rm Sonden}.
\]

Hier ist $r$ der räumliche Eintrag der Multiplikatordichte mit $L_s=r/a^2$ bei $N=1$. Der zeitliche Zwang enthält allein $N-\dot X^0$ und hat keinen Anteil an diesen beiden Variationen. Der ausgewählte Sondenstrom $X^0$ besteht aus Tangentialraumkomponenten und wird bei diesen Variationen wie die Spinoren festgehalten. Für minimal symmetrisierte Dirac-Sonden verschwindet die direkte $b_0$-Variation. Die $a$-Variation hält $b_0$ fest. Setze erst danach $N=1$, $X^0=t$, $b_0=a/t$. Die $b_0$-Variation liefert so denselben $L_s$ wie oben.

Mit $\Pi_{\rm Sonden}=(3a^2)^{-1}\delta S_{\rm Sonden}/\delta a$ pro mitbewegtem Volumen folgt aus der $a$-Variation

\[
\Pi_{\rm Sonden}(t)-\rho_{\rm vac}=\frac{1}{\kappa t^2}.
\]

Alle $H$-Terme fallen in dieser Gleichung weg. Keine konstante $\rho_{\rm vac}$ kann den rechten Ausdruck auf einem offenen Zeitintervall ohne eine zusätzliche räumliche Quelle liefern. Das ist eine notwendige Bedingung für genau diesen homogenen, räumlich flachen Wirkungsansatz. Die Spinorvariation muss weiterhin $X^a=j_S^a/2$ realisieren, außerdem müssen die übrigen Feldgleichungen einschließlich der C7-Schließung erfüllt sein. Insbesondere müsste für die rein vektorielle Wahl die axiale Spinquelle insgesamt verschwinden. Die Anzahl der Seeds bleibt gleich. Für I3 (Gravitation beider Lesarten der Mischung) ist jetzt die räumliche Wirkung der Mischung als Quellgröße festgelegt, die mit der rechten Seite verglichen werden kann.

Python/SymPy und Wolfram bilden die Verbindungen und Ricci-Tensoren aus der räumlich flachen FLRW-Metrik. Beide prüfen die Koframe, Ricci-Identität, skalare Krümmungszerlegung und räumliche Variation. Wolfram prüft auch die isotrope Reaktionskontraktion. Nullmatrizen und Nullskalare sind Prüfresiduen. `Out[1]=Null` ist der Rückgabewert von `Print`. Die Rechnung enthält keine Quantenschaltung.
