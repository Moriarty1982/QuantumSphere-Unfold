"""Lexer, parser and syntax tree of MML 2 (stages 1 to 3: declarations, match, branch, recipe).

MML 2 is a small, total language over QAM/MML/MMA (concept:
``notes/qam_sprache/Entwurf_MML2_Programmiersprache.md``).  Keywords are
English; German keywords are accepted as aliases and mapped to the English
token before parsing.  The parser is a hand-written recursive descent parser.
It is not verified.
"""

import re
from dataclasses import dataclass, field
from fractions import Fraction

# English keyword -> German aliases.
KEYWORDS = {
    "module": ["modul"], "version": [], "kernel": ["kern"], "register": [], "frame": [],
    "map": ["abbildung"], "from": ["aus"], "assume": ["setze"], "measured": ["gemessen"],
    "fn": [], "let": ["sei"], "return": ["gib"], "source": ["quelle"], "predict": ["vorhersage"],
    "of": ["fuer_groesse"], "leaves_open": ["laesst_offen"], "criterion": ["kriterium"], "refuted_if": ["widerlegt_wenn"], "at": ["bei"],
    "sigma": [], "check": ["pruefe"], "else": ["sonst"], "guard": [], "reject": [], "independent": ["unabhaengig"],
    "if": ["wenn"], "then": ["dann"], "for": ["fuer"], "in": [], "collect": ["sammle"], "all": ["alle"],
    "any": ["eines"], "count": ["zaehle"], "via": [], "readout": [], "tape": ["band"], "qtape": ["qband"],
    "search": ["suche"], "list": ["liste"], "record": ["satz"], "and": ["und"], "or": ["oder"], "not": ["nicht"],
    "true": ["wahr"], "false": ["falsch"], "mod": [], "pi": [], "continue": [],
    # stage 2b/3: match, branches (CLONE/ROLLBACK/MERGE_CAND) and recipes for code generation
    "match": ["fall"], "branch": ["zweig"], "merge": ["zusammenfuehren"], "rollback": ["zurueckrollen"],
    "recipe": ["rezept"], "premise": ["praemisse"],
}
ALIASES = {alias: word for word, aliases in KEYWORDS.items() for alias in aliases}
STATUSES = ("open", "reading", "conditional", "computed", "proved")
EFFECTS = {"readout": "READOUT", "tape": "RUN_TAPE", "qtape": "RUN_QTAPE", "search": "SEARCH_ROUTE"}

TOKEN = re.compile(r"""
    (?P<ws>\s+|--[^\n]*)
  | (?P<string>"[^"\n]*")
  | (?P<ref>(?:kernel|kern|mess|measured|store):[A-Za-z0-9_.\-]+)
  | (?P<version>v[0-9]+(?:\.[0-9]+)+)
  | (?P<number>[0-9]+(?:\.[0-9]+)?)
  | (?P<name>[A-Za-z_][A-Za-z0-9_]*)
  | (?P<op>->|=>|==|!=|<=|>=|\+-|\.\.|[-+*/^(){}\[\]<>,;:=@!.|?])
""", re.VERBOSE)


class MMLSyntaxError(Exception):
    def __init__(self, message, line):
        super().__init__(f"line {line}: {message}")
        self.line = line


@dataclass
class Tok:
    kind: str
    text: str
    line: int


def tokenize(source):
    tokens, pos, line = [], 0, 1
    while pos < len(source):
        m = TOKEN.match(source, pos)
        if not m:
            raise MMLSyntaxError(f"unexpected character {source[pos]!r}", line)
        kind, text = m.lastgroup, m.group()
        if kind != "ws":
            if kind == "version":
                kind = "name"
            elif kind == "name":
                word = ALIASES.get(text, text)
                kind = "kw" if word in KEYWORDS else "name"
                text = word if kind == "kw" else text
            elif kind == "ref":
                prefix, _, ident = text.partition(":")
                prefix = {"kern": "kernel", "measured": "mess"}.get(prefix, prefix)
                text = f"{prefix}:{ident}"
            tokens.append(Tok(kind, text, line))
        line += m.group().count("\n")
        pos = m.end()
    tokens.append(Tok("eof", "", line))
    return tokens


