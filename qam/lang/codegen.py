"""Stage 3 of MML 2: generate a Python recipe module and a Wolfram counter-check from `recipe` declarations.

A ``recipe "NAME" (param: Type, ...) { let/check/premise ...; return record{...}; }`` becomes

* a Python function in the format of ``qam/recipes`` (``RECIPES``, ``outcome(result, obligations,
  set_premises)``): ``check ... else reject`` raises ``ValueError`` (MMA status ``reject``),
  ``check ... else guard`` appends an obligation (MMA status ``guard``), ``premise "..."`` is a set premise;
* a Wolfram Language function with the same exact arithmetic (rationals, ``Mod``), and a list of cases whose
  results are printed as JSON, to be compared number for number with the Python recipe.

The generator covers the pure part of the language: numbers, strings, booleans, arithmetic, comparisons,
``if``, ``match``, ``for`` over finite lists and ranges, lists, records, fields, user functions and the built-ins
abs, len, sort, distinct, pi_text and str.  Effects (readout, tape, ...), ``via``, HC/OP operations and ``pi``
are not generated (error G1).  Generated files carry the md5 of their source and are checked to be in sync.
"""

import hashlib
import json
from fractions import Fraction

from . import syntax as S

BUILTINS_PY = {"abs": "_abs", "len": "_len", "length": "_len", "sort": "_sort", "distinct": "_distinct",
               "pi_text": "_pi_text", "str": "_str", "nth": "_nth", "sum": "_sum", "xor": "_xor", "concat": "_concat",
               "join": "_join", "kind": "_kind", "flatten": "_flatten", "max": "_max", "min": "_min",
               "none": "_none"}


class CodegenError(Exception):
    def __init__(self, message, line):
        super().__init__(f"line {line}: {message}")
        self.line = line


def md5(text):
    return hashlib.md5(text.encode("utf-8")).hexdigest()


def py_name(name):
    return f"v_{name}"


def module_basename(name):
    return name.replace(".", "_").replace("-", "_")


# ------------------------------------------------------------------------------------------------ Python

