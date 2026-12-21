"""MMA executor for the HC-routed OP-entry program (instruction RUN_HCOP, MML 2 stage 4).

Companion, sources/research/parts/v470/15_hc_repair_and_transport.tex:
  def:hcop-mma-object-types, def:minimal-mml-hcop-instruction-alphabet,
  def:mma-execution-state-for-hcop-program (state (S, tau, eta, r, c), c empty),
  def:finite-hc-routed-op-entry-mml-program (paired or single-branch word),
  def:paired-op-entry-comparison-execution-packet (Delta_sep = D_joint - D_sep >= 0),
  def:hc-origin-comparison-decision-rule (bind / split / frontier),
  lem:mml-mma-execution-preserves-route-and-frontier-discipline.

The machine executes the word step by step on a finite state. It keeps the route tag and the entry/frontier
flag, and it has no rule that writes the certificate register: a CERTIFY step only records an obligation
(the trigger must be discharged outside the machine). It checks bookkeeping and the decision rule with exact
rationals; it does not compute readout errors, which are inputs.

Request arguments:
  {"route_tag": str, "steps": [ {"op": "CAPTURE_HC"}, {"op": "HANDOFF_HC_OP"}, {"op": "NORMALIZE_OP"},
   {"op": "ROUTE_OP", "paired": bool}, {"op": "COMPARE_HC", "d_joint": q, "d_sep": q},
   {"op": "RESOLVE", "decision": "bind"|"split"|"frontier", "epsilon": q, "ranking_stable": bool},
   {"op": "RETURN_OP"}, {"op": "CERTIFY"} ]}
  q is an integer or a string "a/b". COMPARE_HC data and RESOLVE fields are optional; RESOLVE needs a
  declared decision or (epsilon and compared data).
"""

from fractions import Fraction

from scripts.qsc_audit import tensor_grammar_check as tensor

# op -> (accepted object types, resulting object type)
STEPS = {
    "CAPTURE_HC": ((None,), "HCState"),
    "HANDOFF_HC_OP": (("HCState",), "HandoffPacket"),
    "NORMALIZE_OP": (("HandoffPacket",), "OPNormalForm"),
    "ROUTE_OP": (("OPNormalForm",), "TaskRouting"),
    "COMPARE_HC": (("TaskRouting",), "ComparisonPacket"),
    "RESOLVE": (("ComparisonPacket",), "Decision"),
    "RETURN_OP": (("Decision", "TaskRouting"), None),
    "CERTIFY": (("BoundState", "SplitState", "FrontierState", "SingleBranch"), "CertificateFinal"),
}
DECISIONS = {"bind": "BoundState", "split": "SplitState", "frontier": "FrontierState"}
MAX_STEPS = 32


def rational(value, label):
    if type(value) is int:
        return Fraction(value)
    if isinstance(value, str):
        try:
            return Fraction(value)
        except (ValueError, ZeroDivisionError):
            pass
    raise tensor.InputError(f"{label} must be an integer or a string 'a/b'")


def text(value):
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def decide(delta, epsilon, stable):
    """def:hc-origin-comparison-decision-rule."""
    if delta <= epsilon:
        return "bind"
    return "split" if stable else "frontier"


