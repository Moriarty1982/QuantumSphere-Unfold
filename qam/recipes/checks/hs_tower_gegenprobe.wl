(* Independent cross-check of qam/recipes/hs_tower.py in Wolfram Language.
   Run: wolframscript -file qam/recipes/checks/hs_tower_gegenprobe.wl > qam/recipes/checks/hs_tower_gegenprobe_out.txt
   Convention (k253, k452, k453): (a,b)(c,d) = (a c - conj(d) b, d a + b conj(c)).
   Methods differ from the Python recipe: dense matrices and MatrixRank/NullSpace instead of signed-permutation tables;
   symbolic generic elements for alternativity and norm instead of basis polarisation; Sqrt[3] symbolic for the copies. *)

conj[x_List] := Join[{First[x]}, -Rest[x]];
cd[x_List, y_List] := Module[{h = Length[x]/2, a, b, c, d},
  If[Length[x] == 1, Return[x y]];
  {a, b} = TakeDrop[x, h]; {c, d} = TakeDrop[y, h];
  Join[cd[a, c] - cd[conj[d], b], cd[d, a] + cd[b, conj[c]]]];
unit[n_, i_] := UnitVector[2^n, i + 1];
lmat[n_, u_List] := Transpose[Table[cd[u, unit[n, k]], {k, 0, 2^n - 1}]];

