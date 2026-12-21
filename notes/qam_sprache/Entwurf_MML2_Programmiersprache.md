# Entwurf: MML 2, eine kleine Programmiersprache auf QAM und MMA

Stand 21.12.2026. Konzept; Stufe 1 (Parser und Typprüfer) ist umgesetzt in `qam/lang/`, siehe Abschnitt 12; Abgleich mit der Sprachdefinition des Companion in Abschnitt 13; Stufe 2 (QAM-Export für qamcheck) in Abschnitt 14. Arbeitstitel **MML 2**. Nichts an bestehendem Code, an Kernen, Registern oder
Rezepten wird durch dieses Dokument geändert. Anlass: Frage des Autors vom 21.12.2026, ob man aus QAM/MMA/MML eine echte
Programmiersprache machen kann.

**Kurzantwort.** Ja, als kleine domänenspezifische Sprache (DSL), die auf das Bestehende *übersetzt* und es nicht ersetzt:
Ein MML-2-Programm wird zu den heutigen JSON-MML-Anfragen, zu `.qam`-Akten für den Lean-Prüfer und zu Python-/Wolfram-Gerüsten.
Jede Wirkung läuft weiter durch MMA und hinterlässt eine Quittung. Der eigentliche Gewinn ist das Typsystem: Es prüft Frame,
Status, Herkunft und Seed-Bezug *vor* der Rechnung, also genau die Fehler, die das Projekt heute mit Vorab-Notizen, Boot-Kernen
und Registern von Hand abfängt.

---

## 1. Ist-Stand (gelesen im Repo)

| Baustein | Was es heute gibt | Fundstelle |
|---|---|---|
| **QAM-Akte** | Aussagen mit Frame, Status (`open < reading < conditional < computed < proved`), Prämissen, Inputs, MD5-Hashkette; Regeln „kein Statusaufstieg“, „Input nicht als Ergebnis“, „kein Frame-Mischen“ | `qam/tex/qam.sty`, `qam/README.md` (Abschnitte „Existing record checks“, „TeX package“) |
| **Lean-Prüfer** | `qamcheck` liest `.qam`, Sätze `derive_sound`, `convert_sound`, `no_promotion`, `independent_iff`; Parser unverifiziert | `qam/lean/QAM/QamFile.lean` |
| **Physik-Profile** | Frame-lokale Interpretationen, explizite Übergänge `\qamphysconvert` | `qam/tex/qam-physics.sty` |
| **MML** | JSON-Anfrage `{id, instruction, guards, arguments}`; Befehle `EXPORT`, `SCRUB` (Rahmenschnittstelle) und im DB-Adapter `READOUT`, `RUN_TAPE`, `RUN_QTAPE`, `SEARCH_ROUTE` | `scripts/qsc_audit/FRAMEWORK_INTERFACE.md`, `qam/tools/readout_db.py` |
| **MMA** | Prüft Kontext und Guards, führt aus, Ergebnis `continue` / `guard` / `reject`, Quittung mit SHA-512 in SQLite, Replay | `qam/tools/readout_db.py`, `receipt_context.py` |
| **Rezepte** | Exakte Python-Funktionen `evaluate(arguments) -> outcome(result, obligations, set_premises)`; keine Fließkommazahl im Urteil | `qam/recipes/__init__.py`, z. B. `z3_copies.py` |
| **Secure Boot** | Versiegelte Kerne der Setzungen (Kern v5: 63 Einträge in 8 Klassen, Feld `post_hoc`, `only_for`), Boot weist Prämissen ohne Kerneintrag ab | `qam/boot/secure_boot.py`, `kernel_v5.json` |
| **Register** | Eingefrorene Vorhersage-Register mit Klassen `derived` / `set` / `measured` / `post_hoc` je Abhängigkeitszeile | `qam/recipes/data/register_v5_*.json`, `prediction_register.py` |
| **Frame-Abbildungen** | Typisiert im MCP: Vierteldrehung nur M→T, Tausch J M↔T, Zeitumkehr M→M und T→T; R und P ohne Abbildung, inverse Vierteldrehung nicht registriert | `qam/tools/research_mcp.py` (`DOMAINS`), `register_frame_premises.py` |
| **Seed-Liste** | 6 Zahlen, 1 Bit, 8 Setzungen; Klassen A (Messzahlen), B (feste Werte mit Lesart), C (Bit), D (Setzungen), P (Register-Prämissen) | `notes/research/Seed_Liste.md` |

**Was fehlt zur Sprache.** MML ist heute ein *Protokoll*: eine einzelne Anfrage, keine Komposition. Es gibt keine Grammatik
außerhalb von JSON, keine Variablen, keine Funktionen, keinen Kontrollfluss, und die drei QAM-Regeln werden erst geprüft, wenn
eine Aussage in TeX oder in der `.qam`-Akte steht. Die Seed- und Kernprüfung läuft getrennt beim Boot, die Blindheit
(`post_hoc`) nur im Register. Diese vier Prüfungen sind verstreut; eine Sprache kann sie an einer Stelle zusammenführen.

## 2. Leitlinien

1. **Übersetzen statt ersetzen.** MML 2 ist eine Oberfläche. Ziel bleibt JSON-MML, `.qam`, Lean, Python, Wolfram. MMA bleibt der
   einzige Ausführer mit Quittung.
2. **Total.** Jedes Programm hält an: Schleifen nur über endliche Bereiche oder mit festem Treibstoff, keine allgemeine Rekursion.
   Das passt zu den bestehenden Schranken (`max_steps`, Grenzen in `SEARCH_ROUTE`).
3. **Exakt im Urteil.** Zahlen im Urteil sind rational, algebraisch (z. B. ℚ(√3)) oder Intervalle mit exakten Grenzen. Fließkomma
   nur in Werten mit Typ `approx` und nie in einer Bedingung, die über `continue`/`guard` entscheidet.
4. **Append-only.** Variablen sind unveränderlich. Ein Modul hat eine Version; ein geändertes Modul ist eine neue Version mit neuem Hash.
5. **Ehrlichkeit wird Typ.** Frame, Status, Inputs, Kernbezug und Blindheit gehören zum Typ eines Werts, nicht zu einem Kommentar.
6. **Keine Physik-Behauptung.** Die Sprache prüft Buchführung, nicht Wahrheit. Ein grünes Programm schließt kein OP (OP1–OP5, C5,
   C6/T2 bleiben offen).

## 3. Grammatik (EBNF)

Syntax mit deutschen Schlüsselwörtern (Englisch als Alias möglich, siehe Abschnitt 10). Kommentare mit `--`.

