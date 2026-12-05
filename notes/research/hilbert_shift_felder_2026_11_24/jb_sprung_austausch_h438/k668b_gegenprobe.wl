(* H438 / k668b: unabhaengige Gegenprobe in Wolfram Language *)
beta = 5494056/10000000; x = beta^2;
Print["gamma_L = ", N[(1+x)/(1-x),10]];
uu[{ee_,bb_}] := ee.ee + bb.bb;
SS[{ee_,bb_}] := Cross[ee,bb];
JB[{ee_,bb_}] := {bb,ee};
Ra[{ee_,bb_},a_] := {ee Cos[a] - bb Sin[a], ee Sin[a] + bb Cos[a]};
Dd[st_] := Ra[st,Pi/2];
Tt[{ee_,bb_}] := {ee,-bb};
Par[{ee_,bb_}] := {-ee,bb};
kug[st_] := Simplify[{st[[1]].st[[1]]-st[[2]].st[[2]], 2 st[[1]].st[[2]], 2 SS[st][[3]]}/uu[st]];
(* T1: p,q-Zerlegung *)
p = {p1,p2,p3}; q = {q1,q2,q3}; Es = p+q; Bs = p-q;
Print["T1 u-2(p.p+q.q) = ", Simplify[uu[{Es,Bs}]-2(p.p+q.q)]];
Print["T1 S+2 p x q = ", Simplify[SS[{Es,Bs}]+2 Cross[p,q]]];
Print["T1 E^2-B^2-4p.q = ", Simplify[Es.Es-Bs.Bs-4 p.q], "   E.B-(p.p-q.q) = ", Simplify[Es.Bs-(p.p-q.q)]];
Print["T1 u^2-(E^2-B^2)^2-4(E.B)^2-4|S|^2 = ", Simplify[uu[{Es,Bs}]^2-(Es.Es-Bs.Bs)^2-4(Es.Bs)^2-4 SS[{Es,Bs}].SS[{Es,Bs}]]];
(* Matrizen auf Kugel (Zustaende in der xy-Ebene, S || n), Kandidaten explizit pruefen *)
st = {{e1,e2,0},{c1,c2,0}};
b0 = kug[st];
cands = {
 {"J_B", JB, DiagonalMatrix[{-1,1,-1}]},
 {"D", Dd, DiagonalMatrix[{-1,-1,1}]},
 {"T", Tt, DiagonalMatrix[{1,-1,-1}]},
 {"Par", Par, DiagonalMatrix[{1,-1,-1}]},
 {"R_alpha", Function[s,Ra[s,al]], {{Cos[2 al],-Sin[2 al],0},{Sin[2 al],Cos[2 al],0},{0,0,1}}}};
Do[
  Print["T1 ", c[[1]], ": Rest = ", Simplify[kug[c[[2]][st]] - c[[3]].b0], "  Det = ", Simplify[Det[c[[3]]]], "  Spur = ", Simplify[Tr[c[[3]]]]];
 , {c,cands}];
Print["T1 J_B = T.D auf Kugel: ", DiagonalMatrix[{-1,1,-1}] == DiagonalMatrix[{1,-1,-1}].DiagonalMatrix[{-1,-1,1}]];
(* M, Frames, Winkel psi *)
EM = {1,0,0}/Sqrt[1+x]; BM = {0,beta,0}/Sqrt[1+x]; M = {EM,BM};
Print["T1 Kugel M = ", N[kug[M],10], "   u = ", N[uu[M],10], "  S = ", N[SS[M],10]];
psi[{ee_,bb_}] := ArcTan[(ee+bb).(ee-bb)/4, {0,0,1}.Cross[(ee+bb)/2,(ee-bb)/2]];
frames = {{"R",{{1,0,0},{0,0,0}}},{"M",M},{"P",{{1,0,0}/Sqrt[2],{0,1,0}/Sqrt[2]}},{"T=J_B(M)",JB[M]},{"D(M)",Dd[M]},{"Gegenpol",{{0,0,0},{0,1,0}}}};
Do[Print["T1 psi[deg] ", f[[1]], " = ", N[psi[f[[2]]]*180/Pi,10], "   Kugel = ", N[kug[f[[2]]],8]], {f,frames}];
Print["T1 theta_M [deg] = ", N[2 ArcTan[beta]*180/Pi,10]];
(* Stetiger Weg: Punkte (cos phi,0,sin phi) mit phi=theta_M +- chi *)
thM = 2 ArcTan[beta];
Print["T1 chi bis P (positiv) = ", N[(Pi/2-thM)*180/Pi,8], "  bis Gegenpol = ", N[(Pi-thM)*180/Pi,8], "  bis R (negativ) = ", N[thM*180/Pi,8], "  bis P_rev = ", N[(Pi/2+thM)*180/Pi,8]];
(* Schub laengs z *)
vz = {0,0,v};
schub[{ee_,bb_},vv_] := Module[{g=1/Sqrt[1-vv^2],ez={0,0,1}},
   {(ee.ez) ez + g (ee-(ee.ez) ez + Cross[vv ez,bb]), (bb.ez) ez + g (bb-(bb.ez) ez - Cross[vv ez,ee])}];
