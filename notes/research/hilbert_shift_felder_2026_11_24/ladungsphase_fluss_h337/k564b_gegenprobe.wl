(* k564b: Gegenprobe zu k564/k564c (Test H337), Wolfram Language, exakt und symbolisch; eigenes Produkt, eigene Fassung der Teile *)
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mul[x_, y_] := If[Length[x] == 1, x y, Module[{h = Length[x]/2, a, b, cc, d}, a = x[[;; h]]; b = x[[h + 1 ;;]]; cc = y[[;; h]]; d = y[[h + 1 ;;]];
    Join[mul[a, cc] - mul[cj[d], b], mul[d, a] + mul[b, cj[cc]]]]];
ee = IdentityMatrix[16]; id = IdentityMatrix[16];
Do[ll[a] = Transpose[Table[mul[ee[[a + 1]], ee[[k]]], {k, 16}]]; rr[a] = Transpose[Table[mul[ee[[k]], ee[[a + 1]]], {k, 16}]], {a, 1, 15}];
g = -ll[8]/2 - rr[8];
cc0 = DiagonalMatrix[Join[ConstantArray[1, 8], ConstantArray[-1, 8]]];
psi = id; Do[psi[[i + 1, i + 1]] = -1/2; psi[[i + 1, i + 9]] = -Sqrt[3]/2; psi[[i + 9, i + 1]] = Sqrt[3]/2; psi[[i + 9, i + 9]] = -1/2, {i, 1, 7}];
ss[t_] := MatrixExp[t g];
xx[m_, k_] := Simplify[MatrixPower[psi, k] . ss[m Pi/3] . cc0];
hn = {1, 8, 9, 16}; col = Complement[Range[16], hn];
vv = {{2, 7, 10, 15}, {3, 6, 11, 14}, {4, 5, 12, 13}};
wahl = {{1, 1}, {3, 0}, {3, 1}, {3, 2}, {5, 2}};
p0 = DiagonalMatrix[Table[If[MemberQ[hn, i], 1, 0], {i, 16}]];
qs0 = id/2 - I/6 ll[7] - I/3 rr[7];
ev3 = Select[Eigensystem[qs0[[2 ;; 7, 2 ;; 7]]] // Transpose, #[[1]] == 2/3 &][[All, 2]];
v3 = Table[PadRight[PadLeft[v, 7], 16], {v, ev3}]; v3 = Join[v3, (psi . #) & /@ v3, (psi . psi . #) & /@ v3];
onb = Orthogonalize[v3, Conjugate[#1] . #2 &]; p3 = Simplify[Total[Outer[Times, #, Conjugate[#]] & /@ onb]];
qs = Simplify[p0 . (id/2 - I/2 ll[8]) . p0 + 2/3 p3 + 1/3 (id - p0 - p3)];
jcv[ix_] := Simplify[6 (qs[[ix, ix]] - IdentityMatrix[4]/2)/I];
Print["=== Teil A ==="];
Print["G = 1/2 L(e8) auf dem farbigen Block: ", g[[All, col]] == ll[8][[All, col]]/2, "; psi = S(-4 Pi/3) dort: ", Simplify[ss[-4 Pi/3][[All, col]]] == psi[[All, col]]];
Do[Module[{ix = vv[[c]], jc, gv, sig}, jc = jcv[ix]; gv = g[[ix, ix]]; sig = Simplify[-2 gv . jc];
   Print["  V", c, ": [G, Jc] = 0: ", Simplify[gv . jc - jc . gv] == ConstantArray[0, {4, 4}], "; sigma^2 = 1: ", Simplify[sig . sig] == IdentityMatrix[4], "; Spur sigma = ", Tr[sig],
    "; G = 1/2 sigma Jc: ", Simplify[gv - sig . jc/2] == ConstantArray[0, {4, 4}],
    "; X sigma X^-1 = -sigma fuer alle fuenf Tausche: ", And @@ Table[Module[{x = (xx @@ w)[[ix, ix]]}, Simplify[x . sig . Transpose[x] + sig] == ConstantArray[0, {4, 4}]], {w, wahl}]]], {c, 3}];
Print["=== Teil B und Nachtrag: a tauschfest, b = Exp[chi Jc] S(t) a, symbolisch in p, chi, t ==="];
Do[Module[{x = xx @@ w, ix = vv[[c]], ns, a4, jc, b4, a, b, pr, st},
   ns = Orthogonalize[NullSpace[Simplify[x[[ix, ix]] - IdentityMatrix[4]]]];
   jc = jcv[ix]; st = Simplify[ss[t][[ix, ix]]];
   a4 = Cos[p] ns[[1]] + Sin[p] ns[[2]];
   b4 = (Cos[chi] IdentityMatrix[4] + Sin[chi] jc) . st . a4;
   a = ConstantArray[0, 16]; b = a; a[[ix]] = a4; b[[ix]] = b4;
   pr = FullSimplify[mul[a, b]];
   Print[OutputForm[StringJoin["  X", ToString[w], ", V", ToString[c], ": farbig null: ", ToString[pr[[col]] == ConstantArray[0, 12]], "; Re = ", ToString[pr[[1]], InputForm], "; e8 = ", ToString[pr[[9]], InputForm],
      "; |Richtung|^2 = ", ToString[FullSimplify[pr[[8]]^2 + pr[[16]]^2], InputForm], "; bei chi = 0: Richtung = ", ToString[FullSimplify[{pr[[8]], pr[[16]]} /. chi -> 0], InputForm]]]]],
  {w, wahl}, {c, 3}];
Print[OutputForm["  => K_q = 1/3 + Tan[chi]^2/(6 Cos[t/2]^2); laengs des Flusses allein (chi = 0): K_q = 1/3"]];
Print["=== Teil C (Auswahl): b = M a, a tauschfest unter X{3,0} in V1 ==="];
Module[{x = xx[3, 0], ix = vv[[1]], ns, a, kq},
  ns = Orthogonalize[NullSpace[Simplify[x[[ix, ix]] - IdentityMatrix[4]]]];
  a = ConstantArray[0, 16]; a[[ix]] = Cos[p] ns[[1]] + Sin[p] ns[[2]];
  kq[m_] := Module[{pr = FullSimplify[mul[a, m . a]]}, If[pr[[1]] === 0, "unendlich", FullSimplify[1/3 + (pr[[8]]^2 + pr[[16]]^2)/(6 pr[[1]]^2)]]];
  Print[OutputForm[ToString[Table[m[[1]] -> kq[m[[2]]], {m, {{"psi", psi}, {"psi^2", psi . psi}, {"S(Pi/3)", ss[Pi/3]}, {"S(Pi)", ss[Pi]}, {"X{3,1}", xx[3, 1]}, {"X{1,1}", xx[1, 1]}, {"L(e8)", ll[8]}, {"R(e7)", rr[7]}}}], InputForm]]]];
