#!/usr/bin/env python3
"""Batch-Prüfung der Ergebnis-Notizen (H-Tests) über die Anthropic Message Batches API.

Teilbefehle:
  plan     Trockenlauf: Notizen finden, lokale Vorprüfung, Tokens und Kosten schätzen. Kein API-Aufruf, kein Schlüssel nötig.
  submit   Batch an die API schicken (Schlüssel aus ANTHROPIC_API_KEY oder `ant auth login`). Schreibt <out>/batch.json.
  status   Stand eines Batches abfragen.
  collect  Ergebnisse abholen, Berichte je Notiz (JSON + Markdown) und Zusammenfassung schreiben.

Der Schlüssel wird nie gespeichert oder geschrieben. Siehe README.md.
"""
from __future__ import annotations

import argparse
import json
import random
import re
import sys
import time
from dataclasses import dataclass, field
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
RESEARCH = REPO / "notes" / "research"
SEED_LISTE = RESEARCH / "Seed_Liste.md"

# USD je 1 Mio. Tokens (Standardpreis, Stand Skill-Cache 2026-11-03); der Batch gibt 50 % Rabatt.
PREISE = {
    "claude-haiku-5-5": {"in": 0.10, "out": 0.50},
    "claude-sonnet-5-5": {"in": 2.00, "out": 10.00},
}
DEFAULT_MODEL = "claude-haiku-5-5"
BATCH_RABATT = 0.5
ZEICHEN_PRO_TOKEN = 3.0  # konservativ für deutschen Text mit Formeln
MAX_ERGEBNIS = 24000
MAX_VORAB = 10000
MAX_OUT = 4000  # Denken zählt bei Haiku 5.5 mit
SEED_KOPF = 9000

PRUEFPUNKTE = ["widerspruch", "nummern", "statuszeilen", "seed_register"]