# ------------------------------------------------------------------------------------------------ syntax tree

@dataclass
class TypeExpr:
    base: str
    args: list = field(default_factory=list)
    frame: str = None
    status: str = None
    optional: bool = False     # recipe parameter `name?: Type`: the MMA argument may be absent (test with has(name))


@dataclass
class Node:
    line: int


@dataclass
class Num(Node):
    value: Fraction


@dataclass
class Str(Node):
    value: str


@dataclass
class Name(Node):
    name: str


@dataclass
class Const(Node):
    value: object          # True, False, "pi", "continue", "guard", "reject"


@dataclass
class ListLit(Node):
    items: list


@dataclass
class RecordLit(Node):
    fields: dict


@dataclass
class Unary(Node):
    op: str
    operand: Node


@dataclass
class Binary(Node):
    op: str
    left: Node
    right: Node


@dataclass
class Field(Node):
    target: Node
    field: str


@dataclass
class Call(Node):
    fn: str
    args: list


@dataclass
class Via(Node):
    map: str
    arg: Node


@dataclass
class Effect(Node):
    kind: str
    name: str
    args: dict


@dataclass
class If(Node):
    cond: Node
    then: Node
    other: Node


@dataclass
class Match(Node):
    subject: Node
    arms: list             # [(pattern Node or None for `_`, expr Node)]


@dataclass
class Range(Node):
    low: Node
    high: Node


@dataclass
class For(Node):
    var: str
    domain: Node
    mode: str              # collect, all, any, count
    body: Node


@dataclass
class FrameDecl(Node):
    frames: list


@dataclass
class MapDecl(Node):
    name: str
    source: str
    target: str
    store_id: str


@dataclass
class Assume(Node):
    name: str
    type: TypeExpr
    ref: str


@dataclass
class Measured(Node):
    name: str
    type: TypeExpr
    ref: str
    error: Node = None


@dataclass
class Let(Node):
    name: str
    type: TypeExpr
    expr: Node
    source: str = None


@dataclass
class Check(Node):
    expr: Node
    action: str = "guard"
    message: str = ""
    message_expr: Node = None  # a computed message (recipes); `message` holds a literal one


@dataclass
class Premise(Node):
    text: str


@dataclass
class Branch(Node):
    name: str
    decls: list
    outcome: str           # merge or rollback


@dataclass
class RecipeDecl(Node):
    name: str              # recipe name used in arguments.recipe
    params: list           # [(name, TypeExpr)]
    body: list             # Let / Check / Premise
    result: Node


@dataclass
class Independent(Node):
    name: str


@dataclass
class Predict(Node):
    name: str
    quantity: str
    expr: Node
    refuted_if: Node
    sigma: Node
    source: str = None
    leaves_open: list = None   # open problems named by the non-overclaim statement (promotion item v)


@dataclass
class FnDecl(Node):
    name: str
    params: list           # [(name, TypeExpr)]
    ret: TypeExpr
    body: list             # Let / Check
    result: Node


@dataclass
class Program:
    module: str
    version: str
    kernel: str
    register: str
    decls: list


# ------------------------------------------------------------------------------------------------ parser