class PyGen:
    def __init__(self, checker):
        self.c = checker
        self.fn_used = []

    def expr(self, n):
        if isinstance(n, S.Num):
            v = n.value
            return f"F({v.numerator}, {v.denominator})" if v.denominator != 1 else f"F({v.numerator})"
        if isinstance(n, S.Str):
            return json.dumps(n.value, ensure_ascii=False)
        if isinstance(n, S.Const):
            if isinstance(n.value, bool):
                return "True" if n.value else "False"
            if n.value == "pi":
                raise CodegenError("`pi` is not generated; write angles as rationals in units of pi", n.line)
            return json.dumps(n.value)
        if isinstance(n, S.Name):
            return py_name(n.name)
        if isinstance(n, S.ListLit):
            return "[" + ", ".join(self.expr(i) for i in n.items) + "]"
        if isinstance(n, S.RecordLit):
            return "{" + ", ".join(f"{json.dumps(k)}: {self.expr(v)}" for k, v in n.fields.items()) + "}"
        if isinstance(n, S.Unary):
            return f"(not {self.expr(n.operand)})" if n.op == "not" else f"(-{self.expr(n.operand)})"
        if isinstance(n, S.Binary):
            a, b = self.expr(n.left), self.expr(n.right)
            if n.op in ("and", "or"):
                return f"({a} {n.op} {b})"
            if n.op in ("==", "!="):
                return f"({'' if n.op == '==' else 'not '}_eq({a}, {b}))"
            if n.op == "in":
                return f"_in({a}, {b})"
            op = {"mod": "%", "^": "**"}.get(n.op, n.op)
            if n.op == "^":
                return f"_pow({a}, {b})"
            return f"({a} {op} {b})"
        if isinstance(n, S.Field):
            return f"_get({self.expr(n.target)}, {json.dumps(n.field)})"
        if isinstance(n, S.If):
            return f"({self.expr(n.then)} if _true({self.expr(n.cond)}) else {self.expr(n.other)})"
        if isinstance(n, S.Match):
            subject = self.expr(n.subject)
            out = "_no_match(_s)"
            for pattern, body in reversed(n.arms):
                if pattern is None:
                    out = self.expr(body)
                else:
                    out = f"({self.expr(body)} if _eq(_s, {self.expr(pattern)}) else {out})"
            return f"(lambda _s: {out})({subject})"
        if isinstance(n, S.Range):
            return f"_range({self.expr(n.low)}, {self.expr(n.high)})"
        if isinstance(n, S.For):
            var, dom, body = py_name(n.var), self.expr(n.domain), self.expr(n.body)
            if n.mode == "collect":
                return f"[{body} for {var} in {dom}]"
            if n.mode == "all":
                return f"all(_true({body}) for {var} in {dom})"
            if n.mode == "any":
                return f"any(_true({body}) for {var} in {dom})"
            return f"F(sum(1 for {var} in {dom} if _true({body})))"
        if isinstance(n, S.Call):
            args = ", ".join(self.expr(a) for a in n.args)
            if n.fn in self.c.fns:
                if n.fn not in self.fn_used:
                    self.fn_used.append(n.fn)
                return f"_fn_{n.fn}(_ob, {args})" if args else f"_fn_{n.fn}(_ob)"
            if n.fn in BUILTINS_PY:
                return f"{BUILTINS_PY[n.fn]}({args})"
            if n.fn == "has":
                return f"({json.dumps(n.args[0].name)} in args)"
            raise CodegenError(f"`{n.fn}` is not generated (only pure built-ins and user functions)", n.line)
        raise CodegenError(f"{type(n).__name__} is not generated (effects, via and HC/OP stay in the MML plan)",
                           n.line)

    def body(self, stmts, indent):
        pad = " " * indent
        lines = []
        for stmt in stmts:
            if isinstance(stmt, S.Let):
                lines.append(f"{pad}{py_name(stmt.name)} = {self.expr(stmt.expr)}")
            elif isinstance(stmt, S.Check):
                msg = self.expr(stmt.message_expr) if stmt.message_expr is not None else \
                    json.dumps(stmt.message or f"check failed: {self.show(stmt.expr)}", ensure_ascii=False)
                lines.append(f"{pad}if not _true({self.expr(stmt.expr)}):")
                if stmt.action == "reject":
                    lines.append(f"{pad}    raise ValueError({msg})")
                else:
                    lines.append(f"{pad}    _ob.append({msg})")
            elif isinstance(stmt, S.Premise):
                lines.append(f"{pad}_premises.append({json.dumps(stmt.text, ensure_ascii=False)})")
        return lines

    @staticmethod
    def show(node):
        from .check import show
        return show(node)

    def function(self, decl):
        params = ", ".join(["_ob"] + [py_name(p) for p, _ in decl.params])
        lines = [f"def _fn_{decl.name}({params}):"]
        lines += self.body(decl.body, 4)
        lines.append(f"    return {self.expr(decl.result)}")
        return lines

    def recipe(self, decl):
        fname = "recipe_" + module_basename(decl.name)
        keys = sorted(["recipe"] + [p for p, _ in decl.params])
        required = sorted(["recipe"] + [p for p, t in decl.params if not t.optional])
        check = (f"    _check_keys(args, {json.dumps(keys)})" if required == keys else
                 f"    _check_some_keys(args, {json.dumps(required)}, {json.dumps(keys)})")
        lines = [f"def {fname}(args):",
                 f'    """Recipe {decl.name} (generated from MML 2)."""',
                 check,
                 "    _ob, _premises = [], []"]
        for pname, ptype in decl.params:
            get = f"_param_{ptype.base}(args[{json.dumps(pname)}], {json.dumps(pname)})"
            if ptype.optional:
                get += f" if {json.dumps(pname)} in args else None"
            lines.append(f"    {py_name(pname)} = {get}")
        lines.append("    try:")
        lines += self.body(decl.body, 8)
        lines.append(f"        _result = {self.expr(decl.result)}")
        lines.append("    except ZeroDivisionError as error:")
        lines.append('        raise ValueError(f"division by zero: {error}") from None')
        lines.append("    return outcome(_json(_result), _ob, _premises)")
        return fname, lines


