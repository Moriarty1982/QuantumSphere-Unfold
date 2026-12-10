gm=23753295796592066435/10^20; gobs=237447755370742792/10^18;
gl=gm/(Log[2]/(Pi Sqrt[3])); eta=ArcCosh[gl]/2;
sig=37564/10^9;
Print[N[{gobs/gm,sig/gm,1-gobs/gm,eta,2eta,Pi/2,gobs/gm-1},15]];
Print[N[Table[{k,gm k,(gm k-gobs)/sig},{k,{1,eta,2eta,Pi/2}}],15]];
