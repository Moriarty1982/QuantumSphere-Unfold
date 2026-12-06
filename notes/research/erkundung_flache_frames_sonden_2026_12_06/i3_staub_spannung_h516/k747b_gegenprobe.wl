(* H516 Gegenprobe (Wolfram Language): w_eff = -1 - 2 Hdot/(3 H^2) aus a^3 = J/t; J, J', J'' aus der Bewegungsgleichung. *)
c3 = DiagonalMatrix[{1,-1,0}]/4; m3 = {{0,-I,0},{I,0,0},{0,0,0}};
v0 = Transpose[{{2,-1+I,0}/Sqrt[6], {0,0,1}}];
jt[mm_, cc_, uu_, t_] := Module[{h = mm + cc/t^3, ud, udd}, ud = -I h.uu; udd = -I ((-3 cc/t^4).uu + h.ud);
  ComplexExpand@Re@{Tr[ConjugateTranspose[uu].cc.uu], 2 Tr[ConjugateTranspose[uu].cc.ud], 2 (Tr[ConjugateTranspose[ud].cc.ud] + Tr[ConjugateTranspose[uu].cc.udd])}];
weff[{j_, jd_, jdd_}, t_] := Module[{h = (jd/j - 1/t)/3, hd = (jdd/j - (jd/j)^2 + 1/t^2)/3}, {h, hd, -1 - 2 hd/(3 h^2)}];
Print["Original t=1/2 exakt (J,J',J''): ", Simplify[jt[m3, c3, v0, 1/2]], "  (H, Hdot, w): ", Simplify[weff[jt[m3, c3, v0, 1/2], 1/2]]];
s3 = First@NDSolve[{I w'[s] == (m3 + c3/s^3).w[s], w[1/2] == N[v0]}, w, {s, 1/2, 1}, PrecisionGoal -> 11, AccuracyGoal -> 13];
Print["Original t=0.6, 0.7, 0.8 (H, Hdot, w): ", Table[weff[jt[m3, c3, w[x] /. s3, x], x], {x, {0.6, 0.7, 0.8}}]];
(* Treffer (c)[0] im Sonden-Raum, Original-Zeitmatrix aus linken Kanten *)
Sm = {{0, -1, -1, -1, -1, -1, -1, -1, 1, -1, -1, -1, -1, -1, -1, -1}, {1, 0, 1, 1, -1, -1, -1, 1, 1, -1, 1, 1, -1, -1, -1, 1}, {1, -1, 0, -1, -1, 1, -1, 1, -1, 1, 1, 1, 1, -1, 1, -1}, {1, -1, 1, 0, 1, -1, -1, -1, -1, 1, -1, 1, -1, 1, 1, 1}, {1, 1, 1, -1, 0, -1, 1, 1, -1, -1, -1, 1, 1, 1, -1, -1}, {1, 1, -1, 1, 1, 0, -1, 1, -1, -1, 1, -1, -1, 1, 1, -1}, {1, 1, 1, 1, -1, 1, 0, -1, -1, -1, -1, -1, 1, -1, 1, 1}, {1, -1, -1, 1, -1, -1, 1, 0, -1, 1, 1, -1, 1, 1, -1, 1}, {-1, -1, 1, 1, 1, 1, 1, 1, 0, 1, -1, -1, -1, -1, -1, -1}, {1, 1, -1, -1, 1, 1, 1, -1, -1, 0, 1, 1, -1, -1, -1, 1}, {1, -1, -1, 1, 1, -1, 1, -1, 1, -1, 0, 1, 1, -1, 1, -1}, {1, -1, -1, -1, -1, 1, 1, 1, 1, -1, -1, 0, -1, 1, 1, 1}, {1, 1, -1, 1, -1, 1, -1, -1, 1, 1, -1, 1, 0, 1, -1, -1}, {1, 1, 1, -1, -1, -1, 1, -1, 1, 1, 1, -1, -1, 0, 1, -1}, {1, 1, -1, -1, 1, -1, -1, 1, 1, 1, -1, -1, 1, -1, 0, 1}, {1, -1, 1, -1, 1, 1, -1, -1, 1, -1, 1, -1, 1, 1, -1, 0}};
S1 = Sm; S1[[1,9]] = -1; S1[[9,1]] = 1;
tauv = {0,-1,1,1,1,1,1,1,0,1,-1,-1,-1,-1,-1,-1};
mm = N[I S1/Sqrt[15]]; cc = N[DiagonalMatrix[tauv]/4];
u0 = ConstantArray[0. I, {16,2}]; u0[[2,2]] = 0.991888202859012; u0[[3,1]] = 1.; u0[[9,2]] = -0.093338849216127 - 0.086288193028532 I;
sol = First@NDSolve[{I w'[s] == (mm + cc/s^3).w[s], w[1/2] == u0}, w, {s, 1/2, 1}, PrecisionGoal -> 11, AccuracyGoal -> 13, MaxSteps -> 10^6];
Print["Treffer (c)[0], t=0.5/0.6/0.7 (H, w): ", Table[weff[jt[mm, cc, w[x] /. sol, x], x][[{1,3}]], {x, {0.5, 0.6, 0.7}}]];
