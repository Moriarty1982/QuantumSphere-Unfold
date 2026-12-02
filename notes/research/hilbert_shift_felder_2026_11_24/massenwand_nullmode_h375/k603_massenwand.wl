(* H375 / k603, Hauptrechnung in Wolfram Language: Massenwand (Jackiw-Rebbi) in der H270-Gleichung laengs e8. *)
ClearAll["Global`*"];
say[l_, v_] := Print[l, " = ", ToString[v, InputForm]];
say["WL", $Version];
conj[x_] := Prepend[-Rest[x], First[x]];
cd[x_, y_] := If[Length[x] == 1, x y,
   Module[{h = Length[x]/2, a, b, c, d},
    {a, b} = {x[[;; h]], x[[h + 1 ;;]]}; {c, d} = {y[[;; h]], y[[h + 1 ;;]]};
    Join[cd[a, c] - cd[conj[d], b], cd[d, a] + cd[b, conj[c]]]]];
e[i_] := UnitVector[16, i + 1];
L[i_] := L[i] = Transpose[Table[cd[e[i], e[j]], {j, 0, 15}]];
R[i_] := R[i] = Transpose[Table[cd[e[j], e[i]], {j, 0, 15}]];
id = IdentityMatrix[16];
cc = DiagonalMatrix[Table[Boole[MemberQ[{0, 8}, i]], {i, 0, 15}]]; aa = id - cc;
J = -L[8].R[8]; G = -1/2 L[8] - R[8];
say["Kontrolle: J = +1 auf Kern, -1 auf Richtungen", {cc.J == cc, aa.J == -aa}];
kI = {1, 9}; aI = Complement[Range[16], kI];
cands = {{"1", id}, {"L(e8)", L[8]}, {"R(e8)", R[8]}, {"J", J}, {"G", G}};
(* A *)
Do[Module[{gm = L[8].c[[2]]},
   say["A: M = " <> c[[1]] <> ": Eigenwerte von Gamma8 M auf Kern / auf Richtungen (Bloecke; gueltig wenn vertauscht)",
    {Union[Eigenvalues[gm[[kI, kI]]]], Union[Eigenvalues[gm[[aI, aI]]]]}];
   say["A: M = " <> c[[1]] <> ": Gamma8 M vertauscht mit C?", gm.cc == cc.gm]], {c, cands}];
say["A: Gamma8 G = 1/2 + J", L[8].G == id/2 + J];
(* B: Kink m = mu tanh x, Antikink m = -mu tanh x; psi = cosh(x)^(s mu lam) v *)
Do[Module[{gm = L[8].c[[2]], es, cnt},
   es = Eigensystem[gm];
   cnt = Table[Module[{lam = es[[1, i]], v = es[[2, i]], ok, inC},
       ok = Element[lam, Reals];
       inC = Norm[aa.v] == 0;
       {lam, ok, If[ok, sg lam < 0, False], inC}], {sg, {1, -1}}, {i, 16}];
   say["A/B: M = " <> c[[1]] <> ": normierbare Nullmoden {Kink (mu>0), Antikink}: Anzahl, davon im Kern",
    Table[{Count[cnt[[s]], {_, True, True, _}], Count[cnt[[s]], {_, True, True, True}]}, {s, 2}]]], {c, cands}];
(* symbolische Loesungskontrolle fuer G: psi = Cosh[x]^(mu lam) v *)
Module[{es = Eigensystem[L[8].G], ok},
  ok = Table[Module[{lam = es[[1, i]], v = es[[2, i]], psi},
     psi = Cosh[x]^(mu lam) v;
     Simplify[L[8].D[psi, x] + mu Tanh[x] G.psi] == ConstantArray[0, 16]], {i, 16}];
  say["B: psi = cosh(x)^(mu lam) v loest Gamma8 psi' + mu tanh(x) G psi = 0 fuer alle 16 Eigenvektoren", AllTrue[ok, TrueQ]]];
(* Profilunabhaengigkeit: m = mu Erf[x]; psi = exp(lam mu Int Erf) normierbar? *)
Module[{mu = 1, intErf, nrm},
  intErf[x_] := x Erf[x] + (Exp[-x^2] - 1)/Sqrt[Pi];
  nrm[lam_] := NIntegrate[Exp[2 lam mu intErf[x]], {x, -Infinity, Infinity}];
  say["B: Profil mu Erf(x), mu = 1: Normquadrat fuer lam = 3/2 (Kern), -1/2 (Richtungen)", {Quiet[Check[nrm[3/2], "divergent"]], nrm[-1/2]}]];
(* C *)
say["C: Abklingraten fuer G: Kern 3/2, Richtungen 1/2; Verhaeltnis, eta = (1/2) ln(Verhaeltnis), = (1/2) ln 3?",
  {3/2/(1/2), Log[3]/2, N[Log[3]/2, 12]}];
say["C: C Gamma_a C = 0 fuer alle a = 1..7 (Quer-Gamma mischen den Kern nur in die Richtungen)", AllTrue[Table[cc.L[a].cc == 0 cc, {a, 1, 7}], TrueQ]];
say["C: Quer-Gamma_a vertauscht mit Gamma8 G (also mit 1/2 + J)? (a = 1..7)", Table[L[a].(L[8].G) == (L[8].G).L[a], {a, 1, 7}]];
say["C: Quer-Gamma_a antivertauscht mit J? (a = 1..7)", Table[L[a].J == -J.L[a], {a, 1, 7}]];