```ebnf
programm     = kopf , { deklaration } ;
kopf         = "modul" , NAME , "version" , STRING , [ "kern" , KERNID ] , [ "register" , VERSION ] , ";" ;

deklaration  = frame_decl | abb_decl | annahme | eingabe | funktion | aussage | vorhersage | lauf_decl | pruefe ;

frame_decl   = "frame" , FRAME , { "," , FRAME } , ";" ;                       (* R, M, T, P, *, eigene *)
abb_decl     = "abbildung" , NAME , ":" , FRAME , "->" , FRAME , "aus" , STOREID , ";" ;
annahme      = "setze" , NAME , ":" , typ , "=" , KERNREF , [ "nachtraeglich" ] , ";" ;
eingabe      = "gemessen" , NAME , ":" , typ , "=" , MESSREF , [ "+-" , zahl ] , ";" ;

funktion     = "fn" , NAME , "(" , [ param , { "," , param } ] , ")" , "->" , typ , block ;
param        = NAME , ":" , typ ;
aussage      = "sei" , NAME , [ ":" , typ ] , "=" , ausdruck , [ "quelle" , STRING ] , ";" ;
vorhersage   = "vorhersage" , NAME , "=" , ausdruck , "kriterium" , kriterium , [ "entscheidet" , STRING ] , ";" ;
lauf_decl    = "lauf" , NAME , "=" , mml_aufruf , ";" ;
pruefe       = "pruefe" , ausdruck , [ "sonst" , ( "guard" | "reject" ) , STRING ] , ";" ;

block        = "{" , { aussage | pruefe } , "gib" , ausdruck , ";" , "}" ;

ausdruck     = wenn | fall | fuer | anwendung | vergleich ;
wenn         = "wenn" , ausdruck , "dann" , ausdruck , "sonst" , ausdruck ;
fall         = "fall" , ausdruck , "{" , { muster , "=>" , ausdruck , ";" } , "}" ;
fuer         = "fuer" , NAME , "in" , bereich , ( "sammle" | "alle" | "eines" | "zaehle" ) , ausdruck ;
bereich      = ausdruck , [ ".." , ausdruck ] ;                               (* Bereich oder endliche Liste *)
vergleich    = summe , [ ( "==" | "<" | "<=" | "in" ) , summe ] ;
summe        = produkt , { ( "+" | "-" ) , produkt } ;
produkt      = potenz , { ( "*" | "/" | "mod" ) , potenz } ;
potenz       = einheit , [ "^" , einheit ] ;
einheit      = ( zahl | NAME | "(" , ausdruck , ")" | "|" , ausdruck , "|" | aufruf | uebertrag | mml_aufruf | liste ) ,
               { "." , ( NAME | NATZAHL ) } ;                                      (* Feldzugriff *)
liste        = "liste" , "[" , [ ausdruck , { "," , ausdruck } ] , "]" ;
aufruf       = NAME , "(" , [ ausdruck , { "," , ausdruck } ] , ")" ;
uebertrag    = "via" , NAME , "(" , ausdruck , ")" ;                          (* einziger Frame-Wechsel *)
mml_aufruf   = ( "readout" | "band" | "qband" | "suche" ) , STRING , "{" , { NAME , ":" , ausdruck , [ "," ] } , "}" ;

typ          = basistyp , [ "@" , FRAME ] , [ "!" , STATUS ] ;
basistyp     = "Q" | "Q3" | "Intervall" | "Bool" | "Winkel" | "approx" | "Liste" , "<" , typ , ">"
             | "Tupel" , "<" , typ , { "," , typ } , ">" | NAME ;
STATUS       = "open" | "reading" | "conditional" | "computed" | "proved" ;
kriterium    = "widerlegt_wenn" , ausdruck , "bei" , zahl , "sigma" ;
zahl         = RATIONAL | WINKEL_PI ;                                         (* "1/12 pi", "-7/11" *)
```

`KERNREF` ist ein Eintrag des gewählten Kerns (z. B. `kern:r67.P`), `MESSREF` ein Schlüssel aus `measured` des Kerns
(z. B. `mess:phi`), `STOREID` eine gespeicherte Frame-Abbildung (z. B. `frame-map-exchange-J`).

## 4. Werte, Variablen, Funktionen, Kontrollfluss

- **Variablen** (`sei`) sind unveränderlich und tragen ihren vollen Typ. Jede `sei`-Zeile mit Frame wird eine QAM-Aussage
  (eine `.qam`-Zeile); reine Hilfsgrößen ohne Frame (`@*`) dürfen frei verwendet werden.
- **Funktionen** (`fn`) sind rein. Sie dürfen sich nicht selbst aufrufen; Wiederholung nur mit `fuer` über einen endlichen Bereich.
  Eine Funktion ist **frame-polymorph**, wenn ein Parameter `@F` mit Variable `F` trägt: `fn quadrat(x: Q@F) -> Q@F`.
- **Kontrollfluss**: `wenn … dann … sonst` (beide Zweige gleicher Typ), `fall` über endliche Fälle, `fuer x in a..b sammle/alle/eines/zaehle`.
  Grenzen müssen zur Übersetzungszeit beschränkt sein (Obergrenze z. B. 10⁶ Schritte, wie `max_steps` bei `RUN_TAPE`).
- **Wirkungen** sind nur `readout`, `band` (`RUN_TAPE`), `qband` (`RUN_QTAPE`) und `suche` (`SEARCH_ROUTE`). Jede Wirkung wird zu einer
  JSON-MML-Anfrage; ihr Ergebnis ist ein Wert vom Typ `Quittung<T>` mit `status ∈ {continue, guard, reject}`, Hash und Ergebnis.
  `guard` und `reject` brechen das Programm nicht ab; das Programm muss sie mit `fall` behandeln oder mit `pruefe` weiterreichen.
- **`pruefe`** wird zu einer Verpflichtung (`obligations` im Rezept-Sinn): falsch ⇒ das ganze Programm endet mit `guard`.

## 5. Typsystem

Ein Typ ist ein Tupel **τ = (b, F, s, I, K, h)**:

| Feld | Bedeutung | Herkunft im Bestand |
|---|---|---|
| b | Basistyp (`Q`, `Q3`, `Intervall`, `Winkel`, `Bool`, …) | Rezepte (exakte Zahlen, ℚ(√3)) |
| F | Frame: R, M, T, P, `*` oder eine Frame-Variable | QAM-Frames, Konvention F |
| s | Status aus der Kette `open < reading < conditional < computed < proved` | `qam.sty`, Lean |
| I | Menge der Inputs (gemessene Größen, gefittete Werte) | QAM-Inputs, Register `measured` |
| K | Menge der Kerneinträge (Setzungen) und daraus die Seed-Einträge | Boot-Kern, Seed-Liste |
| h | Blindheit: `blind` oder `nachtraeglich` | Kernfeld `post_hoc`, Register `post_hoc` |

Geschrieben wird meist nur `Q@M!computed`; I, K und h leitet der Prüfer ab und zeigt sie an.

### 5.1 Regeln (in Worten, je eine Zeile = eine Typregel)

**Frames**
1. *Gleicher Frame.* `e1 ⊕ e2` (⊕ ∈ +, −, ·, /, Vergleich) braucht F₁ = F₂ oder einen der beiden `*`. Ergebnis-Frame: der nicht-`*`-Frame.
2. *Übertrag.* `via A(e)` ist nur erlaubt, wenn `A : F₁ -> F₂` aus dem Store deklariert ist und e den Frame F₁ hat. Heutige Domänen:
   Vierteldrehung `M -> T`, Tausch J `M -> T` und `T -> M`, Zeitumkehr `M -> M` und `T -> T`. **R und P haben keine Abbildung**: Ein
   Vergleich mit R oder P scheitert, bis eine Abbildung im Store steht. Die inverse Vierteldrehung `T -> M` ist nicht registriert.
3. *Verwechslungsschutz.* Vierteldrehung (z ↦ iz), Zeitumkehr (z ↦ z̄) und Tausch J (z ↦ i z̄) sind verschiedene Namen und nie
   gegeneinander austauschbar (r51, r81). Ein Übertrag hat den Status `min(s(e), s(A))`.

**Status**
4. *Kein Aufstieg.* Der Status eines Ausdrucks ist das Minimum der Status seiner Bestandteile. Eine Annotation `!s` darf nur
   gleich oder kleiner sein, nie größer.
