(* k654b (H424): Gegenprobe Wolfram. K auf die sechs Woerter und (p1) symbolisch in delta, kanonischer Fall (e1,e2,e4).
   Sedenionen per Cayley-Dickson (wie k652): (a,b)(c,d) = (a c - conj(d) b, d a + b conj(c)). *)
conj[x_List] := Prepend[-Rest[x], First[x]];
mulr[x_List, y_List] := Module[{n = Length[x], h, a, b, c, d},
  If[n == 1, x*y,
   h = n/2; a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
   Join[mulr[a, c] - mulr[conj[d], b], mulr[d, a] + mulr[b, conj[c]]]]];
bas[i_] := UnitVector[16, i + 1];   (* e_i, i = 0..15 *)
u[th_, q_] := Join[Cos[th] q[[;; 8]], Sin[th] q[[;; 8]]];
Kc[x_List] := Prepend[-Rest[x], First[x]];  (* K = Konjugation = diag(1,-1^15) *)

t = {bas[1], bas[2], bas[4]};
U = Table[u[2 Pi k/3 - dl, t[[k + 1]]], {k, 0, 2}];
Upr = Kc /@ U;
wordf[Uu_, key_] := Switch[key,
  "((U0U1)U2)", mulr[mulr[Uu[[1]], Uu[[2]]], Uu[[3]]],
  "(U2(U1U0))", mulr[Uu[[3]], mulr[Uu[[2]], Uu[[1]]]],
  "((U2U1)U0)", mulr[mulr[Uu[[3]], Uu[[2]]], Uu[[1]]],
  "(U0(U1U2))", mulr[Uu[[1]], mulr[Uu[[2]], Uu[[3]]]],
  "A[U0,U1,U2]", mulr[mulr[Uu[[1]], Uu[[2]]], Uu[[3]]] - mulr[Uu[[1]], mulr[Uu[[2]], Uu[[3]]]],
  "A[U2,U1,U0]", mulr[mulr[Uu[[3]], Uu[[2]]], Uu[[1]]] - mulr[Uu[[3]], mulr[Uu[[2]], Uu[[1]]]]];
rev = <|"((U0U1)U2)" -> "(U2(U1U0))", "(U2(U1U0))" -> "((U0U1)U2)", "((U2U1)U0)" -> "(U0(U1U2))", "(U0(U1U2))" -> "((U2U1)U0)",
        "A[U0,U1,U2]" -> "A[U2,U1,U0]", "A[U2,U1,U0]" -> "A[U0,U1,U2]"|>;
