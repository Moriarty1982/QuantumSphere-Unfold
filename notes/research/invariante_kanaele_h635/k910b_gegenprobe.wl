(* k910b: Wolfram-Gegenprobe zu H635. Teil a exakt (2x2-Dichtematrizen), 20 feste Spuren aus Teil b (40 Stellen). *)
sx = {{0, 1}, {1, 0}}; sy = {{0, -I}, {I, 0}}; sz = {{1, 0}, {0, -1}}; id = IdentityMatrix[2];
rot[t_] := {{Cos[t], Sin[t]}, {-Sin[t], Cos[t]}};
rho[{c_, s_, y_}] := (id + c sx + s sz + y sy)/2;
bl[r_] := Table[Tr[r . m], {m, {sx, sz, sy}}];
conj[u_, r_] := u . r . Transpose[u];   (* alle u hier reell *)

(* ---- Teil a, symbolisch ---- *)
b = {bC, bS, bY};
im["J"] = Simplify[bl[conj[sx, rho[b]]]];
im["C"] = Simplify[bl[conj[sz, rho[b]]]];
im["G"] = FullSimplify[bl[conj[rot[3 th/2], rho[b]]]];
im["Psi"] = FullSimplify[bl[conj[-rot[(3/2) (2 Pi/3)], rho[b]]]];
im["H"] = Simplify[bl[(rho[b] + conj[sx, rho[b]])/2]];
im["B"] = {bC/f, bS/f, Sign[bY] Sqrt[bY^2 + (bC^2 + bS^2) (1 - 1/f^2)]};
k0 = 2/(3 (1 + bS));
dI1[n_] := FullSimplify[If[n === "B", (bC/f)^2 + (bS/f)^2 + bY^2 + (bC^2 + bS^2) (1 - 1/f^2), Total[im[n]^2]] - Total[b^2]];
dI3[n_] := Together[2/(3 (1 + im[n][[2]])) - k0];
Do[Print["Bild ", n, " = ", InputForm[im[n]]]; Print["  dI1 = ", InputForm[dI1[n]]], {n, {"J", "C", "G", "Psi", "H", "B"}}];
Do[Print["dI3 ", n, " = ", InputForm[Factor[dI3[n]]]], {n, {"J", "C", "Psi", "H", "B"}}];
s2 = bS Cos[3 th] + bC Sin[3 th];
checks = {
  im["J"] === {bC, -bS, -bY},
  im["C"] === {-bC, bS, -bY},
  FullSimplify[im["G"] - {bC Cos[3 th] - bS Sin[3 th], s2, bY}] === {0, 0, 0},
  FullSimplify[im["Psi"] - b] === {0, 0, 0},
  im["H"] === {bC, 0, 0},
  FullSimplify[k0 - 1/(3 (1 + bS)/2)] === 0,
  dI1["J"] === 0 && dI1["C"] === 0 && dI1["G"] === 0 && dI1["Psi"] === 0 && dI1["B"] === 0,
  And @@ Table[FullSimplify[Abs[im[n][[3]]] - Abs[bY], Element[bY, Reals]] === 0, {n, {"J", "C", "G", "Psi"}}],
  dI3["C"] === 0 && FullSimplify[dI3["Psi"]] === 0,
  FullSimplify[dI3["J"] - 4 bS/(3 (1 - bS^2))] === 0,
  FullSimplify[s2 - bS - 2 Sin[3 th/2] (bC Cos[3 th/2] - bS Sin[3 th/2])] === 0,
  FullSimplify[dI1["H"] + bS^2 + bY^2] === 0,
  FullSimplify[dI3["H"] - 2 bS/(3 (1 + bS))] === 0,
  FullSimplify[dI3["B"] - 2 bS (1 - 1/f)/(3 (1 + bS) (1 + bS/f))] === 0,
  (* H582: B am Frame R gibt b3 = tanh 2 eps *)
  FullSimplify[Sqrt[1 - 1/Cosh[2 e]^2] - Tanh[2 e], e > 0] === 0
};
Print["checks = ", checks];
Print["a_wolfram = ", And @@ checks];

(* ---- 20 Spuren ---- *)
prec = 40;
beta = N[5494056/10^7, prec]; al = ArcTan[beta]; ff = Cosh[2 ArcTanh[beta]];
ang = <|"alpha" -> al, "pi/12" -> Pi/12, "pi/6" -> Pi/6, "pi/4" -> Pi/4, "pi/3" -> Pi/3, "pi/2" -> Pi/2,
   "2pi/3" -> 2 Pi/3, "x_A" -> 395773407/10^10, "x_S" -> 413848167/10^10|>;
zer[v_] := Chop[v, 10^-25];
ap[l_, v_] := zer[N[Which[
    l === "J", bl[conj[sx, rho[v]]],
    l === "C", bl[conj[sz, rho[v]]],
    l === "Psi", bl[conj[-rot[Pi], rho[v]]],
    l === "H", bl[(rho[v] + conj[sx, rho[v]])/2],
    l === "B", {v[[1]]/ff, v[[2]]/ff, If[v[[3]] < 0, -1, 1] Sqrt[v[[3]]^2 + (v[[1]]^2 + v[[2]]^2) (1 - 1/ff^2)]},
    True, bl[conj[rot[3 ang[StringTake[l, {3, -2}]]/2], rho[v]]]], prec]];
psi[chi_] := Module[{p = {1, Exp[I chi]}/Sqrt[2], r}, r = Outer[Times, p, Conjugate[p]]; zer[N[Re[bl[r]], prec]]];
st = <|"R" -> psi[0], "M" -> psi[2 al], "P" -> psi[Pi/2], "T" -> psi[Pi - 2 al], "Ktr" -> N[{36, 48, 80}/100, prec]|>;
samples = {{"R", "B"}, {"M", "B"}, {"T", "H"}, {"M", "G(alpha)"}, {"R", "G(pi/12)"}, {"M", "B.H"}, {"T", "B.G(alpha).B"},
   {"R", "G(pi/6).J"}, {"M", "G(pi/3)"}, {"P", "G(x_A).B"}, {"P", "G(x_S).H"}, {"T", "J.G(pi/4).B"}, {"M", "C.G(2pi/3).Psi"},
   {"R", "B.G(x_S).B"}, {"T", "G(alpha).G(x_A).H"}, {"P", "B.J.B"}, {"M", "G(pi/2).B.C"}, {"T", "H.G(pi/12).B"},
   {"R", "G(x_A).G(x_S).G(alpha)"}, {"Ktr", "B.G(pi/4).H"}};
fm[x_] := If[PossibleZeroQ[x], "0.000000000000000", ToString[DecimalForm[N[Re[x], 17], {20, 15}]]];
Do[Module[{v = st[samples[[i, 1]]], k, tag = "S" <> IntegerString[i, 10, 2]},
   Do[v = Re[ap[l, v]], {l, StringSplit[samples[[i, 2]], "."]}];
   k = If[Abs[1 + v[[2]]] < 10^-12, "inf", fm[2/(3 (1 + v[[2]]))]];
   Print[tag, "_bC = ", fm[v[[1]]]]; Print[tag, "_bS = ", fm[v[[2]]]]; Print[tag, "_bY = ", fm[v[[3]]]]; Print[tag, "_K = ", k]], {i, 20}];