5. *Herkunft der Status.* Literale und exakte Rechnung: `proved`. Kernklassen: `postulate`, `setting`, `convention` → `conditional`;
   `reading`, `identification` → `reading`; `fitted`, `placeholder` → `reading` plus Input; `cited_theorem` → `proved`. Gemessen →
   `computed` mit Input. Ein `readout` gibt höchstens `computed`, es sei denn, das Rezept verweist auf einen Lean-Satz (dann `proved`).
6. *Zweige.* `wenn b dann x sonst y` hat den Status `min(s(b), s(x), s(y))`. Ein Zweig, der nur über einen gesetzten Wert gewählt wird,
   macht das Ergebnis höchstens `conditional`.

**Inputs und Unabhängigkeit**
7. *Inputs wandern mit.* I(e1 ⊕ e2) = I(e1) ∪ I(e2). Nichts geht verloren, nichts wird erfunden (`checked_inputs_record`).
8. *`unabhaengig e`* ist nur gültig, wenn I(e) = ∅ (`independent_iff`).

**Kern und Seed**
9. *Jede Setzung braucht einen Kerneintrag.* `setze x = kern:ID` scheitert, wenn ID im gewählten Kern fehlt oder `only_for` das
   Modul nicht deckt. Das ist dieselbe Prüfung wie beim Boot, nur früher.
10. *Seed-Bilanz.* Der Prüfer ordnet die Kerneinträge eines Werts den Seed-Einträgen zu (z. B. `r67.P` → S2, `J` → S1, `N-hat-real` → S11,
    `mess:phi` → Z3) und meldet je Programm die Seed-Menge. Ein Programm kann einen Seed-Eintrag **nie** selbst streichen; es kann nur
    zeigen, dass ein Wert ohne ihn auskommt. Die Streichung bleibt Entscheidung des Autors (Regel vom 05.12.2026).

**Blindheit und Vorhersagen**
11. *Nachträglich steckt an.* Ist ein Bestandteil `nachtraeglich` (Kernfeld `post_hoc: true` oder Registerfeld `post_hoc`), ist das
    Ergebnis `nachtraeglich`.
12. *`vorhersage` verlangt blind.* Eine `vorhersage` mit h = `nachtraeglich` wird nicht abgewiesen, aber als „nicht blind“ markiert
    und in der Übersetzung so ins Register geschrieben. Ein gemessener Wert der vorhergesagten Größe selbst darf nicht in I stehen
    (sonst Fehler „rückwärts bestimmt“).
13. *Eingefroren.* Eine `vorhersage` gegen eine schon veröffentlichte Registerversion ist ein Fehler; Korrekturen nur in einer neuen
    Version (`register_corrections.json` bleibt append-only).

### 5.2 Beispiele für Fehlermeldungen

```
fehler[F1] Frame: `mW_R` hat Frame R, `mW_reg` hat Frame M. Kein Vergleich ohne Abbildung R -> M.
           Im Store gibt es keine typisierte Abbildung R -> M (Schub mit artanh β_sym ist nur beschrieben).
fehler[S4] Aufstieg: `gL` ist als `proved` annotiert, schwächster Bestandteil `kern:r67.P` ist `conditional`.
fehler[K9] Kern: `kern:share-one-over-sqrt2` steht nicht im Kern kernel-v5.
hinweis[H12] `mW` ist nicht blind: `kern:H15-relation` → Register-Zeile H15 „relation found post hoc“.
```

## 6. Übersetzung und Quittungen

```mermaid
flowchart LR
  P[MML-2-Quelle] --> A[Parser → AST]
  A --> T[Typprüfer: Frame, Status, Inputs, Kern, Blindheit]
  T --> J[JSON-MML-Anfragen] --> MMA[MMA: continue/guard/reject, Quittung SHA-512]
  T --> Q[.qam-Akte] --> L[Lean qamcheck]
  T --> PY[Python-Rezeptgerüst outcome(...)]
  T --> W[Wolfram-Gegenprobe kNNNb_*.wl mit Print]
  MMA --> PR[Programm-Quittung]
  L --> PR
```

| Ziel | Was erzeugt wird | Was geprüft wird |
|---|---|---|
| **JSON-MML** | Je `readout`/`band`/`qband`/`suche` eine Anfrage im heutigen Format | MMA wie heute; keine neue Instruktion in Stufe 1 |
| **`.qam`** | Je `sei` mit Frame eine Zeile (`derive`, `convert`, `input`, `claim`) | Lean-Sätze `no_promotion`, `convert_sound`, `independent_iff` prüfen die Übersetzung unabhängig vom MML-2-Prüfer |
| **Python** | Für reine Funktionen ein Rezeptmodul mit `RECIPES` und `outcome(result, obligations, set_premises)`; `set_premises` = K | Unittests wie in `qam/recipes/test_*.py` |
| **Wolfram** | Gegenprobe der reinen Rechnung in exakter Arithmetik, mit `Print[...]`, Ausgabe nach `kNNNb_out.txt` | Vergleich Zahl für Zahl mit der Quittung |
| **Lean** (später) | Endliche exakte Prüfungen als `decide`-Sätze, wie `formal/QSFormal/Sedenion.lean` | Kernel-Prüfung ohne `sorry`/`native_decide` |

**Programm-Quittung.** Ein Lauf erzeugt eine Quittung höherer Ordnung: Hash des Moduls, Hash des Kerns, Registerversion, die
geordnete Liste der MMA-Quittungs-Hashes, der `.qam`-Hash, die Seed-Menge und die Blindheitsmarke. `replay` spielt jede MMA-Quittung
nach und prüft, dass dieselbe Programm-Quittung entsteht. Ein `guard` bleibt `guard`; Replay macht nichts grün.

## 7. Beispielprogramm 1: das Rezept `z3.copy-rule` neu geschrieben

Vorlage: `qam/recipes/z3_copies.py` und `qam/recipes/examples/z3_copy_rule_mml.json` (H242: span{1, K1, K2, K3} schließt genau für
a1 + a2 + a3 ≡ 0 mod π; 9 von 27 Zuordnungen).

```text
modul z3_kopien version "1" kern kernel-v5;
frame *;

setze kopien   : Bool = kern:H138-copies;          -- drei G2-Kopien mit Phase g·2π/3
setze cd       : Bool = kern:cayley-dickson-k457;  -- Konvention
setze xor      : Bool = kern:xor-reading;          -- Lesart
setze e8       : Bool = kern:embedding-e8;
setze e3       : Bool = kern:kernel-e3;

fn phase(g: Q) -> Winkel { gib g * 2/3 pi; }

-- exakter Rest |sin(a1+a2+a3)|^2, berechnet durch MMA in Q(sqrt3)
fn schliesst(g1: Q, g2: Q, g3: Q) -> Quittung<Bool> {
  gib readout "z3.copy-rule" { assignment: liste[g1, g2, g3] };
}

sei alle   = fuer g in tripel(0..2) sammle schliesst(g.0, g.1, g.2);   -- tripel: Bibliothek, alle 27 Tripel
sei anzahl = fuer q in alle zaehle q.status == continue;

pruefe anzahl == 9 sonst guard "H242: 9 von 27 erwartet";
pruefe fuer q in alle alle (q.status == continue) == ((q.args.0 + q.args.1 + q.args.2) mod 3 == 0)
       sonst guard "Z3-Gesetz verletzt";
```

