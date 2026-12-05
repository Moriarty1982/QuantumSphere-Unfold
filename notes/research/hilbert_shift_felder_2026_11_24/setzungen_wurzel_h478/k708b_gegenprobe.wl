(* k708b (H478): unabhaengige Gegenprobe in Wolfram Language, exakte Arithmetik. Kein Urteil, K4 nicht ausgewertet. *)
PP[args__] := Print[Sequence @@ Map[If[StringQ[#], #, ToString[#, InputForm]] &, {args}]];
conj[x_List] := Prepend[-Rest[x], First[x]];
cdmul[x_List, y_List] := If[Length[x] == 1, x*y,
  Module[{h = Length[x]/2, a, b, c, d},
   a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
   Join[cdmul[a, c] - cdmul[conj[d], b], cdmul[d, a] + cdmul[b, conj[c]]]]];
basis[n_, i_] := UnitVector[n, i + 1];
Lmat[n_, idx_] := Transpose[Table[cdmul[basis[n, idx], basis[n, k]], {k, 0, n - 1}]];
Rmat[n_, idx_] := Transpose[Table[cdmul[basis[n, k], basis[n, idx]], {k, 0, n - 1}]];
n = 16; Id = IdentityMatrix[n];
L8 = Lmat[n, 8]; R8 = Rmat[n, 8];
G = -L8/2 - R8; C16 = DiagonalMatrix[Join[ConstantArray[1, 8], ConstantArray[-1, 8]]];
JB = L8 . C16; X = R8 . C16; JL = Inverse[L8] . R8;
CB = (Id + JB)/2; CX = (Id + X)/2; CL = (Id + JL)/2;
kb[M_] := M[[{1, 9}, {1, 9}]];
Pker = DiagonalMatrix[Table[If[k == 1 || k == 9, 1, 0], {k, 16}]];
vp = Table[If[k == 1 || k == 9, 1/Sqrt[2], 0], {k, 16}];
sx = {{0, 1}, {1, 0}};
PP["=== k708b K1 (exakt) ==="];
PP["Involutionen J_B^2=1, X^2=1, J_L^2=1: ", {JB . JB == Id, X . X == Id, JL . JL == Id}];
PP["Kernbloecke J_B, X, L8.C16, L8, C16, G: ", {kb[JB], kb[X], kb[L8 . C16], kb[L8], kb[C16], kb[G]}];
PP["K1a erfüllt: ", kb[JB] == sx && kb[X] == sx && kb[L8 . C16] == sx];
PP["K1b Rang C_B.C_X = ", MatrixRank[CB . CX], "; C_B.C_X == |v+><v+| : ", CB . CX == Outer[Times, vp, vp]];
PP["K1b erfüllt: ", MatrixRank[CB . CX] == 1 && CB . CX == Outer[Times, vp, vp]];
PP["K1c C_L == P_Kern: ", CL == Pker, "; Rang ", MatrixRank[CL]];
PP["K1c erfüllt: ", CL == Pker];
PP["K1d Gewichte von v+ unter C16: ", {vp . ((Id + C16)/2) . vp, vp . ((Id - C16)/2) . vp}];
PP["K1d erfüllt: ", vp . ((Id + C16)/2) . vp == 1/2 && vp . ((Id - C16)/2) . vp == 1/2];
PP["K1e (1+sx)/2 == |v+><v+| auf Kern: ", (IdentityMatrix[2] + sx)/2 == Outer[Times, {1, 1}/Sqrt[2], {1, 1}/Sqrt[2]]];
PP["K1e erfüllt: ", (IdentityMatrix[2] + sx)/2 == Outer[Times, {1, 1}/Sqrt[2], {1, 1}/Sqrt[2]]];
ops = <|"C16" -> C16, "J_B" -> JB, "X" -> X, "J_L" -> JL, "J_L.C16" -> JL . C16|>;
PP["Involutionen: ", Map[# . # == Id &, ops]];
Do[
 {na, nb} = pq; A = ops[na]; B = ops[nb];
 If[A . B =!= B . A, PP["[", na, ",", nb, "] vertauschen nicht"],
  dims = Table[MatrixRank[((Id + sa A)/2) . ((Id + sb B)/2)], {sa, {1, -1}}, {sb, {1, -1}}];
  PP["[", na, ",", nb, "] Dimensionen (++,+-,-+,--): ", {dims[[1, 1]], dims[[1, 2]], dims[[2, 1]], dims[[2, 2]]}];
  Do[P = ((Id + sa A)/2) . ((Id + sb B)/2);
   If[MatrixRank[P] == 1,
    v = P[[All, First[Select[Range[16], Total[Abs[P]][[#]] =!= 0 &]]]];
    PP["   1-dim Eigenraum (", na, "=", sa, ",", nb, "=", sb, "): Vektor ", Select[Thread[Range[0, 15] -> v], #[[2]] =!= 0 &]]], {sa, {1, -1}}, {sb, {1, -1}}]],
 {pq, Subsets[Keys[ops], {2}]}];

(* K2 exakt: Orbit-Spann ueber das Erzeugnis von D^m h, D f = -Grad f . (G x) *)
PP["=== k708b K2 (exakt; Wirkung f(e^{-tG}x), Orbit-Spann = span{D^m h}) ==="];
harm[f_, k_, vars_] := Module[{nv = Length[vars], r2 = Total[vars^2], cur = f, res = 0, j},
  If[k < 2, Return[f]];
  Do[res += (-1)^j/(4^j j! Pochhammer[nv/2 + k - 1 - j, j]) r2^j cur; cur = Laplacian[cur, vars], {j, 0, Floor[k/2]}];
  Expand[res]];
Dop[f_, vars_, Gm_] := Expand[-Grad[f, vars] . (Gm . vars)];
orbitspan[h_, vars_, Gm_, extra_] := Module[{lst = {h}, cur = h, m, allm, vec},
  Do[cur = Dop[cur, vars, Gm]; AppendTo[lst, cur], {m, 1, 14}];
  allm = DeleteDuplicates[Flatten[Map[Keys[CoefficientRules[#, vars]] &, Join[lst, extra]], 1]];
  vec = Function[f, Lookup[Association[CoefficientRules[f, vars]], allm, 0]];
  {MatrixRank[vec /@ lst], MatrixRank[vec /@ Join[lst, extra]], MatrixRank[vec /@ extra]}];
modes[k_, vars_] := {Expand[ComplexExpand[Re[(vars[[1]] + I vars[[2]])^k]]], Expand[ComplexExpand[Im[(vars[[1]] + I vars[[2]])^k]]]};
x0 = Symbol["x0"]; x1 = Symbol["x1"]; x2 = Symbol["x2"]; x3 = Symbol["x3"]; x8 = Symbol["x8"];
GK = kb[G]; PP["G_K = ", GK, "; Eigenwerte ", Eigenvalues[GK]];
Do[
 {label, av} = pair;
 Do[
  h = harm[Expand[(av . {x0, x8})^k], k, {x0, x8}];
  mo = If[k == 0, {1}, modes[k, {x0, x8}]];
  {ro, ru, rm} = orbitspan[h, {x0, x8}, GK, mo];
  PP["Kern ", label, " k=", k, ": Lap h = ", Simplify[Laplacian[h, {x0, x8}]], "; dim Orbit = ", ro, "; dim Moden = ", rm, "; dim(Orbit+Moden) = ", ru, "; Spann gleich: ", ro == ru == rm],
  {k, 0, 5}],
 {pair, {{"v+ (45 Grad)", {1, 1}/Sqrt[2]}, {"e0 (0 Grad)", {1, 0}}}}];
L2 = Lmat[4, 2]; R2 = Rmat[4, 2]; G4 = -L2/2 - R2;
PP["G4 = ", G4, "; Eigenwerte ", Eigenvalues[G4]];
Do[
 {label, av} = pair;
 Do[
  vars = {x0, x1, x2, x3};
  h = harm[Expand[(av . vars)^k], k, vars];
  mo = modes[k, {x0, x2}];
  {ro, ru, rm} = orbitspan[h, vars, G4, mo];
  PP["Quaternion ", label, " k=", k, ": Lap h = ", Simplify[Laplacian[h, vars]], "; dim Orbit = ", ro, "; dim Moden = ", rm, "; dim(Orbit+Moden) = ", ru, "; Orbit im Mode-Raum: ", ru == rm, "; Orbit=Mode-Raum: ", ro == ru == rm],
  {k, 1, 3}],
 {pair, {{"(e0+e1)/sqrt2", {1, 1, 0, 0}/Sqrt[2]}, {"(e0+e2)/sqrt2 (Kern)", {1, 0, 1, 0}/Sqrt[2]}}}];

(* K3 exakt *)
PP["=== k708b K3 (exakt) ==="];
i2 = kb[L8]; j2 = kb[JB]; k2 = j2 . i2;
PP["i, j, k = ", {i2, j2, k2}, "; Quadrate ", {i2 . i2, j2 . j2, k2 . k2}];
Do[
 v = {Cos[phi], Sin[phi]}; S = {{Cos[2 phi], Sin[2 phi]}, {Sin[2 phi], -Cos[2 phi]}};
 ep = (IdentityMatrix[2] + S)/2; em = (IdentityMatrix[2] - S)/2;
 PP["-- Strahl ", phi/Degree, " Grad --"];
 Do[
  Mt = Transpose[If[tr, {Transpose[i2] . v, Transpose[j2] . v, Transpose[k2] . v}, {i2 . v, j2 . v, k2 . v}]];
  ns = FullSimplify[NullSpace[Mt]];
  cc = First[ns]; uu = FullSimplify[cc[[1]] i2 + cc[[2]] j2 + cc[[3]] k2];
  PP["   ", If[tr, "u^T v=0", "u v=0  "], ": Rang = ", MatrixRank[Mt], ", Dim Loesungsraum = ", Length[ns], "; Basis (a,b,c) = ", cc, "; u = ", uu, "; u^2 = ", FullSimplify[uu . uu], "; -a^2+b^2+c^2 = ", FullSimplify[-cc[[1]]^2 + cc[[2]]^2 + cc[[3]]^2]];
  Do[cn = LinearSolve[Transpose[{Flatten[i2], Flatten[j2], Flatten[k2]}], Flatten[nn[[2]]]];
   PP["      ", nn[[1]], " Koordinaten (a,b,c) = ", FullSimplify[cn], "; parallel zur Annullatorlinie: ", FullSimplify[Cross[cc, cn]] == {0, 0, 0}], {nn, {{"n+", em . i2 . ep}, {"n-", ep . i2 . em}}}],
  {tr, {False, True}}];
 np = Simplify[em . i2 . ep]; nm = Simplify[ep . i2 . em];
 PP["   n+ = e- i e+ = ", np, "; n- = e+ i e- = ", nm, "; n+^2 = ", Simplify[np . np], "; n-^2 = ", Simplify[nm . nm]],
 {phi, {45 Degree, 0, 20 Degree}}];
PP["=== Ende k708b (kein Urteil) ==="];