SYSTEM_REGELN = """Du prüfst Ergebnis-Notizen eines Forschungsrepositories (Quantum Sphaera Companion, Hypothesentests H<n>, Rechnungen k<n>).
Du bist ein strenger, nüchterner Lektor, kein Physiker: du beurteilst nicht, ob die Physik stimmt, sondern ob die Notiz in sich und zu den Regeln des Repos konsistent ist.
Antworte auf Deutsch. Melde nur Befunde, die du am Text belegen kannst (wörtliches Kurzzitat, höchstens 160 Zeichen). Im Zweifel nicht melden.

Regeln des Repos (Auszug):
- Jeder Test mit Entscheidungskriterium hat eine Vorab-Notiz, die vor der Rechnung festgeschrieben wird. Das Urteil der Ergebnis-Notiz muss sich aus dem Vorab-Kriterium ergeben.
- Urteile: „trägt“ / „trägt teilweise“ / „widerlegt“ / „nur umbenannt“ (auch „nach Vorab-Regel“ oder „nach Wortlaut“ ergänzt). „Umbenennen zählt nicht“ als Herleitung.
- Offen trennen: hergeleitet / gesetzt (Postulat, Setzung) / gemessene Eingabe / nachträglich gefunden / rückwärts bestimmt. „Nicht blind“ muss offen gesagt werden, wenn das Ergebnis vor der Rechnung feststand.
- Jede Ergebnis-Notiz nennt, ob die Seed-Liste gleich geblieben, gesunken oder gestiegen ist (Seed-Liste = Zahlen, Bits, Setzungen; ein Eintrag fällt nur weg, wenn er hergeleitet ist, nicht durch Umbenennen).
- Das Vorhersage-Register der veröffentlichten Version bleibt eingefroren; Änderungen stehen nur in einer neuen Version mit Begründung. Offene Probleme OP1–OP5 dürfen nicht als geschlossen dargestellt werden.
- H-Nummern (Hypothesen) und k-Nummern (Rechnungen) sind je einmalig; Doppelvergaben sind Fehler. Notizen nennen Rechenwerkzeug, Ausgabe-Dateien und Grenzen des Ergebnisses.
- Nachträglich Hinzugefügtes (Nachtrag, „c“-Teile) muss als nachträglich gekennzeichnet sein.
- Die Seed-Liste unten ist der HEUTIGE Stand. Eine Notiz nennt den Stand ihrer eigenen Runde (die Zahl der Setzungen, Bits und Zahlen war früher größer, z. B. 7/2/11 bis v5-r08, 7/2/9 bis v5-r22, 6/1/9 in v5-r23 bis v5-r25, 6/1/8 ab v5-r26). Melde eine abweichende Zählung nur, wenn sie innerhalb der Notiz selbst nicht zu ihrem Datum passt, nicht als Abweichung zur heutigen Liste.
- Mehrere Zähler in einer Notiz (z. B. Prüfungen je Werkzeug oder Teil) sind kein Widerspruch, wenn sie verschiedene Läufe oder Formulierungen betreffen.
- Schwere „hoch“ nur bei einem belegbaren Widerspruch in Zahlen oder Urteil, den das Kurzzitat zeigt. Auslegungsfragen, die die Notiz selbst offen benennt (z. B. „Urteilsvorschlag“ gegen „Urteil“), sind höchstens „niedrig“.

Prüfpunkte:
1. widerspruch: Widerspruch zwischen Vorab-Kriterium (Teile a, b, c; erfüllt/nicht erfüllt) und dem Urteil bzw. der Zusammenfassung in der Ergebnis-Notiz; interne Widersprüche (Zahlen, Zähler wie „3 von 5“, Teilurteile gegen Gesamturteil).
2. nummern: falsche, fehlende oder auffällig doppelte H-/k-Nummern, Verweise auf Nummern, die erkennbar nicht passen. Die lokale Vorprüfung unten liefert Hinweise; bewerte sie, erfinde keine.
3. statuszeilen: fehlende Pflichtangaben: Datum, Verweis auf Vorab-Notiz, Urteil, Aussage zur Seed-Liste, Trennung hergeleitet/gesetzt/nachträglich, Rechenwerkzeug und Ausgabedatei, Grenzen.
4. seed_register: Abweichungen zur Seed-Liste oder zum Register (z. B. Zahl der Einträge ändert sich ohne Herleitung, Register als geändert behauptet, OP als geschlossen).

Ausgabe: genau ein JSON-Objekt ohne Umgebungstext und ohne Code-Zaun:
{"notiz": "<Pfad>", "gesamt": "ok" | "auffaellig" | "fehlerhaft",
 "befunde": [{"punkt": "widerspruch"|"nummern"|"statuszeilen"|"seed_register", "schwere": "hoch"|"mittel"|"niedrig", "beschreibung": "...", "beleg": "<Kurzzitat>"}],
 "kurz": "<ein Satz>"}
„fehlerhaft“ nur bei klaren Widersprüchen oder Fehlern, „auffaellig“ bei kleineren Mängeln. Keine Befunde ⇒ leere Liste und „ok“."""


@dataclass
class Notiz:
    pfad: Path
    h_ids: list[str] = field(default_factory=list)
    k_ids: list[str] = field(default_factory=list)
    vorab: Path | None = None
    hinweise: list[str] = field(default_factory=list)

    @property
    def rel(self) -> str:
        return self.pfad.relative_to(REPO).as_posix()

    @property
    def custom_id(self) -> str:
        # API: ^[a-zA-Z0-9_-]{1,64}$
        return re.sub(r"[^a-zA-Z0-9_-]", "_", self.pfad.parent.name + "__" + self.pfad.stem)[:64]


def _lies(p: Path, limit: int) -> str:
    t = p.read_text(encoding="utf-8", errors="replace")
    if len(t) > limit:
        t = t[:limit] + f"\n[... gekürzt, {len(t) - limit} Zeichen weggelassen ...]"
    return t


def finde_notizen() -> list[Notiz]:
    notizen = []
    for p in sorted(RESEARCH.rglob("Ergebnis*.md")):
        kopf = ""
        with p.open(encoding="utf-8", errors="replace") as f:
            for zeile in f:
                if zeile.startswith("#"):
                    kopf = zeile
                    break
        n = Notiz(pfad=p)
        quelle = kopf + " " + p.name
        n.h_ids = sorted(set(re.findall(r"\bH\d+\b", quelle)), key=lambda s: int(s[1:]))
        n.k_ids = sorted(set(re.findall(r"\bk\d+[a-z]?\b", kopf)))
        n.vorab = _finde_vorab(p, n.h_ids)
        notizen.append(n)
    _vorpruefung(notizen)
    return notizen


