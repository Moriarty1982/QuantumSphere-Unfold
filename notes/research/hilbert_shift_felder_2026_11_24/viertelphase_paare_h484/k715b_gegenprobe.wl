(* k715b Gegenprobe H484, Wolfram Language (WolframLanguageEvaluator, zustandslos). Zwei Stuecke, getrennt ausgefuehrt.
   Stueck 1: K1. Stueck 2: K3(a), K3(b) bis k=6, K5 (Summe bis k=120). K2 (numerischer Turm) nicht in Wolfram umgesetzt (nur Python k715).
   Ausgaben: k715b_out.txt (Print-Zeilen, aus der Werkzeugausgabe uebernommen). *)

(* ===== Stueck 1 ===== *)
Vm = {{1, 0}, {0, I}}; Jb = {{0, 1}, {1, 0}}; ka = {{1, 0}, {0, -1}};
mob[m_] := Simplify[(m[[2, 1]] + m[[2, 2]] tt)/(m[[1, 1]] + m[[1, 2]] tt)];
Print["K1 V.JB.V^-1 = ", Simplify[Vm . Jb . Inverse[Vm]], "; ka.JB = ", ka . Jb, "; Verhaeltnis: ", Simplify[(Vm . Jb . Inverse[Vm])[[1, 2]]/(ka . Jb)[[1, 2]]], ", ", Simplify[(Vm . Jb . Inverse[Vm])[[2, 1]]/(ka . Jb)[[2, 1]]]];
Print["K1 V.ka.V^-1 = ", Vm . ka . Inverse[Vm], "; V^2 = ", Vm . Vm, "; V^4 = ", MatrixPower[Vm, 4]];
Print["K1 Moebius: JB ", mob[Jb], "; V ", mob[Vm], "; V JB V^-1 ", mob[Vm . Jb . Inverse[Vm]], "; ka JB ", mob[ka . Jb]];
canon[m_] := Module[{f = Flatten[m], p}, p = First[Select[f, Simplify[#] =!= 0 &]]; Simplify[ComplexExpand[f/p]]];
gp = {IdentityMatrix[2]}; keys = {canon[IdentityMatrix[2]]}; fr = gp;
While[fr =!= {}, new = {}; Do[Do[b = Expand[g . a]; kk = canon[b]; If[! MemberQ[keys, kk], AppendTo[keys, kk]; AppendTo[gp, b]; AppendTo[new, b]], {g, {Vm, Jb}}], {a, fr}]; fr = new];
Print["K1 projektive Gruppe: ", Length[gp], " Elemente: ", Sort[mob /@ gp, ToString[#1] < ToString[#2] &]];
ord[m_] := Module[{p = m, n = 1}, While[canon[p] =!= canon[IdentityMatrix[2]], p = Expand[p . m]; n++]; n];
Print["K1 Ordnungen: ", Tally[ord /@ gp]];
Print["K1 JB V JB^-1 = ", Jb . Vm . Jb, "; V^-1 = ", Inverse[Vm]];
Do[Print["K1 k=", k, " s=", sg, ": Sym^k(V): ", Expand[(xz + sg xe)^k /. xe -> I xe] === Expand[(xz + sg I xe)^k], " (=(x0 + s i xe)^k); f(V^-1 x): ", Expand[(xz + sg xe)^k /. xe -> -I xe] === Expand[(xz - sg I xe)^k], " (=(x0 - s i xe)^k)"], {k, 1, 8}, {sg, {1, -1}}];
f = Sum[c[i, j] xz^i xe^j, {i, 0, 4}, {j, 0, 4 - i}];
g = f /. xe -> I xe;
Print["K1 Operatoren: ", Expand[D[g, {xz, 2}] + D[g, {xe, 2}] - (D[f, {xz, 2}] - D[f, {xe, 2}] /. xe -> I xe)], " ; ", Expand[D[g, {xz, 2}] - D[g, {xe, 2}] - (D[f, {xz, 2}] + D[f, {xe, 2}] /. xe -> I xe)]];
wi = {{0, -1}, {1, 0}}; wj = {{1, 0}, {0, -1}}; wk = {{0, 1}, {1, 0}};
Print["K1 V i V^-1 = ", Vm . wi . Inverse[Vm], "; V j V^-1 = ", Vm . wj . Inverse[Vm], "; V k V^-1 = ", Vm . wk . Inverse[Vm]];
u = a1 wi + b1 wj + c1 wk; vu = Vm . u . Inverse[Vm];
Print["K1 u^2 = ", Expand[u . u], "; (VuV^-1)^2 = ", Expand[vu . vu], "; V u V^-1 = ", vu];

(* ===== Stueck 2 ===== *)
Kf[tv_] := Simplify[2/3 - (1 - tv^2)/3];
Print["K3a K(t) = ", Kf[tt], "; Loesungen K=2/3: ", Solve[Kf[tt] == 2/3, tt], "; K(1), K(-1), K(i), K(-i): ", {Kf[1], Kf[-1], Kf[I], Kf[-I]}];
Print["K3a Q_M/x0^2=1-t^2 bei t=1,-1,i,-i: ", {1 - 1, 1 - 1, 1 + 1, 1 + 1}, "; Q_E/x0^2=1+t^2: ", {2, 2, 0, 0}];
Print["K3a Theta: Solve 1/(3 cos^2 th) == 2/3 in (0,2Pi): ", Solve[1/(3 Cos[th]^2) == 2/3 && 0 < th < 2 Pi, th]];
rep[k_, m_] := Transpose[Table[Module[{mon = xz^(k - i) xe^i, ux = m . {xz, xe}}, Coefficient[Expand[-(D[mon, xz] ux[[1]] + D[mon, xe] ux[[2]])], #] & /@ Table[xz^(k - r) xe^r, {r, 0, k}]], {i, 0, k}]];
cf[p_, k_] := Table[Coefficient[Expand[p], xz^(k - i) xe^i], {i, 0, k}];
Do[Module[{Rk = rep[k, wk], Ri = rep[k, wi], Rj = rep[k, wj], cas},
 cas = Simplify[Rj . Rj + Rk . Rk - Ri . Ri];
 Print["K3b k=", k, ": Eig Schub ", Sort[Eigenvalues[Rk]], "; Eig Drehung ", Sort[Eigenvalues[Ri], Im[#1] < Im[#2] &],
  "; rho(k)(x0+xe)^k = ", Simplify[Rk . cf[(xz + xe)^k, k]/cf[(xz + xe)^k, k]][[1]], "*; rho(k)(x0-xe)^k: ", Simplify[(Rk . cf[(xz - xe)^k, k])[[1]]/cf[(xz - xe)^k, k][[1]]],
  "; rho(i)(x0+i xe)^k: ", Simplify[(Ri . cf[(xz + I xe)^k, k])[[1]]/cf[(xz + I xe)^k, k][[1]]], "; rho(i)(x0-i xe)^k: ", Simplify[(Ri . cf[(xz - I xe)^k, k])[[1]]/cf[(xz - I xe)^k, k][[1]]],
  "; Rest (Eigen) ", {Simplify[Rk . cf[(xz + xe)^k, k] + k cf[(xz + xe)^k, k]], Simplify[Ri . cf[(xz + I xe)^k, k] + I k cf[(xz + I xe)^k, k]]},
  "; Casimir = ", cas[[1, 1]], " skalar: ", cas == cas[[1, 1]] IdentityMatrix[k + 1], " k(k+2)=", k (k + 2)]], {k, 1, 6}];
kmax = 120; fx[k_] := Sqrt[k (k + 2)]/Sqrt[3];
zb[Nf_] := Module[{x, sol, g}, sol = x /. FindRoot[Sum[Nf[k] x^fx[k], {k, 1, kmax}] == 1, {x, 0.3, 0.1, 0.99}, WorkingPrecision -> 30, MaxIterations -> 200]; g = -Log[2, sol]; {N[sol, 10], N[g, 10], N[Sqrt[(g - 1)/(g + 1)], 10]}];
Print["K5 N=2 (kmax=120) {x, gamma, beta}: ", zb[2 &], "; |beta-0.5494056| = ", Abs[zb[2 &][[3]] - 0.5494056]];
rk[ss_, k_] := MatrixRank[Table[cf[(xz + s xe)^k, k], {s, ss}]];
Print["K3b Rang P-Paar k=1..6: ", Table[rk[{1, -1}, k], {k, 1, 6}], "; Kern-Paar: ", Table[rk[{I, -I}, k], {k, 1, 6}], "; beide: ", Table[rk[{1, -1, I, -I}, k], {k, 1, 6}]];
Print["K3b beta P-Paar (N=2): ", zb[2 &], "; Kern-Paar (N=2): ", zb[2 &], "; beide Paare N=min(4,k+1): ", zb[Min[4, # + 1] &]];
Print["K5 K(45 Grad) = ", Simplify[1/(3 Cos[Pi/4]^2)], " = ", Kf[1]];
