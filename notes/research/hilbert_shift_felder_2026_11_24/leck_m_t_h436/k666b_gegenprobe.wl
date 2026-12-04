(* H436 / k666b: unabhaengige Gegenprobe in Wolfram Language *)
beta = 5494056/10000000; x = beta^2; gL = (1+x)/(1-x);
Print["gamma_L = ", N[gL,10]];
Ra[{ee_,bb_},a_] := {ee Cos[a] - bb Sin[a], ee Sin[a] + bb Cos[a]};
JB[{ee_,bb_}] := {bb,ee};
u[{ee_,bb_}] := ee.ee + bb.bb;
S[{ee_,bb_}] := Cross[ee,bb];
sp[{ee_,bb_}] := ee.ee - bb.bb + 2 I ee.bb;
sig[{ee_,bb_}] := Table[ee[[i]]ee[[j]] + bb[[i]]bb[[j]] - 1/2 KroneckerDelta[i,j](ee.ee+bb.bb), {i,3},{j,3}];
Ev = {e1,e2,e3}; Bv = {b1,b2,b3};
st = {Ev,Bv};
(* T1 *)
jrj = JB[Ra[JB[st],a]]; rm = Ra[st,-a];
Print["T1 JRJ - R(-a) = ", Simplify[jrj - rm]];
Print["T1 JRJ - R(+a) = ", Simplify[jrj - Ra[st,a]]];
Print["T1 s(R_a) - e^(2ia) s = ", Simplify[ExpToTrig[sp[Ra[st,a]] - Exp[2 I a] sp[st]]]];
(* T2 *)
r = Ra[st,a];
Print["T2 u(R)-u = ", Simplify[u[r]-u[st]]];
Print["T2 S(R)-S = ", Simplify[S[r]-S[st]]];
Print["T2 sigma(R)-sigma = ", Simplify[sig[r]-sig[st]]];
Print["T2 J_B: u'-u, S'+S, sigma'-sigma = ", Simplify[{u[JB[st]]-u[st], S[JB[st]]+S[st], sig[JB[st]]-sig[st]}]];
Print["T2 J_B: s' + Conjugate[s] = ", Simplify[sp[JB[st]] + (e1^2+e2^2+e3^2 - b1^2-b2^2-b3^2 - 2 I (e1 b1+e2 b2+e3 b3))]];
(* Zeitmittel *)
mean = Integrate[Sin[a0 Sin[t]]^2, {t,0,2 Pi}]/(2 Pi);
Print["T2 <sin^2(a0 sin t)> exakt = ", Simplify[mean]];
Print["T2 Reihe = ", Series[(1-BesselJ[0,2 a0])/2, {a0,0,6}]];
Print["T2 Zahl a0=0.1: ", N[(1-BesselJ[0,2/10])/2, 12], "  numerisch NIntegrate: ", NIntegrate[Sin[Sin[t]/10]^2,{t,0,2Pi}]/(2Pi)];
Print["T2 Aenderung E-Anteil = ", N[-(1-BesselJ[0,1/5])/2/gL, 12]];
(* T3 *)
EM = {1,0,0}/Sqrt[1+x]; BM = {0,beta,0}/Sqrt[1+x];
Print["T3 S(M) = ", N[S[{EM,BM}],10], "  S(J_B M) = ", N[S[JB[{EM,BM}]],10], "  |Delta S|/u = ", N[Norm[S[JB[{EM,BM}]]-S[{EM,BM}]]/u[{EM,BM}], 10]];
Print["T3 b3 = 2beta/(1+x) = ", N[2 beta/(1+x),10]];
Print["T3 F(a)=E' = ", Simplify[Ra[{EM,BM},a][[1]]], "  Serie: ", Series[Ra[{EM,BM},a][[1]],{a,0,2}]];
Print["T3 <F_x> = ", N[BesselJ[0,1/10]/Sqrt[1+x],10]];
(* T4 *)
Print["T4a u^2-|s|^2-4|S|^2 = ", Simplify[ComplexExpand[u[st]^2 - Abs[sp[st]]^2 - 4 S[st].S[st]]]];
Print["T4b Delta/u = 2/gL = ", N[2/gL, 12]];
(* T5 *)
Print["T5 Zuwachs/u (a0=0.1) = ", N[(1-BesselJ[0,1/5])/2/gL, 12]];
Print["T5 B^2 unter R_a - (x/(1+x)+Sin[a]^2/gL) = ", Simplify[Ra[{EM,BM},a][[2]].Ra[{EM,BM},a][[2]] - (x/(1+x)+Sin[a]^2/gL)]];
