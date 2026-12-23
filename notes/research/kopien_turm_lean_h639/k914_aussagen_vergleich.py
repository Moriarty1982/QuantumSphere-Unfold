#!/usr/bin/env python3
"""k914: Sind die vorab festgeschriebenen Lean-Aussagen (H639) mit unverändertem Wortlaut bewiesen?

Vergleicht die fertigen Dateien textlich mit dem Gerüst (84 Zielaussagen) und mit dem
Ergänzungsgerüst (später festgelegte Aussagen). Mit `--lean-pruefung OUT.lean` entsteht
zusätzlich eine Lean-Datei, die jede Aussage des Gerüsts an neutraler Stelle neu elaboriert und
prüft, dass der fertige Satz genau sie beweist. Mit `--lean-axiome OUT.lean` entsteht eine
Lean-Datei mit `#print axioms` für jede Aussage des Gerüsts. Nur Python-Standardbibliothek.
Exit-Code 0 genau dann, wenn alle mit [hart] markierten Prüfungen bestehen.

Eigener Modus `--axiome LOG`: liest die Ausgabe der Axiom-Datei und prüft, dass jede Aussage des
Gerüsts darin vorkommt und nur an `propext`, `Classical.choice` und `Quot.sound` hängt. In
diesem Modus läuft nur diese Prüfung.

Geprüft werden genau die zwölf Dateien des Tests (Grund, zehn Zieldateien, Ergaenzung). Weitere
Lean-Dateien im selben Ordner, etwa aus späteren Tests, werden nur genannt und nicht geprüft.

Grenze: Der Textvergleich prüft keine Beweise und keine Axiome; das tun der Lean-Build, die
Lean-Prüfdatei und die Axiom-Prüfung der CI.
"""

import argparse
import hashlib
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]

ZIEL = ["Struktur", "Vorzeichen", "Algebra", "Chi", "Komponenten", "Tupel", "Zaehlsatz", "Typ",
        "Koerper", "Gesamt"]
ZUSATZ = "Ergaenzung"

VERBOTEN = ["sorry", "admit", "native_decide", "axiom", "unsafe", "implemented_by",
            "ofReduceBool"]

# Zeilenanfänge, die in Prüfung 6 nicht als „Zusatz“ aufgeführt werden.
UEBLICH = ("theorem ", "private theorem ", "/--", "/-!", "-/", "--")

# Öffentliche Deklarationen, die außerhalb des Gerüsts nicht vorkommen dürfen. `theorem` und
# `lemma` stehen dabei für Sätze hinter Modifikatoren (`protected theorem`, `@[simp] theorem`).
DEKLARATION = re.compile(
    r"(?:(?:def|instance|abbrev|structure|inductive|class|opaque|notation|macro|syntax|elab|"
    r"macro_rules|declare_syntax_cat|export|theorem|lemma|alias|example|mutual|"
    r"deriving\s+instance)(?![\w'])|infix|prefix|postfix|initialize|builtin_initialize)")
# Modifikatoren, die vor dem Schlüsselwort stehen können; `private` und `local` fehlen mit Absicht.
MODIFIKATOR = re.compile(
    r"(?:(?:noncomputable|protected|nonrec|partial|scoped)\s+"
    r"|(?:set_option|open)\s+[^\n]*?\s+in(?:\s+|$))")

NAMENSRAUM = "QSFormal.Kopienturm"
ERLAUBTE_AXIOME = ("propext", "Classical.choice", "Quot.sound")

SATZ = re.compile(r"^theorem[ \t]+([^\s:({\[]+)", re.M)
ENDE = re.compile(r":=\s*by\s*\n")

KLAMMERN = {"(": ")", "[": "]", "{": "}", "⦃": "⦄", "⟨": "⟩"}


def zeige(p):
    """Pfad ohne absolute Anteile: relativ zum Repo, sonst die letzten drei Bestandteile."""
    p = Path(p).resolve()
    try:
        return p.relative_to(REPO).as_posix()
    except ValueError:
        return "/".join([t for t in p.parts if t != p.anchor][-3:])