PY_RUNTIME = '''
import re
from fractions import Fraction as F

from . import outcome

RATIONAL = re.compile(r"-?[0-9]{1,7}(?:/[1-9][0-9]{0,6})?")


def _check_keys(args, keys):
    if sorted(args) != keys:
        raise ValueError(f"Unexpected argument keys {sorted(args)}; expected {keys}")


def _check_some_keys(args, required, keys):
    if not set(required) <= set(args) <= set(keys):
        raise ValueError(f"Unexpected argument keys {sorted(args)}; required {required}, allowed {keys}")


def _param_Q(value, name):
    if type(value) is int:
        if abs(value) >= 10 ** 7:
            raise ValueError(f"{name} is out of range")
        return F(value)
    if not isinstance(value, str) or not RATIONAL.fullmatch(value):
        raise ValueError(f"{name} must be an integer or a bounded rational string such as '-1/6'")
    return F(value)


def _param_Str(value, name):
    if not isinstance(value, str):
        raise ValueError(f"{name} must be a string")
    return value


def _param_Bool(value, name):
    if not isinstance(value, bool):
        raise ValueError(f"{name} must be true or false")
    return value


def _param_List(value, name):
    if not isinstance(value, list) or len(value) > 10 ** 4:
        raise ValueError(f"{name} must be a list of at most 10000 entries")
    return [_param_Q(x, name) if isinstance(x, (int, str)) and not isinstance(x, bool) else x for x in value]


def _param_Any(value, name):
    if isinstance(value, bool) or isinstance(value, str):
        return value
    if type(value) is int:
        return _param_Q(value, name)
    if isinstance(value, list):
        return _param_List(value, name)
    raise ValueError(f"{name} must be a boolean, an integer, a string or a list")


def _true(value):
    if not isinstance(value, bool):
        raise ValueError(f"expected true or false, got {value!r}")
    return value


def _eq(a, b):
    return isinstance(a, bool) == isinstance(b, bool) and a == b


def _in(a, items):
    return any(_eq(a, b) for b in items)


def _no_match(value):
    raise ValueError(f"no arm of match fits {value!r}")


def _get(target, key):
    if isinstance(target, dict):
        return target[key]
    return target[int(key)]


def _pow(a, b):
    if b.denominator != 1:
        raise ValueError("exponent must be an integer")
    return a ** int(b)


def _range(low, high):
    return [F(k) for k in range(int(low), int(high) + 1)]


def _abs(x):
    return abs(x)


def _len(x):
    return F(len(x))


def _sort(x):
    return sorted(x)


def _distinct(x):
    out = []
    for item in x:
        if not any(_eq(item, y) for y in out):
            out.append(item)
    return out


def _pi_text(x):
    return f"{x}*pi" if x else "0"


def _str(x):
    return str(x).lower() if isinstance(x, bool) else str(x)


def _nth(seq, i):
    if not isinstance(seq, list) or not isinstance(i, F) or i.denominator != 1 or not 0 <= i < len(seq):
        raise ValueError(f"index {i} out of range")
    return seq[int(i)]


def _sum(seq):
    return sum(seq, F(0))


def _xor(a, b):
    if a.denominator != 1 or b.denominator != 1 or a < 0 or b < 0:
        raise ValueError("xor needs nonnegative integers")
    return F(int(a) ^ int(b))


def _concat(*parts):
    return "".join(parts)


def _join(a, b):
    return {**a, **b}


def _flatten(xs):
    return [y for x in xs for y in x]


def _max(xs):
    if not isinstance(xs, list) or not xs:
        raise ValueError("max needs a nonempty list")
    return max(xs)


def _min(xs):
    if not isinstance(xs, list) or not xs:
        raise ValueError("min needs a nonempty list")
    return min(xs)


def _none():
    return None


def _kind(x):
    if isinstance(x, bool):
        return "Bool"
    if isinstance(x, F):
        return "Q"
    if isinstance(x, str):
        return "Str"
    if isinstance(x, list):
        return "List"
    if isinstance(x, dict):
        return "Record"
    return "None"


def _json(value):
    if isinstance(value, bool) or isinstance(value, str):
        return value
    if isinstance(value, F):
        return int(value) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"
    if isinstance(value, list):
        return [_json(x) for x in value]
    if isinstance(value, dict):
        return {k: _json(v) for k, v in value.items()}
    return value
'''