Was der Prüfer meldet:

```
z3_kopien v1   Frame *   Status conditional   Inputs ∅   blind (siehe unten)
Kern: H138-copies, cayley-dickson-k457, xor-reading, embedding-e8, kernel-e3
Seed: keiner der nummerierten Einträge (B4 „Zuordnung Generation → Kopie“ wird NICHT berührt: kopien ≠ Generationen)
Hinweis: Ergebnis analytisch absehbar (H242 N1–N4 nicht blind) – als Erkundung führen.
Übersetzung: 27 READOUT-Anfragen (oder eine mit enumerate: true, Optimierung), 1 .qam-Akte, Wolfram-Gegenprobe
```

Der Status ist `conditional`, obwohl die Rechnung exakt ist, weil die Lesart „XOR“ und die Kopien gesetzt sind.
(Nachtrag Stufe 1: Nach Regel 5 ist die Lesart `xor-reading` der Klasse `reading` zugeordnet; der Prüfer meldet daher
`reading`, nicht `conditional`.) Das ist genau
der Status-Block des heutigen Rezepts (README_z3_copies.md, „Derived, set, not blind“), nur jetzt vom Prüfer abgeleitet statt von
Hand geschrieben. Die Blindheitsmarke muss in Stufe 2 aus den Ergebnis-Notizen kommen (heute nur Prosa); bis dahin setzt der
Autor `nachtraeglich` von Hand.

## 8. Beispielprogramm 2: m_W aus der Zählregel (mit absichtlichen Fehlern)

Vorlage: Register v5.14.0, Zeile `H15-mW` (80,3615 GeV) und ihre Abhängigkeitszeile H15 (Frame M; gesetzt: Relation
cot θ_W = γ_L, γ aus der Zählgleichung, CT-004; gemessen: m_Z; nachträglich: Relation post hoc gefunden).

```text
modul mw_aus_zaehlregel version "1" kern kernel-v5 register v5.14.0;
frame M, R;

setze zaehl : Bool = kern:r67.P;                   -- Zählregel, S2
setze rel   : Bool = kern:H15-relation;            -- cot θ_W = γ_L (identification)
setze ct    : Bool = kern:CT-004;                  -- Platzhalter
gemessen mZ : Intervall@M = mess:m_Z +- 0.0021;

sei gL : approx@M!proved = readout "op1.gamma-L" {};          -- FEHLER S4 (Aufstieg)
sei mW = mZ * gL / sqrt(1 + gL^2);
sei mW_R : Intervall@R = wert_im_ruheframe();                  -- gedachte Funktion mit Ergebnis in R, nur zur Illustration
pruefe mW in mW_R;                                             -- FEHLER F1 (R gegen M)

vorhersage mW_neu = mW kriterium widerlegt_wenn |mW - 80.3615| > 0 bei 3 sigma;   -- FEHLER R13 (eingefroren)
```

Meldungen:

```
fehler[S4]  `gL` annotiert `proved`; schwächster Bestandteil kern:r67.P ist `conditional` (Postulat).
fehler[F1]  `pruefe mW in mW_R`: Frame M gegen R; keine typisierte Abbildung R -> M im Store.
fehler[R13] Register v5.14.0 ist veröffentlicht und eingefroren; neue Vorhersage nur in einer neuen Version.
hinweis[H12] `mW` ist nachträglich: Abhängigkeitszeile H15, post_hoc „relation found post hoc (0.8 sigma)“.
Seed: S2 (Zählregel) über r67.P; Z1 als fester Wert mit Lesart; m_Z nicht gezählt (Einheit).
```

Nachtrag Stufe 1: Der Prüfer gibt für die englische Fassung (`qam/lang/examples/mw_counting_errors.mml2`) die Fehler
S4, F1, R13, zwei Hinweise H12 und die Warnung W3 (Rezept `op1.gamma-L` ist Platzhalter) aus. Als schwächsten Teil nennt S4
`kernel:CT-004` (Platzhalter, `reading`), nicht `r67.P`, weil der Platzhalter schwächer ist als das Postulat.

Korrigiert (Annotation weg, R-Vergleich weg, nur Nachrechnen der Registerzeile) läuft das Programm mit Status `reading`
(wegen der Identifikation H15) und Marke „nicht blind“, also genau so, wie das Register die Zeile schon führt. Hinweis: das Rezept
`op1.gamma-L` gibt es heute nicht; es ist ein Platzhalter und wäre in Stufe 3 aus der bestehenden Rechnung zu bauen.

## 9. Stufenplan

| Stufe | Inhalt | Annahme-Kriterium | Ändert Bestehendes? |
|---|---|---|---|
| **0** | Dieses Konzept | Autor entscheidet über Syntax-Sprache und Start | nein |
| **1** | Parser (Lark oder handgeschrieben) + Typprüfer in Python, eigener Ordner `qam/lang/`; Ziel nur JSON-MML; liest Kern und Register **nur lesend** | Beispiel 1 erzeugt dieselben MMA-Quittungen wie die heutigen JSON-Dateien; Beispiel 2 erzeugt genau die vier Meldungen; Negativ-Tests für jede Regel 1–13 | nein (neues Modul) |
| **2** | `.qam`-Export und Lauf von `qamcheck`; Blindheit aus einem maschinenlesbaren Feld der Ergebnis-Notizen | Jede `.qam` aus Stufe 1 besteht `qamcheck`; absichtlich fehlerhafte Programme erzeugen `.qam`, die `qamcheck` ebenfalls abweist (zwei unabhängige Prüfer) | nein |
| **3** | Codegen Python-Rezept + Wolfram-Gegenprobe; erste neue Rezepte direkt in MML 2 | Ein bestehendes Rezept (z. B. `z6.branch-reflection`) als MML 2 neu erzeugt, Tests und Gegenprobe identisch | neue Rezeptdateien, alte bleiben |
| **4** | MMA-Instruktion `RUN_PROGRAM` mit Programm-Quittung und Replay | Replay reproduziert die Programm-Quittung bit-genau; `guard` bleibt `guard` | ja, mit Freigabe (neue Instruktion in `readout_db.py`) |
| **5** | Semantik und Typ-Korrektheit in Lean (`QAM.Lang`): „gut typisiertes Programm ⇒ erzeugte `.qam` besteht `qamcheck`“ | Lean-Build grün ohne `sorry` | nein (neue Lean-Datei) |
| **6** | MCP-Werkzeuge `mml2_check` / `mml2_run` im Server `qsc-qam-research`; Skill-Anleitung | Ein Thread kann ein Programm prüfen und laufen lassen, ohne JSON zu schreiben | neue Werkzeuge |

Aufwand grob: Stufe 1 bis 3 sind je ein überschaubarer PR; Stufe 5 ist die schwerste (Beweisarbeit).

## 10. Offene Entscheidungen

1. **Schlüsselwörter Deutsch oder Englisch.** Das QAM-Paper und der Code sind englisch, die Notizen deutsch. Vorschlag: englische
   Schlüsselwörter (`let`, `fn`, `if`, `match`, `for`, `check`, `assume`, `measured`, `predict`, `via`) als Norm, deutsche als Alias.
   Die Beispiele hier sind deutsch zur Lesbarkeit.
2. **Name.** „MML 2“ ist Arbeitstitel.
3. **Wo die Prüfung lebt.** Vorschlag: Python für Stufe 1 (schnell, nutzt `secure_boot.py` und `prediction_register.py` direkt), Lean als
   zweiter, unabhängiger Prüfer ab Stufe 2.
