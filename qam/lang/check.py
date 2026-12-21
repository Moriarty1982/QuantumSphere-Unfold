"""Type checker and stage-1 compiler of MML 2.

The checker reads the sealed boot kernel, the prediction registers and the
typed frame maps *read-only* and checks a program against the rules of the
concept (section 5 of ``notes/qam_sprache/Entwurf_MML2_Programmiersprache.md``):

* frames (F1, F2): combine and compare only within one frame; change frame only
  through a declared map whose domain the store registers;
* status (S4): no annotation above the weakest part;
* inputs (I8): ``independent x`` only for a value without inputs;
* kernel (K9): every ``assume`` names an entry of the sealed kernel that is not
  limited by ``only_for``; measured values name a measured key (M1);
* blindness (H12, R12, R13): post-hoc parts are marked, a prediction must not
  contain the measured value of its own quantity, and a published register is
  frozen.

Stage 1 compiles by partial evaluation: exact rational arithmetic, finite loops
and inlined (non-recursive) functions are evaluated at compile time, and each
effect becomes one static JSON-MML request in the existing format.  Conditions
on effect results that cannot be decided before MMA runs are written to the
plan as post-conditions.  Nothing is executed and no store is written.
"""

import hashlib
import json
import re
from dataclasses import dataclass, field, replace
from fractions import Fraction
from pathlib import Path

from . import syntax as S

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
REGISTER_DIR = ROOT / "qam" / "recipes" / "data"
SEED_MAP = HERE / "seed_map.json"

STATUS = S.STATUSES
RANK = {s: i for i, s in enumerate(STATUS)}
# Status of a kernel entry by its class (concept, rule 5).
CLASS_STATUS = {"postulate": "conditional", "setting": "conditional", "convention": "conditional",
                "reading": "reading", "identification": "reading", "fitted": "reading",
                "placeholder": "reading", "cited_theorem": "proved"}
MAP_STATUS = "conditional"         # the typed frame maps are Convention-F readings of the store
EFFECT_STATUS = "computed"         # an MMA readout gives at most `computed` (no Lean link in stage 1)
NUMERIC = {"Q", "Q3", "Interval", "approx", "Angle", "Real"}
# Readout recipes the MMA adapter accepts besides the research registry (qam/tools/readout_db.py).
ADAPTER_RECIPES = {"em.gram-boost-range", "op1.marked-ring-pair-certificate", "op1.marked-ring-synthesis",
                   "op1.marked-ring-pair-search", "op1.spin-counting-effects"}


class Unknown:
    """A value that is only known after MMA runs."""

    def __repr__(self):
        return "?"


UNKNOWN = Unknown()


@dataclass(frozen=True)
class Ty:
    base: str = "Q"
    frame: str = "*"
    status: str = "proved"
    inputs: frozenset = frozenset()
    kernel: frozenset = frozenset()
    posthoc: frozenset = frozenset()
    receipts: frozenset = frozenset()

    def summary(self):
        text = f"{self.base}@{self.frame}!{self.status}"
        if self.inputs:
            text += f" inputs {{{', '.join(sorted(self.inputs))}}}"
        if self.posthoc:
            text += " not-blind"
        return text


@dataclass
class Diag:
    code: str
    level: str          # error, warning, hint
    line: int
    message: str

    def text(self):
        return f"{self.level}[{self.code}] line {self.line}: {self.message}"


@dataclass
class Receipt:
    request_id: str
    recipe: str
    args: dict


@dataclass
class Fn:
    decl: object


@dataclass
class Env:
    kernel_name: str = None
    kernel: dict = None
    kernel_sealed: bool = False
    register_name: str = None
    register: dict = None
    register_published: bool = False
    lookup_register: dict = None
    domains: dict = field(default_factory=dict)
    seeds: dict = field(default_factory=dict)
    recipes: set = field(default_factory=set)


NOTES_DIR = ROOT / "notes" / "research"


