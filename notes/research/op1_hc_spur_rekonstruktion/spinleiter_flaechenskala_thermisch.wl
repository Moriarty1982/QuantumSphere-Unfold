gm=(Log[2]/(Pi Sqrt[3])) (1864119526555581/10^15);
b=1358911923276572/10^18;
d=b/(2Pi gm);
area=4Pi gm Exp[Pi gm d]/(Exp[Pi gm d]-1)^2;
Print[N[{d,area,Sqrt[area/(4Pi)],4/(Pi gm d^2),Sqrt[4/(Pi gm 10^122)],Sqrt[2Pi gm d]},16]];