4. **Blindheit maschinenlesbar.** Heute steht „nicht blind“ nur in Prosa der Ergebnis-Notizen. Für Regel 11/12 braucht es ein Feld
   (z. B. YAML-Kopf der Ergebnis-Notiz). Das ist eine Änderung der Arbeitsweise, keine des Codes.
5. **Seed-Zuordnung.** Die Abbildung Kerneintrag → Seed-Nummer gibt es heute nicht als Datei; sie wäre neu anzulegen (aus
   `Seed_Liste.md` und Bestandsaufnahme k838).

## 11. Grenzen

- Die Sprache prüft, was deklariert ist. Eine Setzung, die unter neuem Namen in den Kern kommt, erkennt sie nicht (wie QAM heute).
- Physikalische Wahrheit, Einheiten und die Richtigkeit einer Frame-Abbildung prüft sie nicht. Der Store definiert die Abbildungen.
- Der Parser ist (wie der `.qam`-Parser in Lean) unverifiziert, bis Stufe 5 das ändert.
- Ein `continue` heißt „Buchführung stimmt“, nicht „Hypothese trägt“. Urteile (trägt / teilweise / widerlegt) bleiben beim Menschen
  und der Vorab-Regel.

## 12. Umsetzung Stufe 1 (21.12.2026)

Entscheidung des Autors vom 21.12.2026: Stufe 1 bauen, englische Schlüsselwörter, deutsche als Alias.

- Code in `qam/lang/` (`syntax.py` Lexer und Parser, `check.py` Typprüfer und statischer Übersetzer, `__main__.py` CLI,
  `seed_map.json`, Beispiele `examples/*.mml2`, Tests `test_lang.py`, `README.md`). Bestehender Code bleibt unverändert;
  neu ist nur ein CI-Schritt in `qam-batch.yml`.
- Übersetzung durch Teilauswertung: exakte rationale Arithmetik, Vielfache von π, endliche Schleifen und eingesetzte
  Funktionen werden beim Übersetzen ausgerechnet; jede Wirkung wird eine statische JSON-MML-Anfrage. Bedingungen auf
  MMA-Ergebnisse stehen als Nachbedingungen im Plan.
- Geprüft (Tests): Beispiel 1 ergibt 27 `READOUT`-Anfragen; neun davon geben bei MMA `continue`, genau die Tripel mit
  g1 + g2 + g3 ≡ 0 mod 3 (von Hand mit `readout_db mma` nachgeprüft). Ein Einzeiler mit `enumerate: true` erzeugt dieselbe Anfrage
  wie `qam/recipes/examples/z3_copy_rule_mml.json` (bis auf die id) und dasselbe MMA-Ergebnis. Beispiel 2 gibt genau
  die oben genannten Meldungen. Je Regel mindestens ein Negativtest (27 Tests).
- Abweichungen vom Entwurf: `with:` in einer Anfrage und `given(wert, prämisse, …)` binden Prämissen an Werte;
  `.result`, `.status`, `.args` lesen eine Quittung; `match`, `tape`, `qtape`, `search` und `.qam`-Export fehlen noch.
- `seed_map.json` ordnet nur eindeutige Fälle zu (J → S1/Z2, r67.P → S2/Z1, N-hat-real → S11, sign-bit-SAhat → S4,
  share-two-thirds → Z4, copy-generation → B4, phi → Z3, dm2_31 → Z7). Vom Autor am 21.12.2026 bestätigt und erweitert (Abschnitt 18).

## 13. Abgleich mit der Definition im Companion (21.12.2026)

Anlass ist die Frage des Autors, ob sich der Entwurf an die Definition im Companion hält. Die Antwort war: nur
teilweise, denn der Entwurf ging vom Repo-Code aus. Entscheidung des Autors vom selben Tag: einen Abgleich-Abschnitt
schreiben und Stufe 1 anpassen. Quelle ist `sources/research/parts/v470/07_qam_infrastructure.tex`.

| Companion | Stand im Entwurf vorher | jetzt |
|---|---|---|
| Rollenteilung QAM = Objekt- und Speichergrammatik, MML = Routing- und Befehlsgrammatik, MMA = Ausführung und Auslese (`def:v3360-r16-router-language-role-split`) | stillschweigend gleich | ausdrücklich: MML 2 ist eine Oberfläche der MML-Rolle; Objekte bleiben QAM, Ausführung bleibt MMA |
| QAM über ZF, Grundprädikate QState, QLayer, QOp, QReadout, QBranch, QShell, QWitness, QTensor | fehlte | Ledger-Einträge tragen die Art (`frame` → QLayer, `assume`/`measured`/`let` → QState, `map` → QOp, `readout`/`predict` → QReadout, Prüfungen → QWitness); die ZF-Kodierung selbst ist nicht nachgebaut. Nachtrag 21.12.2026: nachgebaut in `qam/lean/QAM/ZF.lean` und im `.qam`-Export (Abschnitt 19) |
| Speicherzustand (A, O, R, G, L) und Befehlsalphabet STORE, LINK, SNAPSHOT, CLONE, ROLLBACK, SCRUB, MERGE_CAND, EXPORT (`def:mml-store-instructions`) | fehlte | jede Deklaration ist ein Befehl aus diesem Alphabet: `frame`/`assume`/`measured`/`let` STORE, `map` LINK, neue Anfrage EXPORT, `check`/`independent` SCRUB, `predict` MERGE_CAND, Programmende SNAPSHOT |
| MMA-Übergang, Status continue/halt/reject/guard, guard-treu und lineage-treu (`def:mma-store-transition`) | nur continue/guard/reject als Status von `check` | Plan `mml2-plan/2` hat ein Ledger: je Schritt Quellzustand, Befehl, Status, Zielzustand, Zustände als Hashkette; `reject` bei Fehler in der Zeile, `guard` bei Warnung; der abschließende SNAPSHOT gibt `halt` bei zulässigem Speicher, sonst `guard` mit Zahl der Defekte |
| „Keine Anweisung erzeugt ein Zertifikat allein durch Syntax“ | Regel S4 (keine Hebung) | unverändert, jetzt mit Verweis |
| Kriterium für physikalische Hebung (fünf Punkte, `def:v3360-r16-physical-promotion-criterion`) | fehlte | `predict` wird geprüft: Ziel (`of`), Kragen (deklarierter Frame), Vergleichsabbildung (`refuted_if … at … sigma`), Rückübersetzung (`source "Zeile"`), Nicht-Überanspruchung (neu: `leaves_open [OP1, …]`); fehlt ein Punkt, Warnung P1, die Vorhersage bleibt Router-Objekt |
| Trennung Maschine/Inhalt (`prop:v3360-r16-machine-content-separation`) | sinngemäß in „Grenzen“ | Geltungszeile des Plans verweist darauf |
| Schnappschuss und Klon (`def:qam-store-snapshot`), ROLLBACK, MERGE_CAND als Zusammenführung | fehlte | nur SNAPSHOT am Ende; Verzweigung und Rücksprung fehlen (append-only-Programme brauchen sie erst bei Zweigen, Stufe 2) |
| Sphaera-Array, Masken-Grammatik, HC/OP-Operationen (CAPTURE_HC, HANDOFF, NORMALIZE, ROUTE, COMPARE, RESOLVE, RETURN), Router-Spur | fehlte | weiter offen; Kandidat für Stufe 2, zusammen mit `match`, `tape`, `search` |