def front_matter(text):
    """Small reader for the front matter of a result note: ``key: value`` and ``key: [a, b]`` lines."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    meta = {}
    for raw in lines[1:]:
        if raw.strip() == "---":
            return meta
        if ":" not in raw:
            continue
        key, value = raw.split(":", 1)
        value = value.strip()
        if value.startswith("[") and value.endswith("]"):
            value = [v.strip().strip('"').strip("'") for v in value[1:-1].split(",") if v.strip()]
        else:
            value = value.strip('"').strip("'")
        meta[key.strip()] = value
    return None


def result_note(source):
    """Find ``Ergebnis_<source>*.md`` under notes/research (None if the folder or the note is missing)."""
    if not re.fullmatch(r"H[0-9]+", source or "") or not NOTES_DIR.is_dir():
        return None
    hits = sorted(NOTES_DIR.rglob(f"Ergebnis_{source}_*.md")) + sorted(NOTES_DIR.rglob(f"Ergebnis_{source}.md"))
    if not hits:
        return None
    path = hits[0]
    shown = path.relative_to(ROOT).as_posix() if path.is_relative_to(ROOT) else path.name
    return shown, front_matter(path.read_text(encoding="utf-8"))


def meet(*types):
    """Combine the bookkeeping of several types (status minimum, unions)."""
    types = [t for t in types if t is not None]
    return Ty(
        status=min((t.status for t in types), key=RANK.get, default="proved"),
        inputs=frozenset().union(*(t.inputs for t in types)),
        kernel=frozenset().union(*(t.kernel for t in types)),
        posthoc=frozenset().union(*(t.posthoc for t in types)),
        receipts=frozenset().union(*(t.receipts for t in types)),
    )


# ------------------------------------------------------------------------------------------------ environment

def load_env(program):
    from qam.boot import secure_boot
    env = Env()
    name = program.kernel or secure_boot.CURRENT
    if not name.startswith("kernel-"):
        name = "kernel-" + name
    env.kernel_name = name
    path = secure_boot.KERNEL_FILES.get(name)
    if path is not None:
        env.kernel = secure_boot.load_kernel(path)
        env.kernel_sealed = secure_boot.kernel_hash(env.kernel) == secure_boot.SEALS.get(name)
    published = {}
    for file in sorted(REGISTER_DIR.glob("register_v*.json")):
        data = json.loads(file.read_text(encoding="utf-8"))
        published[data["version"]] = data
    latest = max(published, key=lambda v: tuple(int(x) for x in v[1:].split("."))) if published else None
    if program.register:
        env.register_name = program.register
        env.register = published.get(program.register)
        env.register_published = env.register is not None and bool(env.register.get("published"))
    env.lookup_register = env.register or (published.get(latest) if latest else None)
    try:
        from qam.tools.research_mcp import DOMAINS
        env.domains = DOMAINS
    except Exception:          # pragma: no cover - the store module is part of the repository
        env.domains = {}
    if SEED_MAP.exists():
        env.seeds = json.loads(SEED_MAP.read_text(encoding="utf-8"))
    try:
        from qam import recipes
        env.recipes = set(recipes.registry()) | ADAPTER_RECIPES
    except Exception:          # pragma: no cover
        env.recipes = set(ADAPTER_RECIPES)
    return env


def edges(domains):
    return {(src, tgt) for domain in domains.values() for src, tgt in domain.items()}


# ------------------------------------------------------------------------------------------------ printer

def show(node):
    if isinstance(node, S.Num):
        return str(node.value)
    if isinstance(node, S.Str):
        return json.dumps(node.value)
    if isinstance(node, S.Name):
        return node.name
    if isinstance(node, S.Const):
        return str(node.value).lower() if isinstance(node.value, bool) else str(node.value)
    if isinstance(node, S.ListLit):
        return "list[" + ", ".join(show(i) for i in node.items) + "]"
    if isinstance(node, S.Unary):
        return f"{node.op} {show(node.operand)}" if node.op == "not" else f"-{show(node.operand)}"
    if isinstance(node, S.Binary):
        return f"({show(node.left)} {node.op} {show(node.right)})"
    if isinstance(node, S.Field):
        return f"{show(node.target)}.{node.field}"
    if isinstance(node, S.Call):
        return f"{node.fn}(" + ", ".join(show(a) for a in node.args) + ")"
    if isinstance(node, S.Via):
        return f"via {node.map}({show(node.arg)})"
    if isinstance(node, S.Effect):
        return f"{node.kind} {json.dumps(node.name)} {{...}}"
    if isinstance(node, S.If):
        return f"if {show(node.cond)} then {show(node.then)} else {show(node.other)}"
    if isinstance(node, S.Range):
        return f"{show(node.low)}..{show(node.high)}"
    if isinstance(node, S.For):
        return f"for {node.var} in {show(node.domain)} {node.mode} {show(node.body)}"
    return type(node).__name__


# ------------------------------------------------------------------------------------------------ checker

class PiMul:
    """Exact rational multiple of pi."""

    def __init__(self, k):
        self.k = Fraction(k)

    def __eq__(self, other):
        return isinstance(other, PiMul) and self.k == other.k

    def __hash__(self):
        return hash(("pi", self.k))

    def __repr__(self):
        return f"{self.k} pi"


MAX_STEPS = 10 ** 6


class Checker:
    def __init__(self, program, env):
        self.p = program
        self.env = env
        self.diags = []
        self.frames = {"*"}
        self.maps = {}
        self.vars = {}           # name -> (Ty, value)
        self.fns = {}
        self.requests = []
        self.request_index = {}
        self.postconditions = []
        self.predictions = []
        self.statements = []
        self.calls = []
        self.steps = 0
        self.events = []         # store transitions in program order (Companion def:mml-store-instructions)

    def event(self, instruction, kind, name, line, **extra):
        self.events.append(dict(instruction=instruction, qam=kind, address=name, line=line, **extra))

    # diagnostics
    def err(self, code, line, message):
        self.diags.append(Diag(code, "error", line, message))

    def warn(self, code, line, message):
        self.diags.append(Diag(code, "warning", line, message))

    def hint(self, code, line, message):
        self.diags.append(Diag(code, "hint", line, message))

    def tick(self, line):
        self.steps += 1
        if self.steps > MAX_STEPS:
            raise S.MMLSyntaxError(f"compile-time evaluation exceeds {MAX_STEPS} steps (bound of stage 1)", line)

    # entry
    def run(self):
        if self.env.kernel is None:
            self.err("K9", 1, f"kernel {self.env.kernel_name} is not a sealed kernel of qam/boot")
        elif not self.env.kernel_sealed:
            self.err("K9", 1, f"kernel {self.env.kernel_name} does not match its seal in qam/boot/secure_boot.py")
        for decl in self.p.decls:
            self.declaration(decl)
        return self

    def declaration(self, d):
        if isinstance(d, S.FrameDecl):
            self.frames.update(d.frames)
            for f in d.frames:
                self.event("STORE", "QLayer", f, d.line)
        elif isinstance(d, S.MapDecl):
            self.map_decl(d)
            self.event("LINK", "QOp", d.name, d.line, source=d.source, target=d.target)
        elif isinstance(d, S.Assume):
            self.assume(d)
            self.event("STORE", "QState", d.name, d.line, origin="kernel")
        elif isinstance(d, S.Measured):
            self.measured(d)
            self.event("STORE", "QState", d.name, d.line, origin="measured")
        elif isinstance(d, S.FnDecl):
            if d.name in self.fns or d.name in self.vars:
                self.err("N1", d.line, f"`{d.name}` is declared twice (append-only)")
            self.fns[d.name] = Fn(d)
        elif isinstance(d, S.Let):
            self.let(d, self.vars, top=True)
            self.event("STORE", "QState", d.name, d.line)
        elif isinstance(d, S.Check):
            self.check(d, self.vars)
            self.event("SCRUB", "QWitness", show(d.expr), d.line, action=d.action)
        elif isinstance(d, S.Independent):
            self.independent(d)
            self.event("SCRUB", "QWitness", d.name, d.line)
        elif isinstance(d, S.Predict):
            self.predict(d)
            self.event("MERGE_CAND", "QReadout", d.name, d.line, register=self.env.register_name)

    def bind(self, scope, name, line, value):
        if name in scope or name in self.fns:
            self.err("N1", line, f"`{name}` is declared twice (append-only)")
        scope[name] = value

    def map_decl(self, d):
        for f in (d.source, d.target):
            if f not in self.frames:
                self.err("F2", d.line, f"frame {f} of map `{d.name}` is not declared")
        domain = self.env.domains.get(d.store_id)
        if domain is None:
            self.err("F2", d.line, f"`{d.store_id}` is no typed frame map of the store "
                                   f"(known: {', '.join(sorted(self.env.domains)) or 'none'})")
        elif domain.get(d.source) != d.target:
            allowed = ", ".join(f"{a} -> {b}" for a, b in domain.items())
            self.err("F2", d.line, f"the store registers `{d.store_id}` only as {allowed}, not {d.source} -> {d.target}")
        self.maps[d.name] = d

    def assume(self, d):
        ident = d.ref.split(":", 1)[1]
        entry = None
        if self.env.kernel:
            entry = next((e for e in self.env.kernel["set"] if e["id"] == ident), None)
        if entry is None:
            self.err("K9", d.line, f"`kernel:{ident}` is not in {self.env.kernel_name}")
            ty = Ty(base=d.type.base, frame=d.type.frame or "*", status="open", kernel=frozenset({ident}))
        else:
            if entry.get("only_for"):
                self.err("K9", d.line, f"`kernel:{ident}` is limited to {', '.join(entry['only_for'])} (only_for)")
            posthoc = frozenset({f"kernel entry {ident} is post hoc"}) if entry.get("post_hoc") else frozenset()
            ty = Ty(base=d.type.base, frame=d.type.frame or "*", status=CLASS_STATUS.get(entry["class"], "open"),
                    kernel=frozenset({ident}), posthoc=posthoc)
        ty = self.annotate(ty, d.type, d.line, d.name)
        self.bind(self.vars, d.name, d.line, (ty, True))
        self.statements.append(self.statement(d.name, ty, "assume", d.line))

    def measured(self, d):
        key = d.ref.split(":", 1)[1]
        known = set(self.env.kernel.get("measured", {})) if self.env.kernel else set()
        if key not in known:
            self.err("M1", d.line, f"`mess:{key}` is no measured input of {self.env.kernel_name} "
                                   f"(known: {', '.join(sorted(known))})")
        if d.error is not None:
            self.expr(d.error, self.vars)
        ty = Ty(base=d.type.base, frame=d.type.frame or "*", status="computed", inputs=frozenset({key}))
        ty = self.annotate(ty, d.type, d.line, d.name)
        self.bind(self.vars, d.name, d.line, (ty, UNKNOWN))
        self.statements.append(self.statement(d.name, ty, "input", d.line))

    def annotate(self, ty, decl, line, name):
        """Apply a declared type: frame and status may only be checked or lowered, never raised."""
        if decl is None:
            return ty
        if decl.base and ty.base and decl.base != ty.base:
            if not (decl.base in NUMERIC and ty.base in NUMERIC) and ty.base != "Unknown":
                self.err("T1", line, f"`{name}` is declared {decl.base} but is {ty.base}")
        frame = ty.frame
        if decl.frame:
            if decl.frame not in self.frames and decl.frame != "*":
                self.err("F2", line, f"frame {decl.frame} is not declared")
            if ty.frame not in ("*", decl.frame):
                e = edges(self.env.domains)
                note = "" if (ty.frame, decl.frame) in e else f"; the store has no typed map {ty.frame} -> {decl.frame}"
                self.err("F1", line, f"`{name}` has frame {ty.frame}, declared {decl.frame}; change frame only with `via`{note}")
            frame = decl.frame
        status = ty.status
        if decl.status:
            if RANK[decl.status] > RANK[ty.status]:
                weakest = self.weakest(ty)
                self.err("S4", line, f"`{name}` is declared `{decl.status}`, but its weakest part {weakest} "
                                     f"is only `{ty.status}` (no promotion)")
            else:
                status = decl.status
        return replace(ty, base=decl.base or ty.base, frame=frame, status=status)

    def weakest(self, ty):
        if self.env.kernel:
            for entry in self.env.kernel["set"]:
                if entry["id"] in ty.kernel and CLASS_STATUS.get(entry["class"]) == ty.status:
                    return f"kernel:{entry['id']} ({entry['class']})"
        if ty.inputs:
            return "input " + ", ".join(sorted(ty.inputs))
        if ty.receipts:
            return "an MMA readout"
        return "a part"

    def let(self, d, scope, top=False):
        ty, value = self.expr(d.expr, scope)
        new = frozenset()
        if d.source:
            new = self.register_posthoc(d.source, d.line) - ty.posthoc
            ty = replace(ty, posthoc=ty.posthoc | new)
        ty = self.annotate(ty, d.type, d.line, d.name)
        self.bind(scope, d.name, d.line, (ty, value))
        if top:
            self.statements.append(self.statement(d.name, ty, "let", d.line, value))
            if new:
                self.hint("H12", d.line, f"`{d.name}` is not blind: {'; '.join(sorted(new))}")

    def register_posthoc(self, source, line):
        """Blindness of a `source`: a dependency row of the register, else the front matter of a result note."""
        reg = self.env.lookup_register
        row = None
        if reg is not None:
            deps = reg.get("dependencies", {})
            row = deps.get(source) if isinstance(deps, dict) else dict(deps).get(source)
        if row is not None:
            return frozenset(f"register {reg['version']} row {source}: {p}" for p in row.get("post_hoc", []))
        note = result_note(source)
        if note is None:
            where = f"dependency row of register {reg['version']}" if reg is not None else "register row"
            self.warn("W2", line, f"`{source}` is no {where} and no result note Ergebnis_{source}*.md")
            return frozenset()
        path, meta = note
        if meta is None:
            self.hint("H13", line, f"blindness of `{source}` is not machine-readable ({path} has no front matter "
                                   "with `blind:`); counted as blind")
            return frozenset()
        reasons = meta.get("not_blind") or []
        if str(meta.get("blind", "yes")).lower() in ("no", "partial", "false") and not reasons:
            reasons = [f"blind: {meta.get('blind')}"]
        return frozenset(f"result note {source}: {r}" for r in reasons)

    def statement(self, name, ty, kind, line, value=None):
        return {"name": name, "kind": kind, "line": line, "type": ty.summary(), "frame": ty.frame,
                "status": ty.status, "inputs": sorted(ty.inputs), "kernel": sorted(ty.kernel),
                "seed": self.seed(ty), "not_blind": sorted(ty.posthoc), "receipts": sorted(ty.receipts),
                "value": self.render(value)}

    def seed(self, ty):
        table = self.env.seeds
        out = set()
        for k in ty.kernel:
            out.update(table.get("kernel", {}).get(k, []))
        for k in ty.inputs:
            out.update(table.get("measured", {}).get(k, []))
        return sorted(out)

    def render(self, value):
        if value is None or isinstance(value, Unknown):
            return None if value is None else "?"
        if isinstance(value, bool):
            return value
        if isinstance(value, Fraction):
            return str(value)
        if isinstance(value, PiMul):
            return f"{value.k} pi"
        if isinstance(value, (list, tuple)):
            return [self.render(v) for v in value]
        if isinstance(value, Receipt):
            return {"receipt": value.request_id}
        return str(value)

    def check(self, d, scope):
        ty, value = self.expr(d.expr, scope)
        if value is True:
            return
        if value is False:
            self.err("C1", d.line, f"check fails at compile time ({d.action}): {d.message or show(d.expr)}")
            return
        self.postconditions.append({"line": d.line, "condition": show(d.expr), "on_failure": d.action,
                                    "message": d.message, "receipts": sorted(ty.receipts)})

    def independent(self, d):
        if d.name not in self.vars:
            self.err("N2", d.line, f"`{d.name}` is not declared")
            return
        ty, _ = self.vars[d.name]
        if ty.inputs:
            self.err("I8", d.line, f"`{d.name}` is not independent: it rests on the input(s) {', '.join(sorted(ty.inputs))}")

    def predict(self, d):
        ty, value = self.expr(d.expr, self.vars)
        self.expr(d.refuted_if, self.vars)
        self.expr(d.sigma, self.vars)
        if d.source:
            ty = replace(ty, posthoc=ty.posthoc | self.register_posthoc(d.source, d.line))
        if self.env.register_name is None:
            self.err("R13", d.line, "a prediction needs `register VERSION` in the module header")
        elif self.env.register_published:
            self.err("R13", d.line, f"register {self.env.register_name} is published ({self.env.register['published']}) "
                                    "and frozen; a new prediction goes into a new version")
        if d.quantity and d.quantity in ty.inputs:
            self.err("R12", d.line, f"`{d.name}` contains the measured value of its own quantity `{d.quantity}` "
                                    "(backward determined, not a prediction)")
        if ty.posthoc:
            self.hint("H12", d.line, f"prediction `{d.name}` is not blind: {'; '.join(sorted(ty.posthoc))}")
        promotion = self.promotion(d, ty)
        missing = [k for k, v in promotion.items() if not v]
        if missing:
            self.warn("P1", d.line, f"prediction `{d.name}` is not physically promotable (Companion "
                                    f"def:v3360-r16-physical-promotion-criterion), missing: {', '.join(missing)}; "
                                    "it stays a router-level object")
        self.predictions.append({"name": d.name, "quantity": d.quantity, "line": d.line,
                                 "promotion": promotion, "promotable": not missing,
                                 "leaves_open": d.leaves_open,
                                 "refuted_if": show(d.refuted_if), "sigma": show(d.sigma),
                                 "type": ty.summary(), "blind": not ty.posthoc, "seed": self.seed(ty),
                                 "register": self.env.register_name})

    def promotion(self, d, ty):
        """The five items of the Companion's physical promotion criterion, read on a `predict` declaration."""
        return {
            "target": bool(d.quantity),                             # (i) declared readout target: `of QUANTITY`
            "collar": ty.frame not in ("*", None),                  # (ii) boundary interface: a declared frame
            "comparison": d.refuted_if is not None and d.sigma is not None,  # (iii) comparison map
            "back_translation": bool(d.source),                     # (iv) back-translation: `source "ROW"`
            "non_overclaim": d.leaves_open is not None,             # (v) `leaves_open [OP...]`
        }

    # ---------------------------------------------------------------------------------------- expressions

    def frame_join(self, a, b, line, op):
        if a == "*" or a == b:
            return b
        if b == "*":
            return a
        note = ""
        e = edges(self.env.domains)
        if (a, b) not in e and (b, a) not in e:
            note = f"; the store has no typed map between {a} and {b}"
        self.err("F1", line, f"`{op}` combines frame {a} with frame {b}; change frame only with `via`{note}")
        return a

    def expr(self, n, scope):
        self.tick(n.line)
        if isinstance(n, S.Num):
            return Ty("Q"), n.value
        if isinstance(n, S.Str):
            return Ty("Str"), n.value
        if isinstance(n, S.Const):
            if n.value == "pi":
                return Ty("Angle"), PiMul(1)
            if isinstance(n.value, bool):
                return Ty("Bool"), n.value
            return Ty("Status"), n.value
        if isinstance(n, S.Name):
            if n.name in scope:
                return scope[n.name]
            if n.name in self.vars:
                return self.vars[n.name]
            self.err("N2", n.line, f"`{n.name}` is not declared")
            return Ty("Unknown", status="open"), UNKNOWN
        if isinstance(n, S.ListLit):
            parts = [self.expr(i, scope) for i in n.items]
            return replace(meet(*(t for t, _ in parts)), base="List",
                           frame=self.frames_of([t for t, _ in parts], n.line)), [v for _, v in parts]
        if isinstance(n, S.RecordLit):
            parts = {k: self.expr(v, scope) for k, v in n.fields.items()}
            return replace(meet(*(t for t, _ in parts.values())), base="Record",
                           frame=self.frames_of([t for t, _ in parts.values()], n.line)), \
                {k: v for k, (_, v) in parts.items()}
        if isinstance(n, S.Unary):
            t, v = self.expr(n.operand, scope)
            if n.op == "not":
                return replace(t, base="Bool"), (not v) if isinstance(v, bool) else UNKNOWN
            return t, self.arith("-", Fraction(0), v)
        if isinstance(n, S.Binary):
            return self.binary(n, scope)
        if isinstance(n, S.Field):
            return self.field(n, scope)
        if isinstance(n, S.Call):
            return self.call(n, scope)
        if isinstance(n, S.Via):
            return self.via(n, scope)
        if isinstance(n, S.Effect):
            return self.effect(n, scope)
        if isinstance(n, S.If):
            tc, vc = self.expr(n.cond, scope)
            ta, va = self.expr(n.then, scope)
            tb, vb = self.expr(n.other, scope)
            frame = self.frame_join(ta.frame, tb.frame, n.line, "if")
            ty = replace(meet(tc, ta, tb), base=ta.base, frame=frame)
            value = va if vc is True else vb if vc is False else UNKNOWN
            return ty, value
        if isinstance(n, S.Range):
            tl, vl = self.expr(n.low, scope)
            th, vh = self.expr(n.high, scope)
            if not all(isinstance(v, Fraction) and v.denominator == 1 for v in (vl, vh)):
                self.err("L1", n.line, "a range needs integer bounds known at compile time (stage 1)")
                return replace(meet(tl, th), base="List"), UNKNOWN
            return replace(meet(tl, th), base="List"), [Fraction(k) for k in range(int(vl), int(vh) + 1)]
        if isinstance(n, S.For):
            return self.loop(n, scope)
        raise S.MMLSyntaxError(f"cannot type {type(n).__name__}", n.line)

    def frames_of(self, types, line):
        frame = "*"
        for t in types:
            frame = self.frame_join(frame, t.frame, line, "list")
        return frame

    def arith(self, op, a, b):
        if isinstance(a, Unknown) or isinstance(b, Unknown) or a is None or b is None:
            return UNKNOWN
        try:
            if isinstance(a, PiMul) or isinstance(b, PiMul):
                if op in ("+", "-") and isinstance(a, PiMul) and isinstance(b, PiMul):
                    return PiMul(a.k + b.k if op == "+" else a.k - b.k)
                if op == "*" and isinstance(b, PiMul) and isinstance(a, Fraction):
                    return PiMul(a * b.k)
                if op == "*" and isinstance(a, PiMul) and isinstance(b, Fraction):
                    return PiMul(a.k * b)
                if op == "/" and isinstance(a, PiMul) and isinstance(b, Fraction):
                    return PiMul(a.k / b)
                if op == "/" and isinstance(a, PiMul) and isinstance(b, PiMul):
                    return a.k / b.k
                return UNKNOWN
            if not (isinstance(a, Fraction) and isinstance(b, Fraction)):
                return UNKNOWN
            if op == "+":
                return a + b
            if op == "-":
                return a - b
            if op == "*":
                return a * b
            if op == "/":
                return a / b if b else UNKNOWN
            if op == "mod":
                return a % b if b else UNKNOWN
            if op == "^":
                return a ** int(b) if b.denominator == 1 and (a or b >= 0) else UNKNOWN
        except (OverflowError, ZeroDivisionError):
            return UNKNOWN
        return UNKNOWN

    def binary(self, n, scope):
        ta, va = self.expr(n.left, scope)
        tb, vb = self.expr(n.right, scope)
        ty = meet(ta, tb)
        if n.op in ("and", "or"):
            if isinstance(va, bool) and isinstance(vb, bool):
                value = (va and vb) if n.op == "and" else (va or vb)
            elif n.op == "and" and (va is False or vb is False):
                value = False
            elif n.op == "or" and (va is True or vb is True):
                value = True
            else:
                value = UNKNOWN
            return replace(ty, base="Bool", frame=self.frame_join(ta.frame, tb.frame, n.line, n.op)), value
        frame = self.frame_join(ta.frame, tb.frame, n.line, n.op)
        if n.op in ("==", "!=", "<", "<=", ">", ">=", "in"):
            value = UNKNOWN
            if not isinstance(va, Unknown) and not isinstance(vb, Unknown):
                try:
                    value = {"==": lambda: va == vb, "!=": lambda: va != vb, "<": lambda: va < vb,
                             "<=": lambda: va <= vb, ">": lambda: va > vb, ">=": lambda: va >= vb,
                             "in": lambda: va in vb if isinstance(vb, list) else UNKNOWN}[n.op]()
                except TypeError:
                    value = UNKNOWN
            return replace(ty, base="Bool", frame=frame), value
        base = "Angle" if "Angle" in (ta.base, tb.base) else ta.base if ta.base != "Q" else tb.base
        return replace(ty, base=base, frame=frame), self.arith(n.op, va, vb)

    def field(self, n, scope):
        t, v = self.expr(n.target, scope)
        if isinstance(v, Receipt):
            if n.field == "status":
                return replace(t, base="Status"), UNKNOWN
            if n.field == "result":
                return replace(t, base="Unknown"), UNKNOWN
            if n.field == "args":
                return replace(t, base="Args"), dict(v.args)
            self.err("T2", n.line, f"a receipt has fields status, result and args, not `{n.field}`")
            return t, UNKNOWN
        if isinstance(v, dict):
            if n.field not in v:
                self.err("T2", n.line, f"no argument `{n.field}` (have {', '.join(v)})")
                return t, UNKNOWN
            return replace(t, base="Q"), v[n.field]
        if isinstance(v, (list, tuple)) and n.field.isdigit():
            k = int(n.field)
            if k >= len(v):
                self.err("T2", n.line, f"index {k} out of range ({len(v)} entries)")
                return t, UNKNOWN
            return replace(t, base="Q"), v[k]
        if isinstance(v, Unknown):
            return t, UNKNOWN
        self.err("T2", n.line, f"`{show(n.target)}` has no field `{n.field}`")
        return t, UNKNOWN

    def loop(self, n, scope):
        td, dom = self.expr(n.domain, scope)
        if not isinstance(dom, list):
            if not isinstance(n.domain, S.Range):              # a range already reported its own L1
                self.err("L1", n.line, "`for` needs a finite list or range known at compile time (stage 1)")
            return replace(td, base="Unknown"), UNKNOWN
        types, values = [td], []
        for item in dom:
            inner = dict(scope)
            inner[n.var] = (replace(td, base="Q"), item)
            t, v = self.expr(n.body, inner)
            types.append(t)
            values.append(v)
        ty = meet(*types)
        frame = self.frames_of(types[1:], n.line) if len(types) > 1 else "*"
        if n.mode == "collect":
            return replace(ty, base="List", frame=frame), values
        if n.mode == "count":
            if any(isinstance(v, Unknown) for v in values):
                return replace(ty, base="Q", frame=frame), UNKNOWN
            return replace(ty, base="Q", frame=frame), Fraction(sum(1 for v in values if v is True))
        if any(v is (n.mode == "any") for v in values):
            return replace(ty, base="Bool", frame=frame), n.mode == "any"
        if any(isinstance(v, Unknown) for v in values):
            return replace(ty, base="Bool", frame=frame), UNKNOWN
        return replace(ty, base="Bool", frame=frame), n.mode == "all"

    def call(self, n, scope):
        if n.fn in self.fns:
            return self.inline(n, scope)
        args = [self.expr(a, scope) for a in n.args]
        ty = meet(*(t for t, _ in args)) if args else Ty()
        frame = self.frames_of([t for t, _ in args], n.line)
        vals = [v for _, v in args]
        if n.fn in ("triples", "pairs", "tuples"):
            size = {"triples": 3, "pairs": 2}.get(n.fn)
            if n.fn == "tuples":
                size = int(vals[1]) if len(vals) == 2 and isinstance(vals[1], Fraction) else None
            if not isinstance(vals[0] if vals else None, list) or size is None:
                self.err("L1", n.line, f"`{n.fn}` needs a finite list known at compile time")
                return replace(ty, base="List"), UNKNOWN
            import itertools
            return replace(ty, base="List", frame=frame), [list(t) for t in itertools.product(vals[0], repeat=size)]
        if n.fn == "abs":
            v = vals[0]
            out = abs(v) if isinstance(v, Fraction) else PiMul(abs(v.k)) if isinstance(v, PiMul) else UNKNOWN
            return replace(ty, base=args[0][0].base, frame=frame), out
        if n.fn == "sqrt":
            v = vals[0]
            out = UNKNOWN
            if isinstance(v, Fraction) and v >= 0:
                import math
                num, den = math.isqrt(v.numerator), math.isqrt(v.denominator)
                if num * num == v.numerator and den * den == v.denominator:
                    out = Fraction(num, den)
            return replace(ty, base=args[0][0].base if out is not UNKNOWN else "approx", frame=frame), out
        if n.fn == "given":
            # given(value, premise, ...): the value rests on the named premises (their status, kernel, inputs)
            if not args:
                self.err("T3", n.line, "`given` needs a value and its premises")
                return ty, UNKNOWN
            first = args[0][0]
            return replace(ty, base=first.base, frame=first.frame if first.frame != "*" else frame), vals[0]
        if n.fn in ("len", "length"):
            v = vals[0]
            return replace(ty, base="Q", frame="*"), Fraction(len(v)) if isinstance(v, list) else UNKNOWN
        self.err("N2", n.line, f"unknown function `{n.fn}`")
        return replace(ty, base="Unknown", status="open"), UNKNOWN

    def inline(self, n, scope):
        fn = self.fns[n.fn].decl
        if n.fn in self.calls:
            self.err("L2", n.line, f"`{n.fn}` calls itself; functions are not recursive (total language)")
            return Ty("Unknown", status="open"), UNKNOWN
        if len(n.args) != len(fn.params):
            self.err("T3", n.line, f"`{n.fn}` takes {len(fn.params)} argument(s), got {len(n.args)}")
            return Ty("Unknown", status="open"), UNKNOWN
        inner, binding = {}, {}
        for (pname, ptype), arg in zip(fn.params, n.args):
            t, v = self.expr(arg, scope)
            pf = ptype.frame
            if pf and pf != "*":
                if pf in self.frames:
                    if t.frame not in ("*", pf):
                        self.err("F1", n.line, f"argument `{pname}` of `{n.fn}` needs frame {pf}, got {t.frame}")
                else:                                       # frame variable
                    if pf in binding and t.frame not in ("*", binding[pf]):
                        self.err("F1", n.line, f"frame variable {pf} of `{n.fn}` is bound to {binding[pf]}, got {t.frame}")
                    binding.setdefault(pf, t.frame)
            inner[pname] = (t, v)
        self.calls.append(n.fn)
        try:
            for stmt in fn.body:
                if isinstance(stmt, S.Let):
                    self.let(stmt, inner)
                else:
                    self.check(stmt, inner)
            ty, value = self.expr(fn.result, inner)
        finally:
            self.calls.pop()
        ret = fn.ret
        if ret.frame and ret.frame not in self.frames and ret.frame != "*":
            ret = replace(ret, frame=binding.get(ret.frame, "*"))
        return self.annotate(ty, replace(ret, base=ret.base if ret.base != "Receipt" else ty.base),
                             n.line, f"{n.fn}(...)"), value

    def via(self, n, scope):
        t, v = self.expr(n.arg, scope)
        m = self.maps.get(n.map)
        if m is None:
            self.err("F2", n.line, f"map `{n.map}` is not declared (declare it with `map {n.map} : A -> B from store:…`)")
            return t, UNKNOWN
        if t.frame not in ("*", m.source):
            self.err("F2", n.line, f"map `{n.map}` goes {m.source} -> {m.target}, but its argument has frame {t.frame}")
        status = min(t.status, MAP_STATUS, key=RANK.get)
        return replace(t, frame=m.target, status=status, kernel=t.kernel | {f"map:{m.store_id}"}), UNKNOWN

    # first argument of each effect: the string after the keyword
    EFFECT_KEY = {"readout": "recipe", "tape": "program", "qtape": "program", "search": "start"}

    def effect(self, n, scope):
        arguments, types = {self.EFFECT_KEY[n.kind]: n.name}, []
        static = True
        for key, node in n.args.items():
            if key == "with":
                continue
            t, v = self.expr(node, scope)
            types.append(t)
            j = self.to_json(v)
            if j is UNKNOWN:
                static = False
                self.err("E1", n.line, f"argument `{key}` of {n.kind} {n.name!r} is not known at compile time "
                                       "(MML 2 compiles static requests only)")
            arguments[key] = j
        if n.kind == "readout" and n.name not in self.env.recipes:
            self.warn("W3", n.line, f"recipe {n.name!r} is not known to the MMA adapter (placeholder?)")
        frame = arguments.get("frame") if isinstance(arguments.get("frame"), str) else "*"
        if frame not in self.frames:
            frame = "*"
        premises = []
        with_node = n.args.get("with")
        if with_node is not None:
            items = with_node.items if isinstance(with_node, S.ListLit) else [with_node]
            for item in items:
                premises.append(self.expr(item, scope)[0])
        if not static:
            return replace(meet(*types, *premises), base="Receipt", status="open"), UNKNOWN
        key = json.dumps(arguments, sort_keys=True)
        if key not in self.request_index:
            rid = f"{self.p.module}_{len(self.requests) + 1:03d}"
            self.request_index[key] = rid
            self.requests.append({"id": rid, "instruction": S.EFFECTS[n.kind], "guards": [], "arguments": arguments})
            self.event("EXPORT", "QReadout", rid, n.line, effect=S.EFFECTS[n.kind], target=n.name)
        rid = self.request_index[key]
        base = meet(*types, *premises)
        status = min(base.status, EFFECT_STATUS, key=RANK.get)
        ty = replace(base, base="Receipt", frame=frame, status=status, receipts=base.receipts | {rid})
        return ty, Receipt(rid, n.name, arguments)

    def to_json(self, v):
        if isinstance(v, Unknown) or v is None:
            return UNKNOWN
        if isinstance(v, bool) or isinstance(v, str):
            return v
        if isinstance(v, Fraction):
            return int(v) if v.denominator == 1 else f"{v.numerator}/{v.denominator}"
        if isinstance(v, PiMul):
            k = v.k
            return int(k) if k.denominator == 1 else f"{k.numerator}/{k.denominator}"
        if isinstance(v, list):
            out = [self.to_json(x) for x in v]
            return UNKNOWN if any(x is UNKNOWN for x in out) else out
        if isinstance(v, dict):
            out = {k: self.to_json(x) for k, x in v.items()}
            return UNKNOWN if any(x is UNKNOWN for x in out.values()) else out
        return UNKNOWN

    # ---------------------------------------------------------------------------------------- result

    def ledger(self, source_hash):
        """Store transitions with guard and lineage data (Companion def:mma-store-transition).

        Each entry names source state, instruction, guard status and output state; states are hash-chained.
        Status: reject if an error sits on the line, guard if a warning does, otherwise continue; the closing
        SNAPSHOT halts on an admissible store and returns guard with the defect count otherwise.
        """
        by_line = {}
        for diag in self.diags:
            by_line.setdefault(diag.line, set()).add(diag.level)
        state = hashlib.sha512(("mml2-store:" + source_hash).encode()).hexdigest()
        out = []
        for i, e in enumerate(self.events, 1):
            levels = by_line.get(e["line"], set())
            status = "reject" if "error" in levels else "guard" if "warning" in levels else "continue"
            entry = dict(step=i, source_state=state[:16], **e, status=status)
            state = hashlib.sha512((state + json.dumps(entry, sort_keys=True)).encode()).hexdigest()
            entry["output_state"] = state[:16]
            out.append(entry)
        defects = sum(1 for d in self.diags if d.level == "error")
        entry = dict(step=len(out) + 1, source_state=state[:16], instruction="SNAPSHOT", qam="QState",
                     address=self.p.module, line=None, status="halt" if not defects else "guard", defects=defects)
        state = hashlib.sha512((state + json.dumps(entry, sort_keys=True)).encode()).hexdigest()
        entry["output_state"] = state[:16]
        out.append(entry)
        return out

    def result(self, source_text):
        errors = [d for d in self.diags if d.level == "error"]
        tops = [s for s in self.statements if s["kind"] == "let"]
        status = min((s["status"] for s in self.statements), key=RANK.get, default="proved")
        seed = sorted({x for s in self.statements for x in s["seed"]} | {x for p in self.predictions for x in p["seed"]})
        kernel = sorted({x for s in self.statements for x in s["kernel"]})
        source_hash = hashlib.sha512(source_text.encode("utf-8")).hexdigest()
        return {
            "format": "mml2-plan/2",
            "module": self.p.module, "version": self.p.version,
            "source_sha512": source_hash,
            "kernel": self.env.kernel_name, "kernel_sealed": self.env.kernel_sealed,
            "register": self.env.register_name,
            "ok": not errors,
            "diagnostics": [d.__dict__ for d in self.diags],
            "summary": {"status": status, "kernel_entries": kernel, "seed": seed,
                        "not_blind": any(s["not_blind"] for s in tops) or any(not p["blind"] for p in self.predictions),
                        "requests": len(self.requests), "postconditions": len(self.postconditions)},
            "statements": self.statements,
            "requests": self.requests,
            "postconditions": self.postconditions,
            "predictions": self.predictions,
            "ledger": self.ledger(source_hash),
            "scope": "Router layer only (Companion prop:v3360-r16-machine-content-separation): frames, status, inputs, "
                     "kernel, blindness. No physics is checked and no open problem (OP1-OP5, C5, C6/T2) is closed "
                     "by a passing program.",
        }


def check_source(source_text):
    program = S.parse(source_text)
    env = load_env(program)
    checker = Checker(program, env).run()
    plan = checker.result(source_text)
    from .qamexport import export_qam
    plan["qam"] = export_qam(checker, source_text)
    return plan


def check_file(path):
    return check_source(Path(path).read_text(encoding="utf-8"))