def _finde_vorab(erg: Path, h_ids: list[str]) -> Path | None:
    kandidaten = sorted(erg.parent.glob("Vorab*.md"))
    if len(kandidaten) == 1:
        return kandidaten[0]
    for h in h_ids:
        for c in kandidaten:
            if re.search(rf"\b{h}\b", c.name):
                return c
    pred = RESEARCH / "predictions"
    for h in h_ids:
        for c in sorted(pred.glob("Vorab*.md")):
            if re.search(rf"(?<!\d){h}(?!\d)", c.name):
                return c
    return None


def _vorpruefung(notizen: list[Notiz]) -> None:
    """Deterministische Hinweise (kein API-Aufruf): Doppelvergaben, fehlende Vorab-Notiz, fehlende Kopfangaben."""
    h_map: dict[str, set[str]] = {}
    k_map: dict[str, set[str]] = {}
    for n in notizen:
        ordner = n.pfad.parent.relative_to(RESEARCH).as_posix()
        for h in n.h_ids:
            h_map.setdefault(h, set()).add(ordner)
        for k in n.k_ids:
            k_map.setdefault(k, set()).add(ordner)
    for n in notizen:
        ordner = n.pfad.parent.relative_to(RESEARCH).as_posix()
        for h in n.h_ids:
            if len(h_map[h]) > 1:
                n.hinweise.append(f"H-Nummer {h} auch in: {', '.join(sorted(h_map[h] - {ordner}))}")
        for k in n.k_ids:
            if len(k_map[k]) > 1:
                n.hinweise.append(f"k-Nummer {k} auch in: {', '.join(sorted(k_map[k] - {ordner}))}")
        if n.vorab is None:
            n.hinweise.append("keine zugehörige Vorab-Notiz gefunden")
        text = n.pfad.read_text(encoding="utf-8", errors="replace")
        h_max = max((int(h[1:]) for h in n.h_ids), default=0)
        if h_max >= 347 and not re.search(r"Seed-Liste", text):  # Seed-Liste gilt ab H347 (02.12.2026)
            n.hinweise.append("Notiz erwähnt die Seed-Liste nicht")
        if not re.search(r"(?i)urteil|trägt|widerlegt|umbenannt", text):
            n.hinweise.append("kein erkennbares Urteil")


def seed_kopf() -> str:
    if SEED_LISTE.exists():
        return _lies(SEED_LISTE, SEED_KOPF)
    return "(Seed-Liste nicht gefunden)"


def system_bloecke() -> list[dict]:
    text = SYSTEM_REGELN + "\n\n=== Kopf der Seed-Liste (notes/research/Seed_Liste.md) ===\n" + seed_kopf()
    return [{"type": "text", "text": text, "cache_control": {"type": "ephemeral"}}]


def nutzer_text(n: Notiz) -> str:
    teile = [f"Notiz: {n.rel}"]
    if n.hinweise:
        teile.append("Lokale Vorprüfung (Hinweise, ungeprüft):\n- " + "\n- ".join(n.hinweise))
    if n.vorab:
        teile.append(f"=== Vorab-Notiz ({n.vorab.relative_to(REPO).as_posix()}) ===\n" + _lies(n.vorab, MAX_VORAB))
    else:
        teile.append("=== Vorab-Notiz: nicht gefunden ===")
    teile.append("=== Ergebnis-Notiz ===\n" + _lies(n.pfad, MAX_ERGEBNIS))
    teile.append("Prüfe die Notiz gemäß den Prüfpunkten und gib das JSON-Objekt aus.")
    return "\n\n".join(teile)


def schaetze(notizen: list[Notiz], modell: str) -> dict:
    sys_tok = sum(len(b["text"]) for b in system_bloecke()) / ZEICHEN_PRO_TOKEN
    nutzer_tok = sum(len(nutzer_text(n)) for n in notizen) / ZEICHEN_PRO_TOKEN
    n = len(notizen)
    pr = PREISE[modell]
    # konservativ: Systemblock zum vollen Preis je Anfrage (Cache-Treffer im Batch sind nur „best effort“)
    ein = sys_tok * n + nutzer_tok
    aus = n * 1500  # erwartete Ausgabe inkl. Denken; Obergrenze MAX_OUT
    aus_max = n * MAX_OUT
    kosten = lambda e, a: (e * pr["in"] + a * pr["out"]) / 1e6 * BATCH_RABATT
    return {
        "anzahl": n,
        "modell": modell,
        "system_tokens": round(sys_tok),
        "eingabe_tokens": round(ein),
        "ausgabe_tokens_erwartet": aus,
        "kosten_usd_erwartet": round(kosten(ein, aus), 2),
        "kosten_usd_obergrenze": round(kosten(ein, aus_max), 2),
    }


