"""Traegt CT-003 nach H409-H411 neu gefasst ein (Ladungsachse e8 hergeleitet, Rest: ein Vorzeichenbit).

Baut eine neue Datenbank mit dem Stand vom 14.11.2026 (CT-001, CT-002, H102 wie in register_ct001_ct002_2026_11_14.py;
CT-003 in der alten Fassung nur als Historie, ohne abhaengige Aussagen) und traegt darauf die neue Fassung ein:
  CT-003 (neu)  "Das geladene Lepton e+ (q = 1) liegt im Kern span{1, e8}, |G| = 3/2; gleichwertig Q^L_{+e8} bei c > 0",
                Lebenszyklus placeholder -> partially_constrained (Achse e8 und Typ L hergeleitet; ein Bit gesetzt),
  S-N, S-GEN    wie im alten Skript, abhaengig von der neuen Fassung (GUARD-ZWEI-GENERATIONEN und EPSILON-C unberuehrt),
  S-2T          requires S-N.
Quellen: Ergebnis_H409, Ergebnis_H410, Ergebnis_H411 (notes/research/hilbert_shift_felder_2026_11_24/).
Der Lebenszyklus kennt keinen Status "conditional/Platzhalter auf ein Bit reduziert"; gewaehlt ist partially_constrained
(erlaubter Uebergang aus placeholder). structurally_matched wird nicht erreicht (kein Residuenbeleg).
Aufruf (aus dem Repo-Wurzelordner, mit PYTHONPATH=.):
  python notes/research/counterterms/register_ct003_2026_12_03.py [--db PFAD] [--out PFAD] [--export ORDNER]
"""
import argparse
import copy
import hashlib
import importlib.util
import json
from pathlib import Path

from qam.store.counterterms import read_lifecycle, register_scheme, register_transition, resolve_dependencies
from qam.store.latex_export import export_selection
from qam.store.registry import register, register_link
from qam.store.selection import select_versions
from qam.store.snapshots import create_snapshot
from qam.tools.store_db import initialize

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('ct3', HERE / 'register_ct003_2026_11_14.py')
ct3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ct3)
ct12 = ct3.ct12

FRAME_S = ct3.FRAME_S
BASE = Path('notes/research/hilbert_shift_felder_2026_11_24')
H409 = BASE / 'ladungserhaltung_ct003_h409/Ergebnis_H409.md'
H410 = BASE / 'vorzeichenbit_s6_h410/Ergebnis_H410.md'
H411 = BASE / 'lepton_im_kern_h411/Ergebnis_H411.md'
REVISION = '2026-12-03'


def provenance(repo, path, locator):
    item = ct12.provenance(repo, path, locator)
    item['revision'] = REVISION
    return item


