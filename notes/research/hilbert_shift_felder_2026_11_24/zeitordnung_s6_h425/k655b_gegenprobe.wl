(* k655b (H425) Gegenprobe: Umlaufsinn je sign(c) und Kernwinkel des T2-Worts, symbolisch in delta, kanonischer Fall (e1,e2,e4). Ohne Urteil. *)
conj[x_] := Module[{y = -x}, y[[1]] = x[[1]]; y];
mulr[x_, y_] := Module[{n = Length[x], h, a, b, c, d},
  If[n == 1, Return[x*y]];
  h = n/2; a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
  Join[mulr[a, c] - mulr[conj[d], b], mulr[d, a] + mulr[b, conj[c]]]];
bas[i_] := UnitVector[16, i + 1];
E8 = bas[8];
Lm = Transpose[Table[mulr[E8, bas[i]], {i, 0, 15}]]; Rm = Transpose[Table[mulr[bas[i], E8], {i, 0, 15}]];
Gm = -Lm/2 - Rm;
u[th_, q_] := Join[Cos[th] q[[;; 8]], Sin[th] q[[;; 8]]];
d = Symbol["delta"];
n = {bas[1], bas[2], bas[4]};
U = Table[u[2 Pi k/3 - d, n[[k + 1]]], {k, 0, 2}];
(* Ablesung der Phase: theta = ArcTan[x . (0,q), x . (q,0)] *)
b1[q_] := Join[q[[;; 8]], ConstantArray[0, 8]]; b2[q_] := Join[ConstantArray[0, 8], q[[;; 8]]];
Print["Kontrolle G^2-Spektrum: ", Union[Eigenvalues[-Gm . Gm]]];
Do[
 Print["sign(c) = ", sc];
 (* d/dt (exp(t c G) U_k) bei t=0 projiziert auf Phasenrichtung: dtheta/dt = (b1 . cGU * (-sin) + ...) *)
 Do[
  Module[{x = U[[k + 1]], q = n[[k + 1]], dx, th = 2 Pi k/3 - d, dth},
   dx = sc Gm . x;
   (* x = cos th b1 + sin th b2; dx = dth(-sin th b1 + cos th b2) *)
   dth = Simplify[dx . b2[q] Cos[th] - dx . b1[q] Sin[th]];
   Print["  Feld U", k, ": dtheta/dt = ", dth, "  (Rest ausserhalb Span: ", Simplify[Norm[dx - (dx . b1[q]) b1[q] - (dx . b2[q]) b2[q]]], ")"]], {k, 0, 2}];
 (* Eigenwert bzgl. I = sc R(e8): cG U = lam I U *)
 Print["  cG U_0 + (1/2) I U_0 = ", Simplify[sc Gm . U[[1]] + (1/2) sc Rm . U[[1]]], "  (I = sign(c) R(e8); lam = -1/2 = -H)"];
 (* Umlaufsinn: Ankunft am Bezugswinkel 0: t_k = (0 - theta_k)/omega mod Periode, omega = -sc/2, delta = 15 Grad *)
 Module[{dl = Pi/12, om = -sc/2, th, tk, ord},
  th = Table[2 Pi k/3 - dl, {k, 0, 2}];
  tk = Table[Mod[(0 - th[[k + 1]])/om, 2 Pi/Abs[om]], {k, 0, 2}];
  ord = Ordering[N[tk]] - 1;
  Print["  Ankunftsreihenfolge am Bezugswinkel 0 (delta = Pi/12): ", ord, " ; zyklisch ab U0: ", RotateLeft[ord, First[Flatten[Position[ord, 0]]] - 1]]];
 (* T2-Wort: c>0: ((U0 U1) U2), c<0: ((U0 U2) U1); Kern von n3.W *)
 Module[{ord = If[sc > 0, {0, 1, 2}, {0, 2, 1}], W, n3, v, x1, x8},
  W = mulr[mulr[U[[ord[[1]] + 1]], U[[ord[[2]] + 1]]], U[[ord[[3]] + 1]]];
  n3 = mulr[mulr[n[[1]], n[[2]]], n[[3]]];
  v = FullSimplify[mulr[n3, W]];
  x1 = v[[1]]; x8 = v[[9]];
  Print["  Wort ((U", ord[[1]], "U", ord[[2]], ")U", ord[[3]], "): Kern (x1, x8) von n3.W = ", {x1, x8}, "; Rest ausserhalb Kern: ", Simplify[Norm[Delete[v, {{1}, {9}}]]]];
  Print["  Kern bei delta=Pi/12: ", Simplify[{x1, x8} /. d -> Pi/12], " ; cos^2 psi = ", Simplify[(x1^2/(x1^2 + x8^2)) /. d -> Pi/12], "; allgemein cos^2 psi = ", FullSimplify[x1^2/(x1^2 + x8^2)]];
  Print["  Loesungen cos^2 psi = 1/2 in delta in (0,Pi/3): ", Quiet[Reduce[Simplify[x1^2 == x8^2] && 0 < d < Pi/3, d, Reals]]]]
 , {sc, {1, -1}}];
Print["Ende k655b."]