def waehle(notizen: list[Notiz], args) -> list[Notiz]:
    if args.filter:
        rx = re.compile(args.filter)
        notizen = [n for n in notizen if rx.search(n.rel)]
    if args.limit and args.limit < len(notizen):
        rng = random.Random(args.seed)
        notizen = sorted(rng.sample(notizen, args.limit), key=lambda n: n.rel)
    return notizen


def baue_anfragen(notizen: list[Notiz], modell: str) -> list[dict]:
    sysb = system_bloecke()
    return [
        {
            "custom_id": n.custom_id,
            "params": {
                "model": modell,
                "max_tokens": MAX_OUT,
                "output_config": {"effort": "low"},
                "system": sysb,
                "messages": [{"role": "user", "content": nutzer_text(n)}],
            },
        }
        for n in notizen
    ]


def client():
    try:
        import anthropic
    except ImportError:
        sys.exit("Das Paket „anthropic“ fehlt: pip install anthropic")
    return anthropic.Anthropic()  # liest ANTHROPIC_API_KEY bzw. ant-Anmeldung; nichts wird gespeichert


def cmd_plan(args) -> None:
    alle = finde_notizen()
    gew = waehle(alle, args)
    s = schaetze(gew, args.model)
    print(f"Ergebnis-Notizen im Repo: {len(alle)}; ausgewählt: {len(gew)}")
    ohne_vorab = sum(1 for n in gew if n.vorab is None)
    mit_hinw = sum(1 for n in gew if n.hinweise)
    print(f"  ohne Vorab-Notiz: {ohne_vorab}; mit lokalen Hinweisen: {mit_hinw}")
    for k, v in s.items():
        print(f"  {k}: {v}")
    print("  (Batch-Rabatt 50 % eingerechnet; Cache-Rabatt nicht angesetzt, Schätzung konservativ)")
    if args.zeige:
        for n in gew[: args.zeige]:
            print(f"- {n.rel} {n.h_ids} Vorab={'ja' if n.vorab else 'nein'} {n.hinweise}")


