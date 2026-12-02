(* H366, independent symbolic checks. r27 doublet, H288 field and H359
   rotation-sense fibre are represented separately. Unit-radius comparison. *)
ClearAll["Global`*"];
say[label_,value_] := Print[label," = ",ToString[value,InputForm]];
id=IdentityMatrix[2]; px=(id+PauliMatrix[1])/2; qx=id-px;
ell=k(k+2); target=ell id+b px;
say["WL",$Version];
say["r27 projector residual",{px.px-px,px.qx}];
say["arbitrary offset, characteristic polynomial",Factor[CharacteristicPolynomial[target,x]]];
say["opposite port, same characteristic polynomial",Factor[CharacteristicPolynomial[ell id+b qx,x]-CharacteristicPolynomial[target,x]]];
say["squared cubic minus scalar by degree",Table[(k+1)^2-ell,{k,1,6}]];
u={{Cos[t],-Sin[t]},{Sin[t],Cos[t]}};
transfer[ops_,p_,q_]:=FullSimplify[Total[Tr[p.#.q.ConjugateTranspose[#]]& /@ ops],Element[{t,h},Reals]];
say["ideal measurement wrong-port probability",transfer[{px,qx},px,qx]];
say["rotation then measurement wrong-port probability",transfer[{px.u,qx.u},px,qx]];
(* H288 two real cells, one per eigenspace of T8; remaining field
   directions repeat the second cell. L^2=-I and R=L T8. *)
jj={{0,-1},{1,0}}; left=KroneckerProduct[id,jj];
tt=KroneckerProduct[DiagonalMatrix[{1,-1}],id];
right=left.tt; gg=-left/2-right; cf=(IdentityMatrix[4]+tt)/2;
say["H288 reduced field square residual",-gg.gg-IdentityMatrix[4]/4-2cf];
say["H288 reduced field eigenvalues and gap",{Union[Eigenvalues[-gg.gg]],2}];
(* H359 normalized K on a fixed T8 cell; A,B denote the two rotation senses.
   h = c sigma (1/2+t8), t8=+1,-1. *)
kk[s_]:=DiagonalMatrix[{Exp[s h],Exp[-s h]}]/Sqrt[2 Cosh[2h]];
pp=DiagonalMatrix[{1,0}]; qq=id-pp;
say["Kraus completeness residual",FullSimplify[TrigToExp[kk[1].kk[1]+kk[-1].kk[-1]-id],Element[h,Reals]]];
say["wrong sense probability",transfer[{kk[1],kk[-1]},pp,qq]];
say["outcome + versus sense + probability",FullSimplify[Tr[pp.kk[1].pp.kk[1]],Element[h,Reals]]];
say["outcome asymmetry across senses residual",FullSimplify[TrigToExp[kk[1].kk[1]-kk[-1].kk[-1]-Tanh[2h](pp-qq)],Element[h,Reals]]];
say["coherence multiplier for outcome sum",FullSimplify[Sum[kk[s][[1,1]] kk[s][[2,2]],{s,{-1,1}}],Element[h,Reals]]];
say["transverse exchange control residual (x in A/B basis, conditional choice of axis)", FullSimplify[TrigToExp[transfer[{kk[1],kk[-1]},px,qx]-(1-Sech[2h])/2],Element[h,Reals]]];
