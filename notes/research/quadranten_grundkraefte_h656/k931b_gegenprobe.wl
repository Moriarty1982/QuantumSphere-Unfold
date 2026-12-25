(* k931b (H656): Wolfram-Gegenprobe zu k931, exakt wo moeglich *)
beta = 5494056/10000000; x = beta^2; gL = (1 + x)/(1 - x);
fr = <|"R" -> {1, 0, 0}, "M" -> {1, I beta, 0}, "P" -> {1, I, 0}, "T" -> {beta, I, 0}|>;
sInv[z_] := z . z;
sch[z_] := Module[{e = Re[z], b = Im[z], u2}, u2 = e . e + b . b;
   {Re[sInv[z]]/u2, Im[sInv[z]]/u2, 2 Norm[Cross[e, b]]/u2}];
Lg = Table[-LeviCivitaTensor[3][[i]], {i, 3}] // Normal;
r6[v_] := Join[Re[v], Im[v]];
stab[z_, dual_] := Module[{c}, c = Join[Table[r6[Lg[[i]] . z], {i, 3}], Table[r6[I Lg[[i]] . z], {i, 3}],
     If[dual, {r6[I z]}, {}]]; Length[c] - MatrixRank[c]];
jb[z_] := I Conjugate[z]; tr[z_] := Conjugate[z]; dm[z_] := I z;
kl[z_] := If[sInv[z] == 0, "null", Arg[sInv[z]]];
eta = ArcTanh[beta];
bo = {{Cosh[eta], -I Sinh[eta], 0}, {I Sinh[eta], Cosh[eta], 0}, {0, 0, 1}};
out = {};
AppendTo[out, "b_schub_s_rest = " <> ToString[N[Abs[FullSimplify[sInv[bo . fr["R"]] - 1]]], InputForm]];
AppendTo[out, "b_JB_M_gleich_T = " <> ToString[Boole[FullSimplify[sch[jb[fr["M"]]] == sch[fr["T"]]]]]];
AppendTo[out, "b_schub_R_gleich_M = " <> ToString[Boole[FullSimplify[sch[bo . fr["R"]] == sch[fr["M"]]]]]];
AppendTo[out, "b_bS_M = " <> ToString[N[sch[fr["M"]][[1]], 10], InputForm]];
AppendTo[out, "b_b3_M = " <> ToString[N[sch[fr["M"]][[3]], 10], InputForm]];
AppendTo[out, "b_gammaL = " <> ToString[N[gL, 10], InputForm]];
nm = {"R", "M", "P", "T"};
k0 = kl /@ (fr /@ nm);
AppendTo[out, "b_L1_bahnen_G0 = " <> ToString[Length[Union[k0]]]];
gr1 = Graph[Range[4], Flatten[Table[If[MemberQ[{kl[jb[fr[nm[[i]]]]], kl[tr[fr[nm[[i]]]]], kl[dm[fr[nm[[i]]]]], k0[[i]]}, k0[[j]]],
      UndirectedEdge[i, j], Nothing], {i, 4}, {j, 4}]]];
AppendTo[out, "b_L1_bahnen_G1 = " <> ToString[Length[ConnectedComponents[gr1]]]];
AppendTo[out, "b_L1_bahnen_G2 = " <> ToString[Length[Union[k0 /. {_?NumericQ -> "nichtnull"}]]]];
z0 = {1, 3 I/10, 2/10 + 4 I/10};
qd = <|"++" -> z0, "+-" -> Conjugate[z0], "-+" -> I Conjugate[z0], "--" -> I z0|>;
qs[z_] := Sign /@ sch[z][[1 ;; 2]];
qn = Keys[qd]; sg = qs /@ Values[qd];
gr2 = Graph[Range[4], Flatten[Table[UndirectedEdge[i, Position[sg, qs[g[qd[qn[[i]]]]]][[1, 1]]], {i, 4}, {g, {jb, tr, dm}}]]];
AppendTo[out, "b_L2_quadranten_verschieden = " <> ToString[Length[Union[sg]]]];
AppendTo[out, "b_L2_bahnen_G1 = " <> ToString[Length[ConnectedComponents[gr2]]]];
Do[AppendTo[out, "b_stab_" <> n <> " = " <> ToString[stab[fr[n], True]]];
   AppendTo[out, "b_stab_ohne_dual_" <> n <> " = " <> ToString[stab[fr[n], False]]], {n, nm}];
Do[AppendTo[out, "b_stab_quadrant_" <> n <> " = " <> ToString[stab[qd[n], True]]], {n, qn}];
al = {1/137.036, 0.0338, 0.118, 5.9*^-39};
q3 = Table[With[{z = fr[n]}, (Re[z] . Re[z])/(Re[z] . Re[z] + Im[z] . Im[z])], {n, nm}];
dev[q_, n_, p_] := Max[Abs[Log[N[q^n]/al[[p]]]]];
devf[q_, n_, p_] := With[{l = Log[N[q^n]/al[[p]]]}, (Max[l] - Min[l])/2];
AppendTo[out, "b_c_beste_q3 = " <> ToString[NumberForm[Min[Table[dev[q3, n, p], {n, 1, 2}, {p, Permutations[Range[4]]}]], {8, 4}]]];
AppendTo[out, "b_c_beste_q3_vorfaktor = " <> ToString[NumberForm[Min[Table[devf[q3, n, p], {n, 1, 2}, {p, Permutations[Range[4]]}]], {8, 4}]]];
AppendTo[out, "b_c_spanne_kopplungen_ln = " <> ToString[NumberForm[Log[Max[al]/Min[al]], {8, 3}]]];
StringRiffle[out, "\n"]
