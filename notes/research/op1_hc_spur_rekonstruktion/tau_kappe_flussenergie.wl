o=23753295796592066435/10^20; ge=237447755370742792/10^18;
ar=4 Pi-2 o; f=(Pi/2-o)/ar;
r=(o-ge)/(o f);
Print[N[{r,ar/o,ar/(ar+o), (1-r)/r, ((1-r)/r) (ar/o)},15]];
Print[FullSimplify[(D[r0^2/(2 cd)+(1-r0)^2/(2 ca),r0]/.r0->cd/(ca+cd)),ca>0&&cd>0]];
