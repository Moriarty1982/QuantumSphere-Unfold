# OP1: Stabilität der Primzahlresonanz bei endlicher Frequenzauflösung

Basis 94211556. Schreibe S(X,ω)=Σ_(γ≤X) cos(ωγ), unter der vollständigen Ordinatenannahme der vorherigen Notizen. Für einen festen Takt ω gibt Ford–Zaharescu S(X,ω)/X→K(ω). Wir mitteln die Frequenz mit einer Gaußverteilung der Standardabweichung σ um ω. Diese breit gewählte Vergleichsoperation ist im Companion nicht als native Auslese belegt. Ihre Fouriertransformierte gewichtet jede Ordinate exakt mit exp(−σ²γ²/2).

Bei festem σ>0 ist die gedämpfte Summe absolut konvergent, aus N(X)=O(X log X), und ihr Quotient durch X verschwindet. Ist dagegen σ=a/X mit festem a≥0, liefert Stieltjes-Integration
S_σ(X)/X = e^(−a²/2) S(X)/X + ∫₀¹ a²u exp(−a²u²/2) S(uX)/X du.
Aus S(t)=K t+o(t) und |S(t)|≤C t (auch bei kleinen t, da die erste Ordinate positiv ist) folgt durch dominierte Konvergenz K ∫₀¹ exp(−a²u²/2)du. Der Integralfaktor ist sqrt(π/2) erf(a/sqrt 2)/a für a>0, mit Grenzwert 1 bei null. Allgemein gilt für σX→∞ die Schranke |S_σ(X)|/X=O(1/(σX)), durch dieselbe partielle Integration und |S(t)|≤Ct. Ein stabiler nichtverschwindender Grenzbeitrag verlangt in diesem Modell eine Frequenzauflösung von Ordnung 1/X oder feiner.

Wolfram prüft den Integrandenrest exakt und illustriert die Dämpfung für den Primtakt log 2 mit 256 ausgewählten Ordinaten. Die Faktoren für a=1,2,4 sind 0,85562, 0,59814, 0,31331. Eine erste Integralauswertung enthielt interne Vorabwarnungen; die abgelegte Fassung prüft die Stammfunktion durch Ableitung. Die finite Stichprobe ist eine Illustration, der Grenzsatz folgt analytisch aus dem zitierten Resonanzsatz. Quelle: https://www.ford126.web.illinois.edu/wwwpapers/fz.pdf.

Der Auflösungstest eröffnet eine konkrete notwendige Frage an die Kaskade: Trägt sie einen Modus mit scharfer Frequenz oder eine mit der spektralen Reichweite anwachsende Beobachtungszeit? Eine feste positive Frequenzbreite genügt in diesem Modell nicht. Die Grenzrechnung setzt keine vierte Restpotenz und liefert keine Bestimmung von β_sym.