Zuordnung der Begriffe: Ein Ledger-Eintrag ist ein Schritt δ_store(S_n, I) im Sinn des Companion. Die Adresse ist der
Name der Deklaration bzw. die Anfrage-id. Guards sind die Diagnosen des Typprüfers in derselben Zeile. Der Ledger
liegt im Plan und wird nicht in den MMA-Speicher geschrieben; Stufe 1 bleibt nur lesend.

Grenzen: Die Zuordnung der Diagnosen zu Schritten läuft über die Zeilennummer, nicht über eine formale Guard-Liste.
Die Zulässigkeit des Speichers heißt hier „keine Fehler“; die Bedingungen des Companion an Adressen und Relationen sind
dadurch nur mittelbar abgedeckt (unbekannte Namen N2, nicht registrierte Abbildungen F2).

## 14. Umsetzung Stufe 2 (21.12.2026)

Auftrag des Autors vom 21.12.2026 („mach das“ auf die Frage nach Stufe 2).

- **QAM-Export.** Jedes Programm ergibt eine QAM-Akte im Format von `qam.sty`, das `qamcheck` liest (`qam/lean/QAM/QamFile.lean`).
  Die Hashkette folgt `qam/tools/qamhash.py`. Die Zuordnung: `map` → `map`, `measured` → Eingabe `<6,…>`, `assume` → `claim` mit
  Kerneintrag und Klasse im Wortlaut, `let`/`predict` → `derive(Prämissen)` oder `claim`, `via J(x)` → `convert(J,x)`,
  `independent` → `independent`. Frame und Status sind die *deklarierten*. Darum weist `qamcheck` eine Hebung (S4), eine Frame-Mischung
  (F1), eine Abbildung mit falscher Quelle (F2), ein falsches `independent` (I8) und einen doppelten Namen (N1) ebenfalls ab.
  Das sind zwei unabhängige Prüfer.
- **Annahme-Kriterium.** Die CI (`qam-lean.yml`) lässt beide Prüfer auf `qam/lang/examples/qam/ok_*` laufen; beide müssen annehmen.
  Auf `bad_*` und Beispiel 2 müssen beide ablehnen. Der Lean-Prüfer ließ sich im Cloud-Container nicht bauen (Lean-Toolchain
  nicht erreichbar). Lokal wurde mit `qamhash verify` und einer Nachbildung der Regeln von `QamFile.step` geprüft. Maßgeblich ist der
  CI-Lauf.
- **Nur Python prüft:** Kern (K9, M1), Register (R12, R13), Blindheit (H12, H13), Totalität (L1, L2) und Hebungskriterium (P1).
  Die Eingaben einer abgeleiteten Zeile sind die ihrer Prämissen, also durch Bau richtig.
- **Weitere Wirkungen.** `tape`, `qtape` und `search` werden zu RUN_TAPE, RUN_QTAPE und SEARCH_ROUTE übersetzt. Mit `record{…}` sind
  auch verschachtelte Argumente möglich. Die Beispiele `run_tape_mml.json`, `run_qtape_measure_0.json` und die Argumente von
  `spin_route_mml.json` entstehen genau so. MMA gibt für die Band-Anfrage dasselbe Ergebnis wie für die handgeschriebene Datei.
  Eine `premises`-Liste auf oberster Ebene einer Anfrage ist noch nicht ausdrückbar.
- **Blindheit maschinenlesbar (Entscheidung 4 aus Abschnitt 10).** `source "H617"` sucht nach einer Registerzeile, sonst nach
  `notes/research/**/Ergebnis_H617_*.md`. Eine Ergebnis-Notiz kann mit einem Kopf beginnen:
  `---` / `test: H617` / `blind: yes|partial|no` / `not_blind: [Grund, …]` / `---`. Die Gründe markieren den Wert als nicht blind (H12).
  Ohne Kopf kommt Hinweis H13. Heute hat keine Notiz einen solchen Kopf. Seit 21.12.2026 ist er für neue Ergebnis-Notizen Pflicht (Entscheidung des Autors, eingetragen in `hypothese-testen.md` und `AGENTS.md`).
- **Noch offen (Stufe 2b oder später):** `match`, Verzweigungen mit CLONE/ROLLBACK, HC/OP-Router-Operationen, Codegen (Stufe 3).

## 15. Umsetzung Stufe 2b und Stufe 3 (21.12.2026)

Auftrag des Autors vom 21.12.2026 („dann bau die stufe“: die Reste von Stufe 2 und Stufe 3).

- **`match` (`fall`).** Muster sind Literale oder zur Übersetzungszeit bekannte Werte, `_` ist der Rest. Ohne `_` müssen die Arme
  den Typ abdecken (`Status`: continue/guard/reject, `Bool`). Ist der Wert bekannt, entscheidet der Übersetzer; ein `match` auf eine
  Quittung wird als Weiche (`dispatches`) im Plan geführt und erst von MMA entschieden. Codes A1 (nicht vollständig), A2 (Arm doppelt
  oder nach `_`), A3 (Muster kein Literal).
- **Verzweigung mit CLONE/ROLLBACK.** `branch NAME { … } merge|rollback;` schreibt CLONE ins Ledger, danach MERGE_CAND (QBranch) oder
  ROLLBACK. Der Ausgangszustand von ROLLBACK ist der Schnappschuss, von dem CLONE ausging (Companion `def:mml-store-instructions`,
  `def:mma-store-transition`); die Abstammungskette bleibt lückenlos. Zurückgerollte Aussagen werden nicht exportiert und nicht gezählt,
  ihre Namen sind wieder frei. Eine Vorhersage in einem zurückgerollten Zweig ist ein Fehler (B1): Vorhersagen werden nie zurückgenommen.
- **HC/OP-Operationen.** Die Kette aus Companion Abschnitt 15 (`def:minimal-mml-hcop-instruction-alphabet`, `def:hcop-mma-object-types`)
  ist typisiert: capture → handoff → normalize → route → (compare → resolve) → return_op, dazu certify, scan, rank. Routen-Etikett,
  Eingangs-/Frontmarke und leeres Zertifikatsregister werden mitgeführt (`lem:mml-mma-execution-preserves-route-and-frontier-discipline`).
  Codes O1–O3, Warnung O4 bei `certify`. **Grenze:** Das ist Typ- und Ledger-Buchführung. MMA hat keinen HC/OP-Ausführer, und kein
  Zertifikat wird ausgestellt.
- **Stufe 3: Codegen.** `recipe "NAME" (…) { … }` wird zu einem Python-Rezept (`qam/recipes/mml2_<modul>.py`, exakte Brüche, gleicher
  Vertrag wie die handgeschriebenen Rezepte) und zu einer Wolfram-Gegenprobe (`qam/lang/examples/codegen/<modul>_gegenprobe.wl`).
  Befehl `python -m qam.lang codegen DATEI [--check]`; die CI prüft, dass die erzeugten Dateien zum Quelltext passen.