def maske(text):
    """Ersetzt Kommentare durch Leerzeichen (Positionen und Zeilen bleiben erhalten).

    Gibt den maskierten Text und die Spannen (Anfang, Ende) der Blockkommentare zurück."""
    aus = list(text)
    spannen = []
    i, n = 0, len(text)

    def leeren(a, b):
        for k in range(a, b):
            if aus[k] != "\n":
                aus[k] = " "

    while i < n:
        if text.startswith("/-", i):
            tiefe, k = 1, i + 2
            while k < n and tiefe:
                if text.startswith("/-", k):
                    tiefe, k = tiefe + 1, k + 2
                elif text.startswith("-/", k):
                    tiefe, k = tiefe - 1, k + 2
                else:
                    k += 1
            spannen.append((i, k))
            leeren(i, k)
            i = k
        elif text.startswith("--", i):
            k = text.find("\n", i)
            k = n if k < 0 else k
            leeren(i, k)
            i = k
        elif text[i] == '"':
            k = i + 1
            while k < n and text[k] != '"':
                k += 2 if text[k] == "\\" else 1
            i = k + 1
        else:
            i += 1
    return "".join(aus), spannen


def norm(text):
    return " ".join(text.split())


class Datei:
    """Eine Lean-Datei; eine fehlende Datei verhält sich wie eine leere."""

    def __init__(self, pfad):
        self.pfad = pfad
        self.da = pfad.is_file()
        self.text = pfad.read_text(encoding="utf-8") if self.da else ""
        self.code, self.spannen = maske(self.text)
        # Öffentliche Sätze: `theorem NAME` in Spalte 0, außerhalb von Kommentaren.
        self.saetze = {}
        for m in SATZ.finditer(self.code):
            self.saetze.setdefault(m.group(1), m.start())

    def importe(self):
        return [z.rstrip() for z in self.code.split("\n") if z.startswith("import ")]

    def kommentar(self, name):
        davor = len(self.text[: self.saetze[name]].rstrip())
        for a, b in self.spannen:
            if b == davor and self.text.startswith("/--", a):
                return norm(self.text[a:b])
        return ""


def aussage(datei, name):
    """Wortlaut einer Aussage des Gerüsts: von `theorem` bis vor das erste `:= by` am Zeilenende."""
    a = datei.saetze[name]
    m = ENDE.search(datei.text, a)
    if not m or SATZ.search(datei.code, a + 1, m.start()):
        raise ValueError(f"{zeige(datei.pfad)}: Aussage `{name}` endet nicht auf `:= by`")
    return datei.text[a : m.start()].rstrip()


def passt(fertig, name, wortlaut):
    if name not in fertig.saetze:
        return False
    return norm(fertig.text[fertig.saetze[name] :]).startswith(norm(wortlaut) + " :=")


def zusatzzeilen(geruest, fertig):
    alt = set(geruest.text.split("\n"))
    return [z for z in fertig.text.split("\n")
            if z.strip() and not z[0].isspace() and z not in alt and not z.startswith(UEBLICH)]


def ohne_vorspann(zeile):
    """Entfernt Attribute und Modifikatoren am Zeilenanfang."""
    rest = zeile.strip()
    while True:
        if rest.startswith("@["):
            tiefe, k = 0, 1
            while k < len(rest):
                tiefe += {"[": 1, "]": -1}.get(rest[k], 0)
                k += 1
                if tiefe == 0:
                    break
            nach = rest[k:].strip()
            if not nach:
                return rest  # Attribut allein in der Zeile: gilt als Fund
            rest = nach
            continue
        m = MODIFIKATOR.match(rest)
        if m and m.end():
            rest = rest[m.end() :]
            continue
        return rest


def verbotene_deklarationen(geruest, fertig):
    """Neue öffentliche Deklarationen, gesucht im Text ohne Kommentare, auch eingerückt."""
    alt = {z.rstrip() for z in geruest.code.split("\n")}
    funde = []
    for z in fertig.code.split("\n"):
        z = z.rstrip()
        if not z or z in alt:
            continue
        spalte0 = not z[0].isspace()
        if spalte0 and z.startswith("theorem "):
            continue  # Prüfung 2
        rest = ohne_vorspann(z)
        if DEKLARATION.match(rest) or rest.startswith("@["):
            funde.append(z)
    return funde


def zerlege(name, wortlaut):
    """Teilt eine Aussage in Binder (wörtlich) und Folgerung."""
    i = wortlaut.index(name, len("theorem")) + len(name)
    n = len(wortlaut)

    def leer(k):
        while k < n and wortlaut[k].isspace():
            k += 1
        return k

    i = leer(i)
    anfang = ende = i
    while i < n and wortlaut[i] in KLAMMERN:
        stapel = [KLAMMERN[wortlaut[i]]]
        i += 1
        while i < n and stapel:
            c = wortlaut[i]
            if c in KLAMMERN:
                stapel.append(KLAMMERN[c])
            elif c in KLAMMERN.values():
                if c != stapel.pop():
                    raise ValueError(f"`{name}`: Klammern passen nicht")
            i += 1
        if stapel:
            raise ValueError(f"`{name}`: Klammer nicht geschlossen")
        ende = i
        i = leer(i)
    if i >= n or wortlaut[i] != ":":
        raise ValueError(f"`{name}`: nach den Bindern fehlt `:`")
    folgerung = wortlaut[i + 1 :].lstrip(" \t").lstrip("\n").rstrip()
    return wortlaut[anfang:ende], folgerung


