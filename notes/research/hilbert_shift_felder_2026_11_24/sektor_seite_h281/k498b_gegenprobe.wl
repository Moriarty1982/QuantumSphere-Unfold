(* k498b: unabhaengige Gegenprobe zu H281 (Wolfram Language, exakt). Eigene Darstellung: j = sigma_x (Python: j = sigma_z). *)
out = {};
pr[s__] := AppendTo[out, StringJoin[ToString[#, InputForm] & /@ {s}]];
id = IdentityMatrix[2]; j = {{0, 1}, {1, 0}}; i = {{0, -1}, {1, 0}}; k = j . i;
ep = (id + j)/2; em = (id - j)/2; np = em . i . ep; nm = ep . i . em;
cf[m_] := {(m[[1, 1]] + m[[2, 2]])/2, (m[[2, 1]] - m[[1, 2]])/2, (m[[1, 2]] + m[[2, 1]])/2, (m[[1, 1]] - m[[2, 2]])/2}; (* s, c_t, c_j, c_k *)
cc[a_, b_] := a id + b i;
pr["Einheiten: i.i = ", i . i, ", j.j = ", j . j, ", k.k = ", k . k, ", i.j + k = ", i . j + k, ", n+ - i.e+ = ", np - i . ep, ", (i+j)^2 = ", (i + j) . (i + j)];
(* Einbettungen: (aI + bI i) fuer c_Im, (aR + bR i) fuer c_Re; S: (c_Im, c_Re) -> (conj c_Re, conj c_Im) *)
e1[aI_, bI_, aR_, bR_] := cc[aI, bI] . ep + cc[aR, bR] . em;
e2[aI_, bI_, aR_, bR_] := cc[aI, bI] + cc[aR, bR] . j;
pr["A E1: Ad(k) psi - psi(S c) = ", Simplify[k . e1[aI, bI, aR, bR] . Inverse[k] - e1[aR, -bR, aI, -bI]], ";  Ad(i) psi - psi(S c) = ", Simplify[i . e1[aI, bI, aR, bR] . Inverse[i] - e1[aR, -bR, aI, -bI]]];
pr["A E1: Ad(i) psi - psi(Tausch ohne Konjugation) = ", Simplify[i . e1[aI, bI, aR, bR] . Inverse[i] - e1[aR, bR, aI, bI]]];
pr["A E2: j.psi - psi(S c) = ", Simplify[j . e2[aI, bI, aR, bR] - e2[aR, -bR, aI, -bI]], ";  Ad(k) psi - psi(S c) = ", Simplify[k . e2[aI, bI, aR, bR] . Inverse[k] - e2[aR, -bR, aI, -bI]]];
(* Familie *)
fam[emb_, pI_, pR_] := emb[Re[-I Exp[-2 I pI]], Im[-I Exp[-2 I pI]], Re[-Exp[-2 I pR]], Im[-Exp[-2 I pR]]] // ComplexExpand;
q2[m_] := Module[{c = cf[m], cm, ct}, cm = Sqrt[c[[3]]^2 + c[[4]]^2]; ct = Abs[c[[2]]]; {1 - ct^2/cm^2, (cm - ct)/(cm + ct)}];
f2 = fam[e2, p, p]; f1 = fam[e1, p, p];
pr["B E2: Koeffizienten (s, c_t, c_j, c_k) = ", FullSimplify[cf[f2]], ";  Det (Norm) = ", FullSimplify[Det[f2]], ";  psi.psi + 2 Sin[2p] psi = ", FullSimplify[f2 . f2 + 2 Sin[2 p] f2]];
pr["B E2: psi + Exp(-2 p i).(i + j) = ", FullSimplify[f2 + MatrixExp[-2 p i] . (i + j)]];
pr["B E2: q^2(N1) - Sin[2p]^2 = ", FullSimplify[q2[f2][[1]] - Sin[2 p]^2, 0 < p < Pi/4], ";  q^2(N2) - Tan[p]^2 = ", FullSimplify[q2[f2][[2]] - Tan[p]^2, 0 < p < Pi/4]];
pr["B E1: Koeffizienten = ", FullSimplify[cf[f1]], ";  Det = ", FullSimplify[Det[f1]], ";  q^2(N1) - (1 + Sin[4p])/2 = ", FullSimplify[q2[f1][[1]] - (1 + Sin[4 p])/2, 0 < p < Pi/8]];
pr["B E1: psi + Exp(-2 p i).(e- + n+) = ", FullSimplify[f1 + MatrixExp[-2 p i] . (em + np)]];
(* Zahlen *)
x = Pi/12 - 2222220470731/10^13; p0 = Log[3]/2; lo = 549074/10^6; hi = 549784/10^6; mz = 91188/1000; smz = 2/1000; mwm = 803625/10000; smw = 77/10000;
beta[q_] := Which[q > 0, Tanh[Sqrt[q] p0]/Sqrt[q], q < 0, Tan[Sqrt[-q] p0]/Sqrt[-q], True, p0];
mw[b_] := Module[{g = (1 + b^2)/(1 - b^2)}, {mz g/Sqrt[1 + g^2], (mz g/Sqrt[1 + g^2] - mwm)/Sqrt[smw^2 + (g/Sqrt[1 + g^2] smz)^2]}];
Do[Module[{qq = N[q2[fam[emb[[2]], x, x]], 30], b},
   Do[b = beta[qq[[n]]]; pr["B ", emb[[1]], " N", n, " bei x: q^2 = ", N[qq[[n]], 10], ", beta = ", N[b, 10], ", m_W = ", N[mw[b][[1]], 7], ", z = ", N[mw[b][[2]], 4], ", im Korridor: ", lo <= b <= hi], {n, 2}]], {emb, {{"E1", e1}, {"E2", e2}}}];
pr["B Vergleich: (1/2)ln3 = ", N[p0, 10], " z = ", N[mw[p0][[2]], 4], ";  K = 2 Cos[2x] = ", N[2 Cos[2 x], 10]];
pr["D Fenster E2: N1 |phi| <= ", N[ph /. FindRoot[beta[Sin[2 ph]^2] == lo, {ph, 3/100}, WorkingPrecision -> 25], 8], ", N2 |phi| <= ", N[ph /. FindRoot[beta[Tan[ph]^2] == lo, {ph, 3/100}, WorkingPrecision -> 25], 8], ";  x = ", N[x, 8]];
pr["D E2 getrennte Winkel: q^2(N1) haengt nur von phi_Im ab: ", FullSimplify[q2[fam[e2, pI, pR]][[1]] - Sin[2 pI]^2, 0 < pI < Pi/4 && 0 < pR < Pi/4], ";  Det = ", FullSimplify[Det[fam[e2, pI, pR]]]];
(* Teil C *)
gg[X_][m_] := -X . m/2 - m . X;
pr["C E2: G_i psi = dI d/dphi_Im + dR d/dphi_Re mit ", FullSimplify[Solve[Thread[Flatten[gg[i][fam[e2, pI, pR]]] == Flatten[dI D[fam[e2, pI, pR], pI] + dR D[fam[e2, pI, pR], pR]]], {dI, dR}]]];
pr["C E2: gemeinsamer Winkel: d/dp psi + 2 i.psi = ", FullSimplify[D[f2, p] + 2 i . f2], ";  Winkelabstand: (d/dpI - d/dpR) psi + 2 psi.i = ", FullSimplify[((D[fam[e2, pI, pR], pI] - D[fam[e2, pI, pR], pR]) + 2 fam[e2, pI, pR] . i) /. {pI -> p, pR -> p}]];
pr["C E2: G_j psi + (1/2) psi(S c) + psi(Tausch) = ", Simplify[gg[j][e2[aI, bI, aR, bR]] + e2[aR, -bR, aI, -bI]/2 + e2[aR, bR, aI, bI]]];
pr["C E1: G_j psi - psi(-aI 3/2, -bI/2, 3 aR/2, bR/2) = ", Simplify[gg[j][e1[aI, bI, aR, bR]] - e1[-3 aI/2, -bI/2, 3 aR/2, bR/2]]];
pr["C E1: G_i psi - psi(bI/2 + bR, -aI/2 - aR, bR/2 + bI, -aR/2 - aI) = ", Simplify[gg[i][e1[aI, bI, aR, bR]] - e1[bI/2 + bR, -aI/2 - aR, bR/2 + bI, -aR/2 - aI]], " (auf der Familie c_Im = i c_Re: c_Im -> (-1 - i/2) c_Im, c_Re -> (+1 - i/2) c_Re)"];
pr["C E1 Fluss G_j: Tan[2 phi_Im(t)] = ", FullSimplify[(Exp[-3 t/2] Re[-I Exp[-2 I q]])/(Exp[-t/2] Im[-I Exp[-2 I q]]) // ComplexExpand], " (c_Im = -i e^(-2i phi): Tan[2phi] = Re c/Im c);  Tan[2 phi_Re(t)] = ", FullSimplify[-(Exp[t/2] Im[-Exp[-2 I q]])/(Exp[3 t/2] Re[-Exp[-2 I q]]) // ComplexExpand]];
pr["C Daten: -Log[Tan[2x]] = ", N[-Log[Tan[2 x]], 8], ";  G_i in E2 mit 3 : -1 und phi0 = 0: x_nu waere ", N[-x/3, 6], " (Abstand ", N[(-x/3 - 4336/10^5)/(213/10^5), 5], " sigma)"];
StringRiffle[out, "\n"]
