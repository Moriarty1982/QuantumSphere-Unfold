(* H579 (k852b): Wolfram-Gegenprobe, exakt. Sedenionen per Cayley-Dickson wie k840b. *)
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mul[x_, y_] := Module[{n = Length[x], h, a, b, c, d}, If[n == 1, {x[[1]] y[[1]]}, h = n/2; a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
   Join[mul[a, c] - mul[cj[d], b], mul[d, a] + mul[b, cj[c]]]]];
ee = IdentityMatrix[16]; id = ee;
L8 = Transpose[Table[mul[ee[[9]], ee[[k]]], {k, 16}]]; R8 = Transpose[Table[mul[ee[[k]], ee[[9]]], {k, 16}]];
C16 = DiagonalMatrix[Join[ConstantArray[1, 8], ConstantArray[-1, 8]]]; JB = L8 . C16; X = R8 . C16; JL = Inverse[L8] . R8;
Phi[g_, r_] := ((id + g)/2) . r . ((id + g)/2) + ((id - g)/2) . r . ((id - g)/2);
Print["W1 g^2 = 1, symmetrisch (J_B, X, J_L): ", Table[{g . g == id, g == Transpose[g]}, {g, {JB, X, JL}}]];
psi = Array[p, 16]; rho = Outer[Times, psi, psi];
Print["W2 Phi_g(rho) - (rho + g rho g)/2 = 0 (symbolisches psi): ", Table[Union[Flatten[Expand[Phi[g, rho] - (rho + g . rho . g)/2]]], {g, {JB, X, JL}}]];
Print["W3 ||rho - Phi_g(rho)||^2 - (|psi|^4 - <psi,g psi>^2)/2 = 0: ", Table[Expand[Total[Flatten[(rho - Phi[g, rho])^2]] - ((psi . psi)^2 - (psi . g . psi)^2)/2], {g, {JB, X, JL}}]];
Print["W4 Phi_B o Phi_X = Mittelung ueber die Klein-Gruppe: ", Union[Flatten[Expand[Phi[JB, Phi[X, rho]] - (rho + JB . rho . JB + X . rho . X + JL . rho . JL)/4]]]];
k[t_] := Cos[t] ee[[1]] + Sin[t] ee[[9]]; pr[v_] := Outer[Times, v, v];
Print["W5 Kern: Phi_B(P_t) - p+ P45 - p- P-45 = 0: ", Union[Flatten[Simplify[Phi[JB, pr[k[t]]] - (1 + Sin[2 t])/2 pr[k[Pi/4]] - (1 - Sin[2 t])/2 pr[k[-Pi/4]]]]],
  "; <J_B> = ", Simplify[k[t] . JB . k[t]], "; Phi_L(P_t) = P_t: ", Union[Flatten[Simplify[Phi[JL, pr[k[t]]] - pr[k[t]]]]]];
tw = Simplify[(pr[k[t]] + JB . pr[k[t]] . JB + X . pr[k[t]] . X + JL . pr[k[t]] . JL)/4 - pr[k[t]]];
Print["W6 reine Fixpunkte der Mittelung auf dem Kern, t in [0, Pi): ", t /. Solve[Total[Flatten[tw^2]] == 0 && 0 <= t < Pi, t, Reals]];
Print["W7 Stoerung^2 auf dem Kern (J_B): ", FullSimplify[Total[Flatten[(pr[k[t]] - Phi[JB, pr[k[t]]])^2]]], " = Cos[2t]^2/2"];
Print["W8 behaltenes Stueck (1+J_B)/2 k(t): ", Simplify[((id + JB)/2) . k[t]][[{1, 9}]]];
bs = 5494056/10000000; gL = (1 + bs^2)/(1 - bs^2);
Print["W9 gamma_L = ", N[gL, 10], "; Hoehe M 1/gamma_L = ", N[1/gL, 10], "; th = ", N[ArcSin[1/gL]/2/Degree, 10], " Grad; K = ", N[1/(3 Cos[ArcSin[1/gL]/2]^2), 10], " und ", N[1/(3 Sin[ArcSin[1/gL]/2]^2), 10], "; Stoerung^2 = ", N[(1 - 1/gL^2)/2, 10]];
u[th_, q_] := Join[Cos[th] q[[;; 8]], Sin[th] q[[;; 8]]];
Print["W10 <U_k, J_B U_k> - Sin[2 d - 4 Pi k/3] (Lage N): ", Table[FullSimplify[u[2 Pi kk/3 - d, ee[[{2, 3, 5}[[kk + 1]]]]] . JB . u[2 Pi kk/3 - d, ee[[{2, 3, 5}[[kk + 1]]]]] - Sin[2 d - 4 Pi kk/3]], {kk, 0, 2}]];
pp = Table[(1 + Sin[2 d - 4 Pi kk/3])/2, {kk, 0, 2}];
Print["W11 A2: K = Sum p^2/(Sum p)^2 = ", FullSimplify[Total[pp^2]/Total[pp]^2], "; Summe p+ = ", FullSimplify[Total[pp]]];
