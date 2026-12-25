(* k934b: Wolfram-Gegenprobe zu H659, Kriterium a. Zustandsloser Wolfram-Evaluator, ein Block je Aufruf, Ausgaben wörtlich in k934b_out.txt.
   NDSolve am regularisierten System (R), Taylor-Start Y0 + eps Y'(0), eps = 10^-5, q = 5/3.
   Abweichung von der Vorab-Notiz: n16 (16 x 16, rund 800 Zahlen) wurde nicht in Wolfram gerechnet; stattdessen ein zweiter n3-Fall (Datensatz 3).
   Die Datensätze 1 und 3 wurden nach dem Python-Lauf gewählt (nach erreichbaren Punkten).
   Das Werkzeug bricht Aufrufe nach 60 s ab; daher TimeConstrained. Ein weiterer Aufruf (wie Block 2 bis x = +-0.05 ohne TimeConstrained) lief in diese
   Grenze und lieferte nichts. Ein Hilfsaufruf ohne Rechnung (nur M0, Cm definiert, Rückgabe eines Textes) ist weggelassen. *)

(* ===== Block 1: n3, Datensatz 1, x = -+0.01 ===== *)
M0={{0.080335559594173989,0.072794824883643583+I*(0.0061127136957421285),-0.0083869990240857187+I*(0.10655837947262609)},{0.072794824883643583+I*(-0.0061127136957421285),-0.082290334181481267,0.11221109106703572+I*(-0.062447257113704274)},{-0.0083869990240857187+I*(-0.10655837947262609),0.11221109106703572+I*(0.062447257113704274),-0.13959488169552906}};
Cm=DiagonalMatrix[{-1/4,0,1/4}];
uT={{0.27431274459774929+I*(0.59392802653338728),-0.13787921115976501+I*(0.54369979304366534)},{0.43285195756520711+I*(-0.38954736993316047),0.3956402457511945+I*(-0.13829163604262118)},{-0.62892299418452691+I*(-0.27494725023612632),-0.51615899522937247+I*(-0.071118865244918186)}};
HT={{-0.64879062697339895,0.052372194161536795+I*(0.079706429920139626),0.20602521214449401+I*(-0.35086956278783754)},{0.052372194161536795+I*(-0.079706429920139626),0.16151713545540439,-0.11054692632270856+I*(-0.076992529535481913)},{0.20602521214449401+I*(0.35086956278783754),-0.11054692632270856+I*(0.076992529535481913),-0.10027573076476283}};
q=5/3; eps=10^-5;
com[H_]:=(M0+H).Cm-Cm.(M0+H);
jT=Re[I Total[Conjugate[uT] (com[HT].uT),2]]; rhoT=uT.ConjugateTranspose[uT]; R0=-rhoT;
G0=-q Re[Tr[R0.R0]]/(2 Abs[jT]^(q+1)); du0=-3 I G0 (Cm.uT); dH0=3 R0/(Sign[jT] Abs[jT]^q);
jp=Re[I Total[Conjugate[du0] (com[HT].uT),2]+I Total[Conjugate[uT] (com[HT].du0),2]+I Total[Conjugate[uT] ((dH0.Cm-Cm.dH0).uT),2]];
s1=3/4 jp; R1=-3/4 (du0.ConjugateTranspose[uT]+uT.ConjugateTranspose[du0]);
ri[z_]:=Flatten[Transpose[{Re[Flatten[z]],Im[Flatten[z]]}]];
start[x_]:=N[Join[ri[uT+x du0],ri[HT+x dH0],{jT+x s1},ri[R0+x R1]]];
f=With[{M=N[M0],C0=N[Cm],qq=N[q]},Compile[{{x,_Real},{y,_Real,1}},Module[{u,H,s,R,t,A,G,j,du,dH,ds,dR},
 u=Table[y[[4 i+2 k-5]]+I y[[4 i+2 k-4]],{i,3},{k,2}];
 H=Table[y[[12+6 (i-1)+2 k-1]]+I y[[12+6 (i-1)+2 k]],{i,3},{k,3}]; s=y[[31]];
 R=Table[y[[31+6 (i-1)+2 k-1]]+I y[[31+6 (i-1)+2 k]],{i,3},{k,3}];
 t=1+x^3; A=M+H; G=x^2/t^3-qq Re[Total[Flatten[Conjugate[R] R]]]/(2 t Abs[s]^(qq+1))+x^2 0.5 Re[Total[Flatten[Conjugate[H] H]]]/t;
 du=-3 I (x^2 A.u+G C0.u); dH=3 R/(Sign[s] Abs[s]^qq); j=Re[I Total[Flatten[Conjugate[u] ((A.C0-C0.A).u)]]];
 ds=(3 j/t-3 s-3 x^3 s/t)/x; dR=(-3 R-3 u.ConjugateTranspose[u]-3 x^3 s H)/x;
 Join[Flatten[Transpose[{Re[Flatten[du]],Im[Flatten[du]]}]],Flatten[Transpose[{Re[Flatten[dH]],Im[Flatten[dH]]}]],{ds},Flatten[Transpose[{Re[Flatten[dR]],Im[Flatten[dR]]}]]]]]];
