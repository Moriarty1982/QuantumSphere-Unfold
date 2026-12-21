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
    fed: frozenset = frozenset()    # receipts whose result or status flows into the value (known only at run time)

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
        fed=frozenset().union(*(t.fed for t in types)),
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
        table = recipes.registry()
        env.recipes = set(table) | ADAPTER_RECIPES
        env.recipe_modules = {name: entry[0].__name__ for name, entry in table.items()}
    except Exception:          # pragma: no cover
        env.recipes = set(ADAPTER_RECIPES)
    return env


def same(a, b):
    """Equality that keeps true apart from 1 (Python has True == 1)."""
    return (isinstance(a, bool) == isinstance(b, bool)) and a == b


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
    if isinstance(node, S.Match):
        arms = "; ".join(f"{'_' if p is None else show(p)} => {show(e)}" for p, e in node.arms)
        return f"match {show(node.subject)} {{ {arms} }}"
    if isinstance(node, S.RecordLit):
        return "record{" + ", ".join(f"{k}: {show(v)}" for k, v in node.fields.items()) + "}"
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
# pure built-ins added in stage 5 (exact; generated for Python and Wolfram): name -> arity (None = variadic)
PURE_BUILTINS = {"nth": 2, "sum": 1, "xor": 2, "concat": None, "join": 2, "kind": 1, "flatten": 1, "max": 1, "min": 1,
                 "none": 0}
RECIPE_PARAM_TYPES = {"Q", "Str", "Bool", "List", "Any"}

# HC/OP instruction alphabet (Companion def:minimal-mml-hcop-instruction-alphabet, def:hcop-mma-object-types):
# function -> (MMA instruction, QAM kind, accepted input object types, output object type)
HCOP = {
    "capture": ("CAPTURE_HC", "QOp", None, "HCState"),
    "handoff": ("HANDOFF_HC_OP", "QOp", ("HCState",), "HandoffPacket"),
    "normalize": ("NORMALIZE_OP", "QOp", ("HandoffPacket",), "OPNormalForm"),
    "route": ("ROUTE_OP", "QBranch", ("OPNormalForm",), "TaskRouting"),
    "compare": ("COMPARE_HC", "QOp", ("TaskRouting",), "ComparisonPacket"),
    "resolve": ("RESOLVE", "QBranch", ("ComparisonPacket",), "Decision"),
    "return_op": ("RETURN_OP", "QOp", ("Decision", "TaskRouting"), None),
    "certify": ("CERTIFY?", "QWitness", None, "CertificateFinal"),
    "scan": ("SCAN", "QReadout", None, "Candidates"),
    "rank": ("RANK", "QReadout", ("Candidates",), "Candidates"),
}
HCOP_ALIASES = {"ausfuehren": "execute", "erfassen": "capture", "uebergeben": "handoff", "normieren": "normalize", "leiten": "route",
                "vergleichen": "compare", "entscheiden": "resolve", "zurueckgeben": "return_op",
                "zertifizieren": "certify", "abtasten": "scan", "ordnen": "rank"}
DECISIONS = {"bind": "BoundState", "split": "SplitState", "frontier": "FrontierState"}
HCOP_CHAIN = "capture -> handoff -> normalize -> route -> (compare -> resolve ->) return_op"


def hcop_decide(delta, epsilon, stable):
    """def:hc-origin-comparison-decision-rule (same rule as qam/tools/hcop_machine.decide)."""
    if delta <= epsilon:
        return "bind"
    return "split" if stable else "frontier"


def kind_of(value):
    """The base type of a value read from a receipt at run time (run-time type check of fed values)."""
    if isinstance(value, bool):
        return "Bool"
    if isinstance(value, Fraction):
        return "Q"
    if isinstance(value, str):
        return "Str"
    if isinstance(value, list):
        return "List"
    if isinstance(value, dict):
        return "Record"
    return "Unknown"


def from_json(value):
    """A receipt value as an MML 2 value (stage 4): integers become exact rationals."""
    if isinstance(value, bool) or isinstance(value, str) or value is None:
        return value
    if isinstance(value, int):
        return Fraction(value)
    if isinstance(value, float):
        return Fraction(str(value))
    if isinstance(value, list):
        return [from_json(x) for x in value]
    if isinstance(value, dict):
        return {k: from_json(x) for k, x in value.items()}
    return UNKNOWN


