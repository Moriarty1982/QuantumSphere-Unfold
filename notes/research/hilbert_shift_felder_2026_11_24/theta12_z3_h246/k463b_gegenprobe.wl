(* k463b (Test H246): exakte Gegenprobe in Wolfram Language: Raum G (Klasse-0-Anteil 0 in der Ladungsbasis), Zugehoerigkeit der DIRS-Richtungen. *)
w = Exp[2 Pi I/3];
tk = {{1,-1,1}/Sqrt[3], {1, -w^2, w}/Sqrt[3], {1, -w, w^2}/Sqrt[3]}; Tb = Transpose[tk];
E3[i_,j_] := Normal[SparseArray[{{i,j}->1},{3,3}]];
dirs = <|"S+b" -> (E3[1,2]+E3[2,1]-E3[2,3]-E3[3,2])/Sqrt[2], "S+c" -> E3[1,3]+E3[3,1], "S+d" -> E3[2,2],
 "S-p" -> (E3[1,2]+E3[2,1]+E3[2,3]+E3[3,2])/Sqrt[2], "S-q" -> (E3[1,1]-E3[3,3])/Sqrt[2],
 "K+" -> I (E3[1,2]-E3[2,1]+E3[2,3]-E3[3,2])/Sqrt[2], "K-1" -> I (E3[1,3]-E3[3,1]), "K-2" -> I (-E3[1,2]+E3[2,1]+E3[2,3]-E3[3,2])/Sqrt[2]|>;
diagPart[D_] := Module[{M = ComplexExpand[ConjugateTranspose[Tb].D.Tb]}, Simplify[ComplexExpand[Tb.DiagonalMatrix[Diagonal[M]].ConjugateTranspose[Tb]]]];
Print["Diagonalteil in Ladungsbasis (0 = liegt in G): ", KeyValueMap[#1 -> Simplify[Norm[N[diagPart[#2]]]] &, dirs]];
Print["Diagonalteil S+d exakt: ", diagPart[dirs["S+d"]]];
gproj[D_] := Simplify[D - diagPart[D]];
Print["Anteil von S+d in G (Frobenius^2 / gesamt): ", Simplify[ComplexExpand[Tr[ConjugateTranspose[gproj[dirs["S+d"]]].gproj[dirs["S+d"]]]]/Tr[dirs["S+d"].dirs["S+d"]]]];
herm = Join[Flatten[Table[E3[i,j]+E3[j,i] (1 - KroneckerDelta[i,j]/2), {i,3},{j,i,3}],1], Flatten[Table[I (E3[i,j]-E3[j,i]), {i,3},{j,i+1,3}],1]];
vecG = Flatten[ComplexExpand[{Re[#], Im[#]}]] & /@ (gproj /@ herm);
Print["Anzahl hermitescher Basismatrizen: ", Length[herm], "; dim G = ", MatrixRank[N[vecG]], "; dim Klasse 0 = ", MatrixRank[N[Flatten[ComplexExpand[{Re[#], Im[#]}]] & /@ (diagPart /@ herm)]]];
Print["T kommutiert mit Klasse-0-Teil (Beispiel S+d): ", Simplify[ComplexExpand[{{0,0,1},{-1,0,0},{0,-1,0}}.diagPart[dirs["S+d"]] - diagPart[dirs["S+d"]].{{0,0,1},{-1,0,0},{0,-1,0}}]]];

(* ---- Teil 2 (eigener Kernelaufruf): unabhaengige Nachrechnung des Datenpunkts aus k463c (G_anti, a = -29,469 Grad) ---- *)
tm = {{0,0,1},{-1,0,0},{0,-1,0}}; rho = 0.9992109872311731`20; del = 2.314751612084459`20; xx = 0.0395773407`20;
pim = {{0,-0.039631531992`20,0.019497671749`20},{0.039631531992`20,0,0.020133860244`20},{-0.019497671749`20,-0.020133860244`20,0}};
cm = IdentityMatrix[3] + rho/Sqrt[2] (Exp[I del] tm + Exp[-I del] tm.tm);
mm = N[cm + I pim, 20];
{vals, vecs} = Eigensystem[mm]; ord = Ordering[Abs[vals]]; vals = vals[[ord]]; ue = Transpose[Normalize /@ vecs[[ord]]];
sq = {0.7148419055987134, 10.279025999577977, 42.15364752900987};
Print["Wurzel-Verhaeltnisse Modell: ", N[Abs[vals]/Abs[vals[[3]]], 10], "  Daten: ", N[sq/sq[[3]], 10]];
l = Table[1 + Sqrt[2] Cos[Pi/6 - xx + 2 Pi k/3], {k,0,2}]; ls = SortBy[l, Abs]; c0 = ls[[1]] - 1; b0 = Sqrt[((ls[[2]] - ls[[3]])^2 - c0^2)/8];
nh = N[{{1,b0,c0},{b0,1,-b0},{c0,-b0,1}}, 20];
{nv, nvec} = Eigensystem[nh]; o2 = Ordering[Abs[nv]]; un = Transpose[Normalize /@ nvec[[o2]]];
vv = ConjugateTranspose[ue].un; pp = Abs[vv]^2;
s13 = pp[[1,3]]; s12 = pp[[1,2]]/(1 - s13); s23 = pp[[2,3]]/(1 - s13);
jj = Im[vv[[1,1]] vv[[2,2]] Conjugate[vv[[1,2]]] Conjugate[vv[[2,1]]]];
sd = jj/(Sqrt[s12 (1 - s12) s23 (1 - s23) s13] (1 - s13));
Print["sin^2 th12, th23, th13, |sin d|: ", N[{s12, s23, s13, Abs[sd]}, 10]];
Print["hermitesch: ", Max[Abs[mm - ConjugateTranspose[mm]]] < 10^-15];