g[x_?NumericQ,y_?(VectorQ[#,NumericQ]&)]:=f[x,y];
Jv[v_]:=With[{um=Partition[Table[v[[2k-1]]+I v[[2k]],{k,1,6}],2]},Re[Total[Flatten[Conjugate[um] (N[Cm].um)]]]];
run[vz_]:=Module[{sol},sol=NDSolveValue[{y'[x]==g[x,y[x]],y[vz N[eps]]==start[vz eps]},y,{x,vz N[eps],vz 0.01},Method->{"ExplicitRungeKutta","DifferenceOrder"->8},PrecisionGoal->12,AccuracyGoal->15,MaxSteps->10^7];
 {vz 0.01,CForm[Jv[sol[vz 0.01]]]}];
Print["jT = ",CForm[jT]];
Print[AbsoluteTiming[{run[-1],run[1]}]//InputForm]

(* ===== Block 2: n3, Datensatz 1, x = -+0.01, -+0.02 ===== *)
M0={{0.080335559594173989,0.072794824883643583+I*(0.0061127136957421285),-0.0083869990240857187+I*(0.10655837947262609)},{0.072794824883643583+I*(-0.0061127136957421285),-0.082290334181481267,0.11221109106703572+I*(-0.062447257113704274)},{-0.0083869990240857187+I*(-0.10655837947262609),0.11221109106703572+I*(0.062447257113704274),-0.13959488169552906}};
Cm=DiagonalMatrix[{-1/4,0,1/4}];
uT={{0.27431274459774929+I*(0.59392802653338728),-0.13787921115976501+I*(0.54369979304366534)},{0.43285195756520711+I*(-0.38954736993316047),0.3956402457511945+I*(-0.13829163604262118)},{-0.62892299418452691+I*(-0.27494725023612632),-0.51615899522937247+I*(-0.071118865244918186)}};
HT={{-0.64879062697339895,0.052372194161536795+I*(0.079706429920139626),0.20602521214449401+I*(-0.35086956278783754)},{0.052372194161536795+I*(-0.079706429920139626),0.16151713545540439,-0.11054692632270856+I*(-0.076992529535481913)},{0.20602521214449401+I*(0.35086956278783754),-0.11054692632270856+I*(0.076992529535481913),-0.10027573076476283}};
q=5/3; eps=10^-5;
com[H_]:=(M0+H).Cm-Cm.(M0+H);
jT=Re[I Total[Conjugate[uT] (com[HT].uT),2]]; rhoT=uT.ConjugateTranspose[uT]; R0=-rhoT;
G0=-q Re[Tr[R0.R0]]/(2 Abs[jT]^(q+1)); du0=-3 I G0 (Cm.uT); dH0=3 R0/(Sign[jT] Abs[jT]^q);
jp=Re[I Total[Conjugate[du0] (com[HT].uT),2]+I Total[Conjugate[uT] (com[HT].du0),2]+I Total[Conjugate[uT] ((dH0.Cm-Cm.dH0).uT),2]];
s1=3/4 jp; R1=-3/4 (du0.ConjugateTranspose[uT]+uT.ConjugateTranspose[du0]);
ri[z_]:=Flatten[Transpose[{Re[Flatten[z]],Im[Flatten[z]]}]];
start[x_]:=N[Join[ri[uT+x du0],ri[HT+x dH0],{jT+x s1},ri[R0+x R1]]];
f=With[{M=N[M0],C0=N[Cm],qq=N[q]},Compile[{{x,_Real},{y,_Real,1}},Module[{u,H,s,R,t,A,G,j,du,dH,ds,dR},
 u=Table[y[[4 i+2 k-5]]+I y[[4 i+2 k-4]],{i,3},{k,2}];
 H=Table[y[[12+6 (i-1)+2 k-1]]+I y[[12+6 (i-1)+2 k]],{i,3},{k,3}]; s=y[[31]];
 R=Table[y[[31+6 (i-1)+2 k-1]]+I y[[31+6 (i-1)+2 k]],{i,3},{k,3}];
 t=1+x^3; A=M+H; G=x^2/t^3-qq Re[Total[Flatten[Conjugate[R] R]]]/(2 t Abs[s]^(qq+1))+x^2 0.5 Re[Total[Flatten[Conjugate[H] H]]]/t;
 du=-3 I (x^2 A.u+G C0.u); dH=3 R/(Sign[s] Abs[s]^qq); j=Re[I Total[Flatten[Conjugate[u] ((A.C0-C0.A).u)]]];
 ds=(3 j/t-3 s-3 x^3 s/t)/x; dR=(-3 R-3 u.ConjugateTranspose[u]-3 x^3 s H)/x;
 Join[Flatten[Transpose[{Re[Flatten[du]],Im[Flatten[du]]}]],Flatten[Transpose[{Re[Flatten[dH]],Im[Flatten[dH]]}]],{ds},Flatten[Transpose[{Re[Flatten[dR]],Im[Flatten[dR]]}]]]]]];
g[x_?NumericQ,y_?(VectorQ[#,NumericQ]&)]:=f[x,y];
Jv[v_]:=With[{um=Partition[Table[v[[2k-1]]+I v[[2k]],{k,1,6}],2]},Re[Total[Flatten[Conjugate[um] (N[Cm].um)]]]];
step[a_,b_,y0_]:=NDSolveValue[{y'[x]==g[x,y[x]],y[a]==y0},y[b],{x,a,b},Method->{"ExplicitRungeKutta","DifferenceOrder"->8},PrecisionGoal->12,AccuracyGoal->15,MaxSteps->10^8];
t0=AbsoluteTime[];
res=Reap[TimeConstrained[Do[Module[{a=vz N[eps],y=start[vz eps],b},
 Do[b=vz xa; y=step[a,b,y]; a=b; Sow[{b,CForm[Jv[y]],AbsoluteTime[]-t0}],{xa,{0.01,0.02}}]],{vz,{-1,1}}],45]][[2]];
InputForm[{CForm[jT],res}]

(* ===== Block 3: n3, Datensatz 3, x = -0.01, -0.02, -0.05 ===== *)
M0={{0.080335559594173989,0.072794824883643583+I*(0.0061127136957421285),-0.0083869990240857187+I*(0.10655837947262609)},{0.072794824883643583+I*(-0.0061127136957421285),-0.082290334181481267,0.11221109106703572+I*(-0.062447257113704274)},{-0.0083869990240857187+I*(-0.10655837947262609),0.11221109106703572+I*(0.062447257113704274),-0.13959488169552906}};
Cm=DiagonalMatrix[{-1/4,0,1/4}];
uT={{0.16026677789397575+I*(0.1934022816087852),0.2455380790880273+I*(0.77581231190416056)},{-0.33629817544122803+I*(-0.048757323466417618),0.65324614263392755+I*(-0.085256022148300289)},{-0.34167815306068144+I*(-0.49083297205224091),0.042301081183668494+I*(0.60482495485091869)}};
HT={{0.015114008617963977,0.00022655445906401078+I*(-0.14415497063498106),-0.36097722169652596+I*(0.46358286772455426)},{0.00022655445906401078+I*(0.14415497063498106),-0.1762503596567262,-0.26751403126077866+I*(0.023190037517180139)},{-0.36097722169652596+I*(-0.46358286772455426),-0.26751403126077866+I*(-0.023190037517180139),0.34918891527077994}};
q=5/3; eps=10^-5;
com[H_]:=(M0+H).Cm-Cm.(M0+H);
jT=Re[I Total[Conjugate[uT] (com[HT].uT),2]]; rhoT=uT.ConjugateTranspose[uT]; R0=-rhoT;
G0=-q Re[Tr[R0.R0]]/(2 Abs[jT]^(q+1)); du0=-3 I G0 (Cm.uT); dH0=3 R0/(Sign[jT] Abs[jT]^q);
jp=Re[I Total[Conjugate[du0] (com[HT].uT),2]+I Total[Conjugate[uT] (com[HT].du0),2]+I Total[Conjugate[uT] ((dH0.Cm-Cm.dH0).uT),2]];
s1=3/4 jp; R1=-3/4 (du0.ConjugateTranspose[uT]+uT.ConjugateTranspose[du0]);
ri[z_]:=Flatten[Transpose[{Re[Flatten[z]],Im[Flatten[z]]}]];
start[x_]:=N[Join[ri[uT+x du0],ri[HT+x dH0],{jT+x s1},ri[R0+x R1]]];
f=With[{M=N[M0],C0=N[Cm],qq=N[q]},Compile[{{x,_Real},{y,_Real,1}},Module[{u,H,s,R,t,A,G,j,du,dH,ds,dR},
 u=Table[y[[4 i+2 k-5]]+I y[[4 i+2 k-4]],{i,3},{k,2}];
 H=Table[y[[12+6 (i-1)+2 k-1]]+I y[[12+6 (i-1)+2 k]],{i,3},{k,3}]; s=y[[31]];
 R=Table[y[[31+6 (i-1)+2 k-1]]+I y[[31+6 (i-1)+2 k]],{i,3},{k,3}];
 t=1+x^3; A=M+H; G=x^2/t^3-qq Re[Total[Flatten[Conjugate[R] R]]]/(2 t Abs[s]^(qq+1))+x^2 0.5 Re[Total[Flatten[Conjugate[H] H]]]/t;
 du=-3 I (x^2 A.u+G C0.u); dH=3 R/(Sign[s] Abs[s]^qq); j=Re[I Total[Flatten[Conjugate[u] ((A.C0-C0.A).u)]]];
 ds=(3 j/t-3 s-3 x^3 s/t)/x; dR=(-3 R-3 u.ConjugateTranspose[u]-3 x^3 s H)/x;
 Join[Flatten[Transpose[{Re[Flatten[du]],Im[Flatten[du]]}]],Flatten[Transpose[{Re[Flatten[dH]],Im[Flatten[dH]]}]],{ds},Flatten[Transpose[{Re[Flatten[dR]],Im[Flatten[dR]]}]]]]]];
g[x_?NumericQ,y_?(VectorQ[#,NumericQ]&)]:=f[x,y];
Jv[v_]:=With[{um=Partition[Table[v[[2k-1]]+I v[[2k]],{k,1,6}],2]},Re[Total[Flatten[Conjugate[um] (N[Cm].um)]]]];
step[a_,b_,y0_]:=NDSolveValue[{y'[x]==g[x,y[x]],y[a]==y0},y[b],{x,a,b},Method->{"ExplicitRungeKutta","DifferenceOrder"->8},PrecisionGoal->12,AccuracyGoal->15,MaxSteps->10^8];
t0=AbsoluteTime[];
res=Reap[TimeConstrained[Module[{a=-N[eps],y=start[-eps],b},Do[b=-xa; y=step[a,b,y]; a=b; Sow[{b,CForm[Jv[y]],AbsoluteTime[]-t0}],{xa,{0.01,0.02,0.05}}]],45]][[2]];
InputForm[{CForm[jT],res}]

(* ===== Block 4: n3, Datensatz 1, x = +0.01, +0.02, +0.05 ===== *)
M0={{0.080335559594173989,0.072794824883643583+I*(0.0061127136957421285),-0.0083869990240857187+I*(0.10655837947262609)},{0.072794824883643583+I*(-0.0061127136957421285),-0.082290334181481267,0.11221109106703572+I*(-0.062447257113704274)},{-0.0083869990240857187+I*(-0.10655837947262609),0.11221109106703572+I*(0.062447257113704274),-0.13959488169552906}};
Cm=DiagonalMatrix[{-1/4,0,1/4}];
uT={{0.27431274459774929+I*(0.59392802653338728),-0.13787921115976501+I*(0.54369979304366534)},{0.43285195756520711+I*(-0.38954736993316047),0.3956402457511945+I*(-0.13829163604262118)},{-0.62892299418452691+I*(-0.27494725023612632),-0.51615899522937247+I*(-0.071118865244918186)}};
HT={{-0.64879062697339895,0.052372194161536795+I*(0.079706429920139626),0.20602521214449401+I*(-0.35086956278783754)},{0.052372194161536795+I*(-0.079706429920139626),0.16151713545540439,-0.11054692632270856+I*(-0.076992529535481913)},{0.20602521214449401+I*(0.35086956278783754),-0.11054692632270856+I*(0.076992529535481913),-0.10027573076476283}};
q=5/3; eps=10^-5;
com[H_]:=(M0+H).Cm-Cm.(M0+H);
jT=Re[I Total[Conjugate[uT] (com[HT].uT),2]]; rhoT=uT.ConjugateTranspose[uT]; R0=-rhoT;
G0=-q Re[Tr[R0.R0]]/(2 Abs[jT]^(q+1)); du0=-3 I G0 (Cm.uT); dH0=3 R0/(Sign[jT] Abs[jT]^q);
jp=Re[I Total[Conjugate[du0] (com[HT].uT),2]+I Total[Conjugate[uT] (com[HT].du0),2]+I Total[Conjugate[uT] ((dH0.Cm-Cm.dH0).uT),2]];
s1=3/4 jp; R1=-3/4 (du0.ConjugateTranspose[uT]+uT.ConjugateTranspose[du0]);
ri[z_]:=Flatten[Transpose[{Re[Flatten[z]],Im[Flatten[z]]}]];
start[x_]:=N[Join[ri[uT+x du0],ri[HT+x dH0],{jT+x s1},ri[R0+x R1]]];
f=With[{M=N[M0],C0=N[Cm],qq=N[q]},Compile[{{x,_Real},{y,_Real,1}},Module[{u,H,s,R,t,A,G,j,du,dH,ds,dR},
 u=Table[y[[4 i+2 k-5]]+I y[[4 i+2 k-4]],{i,3},{k,2}];
 H=Table[y[[12+6 (i-1)+2 k-1]]+I y[[12+6 (i-1)+2 k]],{i,3},{k,3}]; s=y[[31]];
 R=Table[y[[31+6 (i-1)+2 k-1]]+I y[[31+6 (i-1)+2 k]],{i,3},{k,3}];
 t=1+x^3; A=M+H; G=x^2/t^3-qq Re[Total[Flatten[Conjugate[R] R]]]/(2 t Abs[s]^(qq+1))+x^2 0.5 Re[Total[Flatten[Conjugate[H] H]]]/t;
 du=-3 I (x^2 A.u+G C0.u); dH=3 R/(Sign[s] Abs[s]^qq); j=Re[I Total[Flatten[Conjugate[u] ((A.C0-C0.A).u)]]];
 ds=(3 j/t-3 s-3 x^3 s/t)/x; dR=(-3 R-3 u.ConjugateTranspose[u]-3 x^3 s H)/x;
 Join[Flatten[Transpose[{Re[Flatten[du]],Im[Flatten[du]]}]],Flatten[Transpose[{Re[Flatten[dH]],Im[Flatten[dH]]}]],{ds},Flatten[Transpose[{Re[Flatten[dR]],Im[Flatten[dR]]}]]]]]];
g[x_?NumericQ,y_?(VectorQ[#,NumericQ]&)]:=f[x,y];
Jv[v_]:=With[{um=Partition[Table[v[[2k-1]]+I v[[2k]],{k,1,6}],2]},Re[Total[Flatten[Conjugate[um] (N[Cm].um)]]]];
step[a_,b_,y0_]:=NDSolveValue[{y'[x]==g[x,y[x]],y[a]==y0},y[b],{x,a,b},Method->{"ExplicitRungeKutta","DifferenceOrder"->8},PrecisionGoal->12,AccuracyGoal->15,MaxSteps->10^8];
t0=AbsoluteTime[];
res=Reap[TimeConstrained[Module[{a=N[eps],y=start[eps],b},Do[b=xa; y=step[a,b,y]; a=b; Sow[{b,CForm[Jv[y]],AbsoluteTime[]-t0}],{xa,{0.01,0.02,0.05}}]],45]][[2]];
InputForm[{CForm[jT],res}]
