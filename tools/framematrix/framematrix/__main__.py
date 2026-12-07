"""Befehlszeile:
  python -m framematrix matrix [--art zeit] [--konvention ott]
  python -m framematrix werkzeug wkb_gamow [--nach M] [--konvention ...]
  python -m framematrix liste
"""
import argparse

from .matrix import ARTEN, als_text
from .werkzeuge import REGISTER, werkzeug


def main(argv=None):
    p = argparse.ArgumentParser(prog="framematrix")
    sub = p.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("matrix")
    m.add_argument("--art", choices=ARTEN)
    m.add_argument("--konvention")
    w = sub.add_parser("werkzeug")
    w.add_argument("id")
    w.add_argument("--nach", default="M")
    w.add_argument("--konvention")
    sub.add_parser("liste")
    a = p.parse_args(argv)
    if a.cmd == "matrix":
        for art in ([a.art] if a.art else ARTEN):
            kon = a.konvention or ("landsberg" if art == "temperatur" else None)
            print(als_text(art, kon))
            print()
    elif a.cmd == "werkzeug":
        print(werkzeug(a.id).vorab_abschnitt(a.nach, a.konvention))
    else:
        for k, v in REGISTER.items():
            print(f"{k:<26} {v.heimat}  {v.status:<24} {v.name}")


if __name__ == "__main__":
    main()