def beispiel(name, wortlaut):
    binder, folgerung = zerlege(name, wortlaut)

    def block(t):
        # relative Einrückung der Folgezeilen bleibt erhalten
        return "\n".join("    " + z.rstrip() if z.strip() else "" for z in t.split("\n"))

    if not folgerung.startswith(" "):
        folgerung = folgerung.strip()
    if binder:
        return f"example : ∀\n{block(binder)},\n{block(folgerung)} :=\n  @{name}\n"
    return f"example : (\n{block(folgerung)}) :=\n  @{name}\n"


def lean_datei(geruestdateien):
    aus = [
        "import QSFormal.Kopienturm.Ergaenzung",
        "",
        "/-! generated by k914_aussagen_vergleich.py, do not edit.",
        "Jedes `example` nimmt den Wortlaut aus dem Gerüst und belegt ihn mit dem fertigen Satz. -/",
        "",
        "set_option linter.unusedVariables false",
        "",
        "namespace QSFormal.Kopienturm",
        "",
    ]
    anzahl = 0
    for stamm, datei in geruestdateien:
        kopf = []
        for z in datei.code.split("\n"):
            if z.startswith(("open ", "attribute ")):
                kopf.append(z.rstrip())
            elif z.startswith(("variable", "universe", "set_option", "section")):
                raise ValueError(f"{zeige(datei.pfad)}: Kopfzeile nicht unterstützt: {z}")
        aus += [f"section {stamm}", *kopf, ""]
        for name in sorted(datei.saetze, key=datei.saetze.get):
            aus.append(beispiel(name, aussage(datei, name)))
            anzahl += 1
        aus += [f"end {stamm}", ""]
    aus += ["end QSFormal.Kopienturm", ""]
    return "\n".join(aus), anzahl


def axiom_datei(namen):
    aus = ["import QSFormal.Kopienturm.Ergaenzung", "",
           "/-! generated by k914_aussagen_vergleich.py, do not edit. -/", ""]
    aus += [f"#print axioms {NAMENSRAUM}.{name}" for name in namen]
    return "\n".join(aus) + "\n"


