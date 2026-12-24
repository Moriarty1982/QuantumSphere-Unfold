"""Export a checked MML 2 program as a QAM record (`.qam`) for the Lean checker `qamcheck`.

The record has the format `qam.sty` writes and `qam/lean/QAM/QamFile.lean` reads, with the SHA-512 hash chain (``% hash sha512``) of
`qam/tools/qamhash.py` (SHA-512 of ``kind;key;frame;status;inputs;sources;statement``):

    map J : M -> T                                  <- map
    phi := <6,phi>; frame M; status computed; ...   <- measured
    c := claim; frame *; status conditional; ...    <- assume (statement names the kernel entry)
    x := derive(phi,c); frame M; ...                <- let / predict with premises
    y := convert(J,x); frame T; ...                 <- let y = via J(x)
    independent x                                   <- independent

The premises of a `let` are the top-level names its expression reads (also through inlined functions, `given`
and `with:`). A `via` inside a larger expression gets its own line ``<arg>__<map>``. Frame and status are the
*declared* ones where the program declares them, so a program that the Python checker rejects for promotion (S4)
or frame mixing (F1) yields a record that `qamcheck` rejects as well: two independent checkers.

`qamcheck` covers promotion, frames and maps, inputs, independence and duplicate keys. Kernel membership (K9, M1),
registers (R12, R13), blindness (H12) and totality (L1, L2) are checked by the Python checker only.

After the record follows the ZF layer (QAM over ZF, Companion 07; checked by `qam/lean/QAM/ZF.lean`):

    zf x := <0,x>                                   <- every record key is a coded state (QState)
    zf L.M := <1,M,{p,x}>                           <- every frame is a layer of its claims (QLayer)
    zf w.p := <6,p>                                 <- every measured input is a witness (QWitness)
    zf J := <2,L.M,L.T,{(x,y)}>                     <- every map is an operator code, graph = its transports (QOp)
    transport J x y                                 <- QAdmTransport for `let y = via J(x)` (first one per x)
    same x y                                        <- `check same_class(x, y)` (QClEq)
"""

import hashlib
import re

from . import syntax as S

MAP_STATUS = "conditional"
RANK = {s: i for i, s in enumerate(S.STATUSES)}


def sha512(text):
    return hashlib.sha512(text.encode("utf-8")).hexdigest().upper()


def clean(text):
    return re.sub(r"\s+", " ", str(text).replace(";", ",").replace("{", "(").replace("}", ")")).strip()


