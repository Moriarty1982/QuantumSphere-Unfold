"""H617 (k890): Zaehl-Leiter g_s(j) = 2^(1-s) (2j+1)^s fuer beide Naehen (Vorab c22b680c)."""
import mpmath as mp
mp.mp.dps = 40
NMAX = 2000  # n = 2j
a = lambda n: mp.sqrt(mp.mpf(n) / 2 * (mp.mpf(n) / 2 + 1))
A = [a(n) for n in range(1, NMAX + 1)]
def gam(s, area=A):
    f = lambda g: mp.fsum(mp.power(2, 1 - s) * mp.power(n + 1, s) * mp.exp(-2 * mp.pi * g * area[n - 1]) for n in range(1, NMAX + 1)) - 1
    return mp.findroot(f, 0.25)
gT = mp.log(2) / (mp.pi * mp.sqrt(3))
gM, gP = gam(0), gam(1)
DM = gM / gT; b = mp.sqrt((DM - 1) / (DM + 1))
res = []
def chk(t, ok): res.append(ok); print(("PASS " if ok else "FAIL ") + t)
print(f"gamma_T = {mp.nstr(gT, 25)}\ngamma_M = {mp.nstr(gM, 25)}\ngamma_P = {mp.nstr(gP, 25)}\nbeta_sym = {mp.nstr(b, 25)}")
chk("a: gamma_M, gamma_P wie H614", abs(gM / mp.mpf('0.237532957965921') - 1) < 1e-12 and abs(gP / mp.mpf('0.274066858232830') - 1) < 1e-12)
E = lambda s: b / 2 * mp.power(mp.sqrt(3) / 2, 1 - s)
hits = 0
for s in (2, mp.mpf(1) / 2, -1):
    g = gam(s); d = abs(g / E(s) - 1); h = d <= 3e-3; hits += h
    print(f"b: s = {mp.nstr(s, 3)}: gamma_s = {mp.nstr(g, 15)}, E = {mp.nstr(E(s), 15)}, delta = {mp.nstr(d, 6)} -> {'Treffer' if h else 'kein Treffer'}")
for s in (0, 1):
    print(f"   (Anker) s = {s}: gamma = {mp.nstr(gam(s), 15)}, E = {mp.nstr(E(s), 15)}, delta = {mp.nstr(abs(gam(s)/E(s)-1), 6)}")
chk(f"b: alle drei Treffer ({hits}/3)", hits == 3)
# Verlauf: lokaler Leiter-Quotient gamma_{s+1/2}/gamma_s
print("Verlauf gamma_s (Quotient je halbe Stufe):")
prev = None
for k in range(-4, 7):
    s = mp.mpf(k) / 2; g = gam(s)
    print(f"   s = {mp.nstr(s, 3):>5}: gamma = {mp.nstr(g, 12)}" + (f", gamma_s/gamma_(s-1/2) = {mp.nstr(g / prev, 10)}" if prev else ""))
    prev = g
print("(sqrt(3)/2)^(1/2) =", mp.nstr(mp.sqrt(mp.sqrt(3) / 2), 10))
# d: glatte Flaeche (nicht blind)
G = [mp.mpf(n + 1) / 2 for n in range(1, NMAX + 1)]
gTg = mp.log(2) / (2 * mp.pi); gMg, gPg = gam(0, G), gam(1, G)
DMg = gMg / gTg; bg = mp.sqrt((DMg - 1) / (DMg + 1))
print(f"d (glatt, nicht blind): gamma_M = {mp.nstr(gMg, 12)} (ln2/pi = {mp.nstr(mp.log(2)/mp.pi, 12)}), beta = {mp.nstr(bg, 12)}, "
      f"2 gamma_P/beta = {mp.nstr(2 * gPg / bg, 10)}, gamma_M/gamma_P = {mp.nstr(gMg / gPg, 10)}")
print(f"Summe: {sum(res)} PASS, {len(res) - sum(res)} FAIL")