n3 = mulr[mulr[t[[1]], t[[2]]], t[[3]]];
Print["n3 = ", Flatten[Position[n3, 1 | -1]] - 1, " Wert ", Select[n3, # != 0 &]];
Print["K U_k = -U_k symbolisch: ", FullSimplify[Upr + U] === {ConstantArray[0, 16], ConstantArray[0, 16], ConstantArray[0, 16]}];
Print["== K auf die sechs Woerter: K(W) gegen Wort in U' = K U mit umgekehrter Reihenfolge (Vorzeichen +) und gegen -(Wort in U) =="];
Do[
  W = wordf[U, key];
  KW = Kc[W];
  img = wordf[Upr, rev[key]];
  d1 = Simplify[KW - img]; d2 = Simplify[KW + img];
  Print[key, ": K(W) - W'(umgekehrt) = 0: ", AllTrue[d1, # === 0 &], "; K(W) + W'(umgekehrt) = 0: ", AllTrue[d2, # === 0 &]],
  {key, {"((U0U1)U2)", "(U2(U1U0))", "((U2U1)U0)", "(U0(U1U2))", "A[U0,U1,U2]", "A[U2,U1,U0]"}}];
Print["== Kernkomponenten (1, e8) von n3.W und W.n3 symbolisch in delta, Original und Bild =="];
Do[
  W = wordf[U, key]; Wp = Kc[W];
  Lw = mulr[n3, W]; Rw = mulr[W, n3]; Lp = mulr[n3, Wp]; Rp = mulr[Wp, n3];
  Print[key, " n3.W : (1,e8) = ", FullSimplify[{Lw[[1]], Lw[[9]]}], "; Rest ", FullSimplify[Norm[Delete[Lw, {{1}, {9}}]]]];
  Print[key, " W.n3 : (1,e8) = ", FullSimplify[{Rw[[1]], Rw[[9]]}]];
  Print["   Bild K(W) (mit n3 unveraendert) n3.K(W): ", FullSimplify[{Lp[[1]], Lp[[9]]}], " ; K(W).n3: ", FullSimplify[{Rp[[1]], Rp[[9]]}]],
  {key, {"((U0U1)U2)", "(U2(U1U0))", "((U2U1)U0)", "(U0(U1U2))", "A[U0,U1,U2]", "A[U2,U1,U0]"}}];
Print["== (p1) symbolisch in delta: B_G = 1/2 (xy)z + x(yz), B_KGK = (xy)z + 1/2 x(yz), absteigend (U0,U1,U2) und aufsteigend (U2,U1,U0) =="];
BB[wl_, wr_, x_, y_, z_] := wl mulr[mulr[x, y], z] + wr mulr[x, mulr[y, z]];
Do[
  {nm, wl, wr, ord} = cfg;
  V = If[ord == "abs", {U[[1]], U[[2]], U[[3]]}, {U[[3]], U[[2]], U[[1]]}];
  B = BB[wl, wr, V[[1]], V[[2]], V[[3]]];
  Lb = FullSimplify[mulr[n3, B]]; Rb = FullSimplify[mulr[B, n3]];
  zc = FullSimplify[{B . Join[n3[[;; 8]], ConstantArray[0, 8]], B . Join[ConstantArray[0, 8], n3[[;; 8]]]}];
  Print[nm, " ", ord, ": R4-Komponenten (z1,z2) = ", zc, "; |B|^2 = ", FullSimplify[B . B], "; n3.B Kern (1,e8) = ", {Lb[[1]], Lb[[9]]}, "; B.n3 Kern = ", {Rb[[1]], Rb[[9]]}];
  Print["    Kernwinkel n3.B = ", FullSimplify[ArcTan[Lb[[1]], Lb[[9]]]], " (rad); Kernwinkel B.n3 = ", FullSimplify[ArcTan[Rb[[1]], Rb[[9]]]]];
  Print["    cos^2(Kernwinkel) n3.B = ", FullSimplify[Lb[[1]]^2/(Lb[[1]]^2 + Lb[[9]]^2)], "; numerisch Kernwinkel (deg) bei dl = 15 Grad: ", N[ArcTan[Lb[[1]], Lb[[9]]]*180/Pi /. dl -> Pi/12]],
  {cfg, {{"B_G", 1/2, 1, "abs"}, {"B_G", 1/2, 1, "auf"}, {"B_KGK", 1, 1/2, "abs"}, {"B_KGK", 1, 1/2, "auf"}}}];
Print["== Treffer cos^2 = 1/2 in (0,60 deg) fuer (p1), numerisch (NSolve) =="];
Do[
  {nm, wl, wr, ord} = cfg;
  V = If[ord == "abs", {U[[1]], U[[2]], U[[3]]}, {U[[3]], U[[2]], U[[1]]}];
  B = BB[wl, wr, V[[1]], V[[2]], V[[3]]]; Lb = FullSimplify[mulr[n3, B]];
  c2 = FullSimplify[Lb[[1]]^2/(Lb[[1]]^2 + Lb[[9]]^2)];
  sol = Quiet[Check[NSolve[c2 == 1/2 && 0 < dl < Pi/3, dl, Reals], "NSolve-Fehler"]];
  Print[nm, " ", ord, ": cos^2 = ", c2, "; Loesungen dl in (0, Pi/3): ", sol],
  {cfg, {{"B_G", 1/2, 1, "abs"}, {"B_G", 1/2, 1, "auf"}, {"B_KGK", 1, 1/2, "abs"}, {"B_KGK", 1, 1/2, "auf"}}}];
Print["Ende k654b."];