def python_module(checker, source_path, source_text):
    gen = PyGen(checker)
    recipes = []
    for decl in checker.recipes:
        recipes.append(gen.recipe(decl))
    functions = []
    done = set()
    while len(done) < len(gen.fn_used):           # functions used by recipes and by those functions
        for name in list(gen.fn_used):
            if name not in done:
                done.add(name)
                functions.append(gen.function(checker.fns[name].decl))
    header = [
        '"""Recipes generated by qam.lang (MML 2 stage 3). Do not edit by hand.',
        "",
        f"Source: {source_path} (md5 {md5(source_text)}).",
        f"Regenerate: python -m qam.lang codegen {source_path}",
        "",
        "Exact arithmetic (fractions) only. Passing a recipe never closes OP1-OP5, C5 or C6/T2.",
        '"""',
    ]
    out = header + PY_RUNTIME.rstrip("\n").split("\n") + [""]
    for lines in functions:
        out += ["", ""] + lines
    for _, lines in recipes:
        out += ["", ""] + lines
    out += ["", "", "RECIPES = {"]
    out += [f"    {json.dumps(d.name)}: {fname}," for d, (fname, _) in zip(checker.recipes, recipes)]
    out += ["}", ""]
    return "\n".join(out)


# ------------------------------------------------------------------------------------------------ Wolfram

def wl_name(name):
    return "v" + name.replace("_", "U")


def wl_string(text):
    return '"' + text.replace("\\", "\\\\").replace('"', '\\"') + '"'


