# OP5-Erkundung zur selbstkonsistenten Sondendynamik

03.12.2026. Fortsetzung der [Verbindungsgleichung der Sonden-Koframe](OP5_Vector_Torsion_Field_Equation.md). Die dort deklarierte reelle Einstein–Cartan-Wirkung mit unabhängigem $e,\omega$, minimal symmetrisierter Dirac-Kinetik und Multiplikator für $e^a=DX^a$ bleibt die Grundlage. Im Zwei-Sonden-Fall gilt $X^a=\bar\Psi(C\otimes\gamma^a)\Psi$ mit $C=\sigma_x/4$. Im Drei-Moden-Vergleich wird dieser Selektor um eine Null erweitert. Die dritte Mode ist damit in der minimalen Dirac-Spinquelle enthalten. Der alte OP5-Vergleichskeim aus r80 und dessen Hintergrundwerte gehen nicht ein.

## Ausschluss mit zwei klassischen Dirac-Sonden

Die FLRW-Symmetrie setzt $X^i=0$. Eine rein vektorielle Torsion mit isotroper Multiplikator-Reaktion fordert eine verschwindende gesamte axiale Raumquelle. Beide Bedingungen zusammen erzwingen $X^0=0$ für genau zwei klassische Dirac-Spinoren, auch wenn beide Eigenräume von $\gamma^0$ besetzt sind.

Schreibe die oberen Dirac-Komponenten als Matrix $A$ (interne Zeilen, Spinspalten) und die unteren als $\sigma_x B$. Die räumliche axiale Quelle liest den spurfreien Teil von $A^\dagger A+B^\dagger B$. Der räumliche ausgewählte Vektor liest den spurfreien Teil von $A^\dagger B+B^\dagger A$. Bei ihrem gemeinsamen Verschwinden sind die Gram-Matrizen $(A\pm B)^\dagger(A\pm B)$ skalar. Für quadratische Matrizen gilt dasselbe mit umgekehrter Produktordnung. Das folgt für einen positiven Skalar aus Invertierbarkeit und für null aus der Norm. Addieren ergibt $AA^\dagger+BB^\dagger\propto I$. Da $\sigma_x$ mit sich selbst kommutiert, ist $X^0=\tfrac14\operatorname{tr}[\sigma_x(AA^\dagger+BB^\dagger)]=0$. Auf dem FLRW-Zweig verlangt $e^0=DX^0$ in Eigenzeit dagegen $X^0=t$ nach Wahl des Zeitursprungs. Der Ausschluss hängt an den lokalen Bilinearen und gilt unabhängig vom gewählten konstanten Hermiteschen Massenaustausch.

## Geschlossene Gleichung im Drei-Moden-Vergleich

Wir wählen den räumlich flachen homogenen Zweig mit $e^0=N\,dt$, $e^i=a\,dx^i$, $\omega^i{}_0=b_0\,dx^i$ und einer Multiplikatordichte mit Einträgen $(q,r,r,r)$. Alle Dirac-Spinoren liegen im oberen $\gamma^0$-Eigenraum. Sei $M=M^\dagger$ die konstante interne Massen- und Austauschmatrix, und sei $u=a^{3/2}\Psi_{\rm oben}$ die $3\times2$-Matrix der reskalierten Sondenamplituden. Die Normierung ist so gewählt, dass $X^0=a^{-3}\operatorname{tr}(u^\dagger C u)$.

Partielle Integration von $q(N-\dot X^0)+3r(a-b_0 X^0)$ liefert im Spinorteil $(\dot q-3rb_0)X^0$. Daher ist $i\dot u=(NM-fC)u$ mit $f=(\dot q-3rb_0)/a^3$. Aus dieser Gleichung folgt für die räumliche Dirac-Reaktion auf der Lösung $\Pi_{\rm Sonden}=-fX^0$. Die räumliche Koframe-Gleichung der vorigen Erkundung setzt daher $f=-\rho_{\rm vac}/t-1/(\kappa t^3)$, nachdem $N=1$ und $X^0=t$ aus der Zwangsgleichung eingesetzt wurden. Das geschlossene System auf einem offenen Intervall bei $t>0$ lautet

\[
i\dot u=\left[M+\left(\frac{\rho_{\rm vac}}t+\frac1{\kappa t^3}\right)C\right]u,
\qquad
a^3=\frac{\operatorname{tr}(u^\dagger C u)}{t}.
\]