Print["T1 Schub v=beta: Kugel = ", Simplify[kug[schub[M,beta]]], "   u' = ", N[uu[schub[M,beta]],8]];
v2 = 2 beta/(1+x);
Print["T1 Schub v=2beta/(1+x)=", N[v2,10], ": Kugel = ", N[kug[schub[M,v2]],10], "  u' = ", N[uu[schub[M,v2]],10]];
Print["T1 Kugel D(Schub(M)) = ", N[kug[Dd[schub[M,v2]]],10], "   Kugel J_B(M) = ", N[kug[JB[M]],10]];
Print["T1 D(Schub(M)) - J_B(M) (exakt, Felder) = ", Simplify[Dd[schub[M,v2]] - JB[M]]];
Print["T1 Rot_pi(x) o D (M) - J_B(M) = ", Simplify[(RotationMatrix[Pi,{1,0,0}].#)&/@Dd[M] - JB[M]]];
(* T2 *)
Print["--- T2 ---"];
bil[A_,B_,nm_] := Module[{dA=SS[JB[A]]-SS[A], dB=SS[JB[B]]-SS[B]},
  Print["T2 ",nm,": u_A,u_B vorher/nachher = ", Simplify[{uu[A],uu[JB[A]],uu[B],uu[JB[B]]}], "  S_A=", Simplify[SS[A]], " S_B=", Simplify[SS[B]]];
  Print["T2 ",nm,": dS_A = ", Simplify[dA], "  dS_B = ", Simplify[dB], "  dS_A+dS_B = ", Simplify[dA+dB], "  netto Sprung+Rueck: ", Simplify[{SS[JB[JB[A]]]-SS[A], SS[JB[JB[B]]]-SS[B]}]];
  {dA,dB}];
{dA1,dB1} = bil[M,JB[M],"Fall 1"];
{dA2,dB2} = bil[M,Dd[M],"Fall 2"];
Print["T2 |dS_A|/u = ", N[Norm[dA1]/uu[M],12], "  2beta/(1+x) = ", N[2 beta/(1+x),12]];
mitt[f_] := (1-f) M[[1]] + f JB[M][[1]];
Do[Print["T2 f=",f,": <E^2>/u = ", N[(1-f) EM.EM + f BM.BM,10], "  <E> = ", N[mitt[f],8], "  |<E>| = ", N[Norm[mitt[f]],10], "  <S>_z = ", N[((1-f) SS[M] + f SS[JB[M]])[[3]],10]], {f,{1/100,1/10,1/2}}];
Print["T2 <E^2>/u = ", Simplify[((1-f) EM.EM + f BM.BM)], "   |<E>|^2 = ", Simplify[mitt[f].mitt[f]], "   <S>_z = ", Simplify[((1-f) SS[M] + f SS[JB[M]])[[3]]]];
Print["T2 d|<E>|/df bei f=0 relativ = ", Simplify[D[Norm[mitt[f]],f]/Norm[mitt[f]] /. f->0]];
(* T3 *)
Print["--- T3 ---"];
Do[
 e = {Sin[th] Cos[7/10], Sin[th] Sin[7/10], Cos[th]};
 Print["T3 th=", N[th*180/Pi], " deg: Fall1 (A,B) = ", N[{dA1.e, dB1.(-e)},8], "  Fall2 (A,B) = ", N[{dA2.e, dB2.(-e)},8]],
 {th,{0,Pi/6,Pi/3,Pi/2,2Pi/3,Pi}}];
Print["T3 allgemein dS_A.e = ", Simplify[dA1.{Sin[th] Cos[ph], Sin[th] Sin[ph], Cos[th]}], "  (-2|S| cos th, |S|=beta/(1+x))"];
(* T4 *)
Print["T4 |dS|/u = 2 beta/(1+x) = ", N[2 beta/(1+x),12], "   = Sin[theta_M] = ", N[Sin[thM],12], "   cos theta_M = 1/gamma_L = ", N[Cos[thM],12]];
(* T5 *)
Print["--- T5 ---"];
dl[v_] := 2 mb (1/v^2+1);
Print["T5 delta(1/beta)/delta(beta) = ", Simplify[dl[1/bt]/dl[bt]], "   Differenz zu bt^2: ", Simplify[dl[1/bt]-bt^2 dl[bt]]];
Print["T5 delta(beta) [2m/b] = ", N[dl[beta]/(2 mb) /. mb->1,12], "  delta(1/beta) [2m/b] = ", N[dl[1/beta]/(2 mb) /. mb->1,12], "  Verhaeltnis delta_M/delta_T = ", N[dl[beta]/dl[1/beta],12], "  1/beta^2 = ", N[1/x,12]];
Print["T5 allgemeines gamma_PPN: delta(1/v)/delta(v) = ", Simplify[(v^2+gp)/(1/v^2+gp)]];