class WlGen:
    def __init__(self, checker):
        self.c = checker
        self.fn_used = []

    def expr(self, n):
        if isinstance(n, S.Num):
            v = n.value
            return f"({v.numerator}/{v.denominator})" if v.denominator != 1 else f"({v.numerator})"
        if isinstance(n, S.Str):
            return wl_string(n.value)
        if isinstance(n, S.Const):
            if isinstance(n.value, bool):
                return "True" if n.value else "False"
            if n.value == "pi":
                raise CodegenError("`pi` is not generated", n.line)
            return wl_string(n.value)
        if isinstance(n, S.Name):
            return wl_name(n.name)
        if isinstance(n, S.ListLit):
            return "{" + ", ".join(self.expr(i) for i in n.items) + "}"
        if isinstance(n, S.RecordLit):
            return "<|" + ", ".join(f"{wl_string(k)} -> {self.expr(v)}" for k, v in n.fields.items()) + "|>"
        if isinstance(n, S.Unary):
            return f"(!{self.expr(n.operand)})" if n.op == "not" else f"(-{self.expr(n.operand)})"
        if isinstance(n, S.Binary):
            a, b = self.expr(n.left), self.expr(n.right)
            ops = {"and": "&&", "or": "||", "==": "===", "!=": "=!=", "<": "<", "<=": "<=", ">": ">",
                   ">=": ">=", "+": "+", "-": "-", "*": "*", "/": "/"}
            if n.op == "mod":
                return f"Mod[{a}, {b}]"
            if n.op == "^":
                return f"Power[{a}, {b}]"
            if n.op == "in":
                return f"MemberQ[{b}, {a}]"
            if n.op == "+" and self.listy(n):
                return f"Join[{a}, {b}]"
            if n.op == "+":
                # `+` concatenates lists in MML 2 (as in Python); Wolfram's Plus would add them elementwise
                return f"mmlPlus[{a}, {b}]"
            return f"({a} {ops[n.op]} {b})"
        if isinstance(n, S.Field):
            key = f"[[{int(n.field) + 1}]]" if n.field.isdigit() else f"[[{wl_string(n.field)}]]"
            return f"{self.expr(n.target)}{key}"
        if isinstance(n, S.If):
            return f"If[{self.expr(n.cond)}, {self.expr(n.then)}, {self.expr(n.other)}]"
        if isinstance(n, S.Match):
            parts = []
            for pattern, body in n.arms:
                test = "True" if pattern is None else f"s$ === {self.expr(pattern)}"
                parts.append(f"{test}, {self.expr(body)}")
            if n.arms[-1][0] is not None:
                parts.append('True, Throw["reject: no arm of match fits", "reject"]')
            return f"With[{{s$ = {self.expr(n.subject)}}}, Which[{', '.join(parts)}]]"
        if isinstance(n, S.Range):
            return f"Range[{self.expr(n.low)}, {self.expr(n.high)}]"
        if isinstance(n, S.For):
            var, dom, body = wl_name(n.var), self.expr(n.domain), self.expr(n.body)
            table = f"Table[{body}, {{{var}, {dom}}}]"
            return {"collect": table, "all": f"(And @@ {table})", "any": f"(Or @@ {table})",
                    "count": f"Count[{table}, True]"}[n.mode]
        if isinstance(n, S.Call):
            args = [self.expr(a) for a in n.args]
            if n.fn in self.c.fns:
                if n.fn not in self.fn_used:
                    self.fn_used.append(n.fn)
                return f"f{n.fn.replace('_', 'U')}[{', '.join(args)}]"
            simple = {"abs": "Abs", "len": "Length", "length": "Length", "sort": "Sort",
                      "distinct": "DeleteDuplicates"}
            if n.fn in simple:
                return f"{simple[n.fn]}[{', '.join(args)}]"
            if n.fn == "pi_text":
                return f'With[{{x$ = {args[0]}}}, If[x$ === 0, "0", ToString[x$, InputForm] <> "*pi"]]'
            if n.fn == "str":
                return f"ToString[{args[0]}, InputForm]"
            if n.fn == "nth":
                return f"Part[{args[0]}, {args[1]} + 1]"
            if n.fn == "sum":
                return f"Total[{args[0]}]"
            if n.fn == "xor":
                return f"BitXor[{args[0]}, {args[1]}]"
            if n.fn == "concat":
                return f"StringJoin[{', '.join(args)}]"
            if n.fn == "flatten":
                return f"Flatten[{args[0]}, 1]"
            if n.fn == "join":
                return f"Join[{args[0]}, {args[1]}]"
            if n.fn == "max":
                return f"Max[{args[0]}]"
            if n.fn == "min":
                return f"Min[{args[0]}]"
            if n.fn == "none":
                return "Null"
            if n.fn == "kind":
                return (f'With[{{x$ = {args[0]}}}, Which[x$ === Null, "None", BooleanQ[x$], "Bool", StringQ[x$], "Str", '
                        f'ListQ[x$], "List", AssociationQ[x$], "Record", True, "Q"]]')
            if n.fn == "has":
                return f"KeyExistsQ[args, {wl_string(n.args[0].name)}]"
            raise CodegenError(f"`{n.fn}` is not generated", n.line)
        raise CodegenError(f"{type(n).__name__} is not generated", n.line)

    def listy(self, n):
        """`+` on lists: a list literal, an `if` of lists or a `collect` on either side."""
        def is_list(x):
            if isinstance(x, (S.ListLit, S.Range)):
                return True
            if isinstance(x, S.For):
                return x.mode == "collect"
            if isinstance(x, S.If):
                return is_list(x.then) or is_list(x.other)
            if isinstance(x, S.Binary) and x.op == "+":
                return is_list(x.left) or is_list(x.right)
            return False
        return is_list(n.left) or is_list(n.right)

    def body(self, stmts, names):
        out = []
        for stmt in stmts:
            if isinstance(stmt, S.Let):
                names.append(wl_name(stmt.name))
                out.append(f"{wl_name(stmt.name)} = {self.expr(stmt.expr)}")
            elif isinstance(stmt, S.Check):
                msg = self.expr(stmt.message_expr) if stmt.message_expr is not None else \
                    wl_string(stmt.message or "check failed")
                action = f'Throw["reject: " <> {msg}, "reject"]' if stmt.action == "reject" else f"AppendTo[obligations, {msg}]"
                out.append(f"If[!TrueQ[{self.expr(stmt.expr)}], {action}]")
            elif isinstance(stmt, S.Premise):
                out.append(f"AppendTo[premises, {wl_string(stmt.text)}]")
        return out

    def function(self, decl):
        params = ", ".join(f"{wl_name(p)}_" for p, _ in decl.params)
        names = []
        stmts = self.body(decl.body, names)
        stmts.append(self.expr(decl.result))
        return [f"f{decl.name.replace('_', 'U')}[{params}] := Module[{{{', '.join(names)}}},",
                "  " + ";\n  ".join(stmts) + "]", ""]

    def recipe(self, decl, fname):
        names = []
        stmts = [f"{wl_name(p)} = Lookup[args, {wl_string(p)}, Null]" if t.optional else
                 f"{wl_name(p)} = args[{wl_string(p)}]" for p, t in decl.params]
        stmts += self.body(decl.body, names)
        stmts.append(f"result = {self.expr(decl.result)}")
        locals_ = ", ".join([wl_name(p) for p, _ in decl.params] + names + ["result"])
        return [f"{fname}[args_Association] := Block[{{obligations = {{}}, premises = {{}}}}, Module[{{{locals_}}},",
                "  " + ";\n  ".join(stmts) + ";",
                '  <|"result" -> result, "obligations" -> obligations, "set_premises" -> premises|>]]', ""]