def ct003_new(repo):
    request = copy.deepcopy(ct3.ct003(repo))
    payload = request['payload']
    request['source'] = provenance(repo, H411, 'Urteil, Bilanz der Setzungen H409-H411')
    payload['title'] = 'CT-003 Ladungsachse auf den Sedenionen, nach H409-H411 auf ein Vorzeichenbit reduziert'
    payload['target_sector'] = ('Ein-Teilchen-Raum E+ = {I v = i v}, I = sign(c) R(e8), 8 komplexe Dimensionen '
                                '(Kern span{1, e8}: 1, span{e7, e15}: 1, farbiger Block: 6)')
    payload['operator_basis'] = {
        'kind': 'readout', 'frame': FRAME_S,
        'expression': 'Q = Q^L_{+e8} bei c > 0 (Typ L aus S6, Achse +-e8 aus Ladungserhaltung [Q, G] = 0, N3 als Eingabe)'}
    payload['compensation_function'] = {
        'symbolic': (r'e^{+}\ (q=1)\in\ker=\mathrm{span}\{1,e_8\},\ |G|=\tfrac32;\ '
                     r'\nu\ (q=0)\in\mathrm{span}\{e_7,e_{15}\},\ |G|=\tfrac12'),
        'parameters': {'Z': {'role': 'discrete_choice',
                             'options': ['e+ (q = 1) im Kern, nu auf den Richtungen (Q^L_{+e8} bei c > 0)',
                                         'nu (q = 0) im Kern, e+ auf den Richtungen (Q^L_{-e8} bei c > 0)'],
                             'value': 'e+ (q = 1) im Kern, nu auf den Richtungen (Q^L_{+e8} bei c > 0)'}},
        'form': None}
    payload['matching_condition'] = (
        '[Q, G] = 0 (Ladungserhaltung unter S6), [Q, su(3)_c] = 0, conj(Q) = 1 - Q, Spektrum {0, 1/3, 2/3, 1}, N3; '
        'auf dem neutralen Block exakt Q^L_{+-e8}, Q^R_{+-e8} (16 Loesungen, H409); auf E+ nur Typ L (H410)')
    payload['reference_scale'] = ('Sedenionen S = O + O e8 (Cayley-Dickson); Uhr G = -L(e8)/2 - R(e8), '
                                  'Kern |G| = 3/2, Richtungen |G| = 1/2 (H267, H404)')
    payload['open_guards'] = [
        {'title': 'GUARD-CT003-Q8-AUFGEGEBEN',
         'obligation': ('Q_* stimmt auf O nicht mit Q8 ueberein; erklaert, keine Wahl mehr: kein Operator mit [Q, G] = 0 '
                        'laesst eine Kopie O_k treu invariant (H408), und unter Ladungserhaltung ist die Achse +-e8 '
                        'erzwungen (H409). Der Guard bleibt als Hinweis, haengt aber an der Setzung "Ladungserhaltung ist Grundsatz".')},
        {'title': 'GUARD-CT003-LEPTON-IM-KERN',
         'obligation': ('Vorzeichenbit: liegt das geladene Lepton e+ (q = 1) im Kern (|G| = 3/2) oder das Neutrino? '
                        'Gestuetzt nur durch die Lesart in H247; Massenwand, Koide-Lage und Ruhe-Rate waehlen nicht (H411, widerlegt).')},
        {'title': 'GUARD-CT003-ZWEI-GENERATIONEN',
         'obligation': 'Weg A traegt nur zwei Generationen (K28); psi ist kein Generationsschritt (unberuehrt)'},
        {'title': 'GUARD-CT003-EPSILON-C',
         'obligation': 'epsilon wirkt auf den Leptonen als Ladungskonjugation; S3 bricht zu Z3 (unberuehrt)'}]
    payload['assumptions'] = [
        'Ladungserhaltung unter der Zeitentwicklung (S6) ist ein Grundsatz, kein Eintrag der Seed-Liste (Abgrenzung H409); '
        'wer sie als Setzung zaehlt, erhaelt nur eine Umbenennung von CT-003',
        'N3 (3 -> 2/3, 3bar -> 1/3) ist Eingabe (Teilcheninhalt einer Generation), gehoert zur Definition der Ladung, nicht zur Achse',
        'Ein-Teilchen-Raum E+ mit I = sign(c) R(e8) (H404); Typ L aus dem Teilcheninhalt von E+ (H410)',
        'Rest: ein Bit, die Zuordnung e+ im Kern (Lesart H247); gemeinsames Umdrehen von sign(c) und Achse ist Konvention']
    payload['scope'] = ('Lesart auf dem Sedenionen-Weg, auf ein Bit reduziert; keine Herleitung des Bits; '
                        'Seed-Liste unveraendert (CT-003 ist ein Gegenterm, kein Eintrag); OP3/OP4 offen')
    payload['known_tensions'] = [
        {'description': 'Q_* ungleich Q8 auf span(1, e7); erklaert durch Ladungserhaltung', 'convention': 'Companion-Ladung k85',
         'delta': 'kein Operator mit [Q, G] = 0 ist kopientreu (Rest 2/sqrt(13))', 'source': H409.as_posix()},
        {'description': 'nur zwei Neutrino-Flavours', 'convention': 'K28 Weg A',
         'delta': 'dritte Generation fehlt (unberuehrt)', 'source': ct3.GENERATIONS.as_posix()},
        {'description': 'e+ im Kern als Massenordnung gelesen widerspricht den Daten, sobald Quarks mitzaehlen',
         'convention': 'Ruhe-Rate |G| als Masse (H411, K2)',
         'delta': 'Kernzustand in keiner Generation der schwerste; Verhaeltnis 3:1 um 1e9 bis 1e10 zu klein',
         'source': H411.as_posix()}]
    return request


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--repo', default='.')
    parser.add_argument('--db', default='build/ct_register_full_2026_12_03.sqlite3')
    parser.add_argument('--out', default=str(HERE / 'register_ct003_2026_12_03_report.json'))
    parser.add_argument('--export', default='build/ct_register_export_2026_12_03')
    args = parser.parse_args()
    repo = Path(args.repo).resolve()
    db = Path(args.db)
    db = db if db.is_absolute() else (repo / db)
    export_dir = Path(args.export)
    export_dir = export_dir if export_dir.is_absolute() else (repo / export_dir)
    if db.exists() or export_dir.exists():
        raise SystemExit('Datenbank oder Exportordner existiert schon; bitte neue Pfade waehlen')
    db.parent.mkdir(parents=True, exist_ok=True)
    initialize(db)
    s1 = register_scheme(db, repo, ct12.ct001(repo))['version_hash']
    s2 = register_scheme(db, repo, ct12.ct002(repo))['version_hash']
    h102 = register(db, repo, {
        'object_id': 'H102', 'kind': 'claim', 'frame': ct12.FRAME, 'status': 'conditional',
        'source': ct12.provenance(repo, ct12.H102, 'Vorhersage, Entscheidungskriterium'),
        'payload': {'title': 'H102 Tau-Masse aus dem Fluss pi/4 - gamma_M/2', 'latex': 'Φ_e = 3θ_e = π/4 − γ_M/2',
                    'assumptions': ['CT-001', 'CT-002'], 'dependencies': []}})['version_hash']
    for scheme in (s1, s2):
        register_link(db, {'source': h102, 'target': scheme, 'kind': 'depends-on-counterterm',
                           'status': 'declared', 'description': 'H102 benutzt den Gegenterm'})
    register_transition(db, repo, {
        'scheme': s1, 'previous': None, 'status': 'partially_constrained',
        'reviewer': 'KI-Assistent auf Autorenauftrag (Stand 14.11.2026, unveraendert uebernommen)',
        'reason': 'Schritte 1-3: aeusserer Fluss; 1/2 als normierte Sektorflaeche fuer alle j; gamma_M als Winkel '
                  'aus Zaehlregel und Unruh-Bild. Kein Residuenbeleg (Optionen nicht rational), daher nicht structurally_matched.',
        'evidence': ct12.provenance(repo, ct12.STEP2, 'Sektorlesart, Abgleich mit der Konventionstabelle'),
        'replacement': None, 'receipt': None})
    # CT-003: alte Fassung (Historie, bleibt placeholder), neue Fassung nach H409-H411.
    old = register_scheme(db, repo, ct3.ct003(repo))
    new = register_scheme(db, repo, ct003_new(repo))
    transition = register_transition(db, repo, {
        'scheme': new['version_hash'], 'previous': None, 'status': 'partially_constrained',
        'reviewer': 'KI-Assistent, Runde v5-r13 (Pruefung durch den Autor offen)',
        'reason': ('H409 (traegt teilweise): Achse +-e8 und Ausschluss von Q|_O = Q8 aus Ladungserhaltung unter S6 hergeleitet; '
                   'H410 (traegt teilweise): Typ L aus S6 hergeleitet, uebrig ein physikalisches Bit; '
                   'H411 (widerlegt): Massenwand, Koide-/Sektorablesung und Ruhe-Rate waehlen das Bit nicht. '
                   'Kein Residuenbeleg, daher nicht structurally_matched; Seed-Liste unveraendert.'),
        'evidence': provenance(repo, H410, 'Urteil, Tabelle Vorzeichenbit (ergaenzt durch H409 und H411)'),
        'replacement': None, 'receipt': None})
    src = {'S-N': (ct3.CHARGE, 'Ergebnis 4'), 'S-2T': (ct3.HURWITZ, 'Ergebnis 1'), 'S-GEN': (ct3.GENERATIONS, 'Ergebnis 1')}
    def stmt(name, path, latex, title, locator):
        return register(db, repo, {
            'object_id': name, 'kind': 'claim', 'frame': FRAME_S, 'status': 'conditional',
            'source': ct12.provenance(repo, path, locator),
            'payload': {'title': title, 'latex': latex, 'assumptions': ['CT-003'], 'dependencies': []}})['version_hash']
    n = stmt('S-N', *src['S-N'][:1], 'ψ wirkt auf N als diag(1, ω)',
             'Neutrales Qubit N = ker Q_* mit psi = diag(1, omega)', src['S-N'][1])
    t2 = stmt('S-2T', *src['S-2T'][:1], 'Das ist die binäre Tetraedergruppe 2T',
              'Hurwitz-Einheiten von H_n wirken auf N als 2T', src['S-2T'][1])
    gen = stmt('S-GEN', *src['S-GEN'][:1], 'genau **zwei vollständige Generationen**',
               'C(x)S traegt unter Q_* zwei vollstaendige Generationen', src['S-GEN'][1])
    for source, why in ((n, 'N ist der Kern von Q_*; psi-Phase des Neutrinos haengt am Vorzeichenbit (H410)'),
                        (gen, 'Generationszaehlung unter Q_*')):
        register_link(db, {'source': source, 'target': new['version_hash'], 'kind': 'depends-on-counterterm',
                           'status': 'declared', 'description': why})
    register_link(db, {'source': t2, 'target': n, 'kind': 'requires', 'status': 'declared',
                       'description': '2T wirkt auf das neutrale Qubit N'})
    resolved = {name: resolve_dependencies(db, key) for name, key in
                (('H102', h102), ('S-N', n), ('S-2T', t2), ('S-GEN', gen))}
    snapshot = create_snapshot(db, 'ct-register-full-2026-12-03')['snapshot_hash']
    selection = select_versions(db, snapshot, [h102, t2, gen])
    exported = export_selection(selection, export_dir)
    tex = (Path(exported['directory']) / 'paper.tex').read_text(encoding='utf-8')
    schemes = {'CT-001': s1, 'CT-002': s2, 'CT-003 (14.11.2026)': old['version_hash'], 'CT-003 (03.12.2026)': new['version_hash']}
    balance = {name: read_lifecycle(db, key)['status'] for name, key in schemes.items()}
    report = {
        'database': args.db, 'snapshot': snapshot, 'selection_hash': selection['selection_hash'],
        'CT-003': {'old_version_hash': old['version_hash'], 'new_version_hash': new['version_hash'],
                   'new_guards': new['guards'], 'lifecycle': balance['CT-003 (03.12.2026)'],
                   'transition_hash': transition['transition_hash'],
                   'sources': [p.as_posix() for p in (H409, H410, H411)],
                   'sha256': {p.name: hashlib.sha256((repo / p).read_bytes()).hexdigest() for p in (H409, H410, H411)}},
        'statements': {name: {'version_hash': item['version'], 'inherited_guards': len(item['inherited_guards']),
                              'counterterms': sorted(c['status'] for c in item['counterterms'])}
                       for name, item in resolved.items()},
        'balance': {'counterterms': balance,
                    'by_status': {status: sorted(k for k, v in balance.items() if v == status)
                                  for status in sorted(set(balance.values()))},
                    'structurally_matched': sum(v == 'structurally_matched' for v in balance.values()),
                    'note': 'CT-003 neu gefasst: Achse e8 und Typ L hergeleitet, ein Vorzeichenbit gesetzt; '
                            'kein Platzhalter-Status "auf ein Bit reduziert" im Lebenszyklus, daher partially_constrained'},
        'export': {'directory': args.export, 'manifest_hash': exported['manifest_hash'],
                   'registry_entries': tex.count('% qstore-counterterm-entry '),
                   'guard_notes': tex.count('% qstore-counterterm-note ')},
    }
    out = Path(args.out)
    out = out if out.is_absolute() else repo / out
    out.write_text(json.dumps(report, indent=2, ensure_ascii=False, sort_keys=True) + '\n', encoding='utf-8')
    print(json.dumps({'balance': report['balance']['counterterms'], 'statements': report['statements'],
                      'export': report['export']}, indent=1, ensure_ascii=False))


if __name__ == '__main__':
    main()
