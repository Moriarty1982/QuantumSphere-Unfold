"""Befehlszeile:
  python -m framematrix matrix [--art zeit] [--konvention ott]
  python -m framematrix werkzeug wkb_gamow [--nach M] [--pfad "R,M M,T"] [--konvention ...]
  python -m framematrix pfad "R,M M,T,D_MT" [--konvention ...]     Transport längs Matrixkoordinaten
  python -m framematrix holonomie ["R,T" "R,M M,T"]                 Pfade mit gleichen Endpunkten vergleichen
  python -m framematrix erzeuger | liste
"""
import argparse

from .gruppoid import ARTEN, ERZEUGER, holonomie, holonomie_bericht, pfad_text, pruefe_erzeuger, transport
from .matrix import als_text
from .werkzeuge import REGISTER, werkzeug


def lies_pfad(text: str):
    return [tuple(k.split(",")) for k in text.split()]


def main(argv=None):
    p = argparse.ArgumentParser(prog="framematrix")
    sub = p.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("matrix")
    m.add_argument("--art", choices=ARTEN)
    m.add_argument("--konvention")
    w = sub.add_parser("werkzeug")
    w.add_argument("id")
    w.add_argument("--nach", default="M")
    w.add_argument("--pfad")
    w.add_argument("--konvention")
    pf = sub.add_parser("pfad")
    pf.add_argument("pfad")
    pf.add_argument("--konvention")
    h = sub.add_parser("holonomie")
    h.add_argument("pfade", nargs="*")
    sub.add_parser("erzeuger")
    sub.add_parser("liste")
    a = p.parse_args(argv)
    if a.cmd == "matrix":
        for art in ([a.art] if a.art else ARTEN):
            kon = a.konvention or ("landsberg" if art == "temperatur" else None)
            print(als_text(art, kon))
            print()
    elif a.cmd == "werkzeug":
        print(werkzeug(a.id).vorab_abschnitt(a.nach, a.konvention, lies_pfad(a.pfad) if a.pfad else None))
    elif a.cmd == "pfad":
        t = transport(lies_pfad(a.pfad), a.konvention)
        print(f"{pfad_text(t.pfad)}: {t.von} → {t.nach}")
        for art in ARTEN:
            f = "—" if t.faktoren[art] is None else f"{t.faktoren[art]:.7f}"
            print(f"  {art:<15} {f:>12}  [{t.status[art]}] {t.hinweise[art]}")
        print("  Prämissen: " + ("; ".join(t.praemissen) or "—"))
    elif a.cmd == "holonomie":
        if not a.pfade:
            print(holonomie_bericht())
        else:
            if len(a.pfade) != 2:
                p.error("genau zwei Pfade angeben")
            r = holonomie(lies_pfad(a.pfade[0]), lies_pfad(a.pfade[1]))
            print("trivial" if r.trivial else r)
    elif a.cmd == "erzeuger":
        fehler = pruefe_erzeuger()
        for e in ERZEUGER.values():
            dom = ", ".join(f"{x}→{y}" for x, y in e.domaene.items())
            print(f"{e.name:<8} {e.art:<8} {dom:<16} [{e.status}] {'; '.join(e.praemissen)}")
        print("Lageprüfung: " + ("gut" if not fehler else "; ".join(fehler)))
    else:
        for k, v in REGISTER.items():
            print(f"{k:<26} {v.heimat}  {v.status:<24} {v.name}")


if __name__ == "__main__":
    main()