def axiome_pruefen(pfad, namen):
    """Prüft die Ausgabe von `#print axioms` für die Aussagen des Gerüsts. Gibt 0 oder 1 zurück."""
    print("k914: Axiome der vorab festgeschriebenen Lean-Aussagen (H639)")
    print(f"Ausgabe:            {zeige(pfad)}")
    print("erlaubt:            " + ", ".join(ERLAUBTE_AXIOME))
    text = pfad.read_text(encoding="utf-8") if pfad.is_file() else ""
    gefunden = {}
    for m in re.finditer(r"'([^']+)' depends on axioms:\s*\[([^\]]*)\]", text):
        gefunden[m.group(1)] = tuple(a.strip() for a in m.group(2).split(",") if a.strip())
    for m in re.finditer(r"'([^']+)' does not depend on any axioms", text):
        gefunden[m.group(1)] = ()
    fehlend, fremd, mengen = [], [], {}
    for name in namen:
        voll = f"{NAMENSRAUM}.{name}"
        if voll not in gefunden:
            fehlend.append(name)
            continue
        ax = gefunden[voll]
        rest = [a for a in ax if a not in ERLAUBTE_AXIOME]
        if rest:
            fremd.append(f"{name}: " + ", ".join(rest))
        schluessel = ", ".join(a for a in ERLAUBTE_AXIOME if a in ax) or "(keine Axiome)"
        mengen[schluessel] = mengen.get(schluessel, 0) + 1
    print("\n[hart] Jede Aussage des Gerüsts kommt vor und hängt nur an erlaubten Axiomen")
    for schluessel in sorted(mengen, key=lambda k: (-mengen[k], k)):
        print(f"  {mengen[schluessel]:3d} Aussagen: {schluessel}")
    for x in fehlend:
        print(f"  NICHT OK: {x} (fehlt in der Ausgabe)")
    for x in fremd:
        print(f"  NICHT OK: {x}")
    ok = bool(namen) and not fehlend and not fremd
    print()
    for name, wert in (
        ("AXIOME_AUSSAGEN", len(namen)),
        ("AXIOME_FEHLEND", len(fehlend)),
        ("AXIOME_NICHT_ERLAUBT", len(fremd)),
        ("AXIOME_ERGEBNIS", "OK" if ok else "NICHT OK"),
    ):
        print(f"{name} = {wert}")
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser(description="Wortlautvergleich der Lean-Aussagen (H639).")
    ap.add_argument("--fertig", type=Path, default=REPO / "formal" / "QSFormal" / "Kopienturm")
    ap.add_argument("--geruest", type=Path, default=HERE / "geruest" / "QSFormal" / "Kopienturm")
    ap.add_argument("--ergaenzung-geruest", type=Path,
                    default=HERE / "ergaenzung_geruest" / "QSFormal" / "Kopienturm")
    ap.add_argument("--lean-pruefung", type=Path)
    ap.add_argument("--lean-axiome", type=Path)
    ap.add_argument("--axiome", type=Path,
                    help="nur die Ausgabe der Axiom-Datei prüfen, kein Wortlautvergleich")
    args = ap.parse_args()

    if args.axiome:
        namen = []
        for pfad in ([args.geruest / f"{s}.lean" for s in ZIEL]
                     + [args.ergaenzung_geruest / f"{ZUSATZ}.lean"]):
            d = Datei(pfad)
            namen += sorted(d.saetze, key=d.saetze.get)
        return axiome_pruefen(args.axiome, namen)

    print("k914: Wortlautvergleich der vorab festgeschriebenen Lean-Aussagen (H639)")
    print(f"fertig:             {zeige(args.fertig)}")
    print(f"Gerüst:             {zeige(args.geruest)}")
    print(f"Ergänzungsgerüst:   {zeige(args.ergaenzung_geruest)}")

    fehler = []
    geruestpfade = {s: args.geruest / f"{s}.lean" for s in ZIEL}
    geruestpfade[ZUSATZ] = args.ergaenzung_geruest / f"{ZUSATZ}.lean"
    geruestpfade["Grund"] = args.geruest / "Grund.lean"
    staemme = ["Grund", *ZIEL, ZUSATZ]
    weitere = sorted(p.relative_to(args.fertig).with_suffix("").as_posix()
                     for p in args.fertig.rglob("*.lean"))
    weitere = [s for s in weitere if s not in staemme]
    geruest = {s: Datei(geruestpfade[s]) for s in staemme}
    fertig = {s: Datei(args.fertig / f"{s}.lean") for s in staemme}

    for s in staemme:
        if not geruest[s].da:
            fehler.append(f"Gerüstdatei fehlt: {s}.lean")
        if not fertig[s].da:
            fehler.append(f"fertige Datei fehlt: {s}.lean")
        if s != "Grund" and geruest[s].da and not geruest[s].saetze:
            fehler.append(f"Gerüstdatei ohne Aussage: {s}.lean")
    if weitere:
        print("Weitere Dateien ohne Gerüst (nicht Teil dieses Vergleichs): "
              + ", ".join(f"{s}.lean" for s in weitere))

    zahl = {"ziel": [0, 0], "zusatz": [0, 0]}
    print("\n[1] [hart] Jede Aussage des Gerüsts steht mit gleichem Wortlaut in der fertigen Datei")
    for s in ZIEL + [ZUSATZ]:
        k = "zusatz" if s == ZUSATZ else "ziel"
        schlecht = []
        for name in sorted(geruest[s].saetze, key=geruest[s].saetze.get):
            try:
                ok = passt(fertig[s], name, aussage(geruest[s], name))
            except ValueError as e:
                fehler.append(str(e))
                ok = False
            if not ok:
                art = "geändert" if name in fertig[s].saetze else "fehlt"
                schlecht.append(f"{name} ({art})")
        g = len(geruest[s].saetze)
        zahl[k][0] += g
        zahl[k][1] += g - len(schlecht)
        print(f"  {s}.lean: {g - len(schlecht)}/{g} unverändert")
        for x in schlecht:
            print(f"    NICHT OK: {x}")

    print("\n[2] [hart] Keine öffentlichen Sätze ohne Gerüst")
    # Grund.lean ist Sache von Prüfung 7 (byte-gleich).
    ohne = [f"{s}.lean: {name}" for s in ZIEL + [ZUSATZ]
            for name in fertig[s].saetze if name not in geruest[s].saetze]
    for x in ohne:
        print(f"  NICHT OK: {x}")
    print(f"  Anzahl: {len(ohne)}")

    print("\n[3] [hart] Verbotene Wörter (auch in Kommentaren): " + ", ".join(VERBOTEN))
    woerter = 0
    for s in staemme:
        funde = {w: len(re.findall(rf"\b{w}\b", fertig[s].text)) for w in VERBOTEN}
        n = sum(funde.values())
        woerter += n
        details = ", ".join(f"{w}: {c}" for w, c in funde.items() if c)
        print(f"  {s}.lean: {n}" + (f"  NICHT OK ({details})" if n else ""))

    print("\n[4] [hart] Gleiche import-Zeilen in gleicher Reihenfolge")
    importe = [s for s in staemme if geruest[s].importe() != fertig[s].importe()]
    for s in importe:
        print(f"  NICHT OK: {s}.lean")
    print(f"  Dateien mit geänderten Importen: {len(importe)}")

    print("\n[5] [info] Sätze mit geändertem Doc-Kommentar")
    kommentare = [f"{s}.lean: {name}" for s in ZIEL + [ZUSATZ]
                  for name in sorted(geruest[s].saetze, key=geruest[s].saetze.get)
                  if name in fertig[s].saetze
                  and geruest[s].kommentar(name) != fertig[s].kommentar(name)]
    for x in kommentare:
        print(f"  {x}")
    print(f"  Anzahl: {len(kommentare)}")

    print("\n[6] [info] Zusätze außerhalb von Beweisen (Zeilen in Spalte 0, die das Gerüst "
          "nicht hat)")
    for s in staemme:
        zeilen = zusatzzeilen(geruest[s], fertig[s])
        print(f"  {s}.lean: {len(zeilen)}")
        for z in zeilen:
            print(f"    | {z[:110]}")
    print("\n    [hart] darunter keine öffentlichen Deklarationen außer Sätzen aus dem Gerüst")
    dekl = 0
    for s in staemme:
        for z in verbotene_deklarationen(geruest[s], fertig[s]):
            dekl += 1
            print(f"  NICHT OK: {s}.lean: {z[:110]}")
    print(f"  Anzahl: {dekl}")

    print("\n[7] [hart] Grund.lean ist byte-gleich")
    hashes = []
    for titel, d in (("Gerüst", geruest["Grund"]), ("fertig", fertig["Grund"])):
        h = hashlib.sha256(d.pfad.read_bytes()).hexdigest() if d.da else "(Datei fehlt)"
        hashes.append(h)
        print(f"  sha256 {titel}: {h}")
    grund = int(geruest["Grund"].da and fertig["Grund"].da and hashes[0] == hashes[1])

    if args.lean_pruefung:
        try:
            text, anzahl = lean_datei([(s, geruest[s]) for s in ZIEL + [ZUSATZ]])
            args.lean_pruefung.write_text(text, encoding="utf-8")
            print(f"\nLean-Prüfdatei geschrieben: {zeige(args.lean_pruefung)} ({anzahl} example)")
        except ValueError as e:
            fehler.append(f"Lean-Prüfdatei: {e}")

    if args.lean_axiome:
        namen = [name for s in ZIEL + [ZUSATZ]
                 for name in sorted(geruest[s].saetze, key=geruest[s].saetze.get)]
        args.lean_axiome.write_text(axiom_datei(namen), encoding="utf-8")
        print(f"Lean-Axiomdatei geschrieben: {zeige(args.lean_axiome)} ({len(namen)} Aussagen)")

    if fehler:
        print("\nWeitere Fehler [hart]:")
        for x in fehler:
            print(f"  NICHT OK: {x}")

    (zg, zu), (eg, eu) = zahl["ziel"], zahl["zusatz"]
    ok = (not fehler and zg == zu and eg == eu and not ohne and not woerter and not importe
          and not dekl and grund)
    print()
    for name, wert in (
        ("ZIEL_AUSSAGEN_GERUEST", zg),
        ("ZIEL_AUSSAGEN_UNVERAENDERT", zu),
        ("ZIEL_AUSSAGEN_GEAENDERT_ODER_FEHLEND", zg - zu),
        ("ZUSATZ_AUSSAGEN_GERUEST", eg),
        ("ZUSATZ_AUSSAGEN_UNVERAENDERT", eu),
        ("ZUSATZ_AUSSAGEN_GEAENDERT_ODER_FEHLEND", eg - eu),
        ("OEFFENTLICHE_AUSSAGEN_OHNE_GERUEST", len(ohne)),
        ("VERBOTENE_WOERTER", woerter),
        ("IMPORTE_GEAENDERT", len(importe)),
        ("OEFFENTLICHE_ZUSATZDEKLARATIONEN", dekl),
        ("GRUND_IDENTISCH", grund),
        ("KOMMENTARE_GEAENDERT", len(kommentare)),
        ("WEITERE_DATEIEN_UNGEPRUEFT", len(weitere)),
        ("ERGEBNIS", "OK" if ok else "NICHT OK"),
    ):
        print(f"{name} = {wert}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