Print["=== Part 1: Clifford condition L_i L_j + L_j L_i = -2 delta_ij (unordered pairs i <= j) ==="];
Do[
  Module[{dim = 2^n, L, pairs, bad, maxdev},
    L = Table[lmat[n, unit[n, i]], {i, 1, dim - 1}];
    pairs = Select[Tuples[Range[dim - 1], 2], #[[1]] <= #[[2]] &];
    bad = Select[pairs, (L[[#[[1]]]].L[[#[[2]]]] + L[[#[[2]]]].L[[#[[1]]]] +
           2 Boole[#[[1]] == #[[2]]] IdentityMatrix[dim]) =!= ConstantArray[0, {dim, dim}] &];
    maxdev = If[bad === {}, 0, Max[Table[Max[Abs[L[[p[[1]]]].L[[p[[2]]]] + L[[p[[2]]]].L[[p[[1]]]] +
           2 Boole[p[[1]] == p[[2]]] IdentityMatrix[dim]]], {p, bad}]]];
    Print["n=", n, " dim=", dim, " pairs=", Length[pairs], " violated=", Length[bad],
      " first=", If[bad === {}, None, First[bad]], " maxdev=", maxdev,
      " holds=", bad === {}]],
  {n, 1, 5}];

Print["=== Part 2: Radon-Hurwitz rho(N) - 1 (formula of the cited theorem) ==="];
rho[m_] := Module[{k = IntegerExponent[m, 2]}, 8 Quotient[k, 4] + 2^Mod[k, 4]];
Print["N = 1,2,4,8,16,32,64: ", Table[rho[m] - 1, {m, {1, 2, 4, 8, 16, 32, 64}}]];
Print["full frame for N <= 64: ", Select[Range[64], rho[#] - 1 == # - 1 &]];
Print["N = 3,12,24,48: ", Table[rho[m] - 1, {m, {3, 12, 24, 48}}]];

Print["=== Part 3: sedenion map (H237) ==="];
n = 4; dim = 16;
tab = Table[Module[{p = cd[unit[n, i], unit[n, j]]}, First[FirstPosition[p, _?(# != 0 &)]] - 1], {i, 0, 15}, {j, 0, 15}];
closed[s_List] := SubsetQ[s, Flatten[tab[[s + 1, s + 1]]]];
subs = Select[Join[{0}, #] & /@ Subsets[Range[15]], closed];
Print["basis subalgebra counts by dimension: ", Sort[Tally[Length /@ subs]]];

gen[s_List, sym_] := Sum[sym[k] unit[n, k], {k, s}];
alternativeQ[s_] := Module[{x = gen[s, xx], y = gen[s, yy]},
  Expand[cd[cd[x, x], y] - cd[x, cd[x, y]]] === ConstantArray[0, dim] &&
  Expand[cd[cd[y, x], x] - cd[y, cd[x, x]]] === ConstantArray[0, dim]];
normQ[s_] := Module[{x = gen[s, xx], y = gen[s, yy]},
  Expand[(cd[x, y]).(cd[x, y]) - (x.x) (y.y)] === 0];
Lb = Table[lmat[n, unit[n, i]], {i, 0, 15}];
waveK[dirs_List] := Flatten[Table[Lb[[dirs[[a]] + 1]].Lb[[dirs[[b]] + 1]] + Lb[[dirs[[b]] + 1]].Lb[[dirs[[a]] + 1]] +
     2 Boole[a == b] IdentityMatrix[dim], {a, Length[dirs]}, {b, a, Length[dirs]}], 2];
waveInfo[dirs_List] := Module[{K = waveK[dirs]}, {Max[Abs[K]], dim - MatrixRank[K], NullSpace[K]}];

Do[Module[{s4 = Select[subs, Length[#] == d &]},
   Print["dim ", d, ": count=", Length[s4], " alternative=", Count[s4, _?alternativeQ],
     " norm multiplicative=", Count[s4, _?normQ]]], {d, {2, 4}}];
eight = Sort[Select[subs, Length[#] == 8 &]];
Do[Module[{alt = alternativeQ[s], nm = normQ[s], w = waveInfo[Rest[s]]},
   Print[s, " alternative=", alt, " normmult=", nm, " delta=", w[[1]], " dimW=", w[[2]],
     If[w[[2]] <= 8, " W-support=" <> ToString[Union[Flatten[Position[#, _?(# != 0 &)] & /@ w[[3]]] - 1]], ""]]],
  {s, eight}];
Print["octonion (alternative and norm multiplicative): ", Count[eight, _?(alternativeQ[#] && normQ[#] &)],
  ", quasi-octonion: ", Count[eight, _?(! alternativeQ[#] &)]];
all15 = waveInfo[Range[15]];
Print["all 15 directions: delta=", all15[[1]], " dimW=", all15[[2]], " W basis support=",
  Union[Flatten[Position[#, _?(# != 0 &)] & /@ all15[[3]]] - 1]];

g = SimpleGraph[Graph[Range[15], Flatten[Table[If[Lb[[i + 1]].Lb[[j + 1]] + Lb[[j + 1]].Lb[[i + 1]] ===
        ConstantArray[0, {dim, dim}], UndirectedEdge[i, j], Nothing], {i, 1, 15}, {j, i + 1, 15}]]]];
cl = FindClique[g, Infinity, All];
Print["maximal Clifford sets of basis units (FindClique[g, Infinity, All]): ", SortBy[Sort /@ cl, {Length, Identity}]];
Print["sizes of maximal sets: ", Union[Length /@ cl], ", largest: ", Select[Sort /@ cl, Length[#] == Max[Length /@ cl] &]];

Print["=== Part 4: G2 copies (H138) with exact Sqrt[3] ==="];
Lu[u_] := Sum[u[[k + 1]] Lb[[k + 1]], {k, 0, 15}];
copyDirs[{v0_, v1_}] := Table[v0 unit[n, i] + v1 unit[n, 8 + i], {i, 1, 7}];
waveZero[dirs_] := AllTrue[Flatten[Table[Simplify[Lu[dirs[[a]]].Lu[dirs[[b]]] + Lu[dirs[[b]]].Lu[dirs[[a]]] +
       2 Boole[a == b] IdentityMatrix[dim]], {a, Length[dirs]}, {b, a, Length[dirs]}]], # === 0 &];
Scan[Print[#[[1]], " delta=0 on S: ", waveZero[copyDirs[#[[2]]]], ", with e8 (8 directions): ",
    waveZero[Append[copyDirs[#[[2]]], unit[n, 8]]]] &,
  {{"V1", {1, 0}}, {"V2", {-1/2, Sqrt[3]/2}}, {"V3", {-1/2, -Sqrt[3]/2}}}];
Print["circle U_theta (symbolic theta), delta=0: ", waveZero[copyDirs[{Cos[t], Sin[t]}]]];
