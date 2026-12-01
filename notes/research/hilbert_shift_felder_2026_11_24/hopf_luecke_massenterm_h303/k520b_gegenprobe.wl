(* k520b: Gegenprobe zu H303 in Wolfram Language, eigene Herleitung in Polarvariablen.
   Zwei Aufrufe (Teil A, Teil B), weil der Dienst je Aufruf 60 s erlaubt; die Zaehlsumme laeuft bis k = 300
   (Rest unter 10^-100). Ausgabe: k520b_out.txt *)
out = {}; pr[x___] := AppendTo[out, StringJoin[ToString[#, InputForm] & /@ {x}]];
(* ---- Teil A: Phi = (v + r) Exp[I (q s + th)]/Sqrt[2] ---- *)
lag = 1/2 (D[r[t, s], t]^2 - D[r[t, s], s]^2) + 1/2 (v + r[t, s])^2 (D[th[t, s], t]^2 - (q + D[th[t, s], s])^2) - m0sq/2 (v + r[t, s])^2 - lam/4 (v + r[t, s])^4;
tad = Simplify[D[lag /. {r -> (e &), th -> (0 &)}, e] /. e -> 0];
pr["A2 Tadpole: ", Factor[tad]];
el[f_] := D[lag, f[t, s]] - D[D[lag, D[f[t, s], t]], t] - D[D[lag, D[f[t, s], s]], s];
lin[expr_] := Normal[Series[expr /. {r -> (eps R0 Exp[I (k #2 - w #1)] &), th -> (eps T0 Exp[I (k #2 - w #1)] &)}, {eps, 0, 1}]] /. eps -> 1;
er = Simplify[(lin[el[r]] /. m0sq -> -q^2 - lam v^2)/Exp[I (k s - w t)]];
et = Simplify[(lin[el[th]] /. m0sq -> -q^2 - lam v^2)/Exp[I (k s - w t)]];
mat = {{Coefficient[er, R0], Coefficient[er, T0]}, {Coefficient[et, R0], Coefficient[et, T0]}};
det = Factor[Simplify[Det[mat] /. lam -> a/v^2]];
pr["A2 Determinante: ", det];
ziel = (w^2 - k^2 - 2 a) (w^2 - k^2) - 4 q^2 k^2;
pr["A2 Rest det/v^2 gegen +-Ziel: ", Simplify[det/v^2 - ziel], " | ", Simplify[det/v^2 + ziel]];
pr["A2 statisch: kappa^2 = ", Solve[(ziel /. {w -> 0, k -> I kap})/kap^2 == 0, kap^2]];
pr["A2 Schall: ", Simplify[Normal[Series[k^2 + a - Sqrt[a^2 + 4 q^2 k^2], {k, 0, 2}]]/k^2, a > 0]];
pr["A3: ", Table[{j, (j + 1/2)^2 - 1/4 == j (j + 1), 1/Sqrt[1 - j (j + 1)/(j + 1/2)^2]}, {j, 1/2, 2, 1/2}]];
(* ---- Teil B ---- *)
sm[g_?NumericQ, mu_] := Sum[2 Exp[-2 Pi g Sqrt[((kk + 1)/2)^2 - mu^2]], {kk, 1, 300}];
gM[mu_] := g /. FindRoot[sm[g, mu] == 1, {g, 23/100}, WorkingPrecision -> 25];
gT[mu_] := Log[2]/(2 Pi Sqrt[1 - mu^2]);
gL[mu_] := gM[mu]/gT[mu];
pr["B1 erste Ordnung exakt: ", Simplify[2 (1/2 - (Log[2] - 1/2)/(3/4))], " = ", N[(7 - 8 Log[2])/3, 12]];
Do[With[{x = gL[mu]}, pr["B1 mu=", mu, " gamma_L=", N[x, 12], " (2-gamma_L)/mu^2=", N[(2 - x)/mu^2, 10]]], {mu, {1/20, 1/10, 1/5, 3/10, 2/5, 9/20, 1/2}}];
gl = gL[1/2]; pr["B1 Omega^2(1/2) = ", N[1/(4 (2 - gl)), 12], " ; 2Cos[Pi/8] = ", N[2 Cos[Pi/8], 12], " ; 1+Sqrt[3]/2 = ", N[1 + Sqrt[3]/2, 12], " Abstand ", N[1 + Sqrt[3]/2 - gl, 5]];
pr["B1 Loesung von 2-x = 1/(4x): ", Solve[2 - x == 1/(4 x), x]];
g0 = gM[1/2];
avg[f_] := Sum[2 Exp[-2 Pi g0 Sqrt[(kk/2) (kk/2 + 1)]] f[kk/2], {kk, 1, 300}];
pr["B2 Q1..Q6: ", N[{avg[#(# + 1)/(# + 1/2)^2 &], avg[Sqrt[# (# + 1)]/(# + 1/2) &], avg[1/(2 # + 1) &], avg[2 # + 1 &], avg[Sqrt[# (# + 1)] &], avg[# + 1/2 &]}, 10]];
pr["B2 p_(1/2) = ", N[2 Exp[-2 Pi g0 Sqrt[3]/2], 10], " = 2^(1-gamma_L) = ", N[2^(1 - gl), 10]];
StringRiffle[out, "\n"]