- **Annahme-Kriterium aus Abschnitt 9 erfüllt.** `examples/z6_branch.mml2` erzeugt `z6.branch-reflection` (H245) neu, als neues Rezept
  `mml2.z6.branch-reflection` (das alte bleibt, append-only; ein schon registrierter Name ist N1). Ergebnis (ohne die Felder `recipe`
  und `status`), Pflichten und gesetzte Prämissen stimmen auf 1708 Gittereingaben und den 16 festen Fällen mit dem alten Rezept
  überein; Ablehnungen ebenso; der MMA-Weg gibt continue/guard/reject. Das Rezept hat eine Boot-Probe und bootet unter kernel-v5 auf
  denselben sechs Kerneinträgen. Die Wolfram-Gegenprobe lief einmal mit Wolfram 15.0.1 (21.12.2026); die 16 Ausgabezeilen stimmen
  Byte für Byte mit der Python-Ausgabe überein (SHA-256 je Zeile in `z6_branch_gegenprobe_out.json`).
- **Grenzen.** Codegen deckt den reinen Teil der Sprache ab (keine Wirkungen, kein `via`, keine Kern- oder Messwerte im Rezept).
  Wolfram läuft nicht in der CI; geprüft wird die abgelegte Ausgabe. Der Bericht von kernel-v4 wurde nicht neu erzeugt, weil kernel-v4
  schon auf main Register v5.7.0 (S-Â) abweist; das ist unabhängig von dieser Stufe.
- **Offen (Stufe 4):** `RUN_PROGRAM`, also Weichen und Nachbedingungen gegen echte Quittungen auswerten; ein MMA-Ausführer für HC/OP.

## 16. Umsetzung Stufe 4 (21.12.2026)

Auftrag des Autors vom 21.12.2026 („bau es“: `RUN_PROGRAM`, Weichen und Nachbedingungen gegen echte MMA-Quittungen, HC/OP-Ausführer).
Das ist die Freigabe für die neuen Instruktionen in `readout_db.py` aus Abschnitt 9.

- **`RUN_PROGRAM`.** Neue MMA-Instruktion: Argument ist der Programmtext. MMA übersetzt, führt jede Anfrage des Plans als Schritt aus
  (READOUT, SEARCH_ROUTE, RUN_TAPE, RUN_QTAPE, RUN_HCOP; keine Verschachtelung), legt jede Schrittquittung ab und wertet danach `check`
  und `match` gegen die echten Quittungen aus. Die Programm-Quittung nennt Quell- und Sprach-Hash, Kern, Schritte mit Quittungs-Hash und
  Status, Prüfungen mit Ergebnis, Weichen mit gewähltem Arm und die gelesenen Quittungen. Befehl `python -m qam.lang run DATEI`.
- **Statusregel.** reject bei Übersetzungsfehlern oder gescheitertem `check … else reject`; guard bei gescheitertem `check … else guard`,
  bei nicht entscheidbarer Prüfung oder wenn ein Schritt guard/reject endete und das Programm dessen `.status` nie liest; sonst continue.
- **Annahme-Kriterium aus Abschnitt 9 erfüllt.** Replay (`receipt HASH --replay`) reproduziert die Programm-Quittung bitgenau (Tests in
  `test_lang.Stage4`, Beispiele `qam/lang/examples/run/`); ein guard bleibt guard, auch im Replay.
- **HC/OP-Ausführer `RUN_HCOP`** (`qam/tools/hcop_machine.py`). Führt ein HC/OP-Wort nach Companion Abschnitt 15 aus: Reihenfolge der
  Instruktionen, Δ_sep = D_joint − D_sep ≥ 0, Entscheidungsregel bind (Δ ≤ ε) / split (Δ > ε, Rangfolge stabil) / frontier (sonst).
  Routen-Etikett und Eingangsmarke bleiben, das Zertifikatsregister bleibt leer (`lem:mml-mma-execution-preserves-route-and-frontier-discipline`);
  `certify` gibt eine Pflicht (guard). In MML 2 heißt der Aufruf `execute(…)` bzw. `ausfuehren(…)`; der Übersetzer wendet dieselbe Regel
  statisch an (O3).
- **Grenzen.** Die D-Werte sind Eingaben, nicht aus Zuständen gerechnet. Die Maschine ändert die Marke nie (auch nicht auf frontier). Bei split
  wird kein Zweig ausgewählt, die Rangfolge ist nur ein Merker. Der Plan steht vor der Ausführung fest: ein `match` schaltet keine Schritte
  um, und Schritte in einem zurückgerollten Zweig laufen trotzdem (Aussagen verworfen, Quittungen bleiben). Kein offenes Problem wird
  dadurch geschlossen (OP1–OP5, C5, C6/T2 offen).

## 17. Weichen steuern die Schritte (21.12.2026)

Auftrag des Autors vom 21.12.2026 („mach das“: `match` soll steuern, welche Schritte laufen).

- **Ausführung beim Auswerten.** `RUN_PROGRAM` führt eine Anfrage jetzt aus, wenn die Auswertung sie erreicht, nicht mehr alle Anfragen
  vorab. Damit ist jede Quittung allem bekannt, was danach kommt.
- **`match` und `if` auf eine Quittung** wählen ihren Arm an der echten Quittung; nur der gewählte Arm führt seine Anfragen aus. Die anderen
  Arme werden weiter typgeprüft, ihre Anfragen stehen in der Programm-Quittung unter `skipped` und werden weder ausgeführt noch abgelegt.
  Der übersetzte Plan nennt je Weiche die Anfragen jedes Arms (`dispatches[].requests`). Beispiel `qam/lang/examples/run/steer.mml2`.
- **Statusregel ergänzt:** Bleibt ein `match` oder `if` nach dem Lauf unentschieden, endet das Programm mit guard.
- **Zurückgerollte Zweige** laufen weiter als Versuch (CLONE … ROLLBACK): ihre Schritte tragen `branch` und `rolled_back`, ein guard darin
  zählt weiter (ein guard geht nie verloren).
- **Grenze.** Argumente von Anfragen müssen weiter zur Übersetzungszeit feststehen: eine Quittung wählt zwischen Anfragen, berechnet aber
  keine neue. Replay reproduziert die Programm-Quittung bitgenau.

## 18. Seed-Zuordnung bestätigt, Rezepte portiert (21.12.2026)

Auftrag des Autors vom 21.12.2026 („ok“ zur Seed-Zuordnung als Karte und zur Umstellung der übrigen Rezepte).

- **Seed-Zuordnung.** Der Autor hat die Zuordnung Kerneintrag/Messwert → Seed-Eintrag auf der Entscheidungskarte vollständig übernommen
  („Alles übernehmen“, 8 bestehende und 15 neue Zeilen). `qam/lang/seed_map.json` führt jetzt 21 Kerneinträge und 6 Messschlüssel,
  einschließlich der Register-Prämissen P1–P13. Kerneinträge ohne Seed-Gegenstück bleiben ungezählt.
- **Portierte Rezepte.** `z3.copy-rule`, `z3.product-rule` (`qam/lang/examples/z3_recipes.mml2`), `hs.tower-break` und
  `hs.radon-hurwitz` (`qam/lang/examples/hs_tower.mml2`) sind als neue Rezepte `mml2.…` erzeugt; die alten bleiben (append-only), jedes
  neue Rezept hat eine Boot-Probe und bootet unter kernel-v5 auf denselben Setzungen. Gleichheit von Ergebnis (ohne `recipe`, `status`),
  Pflichten und Setzungen sowie gleiche Abweisungen prüft `qam/recipes/test_mml2_ported.py`. Die Wolfram-Gegenproben stimmen
  bytegenau mit Python überein (Wolfram 15.0.1, 21.12.2026).
