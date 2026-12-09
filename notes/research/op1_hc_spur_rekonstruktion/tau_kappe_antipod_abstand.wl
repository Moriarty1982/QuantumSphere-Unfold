omega=23753295796592066435/10^20;
radius=ArcCos[1-omega/(2 Pi)];
dist=ArcCos[-1/Sqrt[3]];
centerToEdge=ArcSin[1/Sqrt[3]];
needed=dist-radius;
Print[N[180/Pi {radius,dist,centerToEdge,needed},17]];
Print[N[2 Pi (1-Cos[dist])/(4 Pi-omega),15]];
Print[FullSimplify[Cos[dist]+1/Sqrt[3]]];
