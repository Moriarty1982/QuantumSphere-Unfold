"""H518 (k749): zwei zulaessige Zaehlungen ueber einen dritten Frame verbinden.
Katalog laut Vorab_H518.md; Ausgabe k749_out.txt im selben Ordner."""
import os, itertools
import mpmath as mp
mp.mp.dps = 30
BETA = mp.mpf('0.5494056'); WIN = mp.mpf('3.5e-4')
spec = {'S': lambda j: mp.sqrt(j*(j+1)), 'E': lambda j: j+mp.mpf(1)/2}
wt = {'1': lambda j: 1, '2': lambda j: 2, '3': lambda j: 2*j+1}
def F(g, a, gam, jmax=None):
    if jmax is not None:
        return sum(g(mp.mpf(n)/2)*mp.e**(-2*mp.pi*gam*a(mp.mpf(n)/2)) for n in range(1, int(2*jmax)+1)) - 1
    return mp.nsum(lambda n: g(n/2)*mp.e**(-2*mp.pi*gam*a(n/2)), [1, mp.inf]) - 1
def solve(g, a, jmax=None):
    return mp.findroot(lambda x: F(g, a, x, jmax), (mp.mpf('0.02'), mp.mpf('1.5')), solver='illinois')
L = []
gam = {}
for s in spec:
    for w in wt:
        gam[s+w] = solve(wt[w], spec[s])
L.append('Katalog (unterscheidbare Punkte, alle Spins):')
for k, v in gam.items(): L.append(f'  {k}: gamma = {mp.nstr(v, 15)}')
abck = solve(wt['2'], spec['S'], jmax=mp.mpf('0.5'))
L.append(f'  Kontrolle ABCK (S2 nur j=1/2): gamma = {mp.nstr(abck,15)}, ln2/(pi sqrt3) = {mp.nstr(mp.log(2)/(mp.pi*mp.sqrt(3)),15)}')
L.append(f'  Kontrolle gamma_S2/ABCK = {mp.nstr(gam["S2"]/abck,15)}  -> V1 beta = {mp.nstr(mp.tanh(mp.acosh(gam["S2"]/abck)/2),12)}')
L.append(''); L.append(f'beta_sym = {BETA}, Fenster +-{WIN}; Ziel V2: r = 1/sqrt(1-b^2) = {mp.nstr(1/mp.sqrt(1-BETA**2),12)}, V1: r = cosh 2eta = {mp.nstr((1+BETA**2)/(1-BETA**2),12)}')
L.append('Paar (A/B, r>=1) | r | V1 beta=tanh(arcosh(r)/2) | V2 beta=tanh(arcosh r) | Treffer')
hits = []
for a, b in itertools.combinations(gam, 2):
    A, B = (a, b) if gam[a] >= gam[b] else (b, a)
    r = gam[A]/gam[B]
    b1 = mp.tanh(mp.acosh(r)/2); b2 = mp.tanh(mp.acosh(r))
    h = [n for n, x in (('V1', b1), ('V2', b2)) if abs(x-BETA) <= WIN]
    hits += [(A, B, n) for n in h]
    L.append(f'  {A}/{B} | {mp.nstr(r,10)} | {mp.nstr(b1,8)} | {mp.nstr(b2,8)} | {",".join(h) or "-"}')
L.append(''); L.append(f'Treffer K1: {hits if hits else "keiner"}')
# naechste Annaeherung
best = min(((abs(mp.tanh(mp.acosh(max(gam[a],gam[b])/min(gam[a],gam[b]))/k)-BETA), a, b, k) for a, b in itertools.combinations(gam,2) for k in (1,2)), key=lambda t: t[0])
L.append(f'Naechster Wert: {best[1]}/{best[2]} ({"V2" if best[3]==1 else "V1"}), |dbeta| = {mp.nstr(best[0],6)}')
# Rueckwaerts: welches gamma braeuchte ein zweiter Frame?
L.append(''); L.append('Rueckwaerts (nicht Teil des Urteils): gamma, das zu einer zulaessigen Regel als Partner noetig waere:')
for k, v in gam.items():
    L.append(f'  zu {k}: V1 {mp.nstr(v/((1+BETA**2)/(1-BETA**2)),8)} oder {mp.nstr(v*(1+BETA**2)/(1-BETA**2),8)}; V2 {mp.nstr(v*mp.sqrt(1-BETA**2),8)} oder {mp.nstr(v/mp.sqrt(1-BETA**2),8)}')
# K3: Registerzustaende der Frames in der Achse b_S (H297): rho = diag(1, x)/(1+x), x = t^2
L.append(''); L.append('K3: Registerzustand je Frame (H297, Achse b_S), Eigenbasis und Gewichte:')
for name, t in (('R', mp.mpf(0)), ('M', BETA), ('P', mp.mpf(1)), ('T', 1/BETA)):
    x = t**2
    p = (1/(1+x), x/(1+x))
    L.append(f'  {name}: t = {mp.nstr(t,8)}, Gewichte b_S-Ports {mp.nstr(p[0],6)} : {mp.nstr(p[1],6)}, quer (b_C) 0.5 : 0.5, Eigenbasis = Achse b_S fuer alle')
out = '\n'.join(L)+'\n'
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'k749_out.txt'), 'w').write(out)
print(out)
