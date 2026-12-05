(* k685b (H455): exakte Gegenprobe in Wolfram Language (kanonisch (e1,e2,e4), delta0 = Pi/12; Teil B0 beim ersten Lauf mit Fehler im Select (Slot), Teil B0 danach allein neu ausgefuehrt; beide Laeufe unter 60 s). Prueft exakt: C-Spiegel (T_a) und J_B (T_d) auf den 12 Konfigurationen, t-Erhaltung, L_j auf psi (T_c), Variante Ca (Brannen-Versatz, S8). Nicht in Wolfram: Lage a(phi), s_b, Pruefgleichung bei x = phi (nur Python). Keine LeviCivita. *)

pr[s___] := Print[StringJoin[If[StringQ[#], #, ToString[#, InputForm]] & /@ {s}]];
cj[x_] := Join[{x[[1]]}, -Rest[x]];
mulg[x_, y_] := If[Length[x] == 1, x*y, Module[{h = Length[x]/2, a, b, c, d}, a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
   Join[mulg[a, c] - mulg[cj[d], b], mulg[d, a] + mulg[b, cj[c]]]]];
TT = Table[mulg[UnitVector[16, i], UnitVector[16, j]], {i, 16}, {j, 16}];
p[x_, y_] := y . (x . TT);
ee[i_] := UnitVector[16, i + 1];
uu[al_, q_] := Join[Cos[al] q[[;; 8]], Sin[al] q[[;; 8]]];
rot[d_] := Module[{M = IdentityMatrix[16]}, Do[M[[i + 1, i + 1]] = Cos[d]; M[[i + 9, i + 9]] = Cos[d]; M[[i + 9, i + 1]] = Sin[d]; M[[i + 1, i + 9]] = -Sin[d], {i, 1, 7}]; M];
imat = rot[Pi/2] - DiagonalMatrix[Table[If[MemberQ[{0, 8}, i], 1, 0], {i, 0, 15}]];
tN = {ee[1], ee[2], ee[4]};
pos[order_, c_] := If[order == "g", c, Mod[-c, 3]];
fieldsP[d_, order_, j_] := Table[uu[2 Pi (pos[order, c] + j)/3 - d, tN[[c + 1]]], {c, 0, 2}];
npr = Table[p[tN[[Mod[k + 1, 3] + 1]], tN[[Mod[k + 2, 3] + 1]]], {k, 0, 2}];
Kc[W_] := Table[(p[W[[Mod[k + 1, 3] + 1]], W[[Mod[k + 2, 3] + 1]]] - p[W[[Mod[k + 2, 3] + 1]], W[[Mod[k + 1, 3] + 1]]])/2, {k, 0, 2}];
ph[Kk_, n_] := ArcTan[Kk[[;; 8]] . n[[;; 8]], Kk[[9 ;;]] . n[[;; 8]]];
(* ---- Ende Vorspann *)
cfgs = Flatten[Table[{s, o, j}, {s, {1, -1}}, {o, {"g", "g^-1"}}, {j, 0, 2}], 2];
te[o_, j_] := If[o == "g", {Mod[-j, 3], 1}, {Mod[j, 3], -1}];
cmat = DiagonalMatrix[Join[ConstantArray[1, 8], ConstantArray[-1, 8]]];
l8 = Transpose[Table[p[ee[8], UnitVector[16, i]], {i, 16}]];
JB = l8 . cmat;
W[c_] := fieldsP[c[[1]] Pi/12, c[[2]], c[[3]]];
pr["=== k685b: exakte Gegenprobe H455 (kanonisch (e1,e2,e4), delta0 = Pi/12) ==="];
pr["B1  J_B = L8.C: J_B^2 = 1: ", Simplify[JB . JB == IdentityMatrix[16]], "; J_B e0 = e8: ", JB[[All, 1]] == UnitVector[16, 9], "; J_B e8 = e0: ", JB[[All, 9]] == UnitVector[16, 1]];
pr["    J_B u(th, q) = u(-th - Pi/2, q) symbolisch fuer q = e1, e2, e4: ", And @@ Table[Simplify[TrigReduce[JB . uu[th, q] - uu[-th - Pi/2, q]]] == ConstantArray[0, 16], {q, tN}]];
pr["    C u(th, q) = u(-th, q): ", And @@ Table[Simplify[cmat . uu[th, q] - uu[-th, q]] == ConstantArray[0, 16], {q, tN}]];
img[M_] := Table[Module[{TW = M . # & /@ W[c], hit = {}}, Do[If[And @@ Table[Simplify[TrigReduce[TW[[m]] - W[c2][[m]]]] == ConstantArray[0, 16], {m, 3}], AppendTo[hit, c2]], {c2, cfgs}]; {c, hit}], {c, cfgs}];
pr["A1  T_a (C): Bild der 12 Konfigurationen exakt (Quelle -> Ziel, t, eps):"];
ia = img[cmat]; Do[pr["    ", r[[1]], " ", te @@ r[[1, 2 ;;]], " -> ", r[[2]], " ", If[r[[2]] === {}, "", te @@ r[[2, 1, 2 ;;]]]], {r, ia}];
pr["    jedes Bild genau eine Konfiguration: ", And @@ (Length[#[[2]]] == 1 & /@ ia), "; t erhalten: ", And @@ ((te @@ #[[1, 2 ;;]])[[1]] == (te @@ #[[2, 1, 2 ;;]])[[1]] & /@ ia), "; eps gekehrt: ", And @@ ((te @@ #[[1, 2 ;;]])[[2]] == -(te @@ #[[2, 1, 2 ;;]])[[2]] & /@ ia)];
pr["A4  T_d (J_B): Bild der 12 Konfigurationen exakt:"];
id = img[JB]; Do[pr["    ", r[[1]], " ", te @@ r[[1, 2 ;;]], " -> ", r[[2]], " ", If[r[[2]] === {}, "kein Bild in der Familie", te @@ r[[2, 1, 2 ;;]]]], {r, id}];
pr["    Quellen mit Bild: ", Count[id, _?(#[[2]] =!= {} &)], " von 12, alle mit s = -1: ", And @@ (#[[1, 1]] == -1 & /@ Select[id, #[[2]] =!= {} &]), "; Quellen s = +1 ohne Bild: ", And @@ (#[[2]] === {} & /@ Select[id, #[[1, 1]] == 1 &])];
pr["A3  T_c: L_j auf psi = c_Im + c_Re j (i = {{0,-1},{1,0}}, j = diag(1,-1), k = j i), c = a + b i, symbolisch:"];
Block[{iq = {{0, -1}, {1, 0}}, jq = {{1, 0}, {0, -1}}, id2 = IdentityMatrix[2], a1, b1, a2, b2, Q, kq, co},
  kq = jq . iq; co[M_, B_] := Simplify[Tr[Transpose[B] . M]/2];
  Q = jq . ((a1 id2 + b1 iq) + (a2 id2 + b2 iq) . jq);
  pr["    L_j psi = c' + c'' j mit c' = ", co[Q, id2] + I co[Q, iq], ", c'' = ", co[Q, jq] - I co[Q, kq], "  (erwartet: conj c_Re = a2 - I b2, conj c_Im = a1 - I b1)"];
  pr["    erfuellt: ", Simplify[co[Q, id2] + I co[Q, iq] == a2 - I b2 && co[Q, jq] - I co[Q, kq] == a1 - I b1]]];
pr["B0  Variante Ca exakt: Zweig +, c_F = 2: x = theta_2; theta_k = 30 + 120 (k + j) Grad (Reihenfolge g, s = +1):"];
wr[a_] := Mod[a + 180, 360] - 180;
Do[Module[{th = Table[30 + 120 (k + j), {k, 0, 2}], x, amp, bk},
  x = th[[3]]; amp = 1 + Sqrt[2] Cos[th Degree];
  bk = Table[Module[{kk = k}, First@Select[{0, 1, 2}, Abs[N[1 + Sqrt[2] Cos[(x + 120 #) Degree] - amp[[kk + 1]], 30]] < 10^-20 &]], {k, 0, 2}];
  pr["    j = ", j, ": t = ", Mod[-j, 3], ", x = ", wr[x], " Grad, Brannen-Index b_k = ", bk, ", Versatz b_k - k = ", Mod[bk - {0, 1, 2}, 3], "; S8-Im (Vorz. x = -1): ", Sign[wr[x]] == -1, "; S8-R (Vorz. x = Vorz. theta_0): ", Sign[wr[x]] == Sign[wr[th[[1]]]]]], {j, 0, 2}];
pr["Ende k685b."];
