"""k842: Registerzeilen des vollen Modells mit lambda = 1/sqrt(2) statt 2/3 (Setzungstausch Z4, Entscheidung des Autors 11.12.2026).
Nur die vier Zeilen des vollen Modells haengen an Z4 (Anhang A der Bestandsaufnahme). Modell: k525_modell.full_model, Massenfit je lambda neu."""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "abhaengigkeiten_modellgroessen_k525"))
sys.dont_write_bytecode = True
import k525_modell as m

MEAS = {"s12": (0.3036, 0.0064), "s13": (0.02248, 0.00056), "s23": (0.470, 0.017)}
base = {k: v[0] for k, v in m.INPUTS.items()}

def run(lam):
    p = dict(base); p["lam"] = lam
    return m.full_model(p)

if base is None:
    raise SystemExit("PARAMS nicht gefunden; Namen im Modell pruefen")
for name, lam in (("alt 2/3", 2 / 3), ("neu 1/sqrt2", 1 / math.sqrt(2))):
    o = run(lam)
    print(f"--- lambda = {name} = {lam:.12f}")
    for k in sorted(o):
        v = o[k]
        if isinstance(v, (int, float)):
            pull = f"  ({(v - MEAS[k][0]) / MEAS[k][1]:+.2f} sigma)" if k in MEAS else ""
            print(f"  {k:10s} {v:.9f}{pull}")
        else:
            print(f"  {k:10s} {v}")
