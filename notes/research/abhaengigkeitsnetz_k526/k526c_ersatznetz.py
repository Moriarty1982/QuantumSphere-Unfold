"""k526 Teil 3 (Erkundung): ein frei trainiertes kleines neuronales Netz (MLP) als Vergleich.

Ein MLP 13 → 64 → 64 → 25 (tanh) lernt die Karte aus Stichproben: ln(Eingaben) in einer Umgebung von ±2 % um den Registerpunkt
(φ und Mischungsdaten ±2 %, K nur ±2·10⁻⁴, weil φ an K extrem hängt), Ziel ln(Ausgaben).  Geprüft wird, wie genau es Werte
und Elastizitäten wiedergibt.  Ein MLP direkt an die Messdaten zu trainieren ist nicht sinnvoll: es gibt nur etwa sechs Messwerte
gegen 25 Ausgaben und 13 Eingaben (unterbestimmt); deshalb wird das nicht gemacht.
Aufruf: python3 k526c_ersatznetz.py > k526c_out.txt
"""
import os, sys, time, warnings
warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from k526_netz import *

torch.manual_seed(526); rng = np.random.default_rng(526)
net = Netz(phi_aus_massen=False); X0 = x0()
span = np.array([2e-4 if n == "K" else 2e-2 for n in PAR])
def sample(n):
    U = rng.uniform(-1, 1, size=(n, len(PAR))) * span
    xs, ys = [], []
    for u in U:
        xx = X0 * torch.exp(t(u))
        try:
            yy = net(xx).detach()
        except Exception:
            continue
        if torch.all(yy > 0):
            xs.append(u); ys.append(torch.log(yy).numpy())
    return t(np.array(xs)), t(np.array(ys))
s = time.time()
Xtr, Ytr = sample(1500); Xte, Yte = sample(300)
print(f"Stichproben: {len(Xtr)} Training, {len(Xte)} Test ({time.time() - s:.0f} s)")
mu, sd = Ytr.mean(0), Ytr.std(0) + 1e-12
xs = t(span)
mlp = torch.nn.Sequential(torch.nn.Linear(13, 64), torch.nn.Tanh(), torch.nn.Linear(64, 64), torch.nn.Tanh(), torch.nn.Linear(64, 25))
opt = torch.optim.Adam(mlp.parameters(), lr=3e-3)
sched = torch.optim.lr_scheduler.StepLR(opt, 1500, 0.3)
for ep in range(6000):
    opt.zero_grad(); loss = ((mlp(Xtr / xs) - (Ytr - mu) / sd) ** 2).mean(); loss.backward(); opt.step(); sched.step()
pred = mlp(Xte / xs).detach() * sd + mu
rel = (torch.exp(pred - Yte) - 1).abs()
print(f"Training: Verlust {loss.item():.2e}; Test: mittlerer relativer Fehler {rel.mean():.1e}, größter {rel.max():.1e}")
var = (Yte - Yte.mean(0)).std(0)
print("  je Zeile: relativer Testfehler (Mittel) gegen Streuung der Zeile über die Stichprobe")
for k, n in enumerate(NAMES):
    print(f"    {n:28s} Fehler {rel[:, k].mean():.1e}   Streuung {var[k]:.1e}")
# Elastizitäten des MLP am Registerpunkt gegen exakt
z = torch.zeros(13, requires_grad=True)
Jm = torch.autograd.functional.jacobian(lambda u: mlp(u / xs) * sd + mu, torch.zeros(13)).numpy()
Ex = np.load(os.path.join(HERE, "k526_jacobi_autograd.npy"))
d = abs(Jm - Ex)
print(f"Elastizitäten des MLP gegen exakt (Autograd der Karte): mittlere Abweichung {d.mean():.2e}, größte {d.max():.2e} "
      f"({NAMES[np.unravel_index(d.argmax(), d.shape)[0]]} nach {PAR[np.unravel_index(d.argmax(), d.shape)[1]]})")
big = np.abs(Ex) > 0.1
print(f"  bei den großen Elastizitäten (|E| > 0,1, {big.sum()} Stück): mittlerer relativer Fehler {np.mean(d[big] / np.abs(Ex[big])):.1%}")
small = np.abs(Ex) < 1e-6
print(f"  bei den exakten Nullen ({small.sum()} Stück, die Karte hängt nicht davon ab): MLP gibt im Mittel |E| = {np.mean(np.abs(Jm[small])):.1e}")
print("Ende k526c.")
