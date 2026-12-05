(* H473 / k703b: exakte Gegenprobe in Wolfram Language. Turm A_n wie k253, (a,b)(c,d) = (ac - d* b, d a + b c* ). *)
conj[x_] := Join[{First[x]}, -Rest[x]];
mul[x_, y_] := If[Length[x] == 1, x*y, Module[{h = Length[x]/2, a, b, c, d},
   a = x[[;; h]]; b = x[[h + 1 ;;]]; c = y[[;; h]]; d = y[[h + 1 ;;]];
   Join[mul[a, c] - mul[conj[d], b], mul[d, a] + mul[b, conj[c]]]]];
Lm[u_] := Transpose[Table[mul[u, UnitVector[Length[u], j]], {j, Length[u]}]];
Rm[u_] := Transpose[Table[mul[UnitVector[Length[u], j], u], {j, Length[u]}]];
Cm[n_] := DiagonalMatrix[Join[{1}, -ConstantArray[1, n - 1]]];
res = Table[Module[{N0 = 2^n, h = 2^(n - 1), u, L, ul, Ll, Rl, Bb},
    u = UnitVector[N0, 2]; L = Lm[u]; ul = UnitVector[h, 2]; Ll = Lm[ul]; Rl = Rm[ul];
    Bb = L[[h + 1 ;;, h + 1 ;;]];
    {n, "L^2+1=0:", L.L == -IdentityMatrix[N0], "orth:", Transpose[L].L == IdentityMatrix[N0],
     "Nebenbloecke 0:", L[[;; h, h + 1 ;;]] == 0 L[[;; h, h + 1 ;;]] && L[[h + 1 ;;, ;; h]] == 0 L[[h + 1 ;;, ;; h]],
     "aBlock=L:", L[[;; h, ;; h]] == Ll, "bBlock=L:", Bb == Ll, "bBlock=R:", Bb == Rl,
     "CBC=+L:", Cm[h].Bb.Cm[h] == Ll, "CBC=-L:", Cm[h].Bb.Cm[h] == -Ll}], {n, 2, 4}];
Print /@ res;
berry[n_] := Module[{N0 = 2^n, u, L, e0, v, th, f, psi, g},
   u = UnitVector[N0, 2]; L = Lm[u]; e0 = UnitVector[N0, 1]; v = UnitVector[N0, 3];
   th = ArcCos[3/4];
   psi = Cos[th/2] e0 + Sin[th/2] (Cos[f] v + Sin[f] L.v);
   g = Integrate[Simplify[psi.L.D[psi, f]], {f, 0, 2 Pi}];
   {n, "gamma =", FullSimplify[g], "-Omega/2 =", -Pi (1 - 3/4)}];
Print[berry[2]]; Print[berry[3]];
Module[{L = Lm[UnitVector[4, 2]], p0 = Array[p, 4], v0 = Array[v, 4], w, t, ps, vs},
  ps = Cos[w t] p0 + Sin[w t]/w v0; vs = D[ps, t];
  Print["dJ/dt n=2: ", Simplify[D[vs.L.ps, t]], "; J(T: psi'->-psi') = -J: ", Simplify[(-v0).L.p0 == -(v0.L.p0)]]];
hb[z_] := -((1 + z)/2 Log2[(1 + z)/2] + (1 - z)/2 Log2[(1 - z)/2]);
Print["dH(z=0) = ", N[hb[0.844] - 1, 10]]