Es gilt auf jedem Intervall mit positivem Zähler. Die Anfangsbedingung $u^\dagger u=sI_2$ mit $s>0$ bleibt erhalten, weil $u$ von links unitär entwickelt wird. Dadurch verschwindet die axiale Raumquelle. Die axiale Zeitquelle und der ausgewählte räumliche Vektor verschwinden im oberen Dirac-Eigenraum. Mit $\varepsilon=a^{-3}\operatorname{tr}(u^\dagger M u)$ liefert die Lapse-Variation $q=a^3[\rho_{\rm vac}+\varepsilon+3/(\kappa t^2)]$. Die Verbindung liefert $r=2a^2(H-1/t)/(\kappa t)$ und $b_0=a/t$. Aus der Spinorgleichung folgt $\dot\varepsilon+3H\varepsilon=f(1+3Ht)$ durch den Kommutator von $M$ und $C$. Damit reproduzieren das rekonstruierte $q,r,b_0$ den eingesetzten Wert $f$.

Der homogene Ansatz erfüllt auch die übrigen Komponenten der unreduzierten Euler-Gleichungen des deklarierten Parents. Die minimale Lorentz-Variation ist axial und verschwindet. Die volle symmetrisierte Verbindungskinetik im Spinoroperator verschwindet für die eingeschalteten Boost-Komponenten, weil das Clifford-Dreifachprodukt dort einen wiederholten Raumindex enthält. Im Koframe-Stress verschwindet der räumliche Zeitableitungsstrom der ausschließlich oberen Komponenten. Palatini-Koframe-Variation und Multiplikator-Reaktion sind diagonal, die drei räumlichen Diagonalen gleich. In der Verbindungsvariation liefern Geometrie und Reaktion nur die drei gleichen Boost-Komponenten, deren Gleichung durch die $b_0$-Variation geprüft ist. In der Spinorvariation ist $\partial_\mu\lambda_a{}^\mu-\lambda_b{}^\mu\omega^b{}_{a\mu}=(\dot q-3rb_0,0,0,0)$. Der volle Zwang $e^a-DX^a=0$ gilt komponentenweise.

## Lokales Beispiel mit beschleunigter Expansion

Wähle Vergleichseinheiten mit $\kappa=1$, $\rho_{\rm vac}=0$, $C=\operatorname{diag}(1,-1,0)/4$. Die erste Spalte von $u(1/2)$ sei $(2,-1+i,0)^T/\sqrt6$, die zweite $(0,0,1)^T$. Setze $M=\sigma_y\oplus0$ in dieser Selektorbasis. Für $J=\operatorname{tr}(u^\dagger C u)$ folgen am Anfangspunkt $(J,\dot J,\ddot J)=(1/12,1/3,1)$. Somit sind $H(1/2)=2/3$ und $\ddot a(1/2)/a(1/2)=4/9$ positiv. Stetige Abhängigkeit der Lösung erlaubt hinreichend kleine von null verschiedene hermitesche Kopplungen der dritten Mode zu beiden anderen bei weiter positiver Expansion und Beschleunigung auf einem lokalen Intervall.

Die beiden positiven Ableitungen belegen ein lokales Lösungsexemplar dieser gesetzten Wirkung. Für die geometrische Auslese ist $a^3t=J$ durch die erhaltene Gesamtnorm beschränkt. Fortgesetzte Expansion bis $t\to\infty$ ist auf diesem Zweig ausgeschlossen. Die Wirkung setzt $M,C,\kappa,\rho_{\rm vac}$ und das gewählte Anfangsdatum ein. Die Rechnung liefert keine native Einbettung des Drei-Moden-Selektors in $P_{C_7}$, keine Herleitung dieser Kopplungen und keinen Wert für die Vakuumenergie. Die Anzahl der Seeds bleibt gleich. Die nächste native Prüfung ist, ob der interne Träger mit den in OP5 bereits vorgesehenen triadischen Austauschslots dieselbe Paarung und dieselbe Drehimpulsbilanz trägt.

Python/SymPy differenziert die Spinoramplitude und prüft die rekonstruierten Reaktionen exakt. Wolfram verwendet stattdessen Kommutatoren zur zweiten Ableitung und prüft die quadratische Gram-Identität sowie die Reaktionsgleichung. Die tatsächlichen Ausgaben liegen bei den Skripten. Es wird keine Quantenschaltung modelliert.
