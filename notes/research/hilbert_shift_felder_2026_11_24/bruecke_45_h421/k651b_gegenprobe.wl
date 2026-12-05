(* k651b (H421): Wolfram-Gegenprobe, kanonischer (N)-Fall e1,e2,e4. Symbolisch in delta.
   Cayley-Dickson-Produkt wie k650 (mul_rek), Indizes 1..16 = e0..e15. *)
cj[x_] := Prepend[-Rest[x], First[x]];
mul[x_, y_] := If[Length[x] == 1, x*y,
  Module[{h = Length[x]/2, a, b, c, d},
   a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
   Join[mul[a, c] - mul[cj[d], b], mul[d, a] + mul[b, cj[c]]]]];
e[i_] := UnitVector[16, i + 1];
u[th_, q_] := Join[Cos[th] q[[;; 8]], Sin[th] q[[;; 8]]];
n = {e[1], e[2], e[4]};
U = Table[u[2 Pi k/3 - d, n[[k + 1]]], {k, 0, 2}];
n3 = mul[mul[n[[1]], n[[2]]], n[[3]]];
Print["n3 = (e1 e2) e4 = e", Position[n3, 1][[1, 1]] - 1, " (Vorzeichen +1: ", MemberQ[n3, 1], ")"];
z[w_] := w[[8]] + I w[[16]];   (* R4-Projektion: b1=(n3,0)=e7, b2=(0,n3)=e15 *)
Wl = mul[mul[U[[1]], U[[2]]], U[[3]]];
Wr = mul[U[[1]], mul[U[[2]], U[[3]]]];
A = Wl - Wr;
restR4[w_] := Simplify[w - w[[8]] UnitVector[16, 8] - w[[16]] UnitVector[16, 16]];
Print["R1 = (U0U1)U2: z = ", FullSimplify[ExpToTrig[z[Wl]]]];
Print["R1: z - Exp[I(240 Grad - d)] = ", FullSimplify[z[Wl] - Exp[I (4 Pi/3) - I d]]];
Print["R1: Rest ausserhalb R4 = ", FullSimplify[restR4[Wl]]];
Print["R1: |z|^2 = ", FullSimplify[ComplexExpand[Abs[z[Wl]]^2], d \[Element] Reals]];
Print["R2 = A[U0,U1,U2]: z = ", FullSimplify[ExpToTrig[z[A]]]];
Print["R2: z - Exp[I(300 Grad - d)] = ", FullSimplify[z[A] - Exp[I (5 Pi/3) - I d]]];
Print["R2: Rest ausserhalb R4 = ", FullSimplify[restR4[A]]];
Print["R2: |z|^2 = ", FullSimplify[ComplexExpand[Abs[z[A]]^2], d \[Element] Reals]];
Print["Geradenphase R1 bei d = 15, 30 Grad: ", Table[Mod[N[Arg[z[Wl]] /. d -> x Degree]/Degree, 180], {x, {15, 30}}]];
Print["Geradenphase R2 bei d = 15, 30 Grad: ", Table[Mod[N[Arg[z[A]] /. d -> x Degree]/Degree, 180], {x, {15, 30}}]];
(* tau = psi g *)
o8[a_, b_] := mul[Join[a, ConstantArray[0, 8]], Join[b, ConstantArray[0, 8]]][[;; 8]];
frame[n0_, n1_, m_] := Module[{q = o8[n0, n1]},
  {UnitVector[8, 1], n0, n1, q, m, o8[n0, m], o8[n1, m], o8[q, m]}];
nn = Map[#[[;; 8]] &, n];
g8 = Transpose[frame[nn[[2]], nn[[3]], nn[[1]]]] . frame[nn[[1]], nn[[2]], nn[[3]]];
g = ArrayFlatten[{{g8, 0}, {0, g8}}];
rotM = IdentityMatrix[16];
Do[rotM[[i, i]] = Cos[2 Pi/3]; rotM[[i + 8, i + 8]] = Cos[2 Pi/3];
   rotM[[i + 8, i]] = Sin[2 Pi/3]; rotM[[i, i + 8]] = -Sin[2 Pi/3], {i, 2, 8}];
tau = rotM . g;
Print["g^3 = 1: ", MatrixPower[g, 3] == IdentityMatrix[16], "; tau^3 = 1: ", Simplify[MatrixPower[tau, 3] == IdentityMatrix[16]]];
Print["tau U_k = U_(k+1): ", Simplify[{tau . U[[1]] == U[[2]], tau . U[[2]] == U[[3]], tau . U[[3]] == U[[1]]}]];
(* Automorphismus-Kontrolle symbolisch an Basisvektoren *)
autDef = Max[Flatten[Table[Abs[Simplify[tau . mul[e[i], e[j]] - mul[tau . e[i], tau . e[j]]]], {i, 0, 15}, {j, 0, 15}]]];
Print["Automorphismus-Defekt tau (alle 256 Basisprodukte): ", autDef];
Print["tau((U0U1)U2) = (U1U2)U0: ", Simplify[tau . Wl == mul[mul[U[[2]], U[[3]]], U[[1]]]]];
b1 = UnitVector[16, 8]; b2 = UnitVector[16, 16];
M2 = {{b1 . tau . b1, b1 . tau . b2}, {b2 . tau . b1, b2 . tau . b2}};
Print["tau auf R4 (Zeile=Komponente b1,b2; Spalte=Bild von b1,b2): ", M2];
Print["Rest tau b_i ausserhalb R4: ", {Simplify[tau . b1 - M2[[1, 1]] b1 - M2[[2, 1]] b2], Simplify[tau . b2 - M2[[1, 2]] b1 - M2[[2, 2]] b2]} // Flatten // Union];
Print["Drehwinkel von tau auf R4 (Grad): ", Simplify[ArcTan[M2[[1, 1]], M2[[2, 1]]]/Degree]];
Print["Bahnsumme R1 + tau R1 + tau^2 R1 (z): ", FullSimplify[z[Wl + tau . Wl + tau . tau . Wl]]];
Print["Bahnsumme A + tau A + tau^2 A (z): ", FullSimplify[z[A + tau . A + tau . tau . A]]];
Print["Phase a von tau^m R1 (Grad, m=0,1,2): ", Table[Mod[N[Arg[z[MatrixPower[tau, m] . Wl] /. d -> 0]]/Degree, 360], {m, 0, 2}]];
