(* k680b (Gegenprobe H450): exakte Rechnung zu k680. Teile A (S3-Zerlegung, Projektoren), B (Summe von Delta o), C (Lage der 12 Zuordnungen), E (Lage Z01 gegen k525).
   Ausfuehrung: Wolfram-Kernel des MCP-Evaluators (zustandslos); die Datei besteht aus VORSPANN + Abschnitt A / B / C, jeder Abschnitt wurde mit
   vorangestelltem VORSPANN als eigener Block ausgefuehrt (je < 60 s). Alle Print-Ausgaben stehen in k680b_out.txt. *)

(* ===== VORSPANN ===== *)
E2m[i_, j_] := Normal[SparseArray[{{i + 1, j + 1} -> 1}, {3, 3}]]; jj[p_, q_] := I (E2m[p, q] - E2m[q, p]);
jb = {jj[0, 1], jj[1, 2], jj[0, 2]};
e1 = (-jj[0, 1] + jj[1, 2])/2; e2 = (jj[0, 1] + jj[1, 2] - 2 jj[0, 2])/(2 Sqrt[3]); um = jj[0, 1] + jj[1, 2] + jj[0, 2];
ipr[A_, B_] := Simplify[Tr[ConjugateTranspose[A].B]];
coefs[A_] := Table[ipr[jb[[i]], A]/2, {i, 3}];
Tm = {{0, 0, 1}, {-1, 0, 0}, {0, -1, 0}}; fam = {Tm, Tm.Tm, -Tm, -Tm.Tm};
actg[g_, K_, M_] := g.If[K, Conjugate[M], M].Transpose[g];
repm[g_, K_] := Transpose[Table[coefs[actg[g, K, jb[[j]]]], {j, 3}]];
cE1 = coefs[e1]; cE2 = coefs[e2];
PE = Outer[Times, cE1, cE1]/(cE1.cE1) + Outer[Times, cE2, cE2]/(cE2.cE2);
o[d_] := Table[Cos[d + 2 Pi k/3], {k, 0, 2}]; dlo = o[Pi/6 - x] - o[Pi/6];
(* Gruppenelemente: vorzeichenbehaftete Permutationen (erstes Vorzeichen +) x {1, K}, die die Familie C(rho, .) erhalten *)
gens = {};
Do[Module[{gm = ConstantArray[0, {3, 3}]},
   Do[gm[[perm[[i]], i]] = sg[[i]], {i, 3}];
   Do[If[AnyTrue[fam, (actg[gm, K, Tm] === #) &], AppendTo[gens, {gm, K}]], {K, {False, True}}]],
  {perm, Permutations[{1, 2, 3}]}, {sg, Select[Tuples[{1, -1}, 3], First[#] == 1 &]}];
reps = {#[[1]], #[[2]], repm[#[[1]], #[[2]]]} & /@ gens;
ordr[M_] := Catch[Do[If[MatrixPower[M, n] === IdentityMatrix[3], Throw[n]], {n, 1, 6}]; 0];
pairs = Flatten[Table[If[ordr[a[[3]]] === 3 && ordr[b[[3]]] === 2 && b[[3]].a[[3]].b[[3]] === a[[3]].a[[3]], {{a, b}}, {}], {a, reps}, {b, reps}], 2];
(* ===== ENDE VORSPANN ===== *)

(* ===== ABSCHNITT A ===== *)
Print["Gruppenelemente (signed perm x K), die C(rho,.) erhalten: ", Length[gens], "; Paare (t,s): ", Length[pairs], "; verschiedene Paare (Mt,Ms): ", Length[DeleteDuplicates[{#[[1, 3]], #[[2, 3]]} & /@ pairs]]];
Print["PE (Projektor auf span{E1,E2}, Koeffizienten): ", PE // MatrixForm, "; Spur ", Tr[PE], "; PE + Umlauf-Projektor = 1: ", PE + Outer[Times, {1, 1, 1}, {1, 1, 1}]/3 === IdentityMatrix[3]];
Do[Module[{Mt = pairs[[n, 1, 3]], Ms = pairs[[n, 2, 3]], I3 = IdentityMatrix[3], Pd, mtriv, msign, mdub},
   Pd = (2/6) (2 I3 - Mt - Mt.Mt);
   mtriv = (Tr[I3] + Tr[Mt] + Tr[Mt.Mt] + Tr[Ms] + Tr[Ms.Mt] + Tr[Ms.Mt.Mt])/6;
   msign = (Tr[I3] + Tr[Mt] + Tr[Mt.Mt] - Tr[Ms] - Tr[Ms.Mt] - Tr[Ms.Mt.Mt])/6;
   mdub = (2 Tr[I3] - Tr[Mt] - Tr[Mt.Mt])/6;
   Print["Paar ", n, ": Vielfachheiten (triv, sign, Dublett) = ", {mtriv, msign, mdub}, "; Pd - PE = 0 exakt: ", Simplify[Pd - PE] === ConstantArray[0, {3, 3}]]],
  {n, Length[pairs]}];
(* A0: reine Permutationsmatrizen (3-Zyklus, Transposition) *)
Module[{P3 = {{0, 0, 1}, {1, 0, 0}, {0, 1, 0}}, Pt = {{0, 0, 1}, {0, 1, 0}, {1, 0, 0}}, Mt, Ms, Pd},
  Mt = repm[P3, False]; Ms = repm[Pt, False];
  Pd = (2/6) (2 IdentityMatrix[3] - Mt - Mt.Mt);
  Print["A0 reine Permutation: Mt = ", Mt, ", Ms = ", Ms, "; Homomorphismus (s t s = t^2): ", Ms.Mt.Ms === Mt.Mt, "; Pd - PE = ", Pd - PE, "; ||Pd - PE||_F = ", Sqrt[Total[Flatten[(Pd - PE)^2]]],
        "; T-Familie erhalten: ", AnyTrue[fam, (actg[P3, False, Tm] === #) &], " / ", AnyTrue[fam, (actg[Pt, False, Tm] === #) &]]];

(* ===== ABSCHNITT B ===== *)
Print["B: Summe der Komponenten von o(d), allgemeines d: ", Simplify[Total[o[d]], Element[d, Reals]]];
Print["B: Summe der Komponenten von Delta o(x), allgemeines x: ", FullSimplify[Total[dlo], Element[x, Reals]]];
Print["B: Singulett-Anteil <(1,1,1)/Sqrt3, Delta o> = ", FullSimplify[Total[dlo]/Sqrt[3], Element[x, Reals]]];
Print["B: |Delta o|^2 = ", FullSimplify[dlo.dlo, Element[x, Reals]], " = 6 Sin[x/2]^2: ", FullSimplify[dlo.dlo - 6 Sin[x/2]^2, Element[x, Reals]] === 0];

(* ===== ABSCHNITT C ===== *)
Sc = Table[If[i == Mod[j, 3] + 1, 1, 0], {i, 3}, {j, 3}];
Rr = Table[If[i == Mod[1 - j, 3] + 1, 1, 0], {i, 3}, {j, 3}];
Dm = Transpose[{{1, -1, 0}/Sqrt[2], {1, 1, -2}/Sqrt[6]}];
Sd = Transpose[Dm].Sc.Dm; Rd = Transpose[Dm].Rr.Dm;
k0 = 2 Sqrt[6] Sin[x/2];
Print["C: Sd, Rd (Kopien-Verschiebung/-Spiegelung im Dublett): ", Sd // Simplify, Rd // Simplify];
Do[Module[{Mt = pairs[[n, 1, 3]], Ms = pairs[[n, 2, 3]], Lm, vars, eqs, sol, Lsol, toP, Pn, c1, c2, un, anum, sig, kk, ac},
   Lm = Table[l[i, j], {i, 3}, {j, 2}]; vars = Flatten[Lm];
   eqs = Flatten[{Lm.Sd - Mt.Lm, Lm.Rd - Ms.Lm}] // Simplify;
   sol = NullSpace[Normal[CoefficientArrays[eqs, vars][[2]]]];
   If[Length[sol] != 1, Print["Paar ", n, ": Dimension der aequivarianten Kopplungen ", Length[sol]]; Continue[]];
   Lsol = Partition[sol[[1]], 2];
   toP[o_] := Sum[(Lsol.(Transpose[Dm].o))[[i]] jb[[i]], {i, 3}];
   Lsol = Lsol 2/Sqrt[Re[Tr[ConjugateTranspose[toP[Dm[[All, 1]]]].toP[Dm[[All, 1]]]]]];
   Pn = toP[dlo] // Simplify;
   un = FullSimplify[ipr[um, Pn], Element[x, Reals]];
   c1 = FullSimplify[ipr[e1, Pn], Element[x, Reals]]; c2 = FullSimplify[ipr[e2, Pn], Element[x, Reals]];
   anum = ArcTan[N[c1 /. x -> 0.2, 30], N[c2 /. x -> 0.2, 30]];
   ac = Select[Flatten[Table[{kk, sg}, {kk, -6, 6}, {sg, {-1, 1}}], 1], Abs[Mod[anum - (#[[1]] Pi/6 + #[[2]] 0.1) + Pi, 2 Pi] - Pi] < 10^-9 &];
   If[ac === {}, Print["Paar ", n, ": Umlauf-Anteil <U,P> = ", un, "; Lage nicht von der Form k Pi/6 +- x/2 (numerisch a(0.2) = ", anum/Degree, " Grad)"]; Continue[]];
   Print["Paar ", n, ": Umlauf-Anteil <U,P> = ", un, "; Lage a = ", ac[[1, 1]] 30, " Grad + (", ac[[1, 2]], ") x/2 (Test exakt: c1 + I c2 = k0 Exp[I a]: ",
     FullSimplify[c1 + I c2 - k0 Exp[I (ac[[1, 1]] Pi/6 + ac[[1, 2]] x/2)], 0 < x < 1/10] === 0, "); mod 180 bei x = phi: ",
     N[Mod[ac[[1, 1]] 30 + ac[[1, 2]] N[0.0395773407/2/Degree, 20] + 90, 180] - 90, 8]]],
  {n, Length[pairs]}];

(* ===== ABSCHNITT E ===== *)
Print["E: k525-Lage a = -a0 + edge x/2 mit a0 = 30 Grad, edge = -1: ", -30 - N[0.0395773407/2/Degree, 12], " Grad; Z01 aus H263: -31,1338 (k480b)"];
