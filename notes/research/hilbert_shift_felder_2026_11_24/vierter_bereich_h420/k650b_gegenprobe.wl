(* k650b (H420): Gegenprobe zu k650. Assoziator der drei Felder (N)-Fall (e1,e2,e4) symbolisch in delta, Projektion auf R4 = span{e7, e15}. *)
conj[x_List]:=Prepend[-Rest[x],First[x]];
mul[x_List,y_List]:=Module[{n=Length[x],h,a,b,c,d},If[n==1,Return[x*y]];h=n/2;a=x[[;;h]];b=x[[h+1;;]];c=y[[;;h]];d=y[[h+1;;]];
 Join[mul[a,c]-mul[conj[d],b],mul[d,a]+mul[b,conj[c]]]];
bas[i_]:=UnitVector[16,i+1];
uf[th_,q_]:=Join[Cos[th]*q[[;;8]],Sin[th]*q[[;;8]]];
d=\[Delta];
U=Table[uf[2 Pi k/3-d,bas[{1,2,4}[[k+1]]]],{k,0,2}];
A=Simplify[mul[mul[U[[1]],U[[2]]],U[[3]]]-mul[U[[1]],mul[U[[2]],U[[3]]]]];
Print["A(delta) Komponenten ungleich 0: ",Select[Table[{i-1,Simplify[TrigExpand[A[[i]]]]},{i,16}],#[[2]]=!=0&]];
z=Simplify[A[[8]]+I A[[16]]];
Print["z = <A,e7> + i <A,e15> = ",z, "  ; ExpToTrig: ",Simplify[ExpToTrig[z]]];
Print["|z|^2 = ",Simplify[ComplexExpand[z Conjugate[z]]]];
Print["Phase z/Exp[-I delta]: ",Simplify[z Exp[I d]]];
Print["numerisch: delta=Pi/12: Arg z in Grad = ",N[Arg[z/.d->Pi/12]/Degree],"; delta=Pi/12-0.0395773407: ",N[Arg[z/.d->Pi/12-0.0395773407]/Degree],"; delta=0: ",N[Arg[z/.d->0]/Degree]];
Print["Rest ausserhalb R4: ",Simplify[Norm[Delete[A,{{8},{16}}]]]];
(* G-Kontrolle: e1,e2,e3 *)
UG=Table[uf[2 Pi k/3-d,bas[{1,2,3}[[k+1]]]],{k,0,2}];
AG=Simplify[mul[mul[UG[[1]],UG[[2]]],UG[[3]]]-mul[UG[[1]],mul[UG[[2]],UG[[3]]]]];
Print["(G) e1,e2,e3 (Vorzeichen wie im Wolfram-Produkt): A = ",Select[Table[{i-1,Simplify[AG[[i]]]},{i,16}],#[[2]]=!=0&],"  |A|^2 = ",Simplify[AG.AG]];
