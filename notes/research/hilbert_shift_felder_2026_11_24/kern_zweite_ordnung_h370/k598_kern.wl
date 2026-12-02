(* H370 / k598, Hauptrechnung in Wolfram Language.
   Loesungen der flachen H270-Gleichung D psi = 0 auf R^4 (Tripel T plus Tiefe e8), wachsender Zweig (Grad n)
   und abfallender Zweig (Kelvin: x-slash psi / r^(2n+4)). Kernkomponenten C psi bzw. C x-slash psi:
   Grad, Harmonie, Rang; Gewicht, das die Exponenten symmetrisch macht.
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
id16 = IdentityMatrix[nf];
cc = DiagonalMatrix[Table[Boole[MemberQ[{0, 8}, i]], {i, 0, nf - 1}]]; aa = id16 - cc;
say["WL", $Version];
vars = {y1, y2, y3, y4};
mons[n_] := mons[n] = Times @@ (vars^#) & /@ Reverse@Sort@Select[Tuples[Range[0, n], 4], Total[#] == n &];
vec[p_, n_] := Module[{r = Association[CoefficientRules[Expand[p], vars]]},
   Lookup[r, Key /@ (Exponent[#, vars] & /@ mons[n]), 0]];
opMat[op_, n_, m_] := opMat[op, n, m] = SparseArray[Transpose[vec[op[#], m] & /@ mons[n]]];
dOp[m_] := Function[p, D[p, vars[[m]]]]; xOp[m_] := Function[p, vars[[m]] p];
lapOp = Function[p, Sum[D[p, {x, 2}], {x, vars}]];
gam[t_] := L /@ Append[t, 8];
Dmat[t_, n_] := Module[{g = gam[t]}, Sum[KroneckerProduct[g[[m]], opMat[dOp[m], n, n - 1]], {m, 4}]];
xslash[t_, n_] := Module[{g = gam[t]}, Sum[KroneckerProduct[g[[m]], opMat[xOp[m], n, n + 1]], {m, 4}]];
lapK[n_] := KroneckerProduct[id16, opMat[lapOp, n, n - 2]];
proj[p_, n_] := KroneckerProduct[p, IdentityMatrix[Length[mons[n]]]];
grow[t_, n_] := If[n == 0, IdentityMatrix[16], Transpose[NullSpace[Normal[Dmat[t, n]]]]];  (* Spalten = Loesungen *)
zq[m_] := Max[Abs[Flatten[Normal[m]]]] == 0;
rk[m_] := MatrixRank[Normal[m]];
lineQ[t_] := Abs[cd[e[t[[1]]], e[t[[2]]]][[t[[3]] + 1]]] == 1;
(* 1. Durchmusterung *)
row[t_, n_] := Module[{s = grow[t, n], xs = xslash[t, n], cg, cdk, ag, adk},
   cg = proj[cc, n].s; ag = proj[aa, n].s;                         (* wachsend: Grad n *)
   cdk = proj[cc, n + 1].xs.s; adk = proj[aa, n + 1].xs.s;         (* abfallend: Zaehler vom Grad n+1 *)
   {lineQ[t], n, Length[s[[1]]], rk[cg], rk[cdk], rk[ag], rk[adk],
    If[n >= 2, zq[lapK[n].cg], True], If[n + 1 >= 2, zq[lapK[n + 1].cdk], True], zq[Dmat[t, n + 1].xs.s] // Not,
    If[n >= 2, zq[lapK[n].ag], True], If[n + 1 >= 2, zq[lapK[n + 1].adk], True]}];
res = Flatten[Table[row[t, n], {t, Subsets[Range[7], {3}]}, {n, 0, 3}], 1];
say["Faelle", Length[res]];
say["je n: {n, Loesungen, Rang Kern wachsend, Rang Kern abfallend, Rang Richtungen wachsend, Rang Richtungen abfallend} (alle Tripel gleich?)",
  Table[Union[Select[res, #[[2]] == n &][[All, 2 ;; 7]]], {n, 0, 3}]];
say["Kernkomponenten harmonisch (beide Zweige), alle Faelle", AllTrue[res[[All, 8 ;; 9]], TrueQ, 2]];
say["Richtungskomponenten harmonisch (beide Zweige), alle Faelle", AllTrue[res[[All, 11 ;; 12]], TrueQ, 2]];
say["x-slash psi selbst ist keine Loesung des wachsenden Zweigs (Kontrolle)", AllTrue[res[[All, 10]], TrueQ]];
say["Vergleich: 2 (m+1)^2 = Dimension von C x Harm_m fuer m = 0..4", Table[2 (m + 1)^2, {m, 0, 4}]];
(* 2. Kelvin-Kontrolle symbolisch: x-slash psi / r^(2n+4) loest D = 0 *)
Module[{t = {1, 2, 3}, n = 1, s, g, xv, r2, kels, picked},
  s = grow[t, n]; g = gam[t]; xv = vars; r2 = Total[vars^2];
  kels = Table[Module[{col = s[[All, c]], comp},
      comp = Table[Sum[col[[i Length[mons[n]] + j]] mons[n][[j]], {j, Length[mons[n]]}], {i, 0, 15}];
      Sum[g[[m]].comp xv[[m]], {m, 4}]/r2^(n + 2)], {c, Length[s[[1]]]}];
  say["Kelvin-Zweig, Tripel {1,2,3}, n=1: alle " <> ToString[Length[kels]] <> " Loesungen erfuellen D psi~ = 0",
    AllTrue[kels, AllTrue[Simplify[Sum[g[[m]].D[#, xv[[m]]], {m, 4}]], (# === 0) &] &]];
  picked = Select[kels, ! AllTrue[cc.#, (# === 0) &] &];
  say["   davon mit Kernkomponente", Length[picked]];
  say["   Homogenitaet der Kernkomponenten f(2x)/f(x) (erwartet 2^(-n-3) = 1/16)",
    Union[Simplify[(# /. Thread[vars -> 2 vars])/#] & /@ Select[Flatten[cc.# & /@ picked], ! (# === 0) &]]]];
say["Gewicht w mit (m + w) = -((-m - 2) + w)", Solve[(m + w) == -((-m - 2) + w), w]];
say["Spinor-Zaehlung: Exponenten n und -n-3, Gewicht", Solve[(n + w) == -((-n - 3) + w), w]];
