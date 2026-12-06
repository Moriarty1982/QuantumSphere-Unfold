(* k720b (Gegenprobe H489): unabhaengig von k720 gebaut (eigene Cayley-Dickson-Rekursion, kein sympy), exakt.
   Aufruf: wolframscript -file k720b_gegenprobe.wl > k720b_out.txt   (oder im Wolfram-Evaluator ausfuehren)
   Cayley-Dickson mit allen g = -1: (a,b)(c,d) = (a c - conj(d) b, d a + b conj(c)); Reihenfolge der Basis wie k719.  *)
cj[x_List] := If[Length[x] == 1, x, Join[cj[Take[x, Length[x]/2]], -Drop[x, Length[x]/2]]];
mul[x_List, y_List] := If[Length[x] == 1, x y,
  Module[{h = Length[x]/2, a, b, c, d},
   a = Take[x, h]; b = Drop[x, h]; c = Take[y, h]; d = Drop[y, h];
   Join[mul[a, c] - mul[cj[d], b], mul[d, a] + mul[b, cj[c]]]]];
fz[v_List] := First[Flatten[Position[v, _?(# =!= 0 &), {1}, Heads -> False]]];
Print["=== H489 Gegenprobe (Wolfram, exakt) ==="];
Do[
 Module[{h = n/2, ub, Lm, Rm, Le, Re, G, dirs, kern, Id, Nb, Eg, Gd, cs, x, xx, a0, b0, A, B, M, mins, Vn, w, ker, vv, other, tt, g, JR},
  ub[k_] := UnitVector[n, k];
  Lm[x_] := Transpose[Table[mul[x, ub[q]], {q, n}]];
  Rm[x_] := Transpose[Table[mul[ub[q], x], {q, n}]];
  Le = Lm[ub[h + 1]]; Re = Rm[ub[h + 1]]; Id = IdentityMatrix[n];
  JR = Inverse[Le].Re; G = Simplify[-Le.(Id/2 + JR)];
  dirs = Complement[Range[n], {1, h + 1}]; kern = {1, h + 1};
  Print["\n######## n = ", n, "  e = e_", h, " (Index ", h + 1, ") ########"];
  Print["G == -Le/2 - Re: ", G == -Le/2 - Re, "; Re.Re == -Id: ", Re.Re == -Id, "; Le.Le == -Id: ", Le.Le == -Id];
  (* K1 *)
  Print["--- K1 ---"];
  Nb = Association[];
  Do[
   Module[{Mx, ns, emb},
    Mx = (Id + s I Re)[[All, dirs]];     (* x -> x(1 + s i e) = (1 + s i R(e)) x auf den Richtungen *)
    ns = NullSpace[Mx];
    Nb[s] = Map[Function[v, Module[{z = ConstantArray[0, n]}, z[[dirs]] = v; z]], ns];
    Print["N", If[s > 0, "+", "-"], ": Dimension ", Length[Nb[s]], "; Reste x(1 ", If[s > 0, "+", "-"], " i e) = Rm[1 + s i e].x: ",
      Union[Map[Simplify[Rm[ub[1] + s I ub[h + 1]].#] &, Nb[s]]]]], {s, {1, -1}}];
  Gd = G[[dirs, dirs]];
  Print["Eigenwerte G|Richtungen (mit Vielfachheit): ", Tally[Eigenvalues[Gd]]];
  Eg = Association[];
  Do[Eg[lam] = Map[Function[v, Module[{z = ConstantArray[0, n]}, z[[dirs]] = v; z]], NullSpace[Gd - lam IdentityMatrix[Length[dirs]]]], {lam, {-I/2, I/2}}];
  Do[Print["Eigenraum G = ", lam, ": Dim ", Length[Eg[lam]]], {lam, {-I/2, I/2}}];
  Do[Print["Rang[N", If[s > 0, "+", "-"], " | Eigenraum ", lam, "] = ", MatrixRank[Join[Nb[s], Eg[lam]]], " (dim N = ", Length[Nb[s]], ", dim E = ", Length[Eg[lam]], ")"], {s, {1, -1}}, {lam, {-I/2, I/2}}];
  Print["G(1 - i e) = ", Simplify[G.(ub[1] - I ub[h + 1])], " ; G(1 + i e) = ", Simplify[G.(ub[1] + I ub[h + 1])]];
  Do[
   cs = Table[Symbol["c" <> ToString[t]], {t, Length[Nb[s]]}];
   x = cs.Nb[s]; xx = Expand[Lm[x].x];
   Print["N", If[s > 0, "+", "-"], ": allgemeines x = Summe c_t b_t, x*x = ", xx, "  (alle Null: ", AllTrue[xx, # === 0 &], ")"], {s, {1, -1}}];
  (* K2 *)
  Print["--- K2 ---"];
  a0 = Nb[1][[1]] + 2 Nb[1][[2]] - Nb[1][[3]]; b0 = 3 Nb[-1][[1]] - Nb[-1][[2]] + Nb[-1][[3]];
  x = A a0 + B b0;
  M = Lm[x][[All, kern]];
  mins = Union[Select[Flatten[Minors[M, 2]] // Expand, # =!= 0 &]];
  Print["x = A a0 + B b0: Anzahl verschiedene nichtverschwindende 2x2-Minoren von L_x|Kern-Ebene: ", Length[mins], "; ggT: ", PolynomialGCD @@ mins, "; Solve(alle Minoren = 0): ", Solve[Thread[mins == 0], {A, B}]];
  Do[
   vv = Total[Table[(Mod[t, 3] + 1) (-1)^t Nb[s][[t]], {t, Length[Nb[s]]}]];
   M = Lm[vv][[All, kern]];
   ker = NullSpace[M];
   Print["reines ", If[s > 0, "a in N+", "b in N-"], ": Rang L_x|Kern-Ebene = ", MatrixRank[M], "; Kern (x0,xe) = ", Map[#/#[[1]] &, ker]], {s, {1, -1}}];
  (* K3 *)
  Print["--- K3 ---"];
  Do[
   vv = Nb[s][[1]];
   ker = NullSpace[Lm[vv][[All, kern]]][[1]];
   w = ConstantArray[0, n]; w[[kern]] = ker; w = w/w[[1]];
   Print["Mode aus N", If[s > 0, "+", "-"], ": ruhender Kern-Vektor ", w[[kern]], "; G w - lam w mit lam = ", Simplify[(G.w)[[1]]], ": Rest ", Simplify[G.w - (G.w)[[1]] w], "; G-Eigenwert Mode ", Simplify[(G.vv)[[fz[vv]]]/vv[[fz[vv]]]],
    "; R(e)-Eigenwert Mode ", Simplify[(Re.vv)[[fz[vv]]]/vv[[fz[vv]]]], "; R(e)-Eigenwert ruhend ", Simplify[(Re.w)[[1]]/w[[1]]]], {s, {1, -1}}];
  Print["G + (1/2) R(e) auf Richtungen == 0: ", Simplify[(G + Re/2)[[dirs, dirs]]] == ConstantArray[0, {Length[dirs], Length[dirs]}], "; G + (3/2) R(e) auf Kern == 0: ", Simplify[(G + 3 Re/2)[[kern, kern]]] == {{0, 0}, {0, 0}}];
  (* K5 *)
  Print["--- K5 ---"];
  Vn = DiagonalMatrix[Join[ConstantArray[1, h], ConstantArray[I, h]]];
  Do[Print["N", If[s > 0, "+", "-"], ": dim ", Length[Nb[s]], "; Rang[N | conj N] = ", MatrixRank[Join[Nb[s], Conjugate[Nb[s]]]], "; Rang[V N | conj(V N)] = ", MatrixRank[Join[Transpose[Vn.Transpose[Nb[s]]], Conjugate[Transpose[Vn.Transpose[Nb[s]]]]]]], {s, {1, -1}}];
  Print["V(1 - i e) = ", (Vn.(ub[1] - I ub[h + 1]))[[kern]], "; V(1 + i e) = ", (Vn.(ub[1] + I ub[h + 1]))[[kern]]];
  Do[
   Module[{Mm = Rm[ub[1] + t ub[h + 1]].Vn.Transpose[Nb[s]]},
    Print["x in N", If[s > 0, "+", "-"], ", (V x)(1 ", If[t > 0, "+", "-"], " e): Rang der Abbildung = ", MatrixRank[Mm], " von ", Length[Nb[s]], "; kleinster Singulaerwert (numerisch, auf orthonormierter Basis) = ",
     Min[SingularValueList[N[Rm[ub[1] + t ub[h + 1]].Vn.Transpose[Orthogonalize[Nb[s]]]]]]]]
   , {s, {1, -1}}, {t, {1, -1}}];
  (* K6 *)
  Print["--- K6 ---"];
  g = Id/2 + JR;
  Do[
   vv = Nb[s][[1]] + 2 Nb[s][[2]] - Nb[s][[3]];
   other = ub[1] - s I ub[h + 1];
   w = ub[1] + s I ub[h + 1];
   tt = Lm[vv].other;
   Print["x in N", If[s > 0, "+", "-"], ": L_x w (w = 1 + ", s, " i e) = ", Simplify[Lm[vv].w], "; (1/2+J_R) w = ", Simplify[(g.w)[[1]]/w[[1]]], " w; t = x*(", other[[kern]], ") hat Kern-Anteil ", tt[[kern]], "; (1/2+J_R) t = ", Simplify[(g.tt)[[fz[tt]]]/tt[[fz[tt]]]], " t; Rest ", Simplify[g.tt - (g.tt)[[fz[tt]]]/tt[[fz[tt]]] tt] // Norm], {s, {1, -1}}];
  Print["Summe 2*3^-k, k>=1: ", Sum[2 3^-k, {k, 1, Infinity}]]
 ], {n, {8, 16}}];