def run(args):
    """Execute the HC/OP word. Returns (result, obligations); raises tensor.InputError for a reject."""
    tensor._keys(args, {"route_tag", "steps"})
    tensor._text(args["route_tag"])
    steps = args["steps"]
    if not isinstance(steps, list) or not 1 <= len(steps) <= MAX_STEPS:
        raise tensor.InputError(f"steps must be a list of 1 to {MAX_STEPS} instructions")
    tau, eta = args["route_tag"], "entry"
    state = {"object": None, "route_tag": tau, "flag": eta, "register": None, "certificate": None}
    trace, obligations = [], []
    paired = None
    for index, step in enumerate(steps):
        if not isinstance(step, dict) or step.get("op") not in STEPS:
            raise tensor.InputError(f"step {index}: unknown instruction")
        op = step["op"]
        accepts, out = STEPS[op]
        if state["object"] not in accepts:
            raise tensor.InputError(f"step {index}: {op} takes {' or '.join(map(str, accepts))}, "
                                    f"the state holds {state['object']}")
        register = state["register"]
        if op == "ROUTE_OP":
            tensor._keys(step, {"op", "paired"})
            if type(step["paired"]) is not bool:
                raise tensor.InputError(f"step {index}: paired must be true or false")
            paired = step["paired"]
            register = {"paired": paired}
        elif op == "COMPARE_HC":
            tensor._keys(step, {"op"}, {"d_joint", "d_sep"})
            if not paired:
                raise tensor.InputError(f"step {index}: the routing selects a single branch; COMPARE_HC is skipped "
                                        "(def:finite-hc-routed-op-entry-mml-program)")
            if ("d_joint" in step) != ("d_sep" in step):
                raise tensor.InputError(f"step {index}: give both d_joint and d_sep or neither")
            register = {"paired": True}
            if "d_joint" in step:
                d_joint = rational(step["d_joint"], "d_joint")
                d_sep = rational(step["d_sep"], "d_sep")
                if d_joint < 0 or d_sep < 0:
                    raise tensor.InputError(f"step {index}: readout errors are non-negative")
                delta = d_joint - d_sep
                if delta < 0:
                    raise tensor.InputError(f"step {index}: Delta_sep = D_joint - D_sep = {text(delta)} < 0 "
                                            "(the joint optimum cannot beat the separated one)")
                register.update(d_joint=text(d_joint), d_sep=text(d_sep), delta_sep=text(delta))
        elif op == "RESOLVE":
            tensor._keys(step, {"op"}, {"decision", "epsilon", "ranking_stable"})
            declared = step.get("decision")
            if declared is not None and declared not in DECISIONS:
                raise tensor.InputError(f"step {index}: decision must be bind, split or frontier")
            computed = None
            if "epsilon" in step:
                epsilon = rational(step["epsilon"], "epsilon")
                if epsilon <= 0:
                    raise tensor.InputError(f"step {index}: the comparison tolerance epsilon must be > 0")
                stable = step.get("ranking_stable", False)
                if type(stable) is not bool:
                    raise tensor.InputError(f"step {index}: ranking_stable must be true or false")
                if "delta_sep" not in register:
                    raise tensor.InputError(f"step {index}: epsilon given, but COMPARE_HC carried no D_joint, D_sep")
                computed = decide(Fraction(register["delta_sep"]), epsilon, stable)
                register = dict(register, epsilon=text(epsilon), ranking_stable=stable)
            elif "ranking_stable" in step:
                raise tensor.InputError(f"step {index}: ranking_stable needs epsilon")
            if declared is None and computed is None:
                raise tensor.InputError(f"step {index}: RESOLVE records exactly one decision; give it or give epsilon")
            if declared is not None and computed is not None and declared != computed:
                raise tensor.InputError(f"step {index}: declared decision {declared} contradicts the decision rule "
                                        f"({computed})")
            decision = computed or declared
            if computed is None:
                obligations.append(f"step {index}: decision {decision} is declared, not computed from D_joint, D_sep "
                                   "and epsilon (def:hc-origin-comparison-decision-rule)")
            register = dict(register, decision=decision, computed=computed is not None)
        elif op == "RETURN_OP":
            tensor._keys(step, {"op"})
            if state["object"] == "TaskRouting":
                if paired:
                    raise tensor.InputError(f"step {index}: the routing selects the paired branch; run COMPARE_HC "
                                            "and RESOLVE first")
                out = "SingleBranch"
            else:
                out = DECISIONS[register["decision"]]
        elif op == "CERTIFY":
            tensor._keys(step, {"op"})
            obligations.append(f"step {index}: CERTIFY needs the mathematical trigger discharged outside the machine; "
                               "the certificate register stays empty (def:mma-execution-state-for-hcop-program)")
        else:
            tensor._keys(step, {"op"})
        state = {"object": out, "route_tag": tau, "flag": eta, "register": register, "certificate": None}
        trace.append(dict(state, step=index, op=op))
    final = state["object"]
    if final not in ("BoundState", "SplitState", "FrontierState", "SingleBranch", "CertificateFinal"):
        obligations.append(f"the word stops at {final}; RETURN_OP was not reached")
    # invariants of lem:mml-mma-execution-preserves-route-and-frontier-discipline, checked on every state
    invariants = {
        "route_tag_preserved": all(s["route_tag"] == tau for s in trace),
        "flag_preserved": all(s["flag"] == eta for s in trace),
        "certificate_empty": all(s["certificate"] is None for s in trace),
    }
    result = {"route_tag": tau, "flag": eta, "paired": paired, "final_object": final,
              "decision": state["register"].get("decision") if isinstance(state["register"], dict) else None,
              "certificate": None, "invariants": invariants, "trace": trace}
    return result, obligations
