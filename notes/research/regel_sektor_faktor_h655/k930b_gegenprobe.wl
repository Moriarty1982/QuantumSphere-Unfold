(* Aufruf: wolframscript -file k930b_gegenprobe.wl > k930b_out.txt; hier ueber den Wolfram-MCP-Server gelaufen.
   k930b, Gegenprobe zu H655 (Wolfram Language, eigene Umsetzung, exakt).
   Teile: B (Lesarten auf AG(2,3) unter der Gitterwirkung aus H649), C1, C2, C3, D2.
   Cayley-Dickson rekursiv auf Listen: (a,b)(c,d) = (a c - conj(d) b, d a + b conj(c)), erste Haelfte = Bit 0 des obersten Index. *)
conj[v_] := Prepend[-Rest[v], First[v]];
cd[u_, v_] := Module[{n = Length[u], h, a, b, c, d},
  If[n == 1, Return[u v]];
  h = n/2; {a, b} = {u[[;; h]], u[[h + 1 ;;]]}; {c, d} = {v[[;; h]], v[[h + 1 ;;]]};
  Join[cd[a, c] - cd[conj[d], b], cd[d, a] + cd[b, conj[c]]]];
n = 32; ev[k_] := UnitVector[n, k + 1];
tab = Table[cd[ev[x], ev[y]], {x, 0, 31}, {y, 0, 31}];
sg[x_, y_] := tab[[x + 1, y + 1, BitXor[x, y] + 1]];
okTab = And @@ Flatten@Table[tab[[x + 1, y + 1]] == sg[x, y] ev[BitXor[x, y]], {x, 0, 31}, {y, 0, 31}];
Print["kontrolle_basisprodukte_einzeln = ", Boole[okTab]];
mul[u_, v_] := Sum[u[[x + 1]] v[[y + 1]] sg[x, y] ev[BitXor[x, y]], {x, Flatten@Position[u, _?(# != 0 &)] - 1}, {y, Flatten@Position[v, _?(# != 0 &)] - 1}];

(* B: Gitterwirkung (H649, k924): psi4 b->b-1, eps4 b->-b, psi5 a->a-1, eps5 a->-a *)
gens = {Function[{p}, {p[[1]], Mod[p[[2]] - 1, 3]}], Function[{p}, {p[[1]], Mod[-p[[2]], 3]}],
   Function[{p}, {Mod[p[[1]] - 1, 3], p[[2]]}], Function[{p}, {Mod[-p[[1]], 3], p[[2]]}]};
pts = Tuples[Range[0, 2], 2];
perm[g_] := (g /@ pts);
grp = FixedPoint[Union[#, Flatten[Table[Map[gens[[i]], w], {i, 4}, {w, #}], 1]] &, {pts}];
Print["b_ordnung_gruppe = ", Length[grp]];
kl = <|"R" -> (Mod[#[[1]], 3] &), "S" -> (Mod[#[[2]], 3] &), "D" -> (Mod[#[[2]] - #[[1]], 3] &), "A" -> (Mod[#[[1]] + #[[2]], 3] &)|>;
img[w_, p_] := w[[Position[pts, p][[1, 1]]]];
linie[Y_, c_] := Select[pts, kl[Y][#] == c &];
klBild[w_, X_] := First@Select[Keys[kl], Function[Y, AllTrue[Range[0, 2], Function[c, Length@Union[kl[Y] /@ (img[w, #] & /@ linie[X, c])] == 1]]]];
lesarten = Flatten[Table[{xr, xi, Y, c}, {xr, Keys[kl]}, {xi, Keys[kl]}, {Y, Keys[kl]}, {c, 0, 2}], 3];
lesarten = Select[lesarten, DuplicateFreeQ[#[[;; 3]]] &];
Print["b_lesarten = ", Length[lesarten]];
lb[w_, {xr_, xi_, Y_, c_}] := With[{Y2 = klBild[w, Y]}, {klBild[w, xr], klBild[w, xi], Y2, kl[Y2][img[w, First@linie[Y, c]]]}];
orbit[g_, L_] := Union[lb[#, L] & /@ g];
orbs = Union[orbit[grp, #] & /@ lesarten];
Print["b2_bahnen = ", Length[orbs], ", laengen = ", Sort[Length /@ orbs]];
paare = Select[Tuples[Keys[kl], 2], #[[1]] =!= #[[2]] &];
res = Table[Module[{alts, stab, ob, rel},
    alts = Select[lesarten, #[[;; 2]] == pq &];
    stab = Select[grp, klBild[#, pq[[1]]] == pq[[1]] && klBild[#, pq[[2]]] == pq[[2]] &];
    ob = Union[orbit[stab, #] & /@ alts];
    rel = Table[Module[{m = Association[(kl[L[[1]]][#] -> kl[L[[2]]][#]) & /@ linie[L[[3]], L[[4]]]]},
       First@Select[Tuples[{{1, -1}, Range[0, 2]}], Function[et, AllTrue[Range[0, 2], m[#] == Mod[et[[1]] # + et[[2]], 3] &]]]], {L, alts}];
    {pq, Length[stab], Sort[Length /@ ob], Length@Union[rel]}], {pq, paare}];
Do[Print["b2_paar_", StringJoin[r[[1]]], ": stab ", r[[2]], ", bahnen ", r[[3]], ", relative_elemente ", r[[4]]], {r, res}];

(* C *)
zeile0 = Range[0, 15]; spalte0 = Select[Range[0, 31], BitAnd[#, 8] == 0 &];
Print["c1_spalte0_abgeschlossen = ", Boole[SubsetQ[spalte0, Flatten@Outer[BitXor, spalte0, spalte0]]]];
iota[i_] := If[i < 8, i, i + 8];
Print["c1_isomorphismus_verletzungen = ", Count[Flatten@Table[{sg[iota[x], iota[y]] == sg[x, y], iota[BitXor[x, y]] == BitXor[iota[x], iota[y]]}, {x, 0, 15}, {y, 0, 15}], False]];
der[idx_] := Module[{m = Length[idx], pos, vars, dm, eqs},
  pos = AssociationThread[idx -> Range[m]];
  dm = Array[dd, {m, m}];
  vars = Flatten[dm];
  eqs = Flatten@Table[Module[{x = idx[[i]], y = idx[[j]], z},
      z = BitXor[x, y];
      Table[sg[x, y] dm[[pos[z], k]] - If[KeyExistsQ[pos, BitXor[idx[[k]], y]], dm[[i, pos[BitXor[idx[[k]], y]]]] sg[BitXor[idx[[k]], y], y], 0] -
         If[KeyExistsQ[pos, BitXor[idx[[k]], x]], dm[[j, pos[BitXor[idx[[k]], x]]]] sg[x, BitXor[idx[[k]], x]], 0], {k, m}]], {i, m}, {j, m}];
  Length[vars] - MatrixRank[Normal@CoefficientArrays[eqs, vars][[2]]]];
Print["c2_der_zeile0 = ", der[zeile0]];
Print["c2_der_spalte0 = ", der[spalte0]];
Print["c2_der_oktonionen = ", der[Range[0, 7]]];
cdVerl[idx_, ell_] := Module[{bas = ev /@ idx, z0 = ConstantArray[0, n], el, phi},
  el = Join[{#, z0} & /@ bas, {z0, #} & /@ bas];
  phi[{x_, y_}] := x + mul[y, ell];
  Count[Flatten[Table[Module[{x = p[[1]], y = p[[2]], z = q[[1]], w = q[[2]]},
      phi[{mul[x, z] - mul[conj[w], y], mul[w, x] + mul[y, conj[z]]}] == mul[phi[p], phi[q]]], {p, el}, {q, el}]], False]];
Print["c3_kontrolle_zeile0_ell_e16 = ", cdVerl[zeile0, ev[16]]];
kompl = Select[Range[0, 31], BitAnd[#, 8] == 8 &];
c3 = Flatten@Table[cdVerl[spalte0, s ev[k]], {k, kompl}, {s, {1, -1}}];
Print["c3_kandidaten = ", Length[c3], ", ohne_verletzung = ", Count[c3, 0], ", min = ", Min[c3], ", max = ", Max[c3]];

(* D2 *)
R8 = Transpose@Table[mul[ev[x], ev[8]], {x, 0, 31}];
Print["d2_R8_quadrat_plus_eins_max = ", Max@Abs@Flatten[R8 . R8 + IdentityMatrix[n]]];
(* D1: Haelften der Richtungen u = f_a (x) f_b *)
f = {{1, 0}, {-1/2, Sqrt[3]/2}, {-1/2, -Sqrt[3]/2}};
lab[v_] := If[Norm[v] == 0, None, SelectFirst[Range[0, 2], Simplify[Abs[v . f[[# + 1]]] == Norm[v]] &, -1]];
d1L3 = AllTrue[pts, Module[{u = Flatten@KroneckerProduct[f[[#[[1]] + 1]], f[[#[[2]] + 1]]]},
      lab[u[[{1, 2}]]] == #[[2]] && If[#[[1]] == 0, lab[u[[{3, 4}]]] === None, lab[u[[{3, 4}]]] == #[[2]]]] &];
d1L3s = AllTrue[pts, Module[{u = Flatten@KroneckerProduct[f[[#[[1]] + 1]], f[[#[[2]] + 1]]]},
      lab[u[[{1, 3}]]] == #[[1]] && If[#[[2]] == 0, lab[u[[{2, 4}]]] === None, lab[u[[{2, 4}]]] == #[[1]]]] &];
Print["d1_L3 = ", Boole[d1L3], ", d1_L3s = ", Boole[d1L3s]];
