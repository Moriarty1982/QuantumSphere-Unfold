(* k648b (H418): exakte Gegenprobe zu T1 und L(n3)/R(n3) an einem (N)- und einem (G)-Fall; Wolfram Language *)
conj[x_] := Prepend[-Rest[x], First[x]];
mulRek[x_, y_] := Module[{n = Length[x], h, a, b, c, d},
  If[n == 1, Return[x*y]]; h = n/2;
  a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
  Join[mulRek[a, c] - mulRek[conj[d], b], mulRek[d, a] + mulRek[b, conj[c]]]];
eb[i_] := UnitVector[16, i + 1];
u[th_, q_] := Join[Cos[th] q[[;; 8]], Sin[th] q[[;; 8]]];
fld[del_, t_] := Table[u[2 Pi k/3 - del, t[[k + 1]]], {k, 0, 2}];
tN = {eb[1], eb[2], eb[4]};
p12 = mulRek[eb[1], eb[2]];
tG = {eb[1], eb[2], p12};
Do[
 {lab, t} = pr;
 w = mulRek[mulRek[t[[1]], t[[2]]], t[[3]]];
 Print[lab, ": w = (n0 n1) n2 = ", w];
 Print[lab, ": Real/Imag/Norm: ", w[[1]], " / ", Norm[w[[2 ;; 8]]], " / ", Norm[w]];
 Print[lab, ": <w,n_k> = ", Table[w . t[[k]], {k, 3}], "; <w, n_a n_b> = ", Table[w . mulRek[t[[a]], t[[b]]], {a, 3}, {b, a + 1, 3}] // Flatten];
 Print[lab, ": Assoziator = ", mulRek[mulRek[t[[1]], t[[2]]], t[[3]]] - mulRek[t[[1]], mulRek[t[[2]], t[[3]]]]];
 If[lab == "N",
  n3 = w;
  F = fld[del, t];
  Do[
   LL = mulRek[n3, F[[k]]]; RR = mulRek[F[[k]], n3];
   expL = u[-(2 Pi (k - 1)/3 - del), mulRek[n3, t[[k]]]];
   expR = u[-(2 Pi (k - 1)/3 - del), mulRek[t[[k]], n3]];
   Print["N: k=", k - 1, " L(n3)U_k - u(-theta_k, n3 n_k) = ", Simplify[LL - expL], "; R(n3)U_k - u(-theta_k, n_k n3) = ", Simplify[RR - expR],
     "; Richtung n3 n_k = ", mulRek[n3, t[[k]]] // Flatten // Position[#, x_ /; x != 0] & // Flatten],
   {k, 3}],
  (* G: w = +-1; Komplement-Richtung m = e4 *)
  F = fld[del, t]; m = eb[4];
  Do[
   LL = mulRek[m, F[[k]]]; expL = u[-(2 Pi (k - 1)/3 - del), mulRek[m, t[[k]]]];
   RR = mulRek[F[[k]], m]; expR = u[-(2 Pi (k - 1)/3 - del), mulRek[t[[k]], m]];
   Print["G: k=", k - 1, " w*U_k - (w)U_k = ", Simplify[mulRek[w, F[[k]]] - w[[1]] F[[k]]], "; L(e4)U_k - u(-theta_k, e4 n_k) = ", Simplify[LL - expL], "; R(e4)U_k - u(-theta_k, n_k e4) = ", Simplify[RR - expR],
     "; Richtung e4 n_k an Position ", Flatten[Position[mulRek[m, t[[k]]], x_ /; x != 0]]],
   {k, 3}]],
 {pr, {{"N", tN}, {"G", tG}}}];
Print["Ende k648b."]
