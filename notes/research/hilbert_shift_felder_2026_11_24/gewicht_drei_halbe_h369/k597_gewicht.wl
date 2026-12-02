(* H369 / k597, Hauptrechnung in Wolfram Language.
   Gewicht der flachen H270-Gleichung in d Dimensionen (Tiefe e8 plus d-1 Querrichtungen) gegen |G| am Kern.
   G = -1/2 L(e8) - R(e8); R[G] = span{1, L(e8), R(e8), L(e8)R(e8)} (H274).
   Sedenionen per Cayley-Dickson wie qam/recipes/hs_tower.py. *)
ClearAll["Global`*"];
say[l_, v_] := Print[l, " = ", ToString[v, InputForm]];
conj[x_] := Prepend[-Rest[x], First[x]];
cd[x_, y_] := If[Length[x] == 1, x y,
   Module[{h = Length[x]/2, a, b, c, d},
    {a, b} = {x[[;; h]], x[[h + 1 ;;]]}; {c, d} = {y[[;; h]], y[[h + 1 ;;]]};
    Join[cd[a, c] - cd[conj[d], b], cd[d, a] + cd[b, conj[c]]]]];
nf = 16; e[i_] := UnitVector[nf, i + 1];
L[i_] := L[i] = Transpose[Table[cd[e[i], e[j]], {j, 0, nf - 1}]];
R[i_] := R[i] = Transpose[Table[cd[e[j], e[i]], {j, 0, nf - 1}]];
id16 = IdentityMatrix[nf];
cc = DiagonalMatrix[Table[Boole[MemberQ[{0, 8}, i]], {i, 0, nf - 1}]]; aa = id16 - cc;
Gop = -L[8]/2 - R[8];
say["WL", $Version];
say["-G^2 = 5/4 + J mit J = -L(e8)R(e8)", -Gop.Gop == 5/4 id16 - L[8].R[8]];
say["J auf Kern / Richtungen", {Union[Diagonal[cc.(-L[8].R[8])]], Union[Diagonal[aa.(-L[8].R[8])]]}];
(* Polynome in dd Variablen *)
vars[dd_] := Array[y, dd];
mons[dd_, n_] := mons[dd, n] = Times @@ (vars[dd]^#) & /@ Reverse@Sort@Select[Tuples[Range[0, n], dd], Total[#] == n &];
vec[dd_, p_, n_] := Module[{r = Association[CoefficientRules[Expand[p], vars[dd]]]},
   Lookup[r, Key /@ (Exponent[#, vars[dd]] & /@ mons[dd, n]), 0]];
opMat[dd_, op_, n_, m_] := SparseArray[Transpose[vec[dd, op[#], m] & /@ mons[dd, n]]];
lmat[dd_, m_, v_, n_] := lmat[dd, m, v, n] = opMat[dd, Function[p, y[m] D[p, y[v]] - y[v] D[p, y[m]]], n, n];
xmat[dd_, m_, n_] := xmat[dd, m, n] = opMat[dd, Function[p, y[m] p], n, n + 1];
harm[dd_, n_] := harm[dd, n] = If[n < 2, IdentityMatrix[Length[mons[dd, n]]],
    Transpose[NullSpace[Normal@opMat[dd, Function[p, Sum[D[p, {y[i], 2}], {i, dd}]], n, n - 2]]]];
hpinv[dd_, n_] := hpinv[dd, n] = Inverse[Transpose[harm[dd, n]].harm[dd, n]].Transpose[harm[dd, n]];
gam[s_] := L /@ s;     (* s = Liste der Einheiten, letzte ist 8 *)
Kmat[s_, n_] := Module[{g = gam[s], dd = Length[s]},
   -Sum[KroneckerProduct[g[[m]].g[[v]], lmat[dd, m, v, n]], {m, dd}, {v, m + 1, dd}]];
Kh[s_, n_] := Module[{g = gam[s], dd = Length[s]},
   -Sum[KroneckerProduct[g[[m]].g[[v]], hpinv[dd, n].lmat[dd, m, v, n].harm[dd, n]], {m, dd}, {v, m + 1, dd}]];
xslash[s_, n_] := Module[{g = gam[s], dd = Length[s]}, Sum[KroneckerProduct[g[[m]], xmat[dd, m, n]], {m, dd}]];
zq[m_] := Max[Abs[Flatten[Normal[m]]]] == 0;
spec[m_] := Sort[Tally[Rationalize[Round[Chop[Re@Eigenvalues[N[Normal[m]]], 10^-9], 10^-6], 10^-6]]];
lineQ[t_] := Length[t] == 3 && Abs[cd[e[t[[1]]], e[t[[2]]]][[t[[3]] + 1]]] == 1;
(* 1. Gewicht c/2 und Kompressionen fuer d = 2..8 *)
cases = {{1}, {1, 2}, {1, 2, 3}, {1, 2, 4}, {1, 2, 3, 4}, {1, 2, 3, 4, 5}, {1, 2, 3, 4, 5, 6}, {1, 2, 3, 4, 5, 6, 7}};
tab = Table[Module[{s = Append[t, 8], dd = Length[t] + 1, n, c, k, k1, xs, kh, ch, ah, d0, vC, sp, lapn},
    n = If[dd >= 7, 1, 2];
    k = Kmat[s, n]; k1 = Kmat[s, n + 1]; xs = xslash[s, n];
    c = SelectFirst[Range[0, 8], zq[xs.k + k1.xs - # xs] &, "keins"];
    kh = Kh[s, n]; d0 = Length[harm[dd, n][[1]]];
    ch = KroneckerProduct[cc, IdentityMatrix[d0]]; ah = KroneckerProduct[aa, IdentityMatrix[d0]];
    vC = If[zq[ch.kh.ch], Module[{m = ch.(kh - c/2 IdentityMatrix[16 d0]).(kh - c/2 IdentityMatrix[16 d0]).ch},
        If[zq[m - m[[1, 1]] ch], m[[1, 1]], "nicht proportional"]], "CKC != 0"];
    lapn = n (n + dd - 2);
    sp = spec[ah.(kh - c/2 IdentityMatrix[16 d0]).(kh - c/2 IdentityMatrix[16 d0]).ah];
    {dd, t, lineQ[t], n, c, vC, vC - lapn, MemberQ[sp[[All, 1]], lapn + 1/4], sp}], {t, cases}];
Do[say["d, Tripel, Gerade, n, c, v_C, v_C - n(n+d-2), Laplace+1/4 in Richtungen", Most[r]]; say["   Spektrum A(K-c/2)^2 A", Last[r]], {r, tab}];
(* 2. Allgemeines Gewicht W in R[G] bei d = 4 *)
Do[Module[{s = Append[t, 8], n = 2, xs, k, k1, a, b, c2, f, W, i0, i1, eq, sol},
   xs = xslash[s, n]; k = Kmat[s, n]; k1 = Kmat[s, n + 1];
   i0 = IdentityMatrix[Length[mons[4, n]]]; i1 = IdentityMatrix[Length[mons[4, n + 1]]];
   W[i_] := KroneckerProduct[a id16 + b L[8] + c2 R[8] + f L[8].R[8], i];
   eq = Normal[xs.(k - W[i0]) + (k1 - W[i1]).xs];
   sol = Solve[Thread[Union[Flatten[eq]] == 0], {a, b, c2, f}];
   say["d=4, Tripel " <> ToString[t] <> ": W = a + b L + c R + f LR mit {x, K - W} = 0", sol]], {t, {{1, 2, 3}, {1, 2, 4}}}];
(* 3. Wo stimmt (d-1)/2 mit |G| am Kern (3/2) bzw. auf den Richtungen (1/2) ueberein? *)
say["d mit (d-1)/2 = 3/2 bzw. 1/2", {Select[Range[2, 8], (# - 1)/2 == 3/2 &], Select[Range[2, 8], (# - 1)/2 == 1/2 &]}];
