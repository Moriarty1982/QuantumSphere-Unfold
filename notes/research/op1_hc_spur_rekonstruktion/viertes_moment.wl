d = 2 a^4 + 3 b^4; w = 5 c^4 + 7 e^4;
dp = 2 (a/mu)^4 + 3 (b/mu)^4; wp = 5 (c/mu)^4 + 7 (e/mu)^4;
Print[FullSimplify[dp-wp-(d-w)/mu^4,mu>0]];
Print[FullSimplify[(dp-wp)/wp-(d-w)/w,mu>0 && w!=0]];
Print[FullSimplify[Series[Exp[-s x/mu],{s,0,4}] // Normal]];
Print[FullSimplify[(dp-wp)/(2(a/mu)^4+3(b/mu)^4)-(d-w)/d,mu>0 && d!=0]];
