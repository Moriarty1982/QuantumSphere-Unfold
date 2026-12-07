"""Befehlszeile: ``python -m wortsuche <befehl> …`` (aus ``tools/wortsuche``) oder ``python tools/wortsuche/wortsuche.py …``."""
from __future__ import annotations

import argparse
import json
import sys
import time

import numpy as np


def _p(*a):
    print(*a, flush=True)


def _ziele(texte):
    from .algebra import ziel_aus_text
    out = {}
    for t in texte:
        out[t] = ziel_aus_text(t)
        if not t.endswith("^-1"):
            out[t + "^-1"] = ziel_aus_text(t + "^-1")
    return out


def cmd_info(a):
    from .algebra import erzeuger, nullteiler
    from .symmetrie import automorphismen, bahn_vertreter
    from .woerter import vertauschen
    _p(f"Nullteiler-Diagonalen: {len(nullteiler())}, Erzeuger: {len(erzeuger())}")
    _p(f"Automorphismen (vorzeichenbehaftete Permutationen): {len(automorphismen())}")
    _p(f"Bahnen der Erzeuger: {len(bahn_vertreter(1))}, der Anfangspaare: {len(bahn_vertreter(2))}")
    _p(f"vertauschende Erzeuger-Paare (ohne g, g⁻¹): {int(vertauschen().sum()) // 2}")


def cmd_pruefe(a):
    from .algebra import parse_wort, wort_name, ziel_aus_text
    from .exakt import ganzzahliger_wert, gleich_ziel, wort_numerisch
    w = parse_wort(a.wort if a.wort else open(a.datei, encoding="utf-8").read())
    _p(f"Wort (Länge {len(w)}): {wort_name(w)}")
    if a.ziel:
        T = ziel_aus_text(a.ziel)
        _p(f"numerisch max. Abweichung zu {a.ziel}: {np.abs(wort_numerisch(w) - T).max():.1e}")
        _p(f"exakt == {a.ziel}: {gleich_ziel(w, T)}")
    m = ganzzahliger_wert(w)
    _p("ganzzahliger Wert:", "nein" if m is None else "ja (vorzeichenbehaftete Permutation)")


def cmd_suche(a):
    from .algebra import wort_name
    from .suche import MatrixSuche
    S = MatrixSuche(_ziele(a.ziel), b=a.tabelle)
    bereich = (a.von, a.bis) if a.von is not None else None
    for n in range(a.min, a.max + 1):
        erg = S.suche(n, symmetrie=not a.ohne_symmetrie, anfang_bereich=bereich, bericht=_p if a.laut else None)
        _p(erg.zeile(n))
        for w, name in erg.treffer[: a.zeige]:
            _p(f"  {name}: {wort_name(w)}")
        if erg.treffer and a.stopp:
            break


def cmd_kuerze(a):
    from .algebra import parse_wort, wort_name, ziel_aus_text
    from .exakt import gleich_ziel
    from .woerter import Guckloch, kuerzen
    w = parse_wort(a.wort if a.wort else open(a.datei, encoding="utf-8").read())
    r = kuerzen(w, Guckloch())
    _p(f"Länge {len(w)} -> {len(r)}: {wort_name(r)}")
    if a.ziel:
        _p(f"exakt == {a.ziel}: {gleich_ziel(r, ziel_aus_text(a.ziel))}")


def cmd_bibliothek(a):
    from .bibliothek import Bibliothek, kurz, spiegel6
    bib = Bibliothek.laden(a.aus) if a.aus else Bibliothek()
    bib.hinzu((), np.eye(16, dtype=np.int64), "leer", pruefen=False)
    if "kurz" in a.vorlage:
        kurz(a.kurz_max, bib, bericht=_p)
    if "spiegel6" in a.vorlage:
        spiegel6(bib, bericht=_p)
    bib.speichern(a.nach)
    _p(f"Bibliothek: {len(bib)} Bausteine -> {a.nach}")


