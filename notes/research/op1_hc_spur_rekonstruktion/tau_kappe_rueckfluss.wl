gm=23753295796592066435/10^20; ge=237447755370742792/10^18; sg=37564/10^9;
area=Pi/2-gm; active=area/(4Pi-gm);
eps[o_]:=ArcCos[1-o/(2Pi)]/2;
Print[N[{(gm-ge)/(gm active),sg/(gm active),eps[gm] 180/Pi,eps[ge] 180/Pi,(eps[gm]-eps[ge]) 180/Pi,sg/(4 Pi Sin[2 eps[ge]]) 180/Pi},16]];