- **Sprache ergänzt.** Optionale Parameter `name?: Typ` mit `has(name)`, Parametertyp `Any`, eingebaute Funktionen `nth`, `sum`, `xor`,
  `concat`, `join`, `flatten`, `kind`, `max`, `min`, `none()`. In Wolfram wird `+` zweier Listen als Verkettung erzeugt (`mmlPlus`);
  vorher wäre es bei zwei Namen als elementweise Addition übersetzt worden (beim ersten Wolfram-Lauf gefunden und behoben).
- **Nicht portiert.** `hs.sedenion-map` (Suche über 2^15 Basisteilmengen und Cliquen, ein Suchprogramm) sowie `lep.h227-masses` und
  `register.compare-measurement` (rechnen mit Gleitkomma bzw. Dezimalzahlen; MML 2 rechnet nur exakt).
- **Bekannter Unterschied.** Eine Kopienzahl als Zeichenkette `"1"` nimmt `mml2.z3.*` an, `z3.*` weist sie ab (Listenparameter wandeln
  rationale Zeichenketten um).
- Kein offenes Problem wird dadurch geschlossen (OP1–OP5, C5, C6/T2 offen).

## 19. ZF-Kodierung der Grundprädikate (21.12.2026)

Auftrag des Autors vom 21.12.2026 (Karte „Womit soll es bei MML 2 weitergehen?“, Wahl „ZF-Kodierung“): die Grundprädikate des Companion
(`07_qam_infrastructure.tex`, QAM über ZF) formal in die Sprache und nach Lean bringen.

- **Lean.** `qam/lean/QAM/ZF.lean` (nur Lean-Kern, kein `sorry`): Codes (Zahlen, Atome, endliche Mengen, Tupel), die acht Objektarten als
  getaggte Tupel `<0,a>` … `<7,p,q>`, die acht Grundprädikate QState … QTensor als Tag-Test (`pred_code`), Kodierung injektiv über ein
  Rücklesen (`decode_code`, `code_injective`). Ein Prüfer für die neuen `.qam`-Zeilen `zf K := <...>`, `transport o s t`, `read r s w`,
  `refine b s t`, `same s t`, gebunden an den Record: ein kodierter Zustand ist ein deklarierter Schlüssel, eine Schicht enthält nur
  Aussagen ihres Frames, ein Operator-Code ist eine deklarierte Abbildung zwischen den Frames seiner Schichten mit funktionalem Graphen,
  und `transport J x y` verlangt im Record `y := convert(J,x)`. Das sind die Klauseln 1–4 von QAdmTransport (`transport_sound`).
- **QClEq.** Die Abschlussklasse ist die von den angenommenen Transporten und Verfeinerungen erzeugte Äquivalenzrelation (`Linked`).
  Damit sind die beiden Axiome des Companion („QClEq ist eine Äquivalenzrelation“, „zulässiger Transport ⇒ QClEq“) hier Sätze; Klausel 5
  von QAdmTransport ist durch die Konstruktion erfüllt, nicht gesondert geprüft. Der Prüfer führt Klassen als Marken, die Invariante
  „gleiche Marke ⇒ verbunden“ ist bewiesen (`same_sound`, `checked_same`). QRead und QBranchRef/QShellRef haben eigene Sätze.
- **Sprache.** Neue eingebaute Funktion `same_class(a, b)` (Bool, beim Kompilieren entschieden) für zwei Werte der obersten Ebene; nur
  `let y = via J(x)` verbindet Klassen (der erste je `x` und Abbildung, weil der Graph funktional ist), `derive` nicht, eine
  zurückgerollte Verzweigung hinterlässt keine Verbindung. Der Export schreibt hinter den Record die ZF-Schicht (Zustände, Schichten je
  Frame, Zeugen je Messwert, Operator-Codes je Abbildung, Transporte, `same` je `check same_class`). Ein falsches `check same_class` ist
  in Python Fehler C1 und in `qamcheck` eine abgewiesene `same`-Zeile; beide Prüfer stimmen überein (`ok_zf.mml2`, `bad_same_class.mml2`).
- **Beispiele.** `qam/examples/zf.qam` mit allen acht Objektarten und allen fünf Relationen; sechs `bad_zf_*.qam` (nicht funktionaler
  Graph, Transport ohne `convert`, Klassenvergleich über `derive`, Schicht mit fremdem Frame, Zustand ohne Aussage, falsche Ablesung),
  die `qamcheck` in der CI abweisen muss.
- **Grenzen.** Mengen sind endliche Listen; QTensorAdm (auch im Companion ein Platzhalter) und abschlussverträgliche Ablesungen mit
  Faktorabbildung J sind nicht geprüft; die ZF-Zeilen stehen nicht in der Hash-Kette (geschützt über die Bindung an den Record).
- Kein offenes Problem wird dadurch geschlossen (OP1–OP5, C5, C6/T2 offen).

## 20. Berechnete Anfragen: Rückkopplung aus Quittungen (21.12.2026)

Auftrag des Autors vom 21.12.2026 (Karte „Wie geht es bei MML 2 weiter?“, Wahl „Berechnete Anfragen“): Werte aus Quittungen sollen in neue
Anfragen fließen, mit Replay und Typprüfung.

- **Sprache.** Ein Argument einer Anfrage, das aus einer früheren Quittung gelesen wird (`r.result…`, auch über `let`, `nth`, Rechnung
  oder `r.status`), macht die Anfrage zu einer berechneten Anfrage. Der Typ führt dafür ein Feld `fed` (welche Quittungen in den Wert
  fließen). Statt Fehler E1 gibt es den Hinweis E2. Der Plan (`mml2-plan/4`) führt sie unter `computed`: feste Kennung `<modul>_cNNN`
  nach ihrer Stelle im Programm, die gespeisten Argumente als Vorlage `{"computed": Ausdruck, "from": [Anfragen]}`, Buchführung
  (Frame, Status, Eingaben) wie bei statischen Anfragen.
- **Ausführung (RUN_PROGRAM).** MMA baut die Argumente, wenn die Auswertung die Anfrage erreicht, also erst nach den gelesenen Quittungen,
  und führt sie dann aus. Der Schritt nennt `computed_from` und die gebauten Argumente; die Wiederholung baut dieselbe Anfrage und
  reproduziert die Programm-Quittung bitgenau.
- **Typprüfung.** Beim Kompilieren hat ein Quittungswert den Typ `Unknown`, zur Laufzeit den Typ des tatsächlichen Werts. Ein
  deklarierter Typ wird dann geprüft; ein Widerspruch ist ein Laufzeitfehler (`reject`), und der falsch getypte Wert speist keine weitere
  Anfrage. Fehlt der gelesene Wert (etwa weil die Quittung `reject` ist), wird die Anfrage nicht gebaut, und das Programm endet `guard`.
- **Grenzen.** Die Sprache bleibt total: Rückkopplung wählt Argumente, nicht die Zahl der Anfragen (Schleifengrenzen weiterhin beim
  Kompilieren bekannt). In Rezepten bleibt ein Quittungswert Fehler E1. `compile` schreibt nur die statischen Anfragen als Dateien.
- **Beispiele.** `qam/lang/examples/run/feedback.mml2` (die Aufzählung von `z3.copy-rule` speist zwei Ablesungen: die fünfte schließende
  Zuordnung schließt erneut, eine Kopie mehr bricht die ℤ₃-Regel, `guard`), `feedback_type.mml2` (`reject`), `feedback_missing.mml2`
  (`guard`). Kein offenes Problem wird dadurch geschlossen (OP1–OP5, C5, C6/T2 offen).
