#!/usr/bin/env python3
"""Vergleicht die Zielaussagen einer Datei mit dem Gerüst und sucht verbotene Wörter.
Aufruf: pruefe.py <Geruestdatei> <Arbeitsdatei> [name1 name2 ...]  (ohne Namen: alle Aussagen des Gerüsts)"""
import re, sys
def aussagen(text):
    out = {}
    for m in re.finditer(r'^theorem\s+(\S+)(.*?):=\s*by\b', text, re.S | re.M):
        out[m.group(1)] = ' '.join((m.group(1) + m.group(2)).split())
    return out
g = aussagen(open(sys.argv[1]).read()); t = open(sys.argv[2]).read(); a = aussagen(t)
namen = sys.argv[3:] or list(g)
ok = True
for n in namen:
    if n not in g: print('NICHT IM GERUEST', n); ok = False; continue
    if n not in a: print('FEHLT   ', n); ok = False
    elif a[n] != g[n]: print('GEAENDERT', n); ok = False
    else: print('gleich  ', n)
for w in ['sorry', 'admit', 'native_decide', 'axiom ', 'unsafe', 'implemented_by', 'ofReduceBool']:
    c = len(re.findall(w, t))
    if c: print(f'VERBOTEN/OFFEN: "{w.strip()}" kommt {c}-mal vor')
print('ERGEBNIS:', 'Wortlaut gleich' if ok else 'ABWEICHUNG')