def cmd_submit(args) -> None:
    alle = finde_notizen()
    gew = waehle(alle, args)
    s = schaetze(gew, args.model)
    print(json.dumps(s, ensure_ascii=False, indent=1))
    if s["kosten_usd_obergrenze"] > args.max_usd:
        sys.exit(f"Obergrenze {s['kosten_usd_obergrenze']} USD > --max-usd {args.max_usd}. Abbruch.")
    if not args.ja:
        if input("Batch abschicken (kostet Guthaben)? [ja/N] ").strip().lower() != "ja":
            sys.exit("abgebrochen")
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    c = client()
    batch = c.messages.batches.create(requests=baue_anfragen(gew, args.model))
    (out / "batch.json").write_text(
        json.dumps({"batch_id": batch.id, "modell": args.model, "notizen": {n.custom_id: n.rel for n in gew}, "schaetzung": s},
                   ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Batch {batch.id} angelegt; Status: {batch.processing_status}. Weiter: status / collect --out {out}")


def _lade(out: str) -> dict:
    return json.loads((Path(out) / "batch.json").read_text(encoding="utf-8"))


def cmd_status(args) -> None:
    b = client().messages.batches.retrieve(_lade(args.out)["batch_id"])
    print(b.processing_status, b.request_counts)


def parse_json(text: str) -> dict | None:
    text = text.strip()
    text = re.sub(r"^```(?:json)?\s*|\s*```$", "", text)
    for kand in (text, text[text.find("{"): text.rfind("}") + 1]):
        try:
            return json.loads(kand)
        except (json.JSONDecodeError, ValueError):
            continue
    return None


def cmd_collect(args) -> None:
    meta = _lade(args.out)
    c = client()
    b = c.messages.batches.retrieve(meta["batch_id"])
    if b.processing_status != "ended":
        sys.exit(f"Batch läuft noch ({b.processing_status}): {b.request_counts}")
    out = Path(args.out)
    (out / "berichte").mkdir(exist_ok=True)
    zeilen, ein, aus, cr, cw = [], 0, 0, 0, 0
    for r in c.messages.batches.results(meta["batch_id"]):
        pfad = meta["notizen"].get(r.custom_id, r.custom_id)
        if r.result.type != "succeeded":
            zeilen.append({"notiz": pfad, "gesamt": "fehler_api", "kurz": r.result.type, "befunde": []})
            continue
        msg = r.result.message
        u = msg.usage
        ein += u.input_tokens; aus += u.output_tokens
        cr += getattr(u, "cache_read_input_tokens", 0) or 0
        cw += getattr(u, "cache_creation_input_tokens", 0) or 0
        text = next((x.text for x in msg.content if x.type == "text"), "")
        d = parse_json(text)
        if d is None:
            d = {"notiz": pfad, "gesamt": "fehler_parse", "kurz": "Antwort nicht als JSON lesbar", "befunde": [], "roh": text[:2000]}
        d["notiz"] = pfad
        (out / "berichte" / (r.custom_id + ".json")).write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
        zeilen.append(d)
    zeilen.sort(key=lambda d: d["notiz"])
    (out / "zusammenfassung.json").write_text(json.dumps(zeilen, ensure_ascii=False, indent=1), encoding="utf-8")
    (out / "zusammenfassung.md").write_text(markdown(zeilen, meta, ein, aus, cr, cw), encoding="utf-8")
    print(f"{len(zeilen)} Berichte in {out}/berichte, Zusammenfassung: {out}/zusammenfassung.md")


def markdown(zeilen: list[dict], meta: dict, ein: int, aus: int, cr: int, cw: int) -> str:
    pr = PREISE.get(meta["modell"], {"in": 0, "out": 0})
    kost = ((ein + cw * 1.25 + cr * 0.1) * pr["in"] + aus * pr["out"]) / 1e6 * BATCH_RABATT
    zaehl: dict[str, int] = {}
    for d in zeilen:
        zaehl[d.get("gesamt", "?")] = zaehl.get(d.get("gesamt", "?"), 0) + 1
    L = ["# Batch-Prüfung der Ergebnis-Notizen", "",
         f"Modell `{meta['modell']}`, Batch `{meta['batch_id']}`, {len(zeilen)} Notizen.",
         f"Tokens: Eingabe {ein}, Cache-Schreiben {cw}, Cache-Lesen {cr}, Ausgabe {aus}; geschätzte Kosten ≈ {kost:.2f} USD.",
         "", "Verteilung: " + ", ".join(f"{k}: {v}" for k, v in sorted(zaehl.items())), ""]
    for stufe in ("fehlerhaft", "auffaellig", "fehler_parse", "fehler_api"):
        sel = [d for d in zeilen if d.get("gesamt") == stufe]
        if not sel:
            continue
        L += [f"## {stufe} ({len(sel)})", ""]
        for d in sel:
            L.append(f"### {d['notiz']}")
            L.append(d.get("kurz", ""))
            for f in d.get("befunde", []):
                L.append(f"- **{f.get('punkt')}** ({f.get('schwere')}): {f.get('beschreibung')} — „{f.get('beleg', '')}“")
            L.append("")
    L.append("Hinweis: Befunde sind Hinweise eines kleinen Modells und müssen von Hand geprüft werden.")
    return "\n".join(L)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    def auswahl(p):
        p.add_argument("--model", default=DEFAULT_MODEL, choices=sorted(PREISE))
        p.add_argument("--limit", type=int, default=0, help="Stichprobe: nur N zufällige Notizen")
        p.add_argument("--seed", type=int, default=1, help="Zufallssaat der Stichprobe")
        p.add_argument("--filter", default="", help="Regex auf den Repo-Pfad, z. B. 'h57[0-9]'")

    p = sub.add_parser("plan"); auswahl(p); p.add_argument("--zeige", type=int, default=0); p.set_defaults(f=cmd_plan)
    p = sub.add_parser("submit"); auswahl(p)
    p.add_argument("--out", default="run/batch_pruefung"); p.add_argument("--max-usd", type=float, default=5.0)
    p.add_argument("--ja", action="store_true", help="ohne Rückfrage abschicken"); p.set_defaults(f=cmd_submit)
    for name, fn in (("status", cmd_status), ("collect", cmd_collect)):
        p = sub.add_parser(name); p.add_argument("--out", default="run/batch_pruefung"); p.set_defaults(f=fn)
    a = ap.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