def wl_value(value):
    """A JSON argument of a case as an exact Wolfram value (rational strings become rationals)."""
    if isinstance(value, bool):
        return "True" if value else "False"
    if isinstance(value, int):
        return str(value)
    if isinstance(value, str):
        try:
            q = Fraction(value)
            return f"({q.numerator}/{q.denominator})"
        except ValueError:
            return wl_string(value)
    if isinstance(value, list):
        return "{" + ", ".join(wl_value(x) for x in value) + "}"
    raise ValueError(f"case value {value!r} is not an exact argument")


def wolfram_file(checker, source_path, source_text, cases):
    gen = WlGen(checker)
    recipes = []
    for decl in checker.recipes:
        recipes.append(gen.recipe(decl, "r" + module_basename(decl.name).replace("_", "U")))
    functions, done = [], set()
    while len(done) < len(gen.fn_used):
        for name in list(gen.fn_used):
            if name not in done:
                done.add(name)
                functions.append(gen.function(checker.fns[name].decl))
    out = [f"(* Wolfram counter-check generated by qam.lang (MML 2 stage 3) from {source_path} *)",
           f"(* source md5 {md5(source_text)}; regenerate with python -m qam.lang codegen {source_path} *)",
           "(* Exact arithmetic only. Each case prints one JSON line: {\"case\": i, \"outcome\": ...} or a reject. *)",
           "",
           'jsonify[x_Rational] := ToString[x, InputForm];',
           'jsonify[x_Association] := jsonify /@ x;',
           'jsonify[x_List] := jsonify /@ x;',
           'jsonify[x_] := x;',
           '(* `+` of MML 2: lists are concatenated, numbers added *)',
           'mmlPlus[x_List, y_List] := Join[x, y];',
           'mmlPlus[x_, y_] := x + y;',
           ""]
    for lines in functions:
        out += lines
    for lines in recipes:
        out += lines
    names = {d.name: "r" + module_basename(d.name).replace("_", "U") for d in checker.recipes}
    rows = []
    for case in cases:
        args = ", ".join(f"{wl_string(k)} -> {wl_value(v)}" for k, v in case.items() if k != "recipe")
        rows.append(f"  {{{names[case['recipe']]}, <|{args}|>}}")
    out += ["(* cases: {recipe function, arguments}; case numbers count from 0 *)",
            "cases = {", ",\n".join(rows), "};",
            "report[i_] := Module[{f = cases[[i + 1, 1]], a = cases[[i + 1, 2]], o},",
            '  o = Catch[f[a], "reject", Function[{m, t}, "reject"]];',
            '  ExportString[<|"case" -> i, "outcome" -> If[o === "reject", "reject",',
            '    <|"result" -> jsonify[KeyDrop[o["result"], {"status"}]], "obligations" -> o["obligations"],',
            '      "premises_sha256" -> Hash[StringRiffle[o["set_premises"], "\\n"], "SHA256", "HexString"]|>]|>,',
            '    "RawJSON", "Compact" -> True]];',
            "Scan[Print[report[#]] &, Range[0, Length[cases] - 1]];",
            ""]
    return "\n".join(out)


def run_cases(module, cases):
    """Run the generated Python recipe on the cases, in the shape the Wolfram file prints."""
    out = []
    for i, case in enumerate(cases):
        try:
            res = module.RECIPES[case["recipe"]](dict(case))
        except ValueError:
            out.append({"case": i, "outcome": "reject"})
            continue
        result = {k: v for k, v in res["result"].items() if k != "status"}
        digest = hashlib.sha256("\n".join(res["set_premises"]).encode("utf-8")).hexdigest()
        out.append({"case": i, "outcome": {"result": result, "obligations": res["obligations"],
                                            "premises_sha256": digest}})
    return out


def wolfram_lines(records):
    """Render run_cases records exactly as the Wolfram file prints them.

    Wolfram's ExportString[..., "RawJSON", "Compact" -> True] writes compact JSON with
    "/" escaped as "\\/"; with this the stored Wolfram output can be compared byte for byte.
    """
    return [json.dumps(r, separators=(",", ":"), ensure_ascii=True).replace("/", "\\/") for r in records]
