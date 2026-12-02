(* k582b: unabhaengige Gegenprobe zu H354 in Wolfram Language (Ausgabe in k582b_out.txt).
   T1: Bogenlaenge der x^3-Lichtlinie auf dem Torus r = 1, R = 1/beta mit NIntegrate (analytische Ableitungen statt Differenzen),
       FindRoot fuer 2 L(beta) = tau0 + 2 pi k, k = 4, 5, 6; exaktes tau0 = -2 ArcTan[3/Sqrt[2]].
   T2: Selbstkonsistenz Seele + Wand bei freiem K (Tiefe 1/2 Log[3]). *)
c = 1/Sqrt[2]; a = {0, c, c}; e1 = {1, 0, 0}; e2 = Cross[a, e1];
p[t_] := {Cos[Pi/4 t^3] Cos[Pi/2 t], Cos[Pi/4 t^3] Sin[Pi/2 t], Sin[Pi/4 t^3]};
s[t_] := p[t] . a;
ps0 = ArcTan[3/Sqrt[2]]; tau0 = -2 ps0; tau = 2 Pi + tau0;
psiL[t_] := ArcTan[p[t] . e1, p[t] . e2] + tau (s[t] + 1)/2;
phiL[t_] := Pi (s[t] + 1);
dpsi[t_] = D[ArcTan[p[t] . e1, p[t] . e2], t] + tau D[s[t], t]/2;
dphi[t_] = Pi D[s[t], t];
Print["Grenzwerte psi(t -> -1), psi(t -> 1) in Grad: ", N[{ArcTan[p[-1 + 10^-9] . e1, p[-1 + 10^-9] . e2], psiL[1 - 10^-9]}/Degree, 10]];
L[beta_?NumericQ] := NIntegrate[Sqrt[((1/beta + Cos[psiL[t]]) dphi[t])^2 + dpsi[t]^2], {t, -1, 1}, PrecisionGoal -> 10, AccuracyGoal -> 12, MaxRecursion -> 20];
Print["L(0,5), L(beta_sym), L(0,7): ", NumberForm[L /@ {0.5, 0.5494056410, 0.7}, 10]];
Do[sol = beta /. FindRoot[2 L[beta] == tau0 + 2 Pi k, {beta, 0.55}, AccuracyGoal -> 10];
   Print["k = ", k, ": beta = ", NumberForm[sol, 10], ", <= 1/Sqrt[2]: ", sol <= 1/Sqrt[2.]], {k, 4, 6}];
Print["Seele (k581): beta = ", N[1/(2 - ps0/(2 Pi)), 10]];
(* T2 *)
les[K_?NumericQ] := With[{q2 = 1 - K^2/4, d = Log[3]/2}, If[q2 > 0, Tanh[Sqrt[q2] d]/Sqrt[q2], Tan[Sqrt[-q2] d]/Sqrt[-q2]]];
Ksc = K /. FindRoot[K 2 Pi/les[K] == 8 Pi - 2 ps0, {K, 1.999}, WorkingPrecision -> 25];
mW[b_] := 91.1880 ((1 + b^2)/(1 - b^2))/Sqrt[1 + ((1 + b^2)/(1 - b^2))^2];
Print["T2: K_sc = ", NumberForm[Ksc, 10], ", beta_sc = ", NumberForm[les[Ksc], 10], ", m_W = ", NumberForm[mW[les[Ksc]], 8], " GeV"];