def cmd_konjugation(a):
    from .algebra import W, wort_name
    from .bibliothek import Bibliothek
    from .suche import ebenen_suche
    from .woerter import Guckloch
    from .zuege import konjugations_suche, konjugatoren_aus_bibliothek, woerter_fuer
    K = a.ziel_k
    ks = [k for k in range(1, 16) if k != K] if not a.k else a.k
    bib = Bibliothek.laden(a.bibliothek) if a.bibliothek else None
    konj, woerter = {}, {}
    for k in ks:
        hs = []
        if bib is not None:
            hs += konjugatoren_aus_bibliothek(bib, k, K)
        for n in a.ebenen_laengen:
            hs += ebenen_suche(0, k, 0, K, n, bericht=_p)
        hs = list(dict.fromkeys(hs))
        konj[k] = hs
        for sig in (1, -1):
            if any(s == sig for s, _ in hs):
                woerter[(k, sig)] = woerter_fuer(W(k, inverse=(sig < 0)), a.wortlaenge, bericht=_p)
        _p(f"k = {k}: {len(hs)} Konjugatoren, Wörter {[len(woerter.get((k, s), [])) for s in (1, -1)]}")
    erg = konjugations_suche(K, konj, woerter, Guckloch(), bericht=_p, pruefen_top=a.top)
    for L, w in erg[: a.zeige]:
        _p(f"  Länge {L}: {wort_name(w)}")
    if a.json and erg:
        json.dump({"ziel": f"W{K}", "laenge": erg[0][0], "wort": wort_name(erg[0][1]).split(" ")},
                  open(a.json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def cmd_produkt(a):
    from .algebra import wort_name, ziel_aus_text
    from .bibliothek import Bibliothek
    from .woerter import Guckloch, kuerzen
    bib = Bibliothek.laden(a.bibliothek)
    T = ziel_aus_text(a.ziel)
    from .zuege import produkt_suche
    r = produkt_suche(T, bib, a.max_kosten, bericht=_p)
    if r is None:
        _p("kein Produkt gefunden")
        return
    _p(f"Produkt Länge {r[0]}: {wort_name(r[1])}")
    k = kuerzen(r[1], Guckloch())
    _p(f"gekürzt Länge {len(k)}: {wort_name(k)}")


def cmd_wolfram(a):
    from .algebra import parse_wort, ziel_aus_text
    from .wolfram import skript
    woerter, ziele = {}, {}
    for i, (w, z) in enumerate(zip(a.wort, a.ziel)):
        woerter[f"{z}#{i}"] = parse_wort(w)
        ziele[f"{z}#{i}"] = ziel_aus_text(z)
    txt = skript(woerter, ziele)
    if a.nach:
        open(a.nach, "w", encoding="utf-8").write(txt)
    else:
        sys.stdout.write(txt)


def main(argv=None):
    ap = argparse.ArgumentParser(prog="wortsuche", description="Such-Engine für exakte Wörter aus Nullteiler-Vierteldrehungen")
    sub = ap.add_subparsers(dest="befehl", required=True)
    s = sub.add_parser("info")
    s.set_defaults(f=cmd_info)
    s = sub.add_parser("pruefe", help="Wort exakt gegen Ziel prüfen")
    s.add_argument("wort", nargs="?")
    s.add_argument("--datei")
    s.add_argument("--ziel")
    s.set_defaults(f=cmd_pruefe)
    s = sub.add_parser("suche", help="vollständige Suche (Mitte-Treffen) nach Wörtern für W<k> (und Inverse)")
    s.add_argument("--ziel", nargs="+", default=["W8"])
    s.add_argument("--min", type=int, default=1)
    s.add_argument("--max", type=int, default=6)
    s.add_argument("--tabelle", type=int, default=3)
    s.add_argument("--von", type=int)
    s.add_argument("--bis", type=int)
    s.add_argument("--ohne-symmetrie", action="store_true")
    s.add_argument("--stopp", action="store_true", help="nach der ersten Länge mit Treffern aufhören")
    s.add_argument("--zeige", type=int, default=3)
    s.add_argument("--laut", action="store_true")
    s.set_defaults(f=cmd_suche)
    s = sub.add_parser("kuerze", help="Wort kürzen (frei, Vertauschungen, Guckloch)")
    s.add_argument("wort", nargs="?")
    s.add_argument("--datei")
    s.add_argument("--ziel")
    s.set_defaults(f=cmd_kuerze)
    s = sub.add_parser("bibliothek", help="Bibliothek ganzzahliger Bausteine bauen")
    s.add_argument("--vorlage", nargs="+", default=["kurz", "spiegel6"])
    s.add_argument("--kurz-max", type=int, default=4)
    s.add_argument("--aus")
    s.add_argument("--nach", required=True)
    s.set_defaults(f=cmd_bibliothek)
    s = sub.add_parser("konjugation", help="W_K = h W_k h⁻¹ aus Konjugatoren und Wörtern, gekürzt")
    s.add_argument("--ziel-k", type=int, default=8)
    s.add_argument("--k", type=int, nargs="*")
    s.add_argument("--bibliothek")
    s.add_argument("--ebenen-laengen", type=int, nargs="*", default=[])
    s.add_argument("--wortlaenge", type=int, default=6)
    s.add_argument("--top", type=int, default=20)
    s.add_argument("--zeige", type=int, default=3)
    s.add_argument("--json")
    s.set_defaults(f=cmd_konjugation)
    s = sub.add_parser("produkt", help="kürzestes Produkt von Bausteinen (Dijkstra)")
    s.add_argument("--ziel", default="W8")
    s.add_argument("--bibliothek", required=True)
    s.add_argument("--max-kosten", type=int, default=18)
    s.set_defaults(f=cmd_produkt)
    s = sub.add_parser("wolfram", help="Wolfram-Gegenprobe als .wl-Skript schreiben")
    s.add_argument("--wort", nargs="+", required=True)
    s.add_argument("--ziel", nargs="+", required=True)
    s.add_argument("--nach")
    s.set_defaults(f=cmd_wolfram)
    a = ap.parse_args(argv)
    t = time.time()
    a.f(a)
    _p(f"({time.time() - t:.0f} s)")


if __name__ == "__main__":
    main()
