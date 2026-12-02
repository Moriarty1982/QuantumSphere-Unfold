(* H368 / k596, Hauptrechnung in Wolfram Language.
   Flache H270-Gleichung D = Sum_mu Gamma_mu d_mu auf R^4 (drei Querrichtungen eines Tripels T und Tiefe e8),
   Zylinderform x-slash D = -(E + K), K = -Sum_{mu<nu} Gamma_mu Gamma_nu L_munu.
   Sedenionen per Cayley-Dickson wie qam/recipes/hs_tower.py: (a,b)(c,d) = (ac - conj(d) b, d a + b conj(c)).
   Alles exakt (ganzzahlige Matrizen). *)
ClearAll["Global`*"];
say[l_, v_] := Print[l, " = ", ToString[v, InputForm]];
conj[x_] := Prepend[-Rest[x], First[x]];
cd[x_, y_] := If[Length[x] == 1, x y,
   Module[{h = Length[x]/2, a, b, c, d},
    {a, b} = {x[[;; h]], x[[h + 1 ;;]]}; {c, d} = {y[[;; h]], y[[h + 1 ;;]]};
    Join[cd[a, c] - cd[conj[d], b], cd[d, a] + cd[b, conj[c]]]]];
nf = 16; e[i_] := UnitVector[nf, i + 1];
L[i_] := L[i] = Transpose[Table[cd[e[i], e[j]], {j, 0, nf - 1}]];
id16 = IdentityMatrix[nf];
cc = DiagonalMatrix[Table[Boole[MemberQ[{0, 8}, i]], {i, 0, nf - 1}]]; aa = id16 - cc;
say["WL", $Version];
vars = {y1, y2, y3, y4};
mons[n_] := mons[n] = Times @@ (vars^#) & /@ Reverse@Sort@Select[Tuples[Range[0, n], 4], Total[#] == n &];
vec[p_, n_] := Module[{r = Association[CoefficientRules[Expand[p], vars]]},
   Lookup[r, Key /@ (Exponent[#, vars] & /@ mons[n]), 0]];
opMat[op_, n_, m_] := Transpose[vec[op[#], m] & /@ mons[n]];   (* Abbildung P_n -> P_m *)
Lop[m_, v_] := Function[p, vars[[m]] D[p, vars[[v]]] - vars[[v]] D[p, vars[[m]]]];
lap = Function[p, Sum[D[p, {x, 2}], {x, vars}]];
(* harmonische Basis von P_n als Spalten (Koeffizientenvektoren) *)
harm[n_] := harm[n] = If[n < 2, IdentityMatrix[Length[mons[n]]], Transpose[NullSpace[opMat[lap, n, n - 2]]]];
gam[t_] := L /@ Append[t, 8];
lmat[m_, v_, n_] := lmat[m, v, n] = SparseArray[opMat[Lop[m, v], n, n]];
xmat[m_, n_] := xmat[m, n] = SparseArray[opMat[Function[p, vars[[m]] p], n, n + 1]];
Kmat[t_, n_] := Module[{g = gam[t]},
   -Sum[KroneckerProduct[g[[m]].g[[v]], lmat[m, v, n]], {m, 4}, {v, m + 1, 4}]];
xslash[t_, n_] := Module[{g = gam[t]}, Sum[KroneckerProduct[g[[m]], xmat[m, n]], {m, 4}]];
Dmat[t_, n_] := Module[{g = gam[t]}, Sum[KroneckerProduct[g[[m]], opMat[Function[p, D[p, vars[[m]]]], n, n - 1]], {m, 4}]];
(* Einschraenkung eines Operators auf die harmonische Faser *)
hpinv[n_] := hpinv[n] = Inverse[Transpose[harm[n]].harm[n]].Transpose[harm[n]];
lh[m_, v_, n_] := lh[m, v, n] = hpinv[n].lmat[m, v, n].harm[n];   (* L_munu auf harmonischen Polynomen *)
Kh[t_, n_] := Module[{g = gam[t]}, -Sum[KroneckerProduct[g[[m]].g[[v]], lh[m, v, n]], {m, 4}, {v, m + 1, 4}]];
spec[m_] := Sort[Tally[Rationalize[Round[Chop[Re@Eigenvalues[N[m]], 10^-9], 10^-6], 10^-6]]]; (* N vor Sort *)
zq[m_] := Max[Abs[Flatten[Normal[m]]]] == 0;
lineQ[t_] := Module[{p = cd[e[t[[1]]], e[t[[2]]]]}, Abs[p[[t[[3]] + 1]]] == 1];
Gop = -L[8]/2 - Transpose[Table[cd[e[j], e[8]], {j, 0, nf - 1}]];  (* G = -1/2 L(e8) - R(e8), H363 *)
say["-G^2 auf Kern / Richtungen", {Union[Diagonal[cc.(-Gop.Gop)]], Union[Diagonal[aa.(-Gop.Gop)]] /. 0 -> Nothing, -Gop.Gop == DiagonalMatrix[Diagonal[-Gop.Gop]]}];
(* 1. Durchmusterung: alle Tripel, n = 1..3 *)
run[nn_] := Flatten[Table[Module[{k = Kmat[t, n], k1 = Kmat[t, n + 1], xs = xslash[t, n], kh, ch, ah, d = (n + 1)^2},
     kh = Kh[t, n]; ch = KroneckerProduct[cc, IdentityMatrix[d]]; ah = KroneckerProduct[aa, IdentityMatrix[d]];
     {lineQ[t], n,
      zq[kh.kh - 2 kh - n (n + 2) IdentityMatrix[16 d]],      (* K^2 - 2K = -Lap_S3 *)
      zq[xs.k + k1.xs - 3 xs],                                  (* Gewicht w* = 3/2 *)
      zq[ch.kh.ch],                                      (* C K C = 0 *)
      zq[ch.kh.ah.kh.ch - n (n + 2) ch],                        (* Austausch = Laplace *)
      spec[kh] == Sort[{{-n, 8 (n + 1) (n + 2)}, {n + 2, 8 n (n + 1)}}],
      spec[(ah.(kh - 3/2 IdentityMatrix[16 d]).(kh - 3/2 IdentityMatrix[16 d]).ah)]}],
    {t, Subsets[Range[7], {3}]}, {n, nn}], 1];
res = run[{1, 2, 3}];
say["Faelle", Length[res]];
Do[say["alle wahr, Spalte " <> ToString[c], AllTrue[res[[All, c]], TrueQ]], {c, 3, 7}];
say["Spektren A(K-3/2)^2 A je n (verschiedene Formen)", Union[res[[All, {2, 8}]]]];
(* 2. Kern: Gewicht w frei; C (K - w)^2 C = (n(n+2) + w^2) C *)
Module[{t = {1, 2, 3}, n = 2, kh, ch, w},
  kh = Kh[t, n]; ch = KroneckerProduct[cc, IdentityMatrix[9]];
  say["C (K-w)^2 C - (n(n+2)+w^2) C == 0 (n=2, symbolisch w)",
    Simplify[Normal[ch.(kh - w IdentityMatrix[144]).(kh - w IdentityMatrix[144]).ch - (8 + w^2) ch]] == 0 Normal[ch]]];
(* 3. Kann ein Gewicht aus G die Rolle von w uebernehmen? x K + K x = (2a + b(...)) x mit W = a + b(-G^2) *)
Module[{t = {1, 2, 3}, n = 2, xs, k, k1, g2n, g2n1, a, b, eq},
  xs = xslash[t, n]; k = Kmat[t, n]; k1 = Kmat[t, n + 1];
  g2n = KroneckerProduct[-Gop.Gop, IdentityMatrix[Length[mons[n]]]];
  g2n1 = KroneckerProduct[-Gop.Gop, IdentityMatrix[Length[mons[n + 1]]]];
  eq = Normal[xs.(k - a IdentityMatrix[Length[k]] - b g2n) + (k1 - a IdentityMatrix[Length[k1]] - b g2n1).xs];
  say["Loesungen (a,b) fuer {x, K - a - b(-G^2)} = 0", Solve[Thread[Flatten[eq] == 0] // Union, {a, b}]];
  say["[G, K] = 0 ?", zq[KroneckerProduct[Gop, IdentityMatrix[Length[mons[n]]]].k - k.KroneckerProduct[Gop, IdentityMatrix[Length[mons[n]]]]]];
  say["[G, x] = 0 ?", zq[KroneckerProduct[Gop, IdentityMatrix[Length[mons[n + 1]]]].xs - xs.KroneckerProduct[Gop, IdentityMatrix[Length[mons[n]]]]]]];
(* 4. Gewichte des Kerns auf den Zweigen K = -n und K = n+2 *)
Module[{t = {1, 2, 3}, kh, ch, n, pm},
  Table[kh = Kh[t, n]; ch = KroneckerProduct[cc, IdentityMatrix[(n + 1)^2]];
   pm = (kh + n IdentityMatrix[Length[kh]])/(2 n + 2);   (* Projektor auf K = n+2 *)
   say["n=" <> ToString[n] <> ": Anteil des Kerns auf K = n+2 bzw. K = -n",
     {Tr[ch.pm.ch]/Tr[ch], 1 - Tr[ch.pm.ch]/Tr[ch]}], {n, 1, 3}]];
say["Nachtrag: w*^2 - 5/4 (H274: J = -G^2 - 5/4 auf dem Kern)", (3/2)^2 - 5/4];
say["Nachtrag: J = -G^2 - 5/4 auf Kern / Richtungen", {9/4 - 5/4, 1/4 - 5/4}];
