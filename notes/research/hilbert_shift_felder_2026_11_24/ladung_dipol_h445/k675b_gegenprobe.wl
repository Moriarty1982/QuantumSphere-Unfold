(* k675b (H445) Gegenprobe in Wolfram Language. Bloecke 1-3 einzeln im Evaluator (stateless Kernel, jeder Block wiederholt die Basisdefinitionen).
   Ausgabe: k675b_out.txt (NICHT wortgetreu kopiert, sondern aus den Evaluator-Rueckgaben uebertragen; siehe Kopf dort). *)

(* ===== Block 1: T1 Kommutatoren, Dirac, Gordon (m=12, p1=(0,3,4), E1=13, p2=(1,4,8), E2=15), M/P-Ablesung ===== *)
X = PauliMatrix[1]; Y = PauliMatrix[2]; Z = PauliMatrix[3]; I2 = IdentityMatrix[2]; kr = KroneckerProduct;
g0 = kr[X, I2]; gi = Table[kr[I Y, PauliMatrix[i]], {i, 3}]; gam = Prepend[gi, g0];
sm[m_, n_] := I/2 (gam[[m + 1]].gam[[n + 1]] - gam[[n + 1]].gam[[m + 1]]);
eta = {1, -1, -1, -1};
Hh = mm kr[X, I2];
Print["[1,H]=", Simplify[IdentityMatrix[4].Hh - Hh] == ConstantArray[0, {4, 4}]];
Print["[X(x)s_l,H]=0: ", And @@ Table[Simplify[kr[X, PauliMatrix[l]].Hh - Hh.kr[X, PauliMatrix[l]]] == ConstantArray[0, {4, 4}], {l, 3}]];
Print["{Y(x)s_l,H}=0: ", And @@ Table[Simplify[kr[Y, PauliMatrix[l]].Hh + Hh.kr[Y, PauliMatrix[l]]] == ConstantArray[0, {4, 4}], {l, 3}]];
Print["[Y(x)s_1,H]= ", Simplify[kr[Y, PauliMatrix[1]].Hh - Hh.kr[Y, PauliMatrix[1]]] // MatrixForm];
mq = 12; p1 = {0, 3, 4}; E1 = 13; p2 = {1, 4, 8}; E2 = 15;
Hp[p_] := Sum[g0.gi[[i]] p[[i]], {i, 3}] + mq g0;
u1 = (E1 IdentityMatrix[4] + Hp[p1]).{1, 2, 0, I}; u2 = (E2 IdentityMatrix[4] + Hp[p2]).{0, 1, I, 3};
a2 = 1/3 - 2 I/3;
ph1 = Exp[-I (E1 t - p1.{x, y, z})]; ph2 = Exp[-I (E2 t - p2.{x, y, z})];
psi = u1 ph1 + a2 u2 ph2;
psib = (Conjugate[u1] Exp[I (E1 t - p1.{x, y, z})] + Conjugate[a2 u2] Exp[I (E2 t - p2.{x, y, z})]);  (* psi^dagger, reelle t,x,y,z *)
Print["Dirac: ", Simplify[I D[psi, t] - (Sum[-I g0.gi[[i]].D[psi, {x, y, z}[[i]]], {i, 3}] + mq g0.psi)]];
bar = psib.g0; co = {t, x, y, z};
dup[f_, mu_] := eta[[mu + 1]] D[f, co[[mu + 1]]]; dlo[f_, nu_] := D[f, co[[nu + 1]]];
Do[
 lhs = bar.gam[[mu + 1]].psi;
 conv = 1/(2 mq) (bar.(I dup[psi, mu]) - (I dup[bar, mu]).psi);
 tens = 1/(2 mq) Sum[dlo[bar.sm[mu, nu].psi, nu], {nu, 0, 3}];
 Print["Gordon mu=", mu, " Residuum: ", Simplify[lhs - conv - tens]], {mu, 0, 3}];
Mv = Table[psib.kr[X, PauliMatrix[l]].psi/(2 mq), {l, 3}]; Pv = Table[psib.kr[Y, PauliMatrix[l]].psi/(2 mq), {l, 3}];
curl = {D[Mv[[3]], y] - D[Mv[[2]], z], D[Mv[[1]], z] - D[Mv[[3]], x], D[Mv[[2]], x] - D[Mv[[1]], y]};
Do[Print["Tensorteil_", i, " - (rot M + d_t P): ", Simplify[1/(2 mq) Sum[dlo[bar.sm[i, nu].psi, nu], {nu, 0, 3}] - (curl[[i]] + D[Pv[[i]], t])]], {i, 3}];
Print["mu=0: Tensorteil + div P: ", Simplify[1/(2 mq) Sum[dlo[bar.sm[0, nu].psi, nu], {nu, 0, 3}] + Sum[D[Pv[[i]], {x, y, z}[[i]]], {i, 3}]]];
Print["g0.sm[i,0] = Y(x)s_i: ", And @@ Table[g0.sm[i, 0] == kr[Y, PauliMatrix[i]], {i, 3}]]

(* ===== Block 2A: T3 16x16 exakt bei rationaler Richtung n=(1/3,2/3,2/3), m1=1, m2=5/2, A=1/100 ===== *)
X = PauliMatrix[1]; Y = PauliMatrix[2]; I2 = IdentityMatrix[2]; kr = KroneckerProduct; sg = Table[PauliMatrix[i], {i, 3}];
pl = {1, 1}/Sqrt[2]; mi = {1, -1}/Sqrt[2]; Pr[v_] := Outer[Times, v, Conjugate[v]]; Pxx[a_, b_] := kr[Pr[a], I2, Pr[b], I2];
nr = {1/3, 2/3, 2/3}; Tr3 = IdentityMatrix[3] - 3 Outer[Times, nr, nr]; Aa = 1/100; m1 = 1; m2 = 5/2; Mm = m1 + m2;
Wd = Aa Sum[Tr3[[a, b]] (kr[X, sg[[a]], X, sg[[b]]] + kr[Y, sg[[a]], Y, sg[[b]]]), {a, 3}, {b, 3}];
H0 = m1 kr[X, I2, I2, I2] + m2 kr[I2, I2, X, I2];
Pp = Pxx[pl, pl];
Heff = Sum[If[{a, b} === {pl, pl}, 0, Pp.Wd.Pxx[a, b].Wd.Pp/(Mm - (If[a === pl, 1, -1] m1 + If[b === pl, 1, -1] m2))], {a, {mi, pl}}, {b, {mi, pl}}];
Print["Spinmittel Tr(Heff)/4 = ", Simplify[Tr[Heff]/4], " ; Formel 3 A^2/(m1+m2) = ", 3 Aa^2/Mm];
Print["Normen ||P W P_{+-}||, ||P W P_{-+}||, ||P W P_{--}||: ", Simplify[Norm[Pp.Wd.Pxx[pl, mi], "Frobenius"]], ", ", Simplify[Norm[Pp.Wd.Pxx[mi, pl], "Frobenius"]], ", ", Simplify[Norm[Pp.Wd.Pxx[mi, mi], "Frobenius"]]];
Print["Eigenwerte S(n): ", Eigenvalues[Sum[Tr3[[a, b]] kr[sg[[a]], sg[[b]]], {a, 3}, {b, 3}]]];
ev = Sort[Eigenvalues[H0 + Wd]];
an = Sort[Flatten[Table[{a + Sqrt[Mm^2 + a^2], a - Sqrt[Mm^2 + a^2], -a + Sqrt[(m1 - m2)^2 + a^2], -a - Sqrt[(m1 - m2)^2 + a^2]} /. a -> Aa s, {s, {0, -2, -2, 4}}]]];
Print["max |exakt - analytisch| (16 Eigenwerte, 40 Stellen): ", Max[Abs[N[ev - an, 40]]]];

(* ===== Block 2B: symbolischer Spinraum, Kugelmittel (Richtung theta, phi); Block 3: T4 ===== *)
Clear[Aa, m1, m2, Mm];
kr = KroneckerProduct; sg = Table[PauliMatrix[i], {i, 3}];
n = {Sin[th] Cos[ph], Sin[th] Sin[ph], Cos[th]}; T = IdentityMatrix[3] - 3 Outer[Times, n, n];
S = Sum[T[[a, b]] kr[sg[[a]], sg[[b]]], {a, 3}, {b, 3}]; S2 = Simplify[S.S];
up = {1, 0}; dn = {0, 1}; v4[a_, b_] := Flatten[kr[a, b]];
st = {"Singulett" -> (v4[up, dn] - v4[dn, up])/Sqrt[2], "uu" -> v4[up, up], "T0" -> (v4[up, dn] + v4[dn, up])/Sqrt[2], "dd" -> v4[dn, dn]};
sph[f_] := Simplify[Integrate[Integrate[f Sin[th], {th, 0, Pi}], {ph, 0, 2 Pi}]/(4 Pi)];
Print["Tr S = ", Simplify[Tr[S]], ", Tr S^2/4 = ", Simplify[Tr[S2]/4]];
Do[v = k[[2]]; Print[k[[1]], ": <S>(z)=", Simplify[Conjugate[v].(S /. th -> 0).v], "  Kugelmittel <S> = ", sph[Simplify[Conjugate[v].S.v]], "  Kugelmittel <S^2> = ", sph[Simplify[Conjugate[v].S2.v]]], {k, st}];
Print["Eigenwerte S^2 bei z: ", Eigenvalues[S2 /. th -> 0], "; S.Singulett = ", Simplify[S.st[[1, 2]]]];
al = 1/137035999*10^6; hc = 1973269804/10^7;
mass = {"e" -> 51099895/10^8, "mu" -> 1056583755/10^7, "tau" -> 177686/100};
rs[m1_, m2_, s_ : 4] := (s al/(4 m1 m2 (m1 + m2)))^(1/3);
Print["r*^3 (s=4) = alpha/(m1 m2 (m1+m2)): ", Simplify[rs[a, b]^3, Assumptions -> a > 0 && b > 0]];
Print["Loesung A s = m1+m2 : ", Solve[4 alpha/(4 a b rr^3) == a + b, rr, Reals]];
Do[mq = k[[2]]; Print[k[[1]], ": lam_C=", N[hc/mq, 8], " fm, alpha/(2m)=", N[al/(2 mq) hc, 8], ", alpha/m=", N[al/mq hc, 8], ", r*(s=4)=", N[rs[mq, mq] hc, 8], ", r*(s=Sqrt[6])=", N[rs[mq, mq, Sqrt[6]] hc, 8], ", r*/lamC=", N[rs[mq, mq] mq, 8]], {k, mass}];
Print["2^(-1/3) al^(1/3) = ", N[2^(-1/3) al^(1/3), 8], "; 2^(-1/3) al^(-2/3) = ", N[2^(-1/3) al^(-2/3), 8], "; 2^(2/3) al^(-2/3) = ", N[2^(2/3) al^(-2/3), 8]];
Print["Reihe a+Sqrt[M^2+a^2]-M: ", Series[a + Sqrt[M^2 + a^2] - M, {a, 0, 4}]]