class Parser:
    def __init__(self, source):
        self.toks = tokenize(source)
        self.i = 0

    # helpers
    @property
    def tok(self):
        return self.toks[self.i]

    def at(self, text, kind=None):
        t = self.tok
        return t.text == text and (kind is None or t.kind == kind) and t.kind != "string"

    def eat(self, text):
        if not self.at(text):
            raise MMLSyntaxError(f"expected {text!r}, found {self.tok.text!r}", self.tok.line)
        self.i += 1
        return self.toks[self.i - 1]

    def accept(self, text):
        if self.at(text):
            self.i += 1
            return True
        return False

    def ident(self):
        t = self.tok
        if t.kind not in ("name", "string") and not (t.kind == "kw" and t.text in ("version",)):
            raise MMLSyntaxError(f"expected a name, found {t.text!r}", t.line)
        self.i += 1
        return t.text.strip('"')

    def ref(self, prefixes):
        t = self.tok
        if t.kind != "ref" or t.text.split(":")[0] not in prefixes:
            raise MMLSyntaxError(f"expected a reference {'/'.join(p + ':' for p in prefixes)}…, found {t.text!r}", t.line)
        self.i += 1
        return t.text

    def string(self):
        t = self.tok
        if t.kind != "string":
            raise MMLSyntaxError(f"expected a string, found {t.text!r}", t.line)
        self.i += 1
        return t.text[1:-1]

    # program
    def program(self):
        self.eat("module")
        module = self.ident()
        self.eat("version")
        version = self.string()
        kernel = register = None
        if self.accept("kernel"):
            kernel = self.ident()
        if self.accept("register"):
            register = self.ident()
        self.eat(";")
        decls = []
        while self.tok.kind != "eof":
            decls.append(self.declaration())
        return Program(module, version, kernel, register, decls)

    def declaration(self):
        line = self.tok.line
        if self.accept("frame"):
            frames = [self.frame_name()]
            while self.accept(","):
                frames.append(self.frame_name())
            self.eat(";")
            return FrameDecl(line, frames)
        if self.accept("map"):
            name = self.ident()
            self.eat(":")
            src = self.frame_name()
            self.eat("->")
            tgt = self.frame_name()
            self.eat("from")
            store = self.ref(["store"]).split(":", 1)[1]
            self.eat(";")
            return MapDecl(line, name, src, tgt, store)
        if self.accept("assume"):
            name = self.ident()
            typ = self.opt_type() or TypeExpr("Bool")
            self.eat("=")
            ref = self.ref(["kernel"])
            self.eat(";")
            return Assume(line, name, typ, ref)
        if self.accept("measured"):
            name = self.ident()
            typ = self.opt_type() or TypeExpr("Q")
            self.eat("=")
            ref = self.ref(["mess"])
            err = self.expr() if self.accept("+-") else None
            self.eat(";")
            return Measured(line, name, typ, ref, err)
        if self.accept("fn"):
            return self.function(line)
        if self.accept("branch"):
            name = self.ident()
            self.eat("{")
            decls = []
            while not self.at("}"):
                decls.append(self.declaration())
            self.eat("}")
            if self.accept("merge"):
                outcome = "merge"
            else:
                self.eat("rollback")
                outcome = "rollback"
            self.eat(";")
            return Branch(line, name, decls, outcome)
        if self.accept("recipe"):
            return self.recipe(line)
        if self.at("let"):
            return self.let()
        if self.at("check"):
            return self.check()
        if self.accept("independent"):
            name = self.ident()
            self.eat(";")
            return Independent(line, name)
        if self.accept("predict"):
            name = self.ident()
            quantity = None
            if self.accept("of"):
                quantity = self.ident()
            self.eat("=")
            expr = self.expr()
            self.eat("criterion")
            self.eat("refuted_if")
            ref = self.expr()
            self.eat("at")
            sigma = self.expr()
            self.eat("sigma")
            source = self.string() if self.accept("source") else None
            leaves_open = None
            if self.accept("leaves_open"):
                self.eat("[")
                leaves_open = []
                while not self.at("]"):
                    leaves_open.append(self.string() if self.tok.kind == "string" else self.ident())
                    if not self.accept(","):
                        break
                self.eat("]")
            self.eat(";")
            return Predict(line, name, quantity, expr, ref, sigma, source, leaves_open)
        raise MMLSyntaxError(f"unexpected {self.tok.text!r} at the start of a declaration", line)

    def frame_name(self):
        if self.accept("*"):
            return "*"
        return self.ident()

    def let(self):
        line = self.eat("let").line
        name = self.ident()
        typ = self.opt_type()
        self.eat("=")
        expr = self.expr()
        source = self.string() if self.accept("source") else None
        self.eat(";")
        return Let(line, name, typ, expr, source)

    def check(self):
        line = self.eat("check").line
        expr = self.expr()
        action, message, message_expr = "guard", "", None
        if self.accept("else"):
            if self.accept("reject"):
                action = "reject"
            else:
                self.eat("guard")
            if not self.at(";"):
                node = self.expr()
                if isinstance(node, Str):
                    message = node.value
                else:
                    message_expr = node
        self.eat(";")
        return Check(line, expr, action, message, message_expr)

    def params(self):
        self.eat("(")
        params = []
        if not self.at(")"):
            while True:
                pname = self.ident()
                optional = self.accept("?")
                self.eat(":")
                ptype = self.type_expr()
                ptype.optional = bool(optional)
                params.append((pname, ptype))
                if not self.accept(","):
                    break
        self.eat(")")
        return params

    def recipe(self, line):
        name = self.string()
        params = self.params()
        self.eat("{")
        body = []
        while self.at("let") or self.at("check") or self.at("premise"):
            if self.at("premise"):
                pline = self.eat("premise").line
                body.append(Premise(pline, self.string()))
                self.eat(";")
            else:
                body.append(self.let() if self.at("let") else self.check())
        self.eat("return")
        result = self.expr()
        self.eat(";")
        self.eat("}")
        return RecipeDecl(line, name, params, body, result)

    def function(self, line):
        name = self.ident()
        params = self.params()
        self.eat("->")
        ret = self.type_expr()
        self.eat("{")
        body = []
        while self.at("let") or self.at("check"):
            body.append(self.let() if self.at("let") else self.check())
        self.eat("return")
        result = self.expr()
        self.eat(";")
        self.eat("}")
        return FnDecl(line, name, params, ret, body, result)

    # types
    def opt_type(self):
        if self.accept(":"):
            return self.type_expr()
        return None

    def type_expr(self):
        base = self.ident()
        args = []
        if self.accept("<"):
            args.append(self.type_expr())
            while self.accept(","):
                args.append(self.type_expr())
            self.eat(">")
        frame = status = None
        if self.accept("@"):
            frame = self.frame_name()
        if self.accept("!"):
            status = self.ident()
            if status not in STATUSES:
                raise MMLSyntaxError(f"unknown status {status!r}; expected one of {', '.join(STATUSES)}", self.tok.line)
        return TypeExpr(base, args, frame, status)

    # expressions (lowest precedence first)
    def expr(self):
        line = self.tok.line
        if self.accept("if"):
            c = self.expr()
            self.eat("then")
            a = self.expr()
            self.eat("else")
            b = self.expr()
            return If(line, c, a, b)
        if self.accept("for"):
            var = self.ident()
            self.eat("in")
            dom = self.range_expr()
            for mode in ("collect", "all", "any", "count"):
                if self.accept(mode):
                    return For(line, var, dom, mode, self.expr())
            raise MMLSyntaxError("expected collect, all, any or count", self.tok.line)
        if self.accept("match"):
            subject = self.expr()
            self.eat("{")
            arms = []
            while not self.at("}"):
                if self.tok.kind == "name" and self.tok.text == "_":
                    self.i += 1
                    pattern = None
                else:
                    pattern = self.sum()
                self.eat("=>")
                arms.append((pattern, self.expr()))
                if not self.accept(";"):
                    self.accept(",")
            self.eat("}")
            if not arms:
                raise MMLSyntaxError("`match` needs at least one arm", line)
            return Match(line, subject, arms)
        return self.disjunction()

    def call_arg(self):
        if self.at("for") or self.at("if") or self.at("match"):
            return self.expr()
        return self.range_expr()

    def range_expr(self):
        line = self.tok.line
        low = self.disjunction()
        if self.accept(".."):
            return Range(line, low, self.disjunction())
        return low

    def disjunction(self):
        left = self.conjunction()
        while self.at("or"):
            line = self.eat("or").line
            left = Binary(line, "or", left, self.conjunction())
        return left

    def conjunction(self):
        left = self.negation()
        while self.at("and"):
            line = self.eat("and").line
            left = Binary(line, "and", left, self.negation())
        return left

    def negation(self):
        if self.at("not"):
            line = self.eat("not").line
            return Unary(line, "not", self.negation())
        return self.comparison()

    def comparison(self):
        left = self.sum()
        for op in ("==", "!=", "<=", ">=", "<", ">", "in"):
            if self.at(op):
                line = self.eat(op).line
                return Binary(line, op, left, self.sum())
        return left

    def sum(self):
        left = self.product()
        while self.at("+") or self.at("-"):
            t = self.tok
            self.i += 1
            left = Binary(t.line, t.text, left, self.product())
        return left

    def product(self):
        left = self.unary()
        while self.at("*") or self.at("/") or self.at("mod"):
            t = self.tok
            self.i += 1
            left = Binary(t.line, t.text, left, self.unary())
        return left

    def unary(self):
        if self.at("-"):
            line = self.eat("-").line
            return Unary(line, "-", self.unary())
        return self.power()

    def power(self):
        base = self.postfix()
        if self.at("^"):
            line = self.eat("^").line
            return Binary(line, "^", base, self.unary())
        return base

    def postfix(self):
        node = self.atom()
        while self.at("."):
            line = self.eat(".").line
            t = self.tok
            if t.kind == "number" and "." not in t.text:
                self.i += 1
                node = Field(line, node, t.text)
            elif t.kind == "number":          # q.args.0.1 lexes "0.1" as one number
                self.i += 1
                for part in t.text.split("."):
                    node = Field(line, node, part)
            elif t.kind == "string":            # here."im_interval_[0,pi/12]"
                self.i += 1
                node = Field(line, node, t.text[1:-1])
            else:
                node = Field(line, node, self.ident() if t.kind != "kw" else self._kw_field())
        return node

    def _kw_field(self):
        t = self.tok
        self.i += 1
        return t.text

    def fields(self):
        """``{ key: expr, ... }`` of an effect or a record."""
        self.eat("{")
        args = {}
        while not self.at("}"):
            t = self.tok
            if t.kind in ("name", "kw", "string"):    # keys may be keywords (recipe) or strings ("a_[0,1]")
                self.i += 1
                key = t.text[1:-1] if t.kind == "string" else t.text
            else:
                key = self.ident()
            self.eat(":")
            if key in args:
                raise MMLSyntaxError(f"key `{key}` given twice", self.tok.line)
            args[key] = self.expr()
            self.accept(",")
        self.eat("}")
        return args

    def atom(self):
        t = self.tok
        line = t.line
        if t.kind == "number":
            self.i += 1
            return Num(line, Fraction(t.text))
        if t.kind == "string":
            self.i += 1
            return Str(line, t.text[1:-1])
        if t.kind == "kw":
            if t.text in ("true", "false"):
                self.i += 1
                return Const(line, t.text == "true")
            if t.text in ("pi", "continue", "guard", "reject"):
                self.i += 1
                return Const(line, t.text)
            if t.text == "list":
                self.i += 1
                self.eat("[")
                items = []
                if not self.at("]"):
                    items.append(self.expr())
                    while self.accept(","):
                        items.append(self.expr())
                self.eat("]")
                return ListLit(line, items)
            if t.text == "record":
                self.i += 1
                return RecordLit(line, self.fields())
            if t.text == "via":
                self.i += 1
                name = self.ident()
                self.eat("(")
                arg = self.expr()
                self.eat(")")
                return Via(line, name, arg)
            if t.text in EFFECTS:
                self.i += 1
                name = self.string()
                return Effect(line, t.text, name, self.fields())
        if self.accept("("):
            node = self.expr()
            self.eat(")")
            return node
        if self.accept("|"):
            node = self.sum()
            self.eat("|")
            return Call(line, "abs", [node])
        if t.kind == "name":
            self.i += 1
            if self.accept("("):
                args = []
                if not self.at(")"):
                    args.append(self.call_arg())
                    while self.accept(","):
                        args.append(self.call_arg())
                self.eat(")")
                return Call(line, t.text, args)
            return Name(line, t.text)
        raise MMLSyntaxError(f"unexpected {t.text!r} in an expression", line)


def parse(source):
    return Parser(source).program()
