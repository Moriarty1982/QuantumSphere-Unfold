(* k716b Gegenprobe H485, Wolfram Language (WolframLanguageEvaluator, zustandslos). Zwei Stuecke, getrennt ausgefuehrt (Stueck 2 enthaelt die Zeile "K1a Rest (nachgereicht)").
   Stueck 1: K1 vollstaendig (cG = -3/2 aus dem Python-Turm uebernommen, nicht in Wolfram nachgerechnet). Stueck 2: K3(a),(b) bis k=6, K4(b), K3(c)/K5 (Summe bis k=120).
   K2 (numerischer Turm) NICHT in Wolfram umgesetzt (nur Python k716). Ausgaben: k716b_out.txt. *)
(* Hinweis: ratio[] war im ersten Lauf fehlerhaft (Position fand den Kopf List, Ausgabe c = 1); hier mit Heads -> False korrigiert und separat neu ausgefuehrt (Stueck 3, Ausgabe c = I). *)
(* ===== Stueck 1 ===== *)
Rt = {{0, -1}, {1, 0}}; Sh = {{0, 1}, {1, 0}}; ka = {{1, 0}, {0, -1}}; Vm = {{1, 0}, {0, I}}; Vi = Inverse[Vm]; jj2 = {{1, 0}, {0, -1}};
ratio[m_, n_] := Module[{p = Position[Flatten[n], x_ /; x =!= 0, {1}, Heads -> False][[1, 1]]}, Simplify[Flatten[m][[p]]/Flatten[n][[p]]]];
Print["K1a V Rot V^-1 = ", Vm . Rt . Vi, " = c*S, c = ", ratio[Vm . Rt . Vi, Sh]];
Print["K1a V S V^-1 = ", Vm . Sh . Vi, " = c*Rot, c = ", ratio[Vm . Sh . Vi, Rt]];
Print["K1a V kappa V^-1 = ", Vm . ka . Vi];
cG = -3/2;
Print["K1a (cG = -3/2 aus Python-Turm uebernommen, nicht in Wolfram nachgerechnet) V e^{tG} V^-1 = ", Simplify[Vm . MatrixExp[t cG Rt] . Vi // ComplexExpand]];
Print["K1a mit t->it: ", Simplify[(Vm . MatrixExp[t cG Rt] . Vi) /. t -> I t // ComplexExpand], " ; Rest gegen MatrixExp[-cG t Sh]: ", Simplify[((Vm . MatrixExp[t cG Rt] . Vi) /. t -> I t) - MatrixExp[-cG t Sh] // ComplexExpand]];
rho[k_, m_] := Transpose[Table[Module[{mon = xz^(k - i) xe^i, ux = m . {xz, xe}}, Coefficient[Expand[-(D[mon, xz] ux[[1]] + D[mon, xe] ux[[2]])], #] & /@ Table[xz^(k - r) xe^r, {r, 0, k}]], {i, 0, k}]];
cf[p_, k_] := Table[Coefficient[Expand[p], xz^(k - i) xe^i], {i, 0, k}];
pol[v_, k_] := Sum[v[[i + 1]] xz^(k - i) xe^i, {i, 0, k}];
lin[s_, k_] := (xz + s xe)^k;
eigOn[m_, f_, k_] := Module[{r = Expand[pol[rho[k, m] . cf[f, k], k]], c}, c = Cancel[r/f]; If[FreeQ[c, xz | xe], c, None]];
Do[Print["K1b k=", k, ": rho(Rot)(x0+i xe)^k: ", eigOn[Rt, lin[I, k], k], "; (x0-i xe)^k: ", eigOn[Rt, lin[-I, k], k], "; rho(S)(x0+xe)^k: ", eigOn[Sh, lin[1, k], k], "; (x0-xe)^k: ", eigOn[Sh, lin[-1, k], k], "; spec S: ", Sort[Eigenvalues[rho[k, Sh]]], "; spec Rot: ", Sort[Eigenvalues[rho[k, Rt]], Im[#1] < Im[#2] &]], {k, 1, 8}];
comp[f_, g_] := Expand[f /. {xz -> g[[1, 1]] xz + g[[1, 2]] xe, xe -> g[[2, 1]] xz + g[[2, 2]] xe}];
cls[f_, o_, g_] := Module[{h = comp[f, g], c1, c2}, c1 = Cancel[h/f]; c2 = Cancel[h/o]; If[FreeQ[c1, xz | xe], {"fest", c1}, If[FreeQ[c2, xz | xe], {"tausch", c2}, {"anders", None}]]];
Do[Do[Print["K1c ", pn[[1]], " ", gn[[1]], ": ", Table[{cls[lin[pn[[2]], k], lin[-pn[[2]], k], gn[[2]]], cls[lin[-pn[[2]], k], lin[pn[[2]], k], gn[[2]]]}, {k, 1, 8}]], {gn, {{"J_B", Sh}, {"kappa", ka}, {"kappa.J_B", ka . Sh}}}], {pn, {{"Kernpaar", I}, {"P-Paar", 1}}}];
Do[Print["K1d ", gn[[1]], ": g Rot g^-1 = ", gn[[2]] . Rt . Inverse[gn[[2]]], " ; g S g^-1 = ", gn[[2]] . Sh . Inverse[gn[[2]]]], {gn, {{"J_B", Sh}, {"kappa", ka}, {"kappa.J_B", ka . Sh}}}];
(* ===== Stueck 2 (zustandslos: Definitionen aus Stueck 1 muessen neu gesetzt werden) ===== *)
Print["K1a Rest (nachgereicht): ", Simplify[ExpToTrig[((Vm . MatrixExp[t cG Rt] . Vi // ComplexExpand) /. t -> I t) - MatrixExp[-cG t Sh]]]];
Do[Module[{ev = Sort[Eigenvalues[rho[k, Sh]]]}, Print["K3a k=", k, ": Raten ", ev, "; <0: ", Count[ev, x_ /; x < 0], ", =0: ", Count[ev, 0], ", >0: ", Count[ev, x_ /; x > 0], "; ceil(k/2)=", Ceiling[k/2], ", floor(k/2)+1=", Floor[k/2] + 1]], {k, 1, 6}];
Do[Module[{l = (xz + tt xe)^k, sol, linf}, sol = Solve[Thread[rho[k, Sh] . cf[l, k] == lam cf[l, k]], {tt, lam}];
 linf = eigOn[Sh, xe^k, k];
 Print["K3a Frame-Zustaende k=", k, ": Loesungen {tt, lam}: ", {tt, lam} /. sol, "; t=oo: ", linf]], {k, 1, 6}];
Do[Module[{f = (xz + xe)^k, h = (xz - xe)^k}, Print["K3b k=", k, ": kappa S kappa^-1 = ", ka . Sh . Inverse[ka], "; abklingend (x0+xe)^k Rate ", eigOn[Sh, f, k], " (unter -S ", eigOn[-Sh, f, k], "); kappa-Bild ", Expand[f /. xe -> -xe], ": Rate unter S ", eigOn[Sh, h, k], ", unter -S ", eigOn[-Sh, h, k]]], {k, 1, 6}];
Print["K4b innen=+k: w = ", Solve[k + w == k, w], "; innen=-k: ", Solve[k + w == -k, w], "; aussen=-k: ", Solve[-(k + 2 - w) == -k, w], "; aussen=+k: ", Solve[-(k + 2 - w) == k, w]];
fl[ww_] := ((k/2 + 1/2)^2 - ((1 - ww)/2)^2);
Print["K4b Flaeche^2 - j(j+1) = ", Factor[Simplify[fl[w] - (k/2) (k/2 + 1)]]];
Print["K4b w=0: ", Factor[fl[0]], "; w=2: ", Factor[fl[2]], "; w=1: ", Factor[fl[1]], "; w=-2k: ", Factor[fl[-2 k]], "; w=2k+2: ", Factor[fl[2 k + 2]], "; j(j+1)= ", Factor[(k/2) (k/2 + 1)]];
kmax = 120; fx[k_] := Sqrt[k (k + 2)]/Sqrt[3];
zb[Nf_] := Module[{x, sol, g}, sol = x /. FindRoot[Sum[Nf[k] x^fx[k], {k, 1, kmax}] == 1, {x, 0.3, 0.1, 0.99}, WorkingPrecision -> 30, MaxIterations -> 200]; g = -Log[2, sol]; {N[sol, 10], N[g, 10], N[Sqrt[(g - 1)/(g + 1)], 10]}];
Print["K3c N=2 {x,gamma,beta}: ", zb[2 &]];
Print["K3c N=2*ceil(k/2): ", zb[2 Ceiling[#/2] &], "; N=2*(floor(k/2)+1): ", zb[2 (Floor[#/2] + 1) &], "; ohne Faktor 2 ceil: ", zb[Ceiling[#/2] &], "; floor+1: ", zb[(Floor[#/2] + 1) &]];
Print["K5 N=2: ", zb[2 &][[3]], " |beta-0.5494056| = ", Abs[zb[2 &][[3]] - 0.5494056], "; N=k+1: ", zb[(# + 1) &][[3]], " |beta-0.6044682| = ", Abs[zb[(# + 1) &][[3]] - 0.6044682]];