class Checker:
    def __init__(self, program, env, receipts=None, execute=None):
        self.p = program
        self.env = env
        # stage 4 (RUN_PROGRAM): request id -> MMA receipt; checks and matches are then decided at run time
        self.execute = execute   # run mode: execute(request) -> receipt, called when a live request is reached
        self.receipts = {} if execute is not None and receipts is None else receipts
        self.check_outcomes = []
        self.match_outcomes = []
        self.if_outcomes = []
        self.inspected = set()
        self.dormant = 0         # > 0 inside an arm that was not chosen: its requests are typed but not executed
        self.arm_collect = []    # request ids met inside each arm (for the dispatch table of the plan)
        self.step_log = []       # executed requests in order: id, instruction, branch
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
        self.dispatches = []     # `match` on values only MMA knows (receipt status), kept for the runner
        self.branches = []       # CLONE ... MERGE_CAND / ROLLBACK
        self.branch_stack = []
        self.recipes = []        # recipe declarations for code generation (stage 3)
        self.in_recipe = False
        self.recipe_params = {}  # parameters of the recipe being checked: name -> optional?
        self.recipe_fns = {}     # inside a recipe a function is typed once with unknown arguments (cached type)
        self.computed = []       # computed requests: arguments fed by receipts, built and executed at run time
        self.computed_count = 0  # computed request sites in evaluation order (same order in compile and run mode)
        self.uncomputed = []     # run mode: computed requests whose arguments stayed unknown (no result to feed)
        self.links = []          # admissible transports `let y = via J(x)` as (x, J, y): QAdmTransport (ZF layer)
        self.same_checks = []    # top-level `check same_class(a, b)`: exported as ZF `same a b`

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
            if isinstance(d.expr, S.Call) and d.expr.fn == "same_class" and len(d.expr.args) == 2 \
                    and all(isinstance(a, S.Name) for a in d.expr.args):
                self.same_checks.append((d.expr.args[0].name, d.expr.args[1].name, d.line))
            self.event("SCRUB", "QWitness", show(d.expr), d.line, action=d.action)
        elif isinstance(d, S.Independent):
            self.independent(d)
            self.event("SCRUB", "QWitness", d.name, d.line)
        elif isinstance(d, S.Predict):
            if any(b["outcome"] == "rollback" for b in self.branch_stack):
                self.err("B1", d.line, f"prediction `{d.name}` sits in a branch that is rolled back; a prediction "
                                       "is never withdrawn (register append-only), move it out of the branch")
            self.predict(d)
            self.event("MERGE_CAND", "QReadout", d.name, d.line, register=self.env.register_name)
        elif isinstance(d, S.Branch):
            self.branch(d)
        elif isinstance(d, S.RecipeDecl):
            self.recipe(d)
            self.event("STORE", "QOp", d.name, d.line, origin="recipe")
        elif isinstance(d, S.Premise):
            self.err("T4", d.line, "`premise` belongs in a recipe")

    def branch(self, d):
        """CLONE a guarded side branch, then MERGE_CAND it into the store or ROLLBACK to the snapshot
        (Companion def:qam-store-snapshot, def:mml-store-instructions)."""
        if any(b["name"] == d.name for b in self.branches) or any(b["name"] == d.name for b in self.branch_stack):
            self.err("N1", d.line, f"branch `{d.name}` is declared twice")
        self.event("CLONE", "QBranch", d.name, d.line)
        saved = (dict(self.vars), set(self.frames), dict(self.maps), dict(self.fns), len(self.statements),
                 len(self.links))
        frame = {"name": d.name, "outcome": d.outcome, "line": d.line}
        self.branch_stack.append(frame)
        try:
            for decl in d.decls:
                self.declaration(decl)
        finally:
            self.branch_stack.pop()
        added = self.statements[saved[4]:]
        names = [s["name"] for s in added]
        for s in added:
            s.setdefault("branch", d.name)
        if d.outcome == "rollback":
            self.vars, self.frames, self.maps, self.fns = saved[0], saved[1], saved[2], saved[3]
            del self.links[saved[5]:]
            for s in added:
                s["rolled_back"] = True
            for step in self.step_log:
                if d.name in step["branch"]:
                    step["rolled_back"] = True
            self.event("ROLLBACK", "QBranch", d.name, d.line, discarded=names)
        else:
            self.event("MERGE_CAND", "QBranch", d.name, d.line, merged=names)
        self.branches.append(dict(frame, statements=names))

    def recipe(self, d):
        """A recipe: parameters are MMA arguments, known only at run time; checked here, generated by codegen."""
        if any(r.name == d.name for r in self.recipes):
            self.err("N1", d.line, f"recipe {d.name!r} is declared twice")
        own = f"qam.recipes.mml2_{self.p.module}"
        if d.name in self.env.recipes and getattr(self.env, "recipe_modules", {}).get(d.name) != own:
            self.err("N1", d.line, f"recipe {d.name!r} already exists in qam/recipes; a regenerated recipe gets a new "
                                   "name (old recipes stay, append-only)")
        scope = {}
        self.recipe_params = {pname: ptype.optional for pname, ptype in d.params}
        for pname, ptype in d.params:
            if ptype.base not in RECIPE_PARAM_TYPES:
                self.err("T5", d.line, f"recipe parameter `{pname}` has type {ptype.base}; allowed: "
                                       f"{', '.join(sorted(RECIPE_PARAM_TYPES))}")
            scope[pname] = (Ty(ptype.base, frame=ptype.frame or "*", status=ptype.status or "proved"), UNKNOWN)
        self.in_recipe = True
        try:
            for stmt in d.body:
                if isinstance(stmt, S.Let):
                    self.let(stmt, scope)
                elif isinstance(stmt, S.Check):
                    self.check(stmt, scope, record=False)
            ty, _ = self.expr(d.result, scope)
        finally:
            self.in_recipe = False
            self.recipe_params = {}
        if ty.base not in ("Record", "Unknown"):
            self.err("T5", d.line, f"recipe {d.name!r} returns {ty.base}; a recipe returns a record (its readout)")
        self.recipes.append(d)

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
            if not (decl.base in NUMERIC and ty.base in NUMERIC) and ty.base != "Unknown" and decl.base != "Any":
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
        before = len(self.diags)
        ty = self.annotate(ty, d.type, d.line, d.name)
        if ty.fed and any(x.level == "error" for x in self.diags[before:]):
            value = UNKNOWN      # a receipt value that fails its declared type feeds nothing further
        self.bind(scope, d.name, d.line, (ty, value))
        if top and isinstance(d.expr, S.Via) and isinstance(d.expr.arg, S.Name) and d.expr.arg.name in self.vars \
                and d.expr.map in self.maps \
                and not any(a == d.expr.arg.name and m == d.expr.map for a, m, _ in self.links):
            # the coded graph of J is functional: only the first `via J(x)` of an x is its transport
            self.links.append((d.expr.arg.name, d.expr.map, d.name))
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

    def check(self, d, scope, record=True):
        ty, value = self.expr(d.expr, scope)
        if d.message_expr is not None:
            mt, _ = self.expr(d.message_expr, scope)
            if mt.base not in ("Str", "Unknown"):
                self.err("T1", d.line, f"the message of a check is {mt.base}, expected Str")
        if not record or self.in_recipe:   # in a recipe: a run-time obligation (guard) or a malformed request (reject)
            return
        if self.receipts is not None and ty.receipts:
            self.check_outcomes.append({"line": d.line, "condition": show(d.expr), "on_failure": d.action,
                                        "message": d.message, "receipts": sorted(ty.receipts),
                                        "holds": value if isinstance(value, bool) else None})
            return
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
            compile_mode = self.execute is None
            (ta, va), met_a = self.arm(n.then, scope, live=compile_mode or vc is True)
            (tb, vb), met_b = self.arm(n.other, scope, live=compile_mode or vc is False)
            if self.receipts is not None and tc.receipts and not self.in_recipe and not self.dormant:
                self.if_outcomes.append({"line": n.line, "condition": show(n.cond),
                                         "value": vc if isinstance(vc, bool) else None,
                                         "arm": "then" if vc is True else "else" if vc is False else None})
            if not isinstance(vc, bool) and tc.receipts and not self.in_recipe and compile_mode:
                self.dispatches.append({"line": n.line, "subject": show(n.cond), "receipts": sorted(tc.receipts),
                                        "arms": ["then", "else"],
                                        "requests": {a: m for a, m in (("then", met_a), ("else", met_b)) if m}})
            frame = self.frame_join(ta.frame, tb.frame, n.line, "if")
            ty = replace(meet(tc, ta, tb), base=ta.base, frame=frame)
            value = va if vc is True else vb if vc is False else UNKNOWN
            return ty, value
        if isinstance(n, S.Range):
            tl, vl = self.expr(n.low, scope)
            th, vh = self.expr(n.high, scope)
            if self.in_recipe and any(isinstance(v, Unknown) for v in (vl, vh)):
                return replace(meet(tl, th), base="List"), UNKNOWN      # bounds of a recipe are run-time values
            if not all(isinstance(v, Fraction) and v.denominator == 1 for v in (vl, vh)):
                self.err("L1", n.line, "a range needs integer bounds known at compile time (stage 1)")
                return replace(meet(tl, th), base="List"), UNKNOWN
            return replace(meet(tl, th), base="List"), [Fraction(k) for k in range(int(vl), int(vh) + 1)]
        if isinstance(n, S.For):
            return self.loop(n, scope)
        if isinstance(n, S.Match):
            return self.match(n, scope)
        raise S.MMLSyntaxError(f"cannot type {type(n).__name__}", n.line)

    def match(self, n, scope):
        ts, vs = self.expr(n.subject, scope)
        seen, types, frame, value, chosen = [], [ts], "*", UNKNOWN, False
        wildcard, arm_requests = False, []
        for pattern, body in n.arms:
            if wildcard:
                self.err("A2", n.line, "arm after `_` is never reached")
            if pattern is None:
                wildcard = True
                pv = None
            else:
                _, pv = self.expr(pattern, scope)
                if isinstance(pv, Unknown) or not isinstance(pv, (bool, str, Fraction, PiMul)):
                    self.err("A3", n.line, f"pattern `{show(pattern)}` must be a literal (number, string, true/false, "
                                           "continue/guard/reject)")
                elif any(pv == x and type(pv) is type(x) for x in seen):
                    self.err("A2", n.line, f"pattern `{show(pattern)}` appears twice")
                else:
                    seen.append(pv)
            hit = not chosen and not isinstance(vs, Unknown) and (pattern is None or same(vs, pv))
            (tb, vb), met = self.arm(body, scope, live=hit or self.execute is None)
            arm_requests.append(("_" if pattern is None else show(pattern), met))
            types.append(tb)
            frame = self.frame_join(frame, tb.frame, n.line, "match")
            if hit:
                value, chosen = vb, True
        if not wildcard:
            full = {"Status": {"continue", "guard", "reject"}, "Bool": {True, False}}.get(ts.base)
            if full is not None and set(seen) >= full:
                pass
            elif not chosen:
                need = f" (missing: {', '.join(sorted(map(str, full - set(seen))))})" if full is not None else ""
                self.err("A1", n.line, f"`match` is not exhaustive{need}; add the missing arms or `_ => ...`")
        if self.receipts is not None and ts.receipts and not self.in_recipe and not self.dormant:
            arm = next(("_" if p is None else show(p) for p, _ in n.arms
                        if not isinstance(vs, Unknown) and (p is None or same(vs, self.expr(p, scope)[1]))), None)
            self.match_outcomes.append({"line": n.line, "subject": show(n.subject), "value": self.to_json(vs)
                                        if not isinstance(vs, Unknown) else None, "arm": arm})
        if isinstance(vs, Unknown) and ts.receipts and not self.in_recipe:
            self.dispatches.append({"line": n.line, "subject": show(n.subject), "receipts": sorted(ts.receipts),
                                    "arms": ["_" if p is None else show(p) for p, _ in n.arms],
                                    "requests": {a: met for a, met in arm_requests if met}})
        base = types[1].base if len(types) > 1 else "Unknown"
        return replace(meet(*types), base=base, frame=frame), value

    def arm(self, body, scope, live):
        """Type an arm of `match`/`if`; in run mode only a live arm executes its requests (the others are typed)."""
        self.arm_collect.append([])
        if not live:
            self.dormant += 1
        try:
            return self.expr(body, scope), self.arm_collect[-1]
        finally:
            if not live:
                self.dormant -= 1
            met = self.arm_collect.pop()
            if self.arm_collect:
                self.arm_collect[-1].extend(r for r in met if r not in self.arm_collect[-1])

    def hcop(self, n, name, args):
        """One typed HC/OP instruction; route tag, entry/frontier flag and empty certificate register are kept
        (Companion lem:mml-mma-execution-preserves-route-and-frontier-discipline). The value carries the word
        (`steps`) that `execute` sends to MMA as RUN_HCOP (stage 4)."""
        instruction, kind, accepts, out = HCOP[name]
        ty = meet(*(t for t, _ in args)) if args else Ty()
        status = min(ty.status, EFFECT_STATUS, key=RANK.get)   # a machine step is at most `computed`
        first_ty, first = args[0] if args else (Ty("Unknown"), UNKNOWN)
        packet = dict(first) if isinstance(first, dict) and "object" in first else {}
        got = packet.get("object", first_ty.base)
        if accepts is not None and got not in accepts and got != "Unknown":
            self.err("O1", n.line, f"`{name}` takes {' or '.join(accepts)}, got {got}; order: {HCOP_CHAIN}")
        step = {"op": instruction.rstrip("?")}
        extra = [v for _, v in args[1:]]
        value = UNKNOWN
        if name == "capture":
            tag = extra[0] if extra else "untagged"
            value = {"object": out, "route": tag if isinstance(tag, str) else "?", "flag": "entry", "certificate": "empty",
                     "steps": []}
            packet = value
        elif name in ("handoff", "normalize"):
            value = dict(packet, object=out) if packet else UNKNOWN
        elif name == "route":
            paired = extra[0] if extra else False
            if isinstance(paired, bool):
                step["paired"] = paired
            value = dict(packet, object=out, paired=paired) if packet else UNKNOWN
        elif name == "compare":
            if packet.get("paired") is False:
                self.err("O2", n.line, "the routing does not select the paired branch; `compare` is skipped, "
                                       "use `return_op` on the routing (single work family)")
            data = {}
            if len(extra) == 2:
                if all(isinstance(x, Fraction) for x in extra):
                    if extra[0] < 0 or extra[1] < 0 or extra[0] < extra[1]:
                        self.err("O3", n.line, "`compare(r, d_joint, d_sep)` needs 0 <= d_sep <= d_joint "
                                               "(Delta_sep = D_joint - D_sep >= 0)")
                    data = {"d_joint": extra[0], "d_sep": extra[1]}
                    step.update(d_joint=self.to_json(extra[0]), d_sep=self.to_json(extra[1]))
            elif extra:
                self.err("T3", n.line, "`compare` takes the routing and optionally d_joint and d_sep")
            value = dict(packet, object=out, **data) if packet else UNKNOWN
        elif name == "resolve":
            declared = next((x for x in extra if isinstance(x, str)), None)
            epsilon = next((x for x in extra if isinstance(x, Fraction)), None)
            stable = next((x for x in extra if isinstance(x, bool)), None)
            if declared is not None and declared not in DECISIONS:
                self.err("O3", n.line, f"`resolve` records exactly one of bind, split, frontier, not {declared!r}")
            decision = declared
            if epsilon is not None:
                if epsilon <= 0:
                    self.err("O3", n.line, "the comparison tolerance epsilon must be > 0")
                elif "d_joint" in packet:
                    computed = hcop_decide(packet["d_joint"] - packet["d_sep"], epsilon, bool(stable))
                    if declared is not None and declared != computed:
                        self.err("O3", n.line, f"declared decision {declared} contradicts the decision rule ({computed})")
                    decision = computed
                else:
                    self.err("O3", n.line, "`resolve` with epsilon needs `compare(r, d_joint, d_sep)`")
                step["epsilon"] = self.to_json(epsilon)
                if stable is not None:
                    step["ranking_stable"] = stable
            if declared is not None:
                step["decision"] = declared
            value = dict(packet, object=out, decision=decision if isinstance(decision, str) else "?") if packet else UNKNOWN
        elif name == "return_op":
            if got == "TaskRouting" and packet.get("paired") is True:
                self.err("O2", n.line, "the routing selects the paired branch; run `compare` and `resolve` first")
            if got == "Decision":
                out = DECISIONS.get(packet.get("decision"), "ReturnState")
            else:
                out = "SingleBranch"
            # the flag is kept: only a proved trigger outside the machine changes it (Companion lemma)
            value = dict(packet, object=out) if packet else UNKNOWN
        elif name == "certify":
            self.warn("O4", n.line, "no machine step fills the certificate register: a certificate needs the "
                                    "mathematical trigger discharged outside the machine interface "
                                    "(Companion def:hcop-mma-object-types)")
            status = "open"
            value = dict(packet, object=out, certificate="empty") if packet else UNKNOWN
        elif name in ("scan", "rank"):
            items = first if isinstance(first, list) else None
            if name == "rank" and isinstance(first, dict):
                items = first.get("items")
            if isinstance(items, list) and name == "rank" and all(isinstance(x, Fraction) for x in items):
                items = sorted(items, reverse=True)
            value = {"object": out, "items": items} if items is not None else UNKNOWN
        if isinstance(value, dict) and name not in ("scan", "rank"):
            value["steps"] = list(packet.get("steps", [])) + [step] if name != "capture" else [step]
        self.event(instruction, kind, f"{name}@{n.line}", n.line, object=out)
        return replace(ty, base=out or "ReturnState", status=status), value

    def hcop_execute(self, n, args):
        """`execute(x)` (ausfuehren): send the HC/OP word behind x to MMA as RUN_HCOP; the value is a receipt."""
        ty, packet = args[0] if len(args) == 1 else (Ty("Unknown"), UNKNOWN)
        if len(args) != 1:
            self.err("T3", n.line, "`execute` takes one HC/OP value")
        if not isinstance(packet, dict) or not isinstance(packet.get("steps"), list):
            self.err("E1", n.line, "`execute` needs an HC/OP value known at compile time (capture ... return_op)")
            return replace(ty, base="Receipt", status="open"), UNKNOWN
        arguments = {"route_tag": packet.get("route", "untagged"), "steps": packet["steps"]}
        rid = self.add_request("RUN_HCOP", arguments, n.line, "hcop")
        status = min(ty.status, EFFECT_STATUS, key=RANK.get)
        return replace(ty, base="Receipt", status=status, receipts=ty.receipts | {rid}), Receipt(rid, "hcop", arguments)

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
            if op == "+" and isinstance(a, list) and isinstance(b, list):
                return a + b
            if op == "+" and isinstance(a, str) and isinstance(b, str):
                return a + b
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
        if n.op == "+" and "List" in (ta.base, tb.base):
            base = "List"
        return replace(ty, base=base, frame=frame), self.arith(n.op, va, vb)

    def field(self, n, scope):
        t, v = self.expr(n.target, scope)
        if isinstance(v, Receipt):
            got = self.receipts.get(v.request_id) if self.receipts is not None else None
            fed = replace(t, fed=t.fed | {v.request_id})
            if n.field == "status":
                if got is not None:
                    self.inspected.add(v.request_id)
                    return replace(fed, base="Status"), got["mma_status"]
                return replace(fed, base="Status"), UNKNOWN
            if n.field == "result":
                value = from_json(got["result"]) if got is not None else UNKNOWN
                return replace(fed, base=kind_of(value)), value
            if n.field == "args":
                return replace(t, base="Args"), from_json(v.args)
            self.err("T2", n.line, f"a receipt has fields status, result and args, not `{n.field}`")
            return t, UNKNOWN
        if isinstance(v, dict):
            if n.field not in v and t.fed:   # a receipt without this result (e.g. rejected): unknown, not an error
                return replace(t, base="Unknown"), UNKNOWN
            if n.field not in v:
                self.err("T2", n.line, f"no argument `{n.field}` (have {', '.join(v)})")
                return t, UNKNOWN
            return replace(t, base=kind_of(v[n.field]) if t.fed else "Q"), v[n.field]
        if isinstance(v, (list, tuple)) and n.field.isdigit():
            k = int(n.field)
            if k >= len(v):
                self.err("T2", n.line, f"index {k} out of range ({len(v)} entries)")
                return t, UNKNOWN
            return replace(t, base=kind_of(v[k]) if t.fed else "Q"), v[k]
        if isinstance(v, Unknown):
            return (replace(t, base="Unknown") if t.base in ("List", "Record", "Any") else t), UNKNOWN
        self.err("T2", n.line, f"`{show(n.target)}` has no field `{n.field}`")
        return t, UNKNOWN

    def loop(self, n, scope):
        td, dom = self.expr(n.domain, scope)
        if self.in_recipe:          # recipe bodies are evaluated by the generated code; the body is typed once here
            inner = dict(scope)
            inner[n.var] = (replace(td, base="Q"), UNKNOWN)
            t, _ = self.expr(n.body, inner)
            base = {"collect": "List", "count": "Q"}.get(n.mode, "Bool")
            return replace(meet(td, t), base=base, frame=self.frames_of([t], n.line)), UNKNOWN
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

    def closure_class(self, name):
        """The closure class of a top-level value: everything joined to it by `let y = via J(x)` (QClEq)."""
        cls, todo = {name}, [name]
        while todo:
            x = todo.pop()
            for a, _, b in self.links:
                for u, v in ((a, b), (b, a)):
                    if u == x and v not in cls:
                        cls.add(v)
                        todo.append(v)
        return cls

    def same_class(self, n, scope):
        """`same_class(a, b)`: are the top-level values a and b in one closure class (QClEq of the Companion)?
        Decided at compile time; only admissible transports (`let y = via J(x)`) join classes, `derive` does not."""
        ty = Ty("Bool", frame="*")
        top = lambda a: (isinstance(a, S.Name) and a.name in self.vars
                         and (scope is self.vars or a.name not in scope))
        if len(n.args) != 2 or not all(top(a) for a in n.args):
            self.err("T3", n.line, "`same_class(a, b)` takes two names of top-level values")
            return replace(ty, base="Unknown"), UNKNOWN
        if self.in_recipe:
            self.err("T3", n.line, "`same_class` reads the store of the program; it is not available in a recipe")
            return replace(ty, base="Unknown"), UNKNOWN
        a, b = (x.name for x in n.args)
        return ty, b in self.closure_class(a)

    def call(self, n, scope):
        if n.fn in self.fns:
            return self.inline(n, scope)
        if n.fn == "same_class":
            return self.same_class(n, scope)
        args = [self.expr(a, scope) for a in n.args]
        fname = HCOP_ALIASES.get(n.fn, n.fn)
        if fname == "execute":
            return self.hcop_execute(n, args)
        if fname in HCOP:
            return self.hcop(n, fname, args)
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
        if n.fn in ("sort", "distinct"):
            v = vals[0] if vals else UNKNOWN
            out = UNKNOWN
            if isinstance(v, list):
                try:
                    out = sorted(v) if n.fn == "sort" else [x for i, x in enumerate(v) if not any(same(x, y) for y in v[:i])]
                except TypeError:
                    out = UNKNOWN
            return replace(ty, base="List", frame=frame), out
        if n.fn in ("pi_text", "str"):
            v = vals[0] if vals else UNKNOWN
            out = UNKNOWN
            if isinstance(v, Fraction):
                out = (f"{v}*pi" if v else "0") if n.fn == "pi_text" else str(v)
            elif isinstance(v, (str, bool)) and n.fn == "str":
                out = str(v).lower() if isinstance(v, bool) else v
            return replace(ty, base="Str", frame="*"), out
        if n.fn in ("len", "length"):
            v = vals[0]
            return replace(ty, base="Q", frame="*"), Fraction(len(v)) if isinstance(v, list) else UNKNOWN
        if n.fn in PURE_BUILTINS:
            arity = PURE_BUILTINS[n.fn]
            if arity is not None and len(vals) != arity:
                self.err("T3", n.line, f"`{n.fn}` takes {arity} argument(s), got {len(vals)}")
                return replace(ty, base="Unknown"), UNKNOWN
            return self.builtin(n, ty, frame, vals)
        if n.fn == "has":
            if not (len(n.args) == 1 and isinstance(n.args[0], S.Name) and n.args[0].name in self.recipe_params):
                self.err("T3", n.line, "`has(name)` takes one parameter of the recipe being declared")
            elif not self.recipe_params[n.args[0].name]:
                self.hint("H14", n.line, f"`{n.args[0].name}` is a required parameter; `has` is always true")
            return replace(ty, base="Bool", frame="*"), UNKNOWN
        self.err("N2", n.line, f"unknown function `{n.fn}`")
        return replace(ty, base="Unknown", status="open"), UNKNOWN

    def builtin(self, n, ty, frame, vals):
        """Pure built-ins of stage 5 (exact, also generated for Python and Wolfram)."""
        known = not any(isinstance(v, Unknown) for v in vals)
        base = {"nth": "Unknown", "sum": "Q", "xor": "Q", "concat": "Str", "join": "Record", "kind": "Str",
                "flatten": "List", "max": "Q", "min": "Q", "none": "Unknown"}[n.fn]
        out = UNKNOWN
        if known:
            try:
                if n.fn == "nth":
                    seq, i = vals
                    if isinstance(seq, list) and isinstance(i, Fraction) and i.denominator == 1 and 0 <= i < len(seq):
                        out = seq[int(i)]
                elif n.fn == "sum":
                    if isinstance(vals[0], list) and all(isinstance(x, Fraction) for x in vals[0]):
                        out = sum(vals[0], Fraction(0))
                elif n.fn == "xor":
                    a, b = vals
                    if all(isinstance(x, Fraction) and x.denominator == 1 and x >= 0 for x in (a, b)):
                        out = Fraction(int(a) ^ int(b))
                elif n.fn == "concat":
                    if all(isinstance(x, str) for x in vals):
                        out = "".join(vals)
                elif n.fn == "join":
                    if all(isinstance(x, dict) for x in vals):
                        out = {**vals[0], **vals[1]}
                elif n.fn == "flatten":
                    if isinstance(vals[0], list) and all(isinstance(x, list) for x in vals[0]):
                        out = [y for x in vals[0] for y in x]
                elif n.fn in ("max", "min"):
                    if isinstance(vals[0], list) and vals[0] and all(isinstance(x, Fraction) for x in vals[0]):
                        out = (max if n.fn == "max" else min)(vals[0])
                elif n.fn == "kind":
                    v = vals[0]
                    out = ("Bool" if isinstance(v, bool) else "Q" if isinstance(v, Fraction) else "Str"
                           if isinstance(v, str) else "List" if isinstance(v, list) else "Record"
                           if isinstance(v, dict) else UNKNOWN)
            except TypeError:
                out = UNKNOWN
        if n.fn == "concat" and len(vals) < 1:
            self.err("T3", n.line, "`concat` needs at least one string")
        return replace(ty, base=base, frame=frame if n.fn in ("nth", "sum", "max", "min") else "*"), out

    def inline(self, n, scope):
        fn = self.fns[n.fn].decl
        if n.fn in self.calls:
            self.err("L2", n.line, f"`{n.fn}` calls itself; functions are not recursive (total language)")
            return Ty("Unknown", status="open"), UNKNOWN
        if len(n.args) != len(fn.params):
            self.err("T3", n.line, f"`{n.fn}` takes {len(fn.params)} argument(s), got {len(n.args)}")
            return Ty("Unknown", status="open"), UNKNOWN
        if self.in_recipe and n.fn in self.recipe_fns:     # typed once inside recipes; values are run-time
            for arg in n.args:
                self.expr(arg, scope)
            return self.recipe_fns[n.fn], UNKNOWN
        inner, binding = {}, {}
        for (pname, ptype), arg in zip(fn.params, n.args):
            if ptype.optional:
                self.err("T5", n.line, f"parameter `{pname}` of `{n.fn}`: only recipe parameters can be optional")
            t, v = self.expr(arg, scope)
            if self.in_recipe:
                v = UNKNOWN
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
        out = self.annotate(ty, replace(ret, base=ret.base if ret.base != "Receipt" else ty.base),
                            n.line, f"{n.fn}(...)")
        if self.in_recipe:
            self.recipe_fns[n.fn] = out
            return out, UNKNOWN
        return out, value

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
        fed = {}                 # argument -> receipts feeding it (a computed request)
        pending = []             # fed arguments whose value is not known (yet)
        for key, node in n.args.items():
            if key == "with":
                continue
            t, v = self.expr(node, scope)
            types.append(t)
            if t.fed and not self.in_recipe:
                fed[key] = t.fed
                j = self.to_json(v)
                if j is UNKNOWN:
                    pending.append(key)
                    j = {"computed": show(node), "from": sorted(t.fed)}
                arguments[key] = j
                continue
            j = self.to_json(v)
            if j is UNKNOWN:
                static = False
                self.err("E1", n.line, f"argument `{key}` of {n.kind} {n.name!r} is not known at compile time "
                                       "(MML 2 compiles static requests only; a value read from a receipt "
                                       "makes a computed request)")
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
        if fed:
            return self.computed_request(n, arguments, fed, pending, frame, meet(*types, *premises))
        rid = self.add_request(S.EFFECTS[n.kind], arguments, n.line, n.name)
        base = meet(*types, *premises)
        status = min(base.status, EFFECT_STATUS, key=RANK.get)
        ty = replace(base, base="Receipt", frame=frame, status=status, receipts=base.receipts | {rid})
        return ty, Receipt(rid, n.name, arguments)

    def computed_request(self, n, arguments, fed, pending, frame, base):
        """A request whose arguments are read from earlier receipts (feedback): its id is fixed by its place in
        the program, its arguments are built when the run reaches it, and it runs only after every receipt it
        reads. Bookkeeping as for a static request; the receipts it reads are its premises (lineage)."""
        self.computed_count += 1
        rid = f"{self.p.module}_c{self.computed_count:03d}"
        instruction = S.EFFECTS[n.kind]
        sources = sorted(set().union(*fed.values()))
        if self.execute is None:
            self.computed.append({"id": rid, "instruction": instruction, "line": n.line, "target": n.name,
                                  "arguments": arguments, "from": sources})
            self.event("EXPORT", "QReadout", rid, n.line, effect=instruction, target=n.name, computed_from=sources)
            self.hint("E2", n.line, f"{n.kind} {n.name!r} is a computed request: argument(s) "
                                    f"{', '.join(sorted(fed))} are read from {', '.join(sources)} at run time")
        if self.arm_collect and rid not in self.arm_collect[-1]:
            self.arm_collect[-1].append(rid)
        status = min(base.status, EFFECT_STATUS, key=RANK.get)
        ty = replace(base, base="Receipt", frame=frame, status=status, receipts=base.receipts | {rid})
        if self.execute is not None and not self.dormant and rid not in self.receipts:
            if pending:
                self.uncomputed.append({"id": rid, "line": n.line, "from": sources, "arguments": pending})
                return ty, Receipt(rid, n.name, arguments)
            request = {"id": rid, "instruction": instruction, "guards": [], "arguments": arguments}
            self.receipts[rid] = self.execute(request)
            self.step_log.append({"id": rid, "instruction": instruction, "computed_from": sources,
                                  "arguments": arguments, "branch": [b["name"] for b in self.branch_stack]})
        return ty, Receipt(rid, n.name, arguments)

    def add_request(self, instruction, arguments, line, target):
        key = json.dumps([instruction, arguments], sort_keys=True)
        if key not in self.request_index:
            rid = f"{self.p.module}_{len(self.requests) + 1:03d}"
            self.request_index[key] = rid
            self.requests.append({"id": rid, "instruction": instruction, "guards": [], "arguments": arguments})
            self.event("EXPORT", "QReadout", rid, line, effect=instruction, target=target)
        rid = self.request_index[key]
        if self.arm_collect and rid not in self.arm_collect[-1]:
            self.arm_collect[-1].append(rid)
        if self.execute is not None and not self.dormant and rid not in self.receipts:
            request = next(r for r in self.requests if r["id"] == rid)
            self.receipts[rid] = self.execute(request)
            self.step_log.append({"id": rid, "instruction": instruction,
                                  "branch": [b["name"] for b in self.branch_stack]})
        return rid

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
        out, clones = [], []
        for i, e in enumerate(self.events, 1):
            levels = by_line.get(e["line"], set())
            status = "reject" if "error" in levels else "guard" if "warning" in levels else "continue"
            if e["instruction"] == "CLONE":
                clones.append(state)
            entry = dict(step=i, source_state=state[:16], **e, status=status)
            if e["instruction"] == "ROLLBACK":
                # lineage: the output state is the recorded snapshot the branch was cloned from
                entry["snapshot"] = clones[-1][:16]
                state = clones.pop()
            else:
                if e["instruction"] == "MERGE_CAND" and e["qam"] == "QBranch":
                    entry["snapshot"] = clones.pop()[:16]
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
        kept = [s for s in self.statements if not s.get("rolled_back")]
        tops = [s for s in kept if s["kind"] == "let"]
        status = min((s["status"] for s in kept), key=RANK.get, default="proved")
        seed = sorted({x for s in kept for x in s["seed"]} | {x for p in self.predictions for x in p["seed"]})
        kernel = sorted({x for s in kept for x in s["kernel"]})
        source_hash = hashlib.sha512(source_text.encode("utf-8")).hexdigest()
        return {
            "format": "mml2-plan/4",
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
            "computed": self.computed,
            "postconditions": self.postconditions,
            "predictions": self.predictions,
            "dispatches": self.dispatches,
            "branches": self.branches,
            "recipes": [r.name for r in self.recipes],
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
