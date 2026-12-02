(* k578b (Gegenprobe H351): Schwingungen von M im Planck-Spalt, unabhaengig. *)
B = 0.5494056; gL = (1 + B^2)/(1 - B^2); hbarc = 1.973269804*^-16; MPl = 1.220890*^19; lP = 1.616255*^-35;
mgo = 2 Cosh[ArcTanh[B]]; m0o = Sqrt[2 - gL];
om = 125.20/mgo;
Print["omega (m_gap = m_H) = ", om, " GeV"];
Print["omega*eps (l_M, l_T L1, l_T L2): ", ScientificForm[om {1, Sqrt[gL], 1/Sqrt[gL]}/MPl, 4]];
Print["max ueber m_H, m_W, m_Z, v: ", ScientificForm[Max[Flatten[Outer[Times, {125.20, 80.3692, 91.1876, 246.21965}/mgo, {1, Sqrt[gL], 1/Sqrt[gL]}]]/MPl], 4]];
x = {Log[1/3.4*^-5]/(2 m0o), Log[1/8.6*^-27]/(2 m0o), Log[1/3.4*^-5]/(2 mgo), Log[1/8.6*^-27]/(2 mgo)};
Print["Schwellen x: ", x];
Print["eps_min (m): ", ScientificForm[x hbarc/om, 4], "; in l_P: ", ScientificForm[x hbarc/om/lP, 4]];
Print["omega_min bei eps = l_P (in M_Pl): ", x];
