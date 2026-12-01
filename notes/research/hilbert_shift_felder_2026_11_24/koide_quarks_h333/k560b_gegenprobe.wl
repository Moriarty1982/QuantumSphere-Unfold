(* k560b: Gegenprobe zu k560 (Test H333), Wolfram Language; Zentralwerte exakt aus Bruechen, Fehler linear fortgepflanzt (statt Ziehungen) *)
kk[a_, b_, c_] := (a + b + c)/(Sqrt[a] + Sqrt[b] + Sqrt[c])^2;
(* Down: K als Funktion der Eingaben *)
kd[msmud_, mumd_, mcms_, mbmc_, sch_] := Module[{msmd = msmud (1 + mumd)/2}, kk[1, msmd, msmd mbmc mcms sch]];
(* Up bei M_Z: m_t/m_c = mt/(mc0 (mcmc/1.27)^1.3 run) *)
ku[msmud_, mumd_, mcms_, mt_, mcmc_, run_] := Module[{mcmu = mcms msmud (1 + 1/mumd)/2, r}, r = mt/(620/1000 (mcmc/(127/100))^(13/10) run); kk[1, mcmu, mcmu r]];
c0 = {27227/1000, 465/1000, 11766/1000, 4578/1000, 1};
s0 = {81/1000, 24/1000, 30/1000, 8/1000, 2/1000};
kd0 = kd @@ c0;
gd = Table[D[kd[a1, a2, a3, a4, a5], {a1, a2, a3, a4, a5}[[i]]] /. Thread[{a1, a2, a3, a4, a5} -> c0], {i, 5}];
sd = Sqrt[Total[(gd s0)^2]];
Print["K_Down = ", InputForm[N[kd0, 7]], " +- ", InputForm[N[sd, 3]], "; z = ", InputForm[N[(kd0 - 3/4)/sd, 4]], "; Anteile (m_s/m_ud, m_u/m_d, m_c/m_s, m_b/m_c, Schema): ", InputForm[N[Abs[gd s0], 2]]];
cu = {27227/1000, 465/1000, 11766/1000, 16826/100, 12730/10000, 1};
su = {81/1000, 24/1000, 30/1000, 75/100, 46/10000, 18/1000};
ku0 = ku @@ cu;
gu = Table[D[ku[b1, b2, b3, b4, b5, b6], {b1, b2, b3, b4, b5, b6}[[i]]] /. Thread[{b1, b2, b3, b4, b5, b6} -> cu], {i, 6}];
suu = Sqrt[Total[(gu su)^2]];
Print["K_Up = ", InputForm[N[ku0, 7]], " +- ", InputForm[N[suu, 3]], "; z = ", InputForm[N[(ku0 - 8/9)/suu, 4]], "; m_t/m_c = ", InputForm[N[16826/100/(620/1000 (12730/12700)^(13/10)), 6]]];
zd = (kd0 - 3/4)/sd; zu = (ku0 - 8/9)/suu;
Print["chi^2 = ", InputForm[N[zd^2 + zu^2, 4]], ", p = ", InputForm[N[Exp[-(zd^2 + zu^2)/2], 3]]];
Print["Folgezahl (a): m_u/m_d fuer K_Down = 3/4: ", InputForm[x /. FindRoot[kd[27227/1000, x, 11766/1000, 4578/1000, 1] == 3/4, {x, 1/2}, WorkingPrecision -> 20]]];
mcmu0 = 11766/1000 27227/1000 (1 + 1000/465)/2;
Print["Folgezahl (b): m_t/m_c fuer K_Up = 8/9 bei m_c/m_u = ", InputForm[N[mcmu0, 6]], ": ", InputForm[t /. FindRoot[kk[1, mcmu0, mcmu0 t] == 8/9, {t, 270}, WorkingPrecision -> 20]]];
Print["Huang/Zhou-Zentralwerte, K_Up und K_Down bei M_Z und 10^12 GeV: ", InputForm[N[{kk[123/100000, 620/1000, 16826/100], kk[267/100, 5316/100, 2839], kk[56/100000, 283/1000, 8507/100], kk[124/100, 2476/100, 1194]}, 5]]];