class Exporter:
    def __init__(self, checker):
        self.c = checker
        self.lines = []
        self.info = {}           # key -> (frame, status, inputs)
        self.hashes = {}
        self.order = []
        self.top = set()         # top-level names declared so far (in program order)
        self.measured = {}       # measured key -> variable name
        self.keys = []           # record keys in order
        self.maps_out = []       # (map, source frame, target frame) as written
        self.converts = []       # (key, map, premise) of every convert line

    # ------------------------------------------------------------------ emit

    def emit(self, key, kind, body, frame, status, inputs, prem, statement=""):
        sources = [self.hashes[p] for p in prem if p in self.hashes]
        canon = ";".join([kind, key, frame, status, ",".join(inputs), ",".join(sources), statement])
        digest = sha512(canon)
        if key not in self.hashes:
            self.hashes[key] = digest
            self.info[key] = (frame, status, list(inputs))
            self.keys.append(key)
            if kind.startswith("convert("):
                self.converts.append((key, kind[len("convert("):-1], prem[0]))
        self.order.append(digest)
        tail = f"; statement {statement}" if statement else ""
        self.lines.append(f"{key} := {body}; frame {frame}; status {status}; inputs {{{','.join(inputs)}}}; "
                          f"hash {digest}; sources {{{','.join(sources)}}}{tail}")

    def inputs_of(self, prem):
        out = []
        for p in prem:
            for x in self.info.get(p, (None, None, []))[2]:
                if x not in out:
                    out.append(x)
        return out

    # ------------------------------------------------------------------ premises

    def premises(self, node, bound, out, calls=()):
        """Top-level names `node` reads, in first-use order; `via` subterms become their own lines."""
        if node is None:
            return out
        if isinstance(node, S.Name):
            if node.name not in bound and node.name in self.top and node.name not in out:
                out.append(node.name)
        elif isinstance(node, S.Via):
            key = self.via_line(node, bound)
            if key and key not in out:
                out.append(key)
        elif isinstance(node, S.Unary):
            self.premises(node.operand, bound, out, calls)
        elif isinstance(node, S.Binary):
            self.premises(node.left, bound, out, calls)
            self.premises(node.right, bound, out, calls)
        elif isinstance(node, S.Field):
            self.premises(node.target, bound, out, calls)
        elif isinstance(node, S.RecordLit):
            for item in node.fields.values():
                self.premises(item, bound, out, calls)
        elif isinstance(node, S.ListLit):
            for item in node.items:
                self.premises(item, bound, out, calls)
        elif isinstance(node, S.Range):
            self.premises(node.low, bound, out, calls)
            self.premises(node.high, bound, out, calls)
        elif isinstance(node, S.If):
            for part in (node.cond, node.then, node.other):
                self.premises(part, bound, out, calls)
        elif isinstance(node, S.Match):
            self.premises(node.subject, bound, out, calls)
            for pattern, body in node.arms:
                self.premises(pattern, bound, out, calls)
                self.premises(body, bound, out, calls)
        elif isinstance(node, S.For):
            self.premises(node.domain, bound, out, calls)
            self.premises(node.body, bound | {node.var}, out, calls)
        elif isinstance(node, S.Effect):
            for arg in node.args.values():
                self.premises(arg, bound, out, calls)
        elif isinstance(node, S.Call):
            for arg in node.args:
                self.premises(arg, bound, out, calls)
            fn = self.c.fns.get(node.fn)
            if fn is not None and node.fn not in calls:
                decl = fn.decl
                inner = bound | {p for p, _ in decl.params}
                for stmt in decl.body:
                    expr = getattr(stmt, "expr", None)
                    self.premises(expr, inner, out, calls + (node.fn,))
                    if isinstance(stmt, S.Let):
                        inner = inner | {stmt.name}
                self.premises(decl.result, inner, out, calls + (node.fn,))
        return out

    def via_line(self, node, bound):
        m = self.c.maps.get(node.map)
        if m is None:
            return None
        if isinstance(node.arg, S.Name) and node.arg.name in self.top and node.arg.name not in bound:
            arg = node.arg.name
        else:
            prem = self.premises(node.arg, bound, [])
            if not prem:
                return None
            arg = "_".join(prem) + "__term"
            if arg not in self.hashes:
                frame = self.common_frame(prem)
                self.emit(arg, "derive", f"derive({','.join(prem)})", frame, self.min_status(prem),
                          self.inputs_of(prem), prem)
        key = f"{arg}__{node.map}"
        if key not in self.hashes:
            status = min(self.info[arg][1], MAP_STATUS, key=RANK.get)
            self.emit(key, f"convert({node.map})", f"convert({node.map},{arg})", m.target, status,
                      self.inputs_of([arg]), [arg])
        return key

    def common_frame(self, prem):
        frames = {self.info[p][0] for p in prem} - {"*"}
        return frames.pop() if len(frames) == 1 else "*"

    def min_status(self, prem):
        return min((self.info[p][1] for p in prem), key=RANK.get, default="proved")

    # ------------------------------------------------------------------ declarations

    def value_line(self, key, decl_type, expr, ty, statement=""):
        frame = (decl_type.frame if decl_type and decl_type.frame else ty.frame) or "*"
        status = decl_type.status if decl_type and decl_type.status else ty.status
        if isinstance(expr, S.Via) and isinstance(expr.arg, S.Name) and expr.arg.name in self.top \
                and expr.map in self.c.maps:
            p = expr.arg.name
            self.emit(key, f"convert({expr.map})", f"convert({expr.map},{p})", frame, status,
                      self.inputs_of([p]), [p], statement)
            return
        prem = self.premises(expr, frozenset(), [])
        if prem:
            self.emit(key, "derive", f"derive({','.join(prem)})", frame, status, self.inputs_of(prem), prem,
                      statement)
        else:
            self.emit(key, "claim", "claim", frame, status, [], [], statement)

    def run(self, source_text):
        c = self.c
        self.lines = [f"% QAM record exported by qam.lang (MML 2) from module {c.p.module} "
                      f"version {c.p.version}",
                      f"% source {c.p.module}.mml2 sha512 {sha512(source_text)}",
                      "% hash sha512",
                      f"% kernel {c.env.kernel_name} register {c.env.register_name or '-'}"]
        self.types = {s["name"]: s for s in c.statements if not s.get("rolled_back")}
        self.decls(c.p.decls)
        self.lines.append(f"% record {sha512(''.join(h + ',' for h in self.order))}")
        self.zf_block()
        return "\n".join(self.lines) + "\n"

    # ------------------------------------------------------------------ ZF layer

    def zf_block(self):
        """The QAM-over-ZF layer (Companion 07): coded states, layers, operator graphs, transports, closure checks.

        Not part of the hash chain; `qamcheck` ties every object to the record above (QAM/ZF.lean)."""
        if not self.keys:
            return
        out = ["% ZF layer (QAM over ZF, Companion 07_qam_infrastructure): checked by qamcheck against the record"]
        for k in self.keys:
            out.append(f"zf {k} := <0,{k}>")
        frames = []
        for k in self.keys:
            if self.info[k][0] not in frames:
                frames.append(self.info[k][0])
        for _, a, b in self.maps_out:
            for f in (a, b):
                if f not in frames:
                    frames.append(f)
        for f in frames:
            members = [k for k in self.keys if self.info[k][0] == f]
            out.append(f"zf L.{f} := <1,{f},{{{','.join(members)}}}>")
        for k in self.measured.values():
            if k in self.info:
                out.append(f"zf w.{k} := <6,{k}>")
        transports = []
        for g, a, b in self.maps_out:
            graph, seen = [], set()
            for key, m, p in self.converts:
                if m != g or p in seen or self.info.get(p, ("",))[0] != a or self.info[key][0] != b:
                    continue           # a graph is functional; a frame misfit is rejected by the record already
                seen.add(p)
                graph.append((p, key))
            out.append(f"zf {g} := <2,L.{a},L.{b},{{{','.join(f'({p},{k})' for p, k in graph)}}}>")
            transports += [f"transport {g} {p} {k}" for p, k in graph]
        out += transports
        for a, b, _ in getattr(self.c, "same_checks", []):
            if a in self.info and b in self.info:
                out.append(f"same {a} {b}")
        self.lines += out

    def decls(self, decls):
        c, types = self.c, self.types
        for d in decls:
            if isinstance(d, S.Branch):
                rolled = next((b for b in c.branches if b["name"] == d.name), {"statements": []})
                if d.outcome == "merge":
                    self.lines.append(f"% branch {d.name}: CLONE, merged (MERGE_CAND)")
                    self.decls(d.decls)
                else:
                    names = ", ".join(rolled["statements"]) or "-"
                    self.lines.append(f"% branch {d.name}: CLONE, rolled back (ROLLBACK), not exported: {names}")
                continue
            if isinstance(d, S.RecipeDecl):
                self.lines.append(f"% recipe {d.name}: code (qam.lang codegen), not a statement")
                continue
            if isinstance(d, S.MapDecl):
                self.lines.append(f"map {d.name} : {d.source} -> {d.target}")
                self.maps_out.append((d.name, d.source, d.target))
            elif isinstance(d, S.Measured):
                key = d.ref.split(":", 1)[1]
                self.measured.setdefault(key, d.name)
                s = types.get(d.name, {})
                frame = d.type.frame or s.get("frame") or "*"
                self.emit(d.name, "input", f"<6,{d.name}>", frame, "computed", [d.name], [],
                          clean(f"measured {key}"))
                self.top.add(d.name)
            elif isinstance(d, S.Assume):
                ty = c.vars.get(d.name, (None,))[0]
                ident = d.ref.split(":", 1)[1]
                entry = next((e for e in (c.env.kernel or {}).get("set", []) if e["id"] == ident), None)
                cls = entry["class"] if entry else "missing"
                status = d.type.status or (ty.status if ty else "open")
                self.emit(d.name, "claim", "claim", d.type.frame or (ty.frame if ty else "*"), status, [], [],
                          clean(f"{c.env.kernel_name} entry {ident} class {cls}"))
                self.top.add(d.name)
            elif isinstance(d, S.Let):
                ty = c.vars.get(d.name, (None,))[0]
                if ty is None or d.name in self.hashes:
                    self.top.add(d.name)
                    if d.name in self.hashes:     # duplicate key: write it, qamcheck rejects it
                        self.emit(d.name, "claim", "claim", "*", "open", [], [])
                    continue
                self.value_line(d.name, d.type, d.expr, ty, clean(f"source {d.source}") if d.source else "")
                self.top.add(d.name)
            elif isinstance(d, S.Independent):
                self.lines.append(f"independent {d.name}")
            elif isinstance(d, S.Predict):
                pred = next((p for p in c.predictions if p["name"] == d.name), None)
                if pred is None:
                    continue
                frame, status = self.pred_frame_status(pred)
                prem = self.premises(d.expr, frozenset(), [])
                statement = clean(f"prediction of {d.quantity or '-'} for register {c.env.register_name}"
                                  + (f" source {d.source}" if d.source else "")
                                  + (f" leaves open {', '.join(d.leaves_open)}" if d.leaves_open else ""))
                if prem:
                    self.emit(d.name, "derive", f"derive({','.join(prem)})", frame, status, self.inputs_of(prem),
                              prem, statement)
                else:
                    self.emit(d.name, "claim", "claim", frame, status, [], [], statement)
                self.top.add(d.name)

    @staticmethod
    def pred_frame_status(pred):
        summary = pred["type"].split()[0]              # Base@Frame!status
        frame = summary.split("@", 1)[1].split("!", 1)[0]
        status = summary.split("!", 1)[1]
        return frame, status


def export_qam(checker, source_text):
    return Exporter(checker).run(source_text)
