"""Exact bounded execution of a two-qubit instruction tape."""

from scripts.qsc_audit import tensor_grammar_check as tensor


OPS = {"nop": 0, "x": 1, "z": 2, "s": 3, "sdg": 4, "t": 5, "tdg": 6, "h": 7, "cx": 8}
NAMES = {opcode: name for name, opcode in OPS.items()}
ROT = {"z": 4, "s": 2, "sdg": 6, "t": 1, "tdg": 7}
CONTINUE, GUARD, REJECT = range(3)
HALT = 15
MEASURE = 16
JUMP_IF = 17
MAX_OPCODE = 31
WIDTH = 16
CAPACITY = 64


def initial_coefficients():
    return [[1, 0, 0, 0]] + [[0] * 4 for _ in range(3)]


def positive_spinor_phase(coefficients):
    """Read the relative phase of the spinor in amplitudes 00 and 01."""
    alpha, beta, upper0, upper1 = coefficients
    if any(upper0) or any(upper1):
        return False

    def crossed_sum(offset):
        return sum(alpha[j] * beta[j + offset] - alpha[j + offset] * beta[j]
                   for j in range(4 - offset))

    axis = crossed_sum(2)
    diagonal = crossed_sum(1) + crossed_sum(3)
    # The common denominator is positive. Determine sign(axis + diagonal/sqrt(2)).
    if axis >= 0 and diagonal >= 0:
        return axis > 0 or diagonal > 0
    if axis > 0:
        return 2 * axis**2 > diagonal**2
    return diagonal > 0 and diagonal**2 > 2 * axis**2


def apply_gate(coefficients, k, opcode, target, width, *, phase_guard=False):
    """Return the status and the committed coefficients and exponent for one gate."""
    name = NAMES.get(opcode)
    if name is None:
        return REJECT, coefficients, k
    if phase_guard and not positive_spinor_phase(coefficients):
        return GUARD, coefficients, k

    updated = [row[:] for row in coefficients]
    next_k = k
    bit = 2 if target else 1
    if name == "x":
        for i in range(4):
            if not i & bit:
                updated[i], updated[i | bit] = updated[i | bit], updated[i]
    elif name == "cx":
        for i in range(4):
            if not i & bit and i & (3 ^ bit):
                updated[i], updated[i | bit] = updated[i | bit], updated[i]
    elif name in ROT:
        for i in range(4):
            if i & bit:
                for _ in range(ROT[name]):
                    a, b, c, d = updated[i]
                    updated[i] = [-d, a, b, c]
    elif name == "h":
        for i in range(4):
            if not i & bit:
                first, second = updated[i], updated[i | bit]
                updated[i] = [left + right for left, right in zip(first, second)]
                updated[i | bit] = [left - right for left, right in zip(first, second)]
        next_k += 1

    if next_k >= 2 and all(value % 2 == 0 for row in updated for value in row):
        updated = [[value // 2 for value in row] for row in updated]
        next_k -= 2
    limit = 1 << (width - 1)
    if next_k > 255 or any(not -limit <= value < limit for row in updated for value in row):
        return GUARD, coefficients, k
    return CONTINUE, updated, next_k


def reference(gates, width):
    """Use the same gate rules for a testbench sequence without tape controls."""
    coefficients = initial_coefficients()
    status, k, done = CONTINUE, 0, 0
    for opcode, target in gates:
        status, coefficients, k = apply_gate(coefficients, k, opcode, target, width)
        if status != CONTINUE:
            break
        done += 1
    return status, k, done, [value for row in coefficients for value in row]


def validate(program, args):
    tensor._keys(program, {"cells"})
    cells = program["cells"]
    if not isinstance(cells, list) or len(cells) > CAPACITY:
        raise tensor.InputError(f"Expected a list of at most {CAPACITY} quantum tape cells")
    if type(args["max_steps"]) is not int or not 0 <= args["max_steps"] <= CAPACITY:
        raise tensor.InputError(f"max_steps must be an integer in [0, {CAPACITY}]")
    if type(args["trace"]) is not bool:
        raise tensor.InputError("trace must be Boolean")
    for cell in cells:
        required = {"opcode", "target", "phase_guard"}
        tensor._keys(cell, required, {"outcome", "destination"})
        opcode = cell["opcode"]
        if type(opcode) is not int or not 0 <= opcode <= MAX_OPCODE:
            raise tensor.InputError(f"Cell opcode must be an integer in [0, {MAX_OPCODE}]")
        if type(cell["target"]) is not int or cell["target"] not in (0, 1):
            raise tensor.InputError("Cell target must be an integer in [0, 1]")
        if type(cell["phase_guard"]) is not bool:
            raise tensor.InputError("Cell phase_guard must be Boolean")
        if opcode == MEASURE:
            tensor._keys(cell, required | {"outcome"})
            if cell["phase_guard"] or type(cell["outcome"]) is not int or cell["outcome"] not in (0, 1):
                raise tensor.InputError("MEASURE requires outcome 0 or 1 and phase_guard false")
        elif opcode == JUMP_IF:
            tensor._keys(cell, required | {"destination"})
            destination = cell["destination"]
            if (cell["target"] != 0 or cell["phase_guard"]
                    or type(destination) is not int or not 0 <= destination <= CAPACITY):
                raise tensor.InputError(f"JUMP_IF requires destination in [0, {CAPACITY}], target 0 and phase_guard false")
        else:
            tensor._keys(cell, required)


def has_control(cells):
    return any(cell["opcode"] in (MEASURE, JUMP_IF) for cell in cells)


def project(coefficients, target, outcome):
    """Produce the exact unnormalized branch in the same coefficient basis."""
    return [row if ((index >> target) & 1) == outcome else [0] * 4
            for index, row in enumerate(coefficients)]


def run(program, args):
    """Read gates in order, with the tape head at the next or failed cell."""
    validate(program, args)
    coefficients = initial_coefficients()
    cells = program["cells"]
    control = has_control(cells)
    k, head, steps = 0, 0, 0
    measurement = None

    def snapshot():
        state = {"coefficients": [value for row in coefficients for value in row], "k": k}
        if control:
            state["measurement"] = measurement
        return state

    trace = [{"head": head, "steps": steps, **snapshot()}] if args["trace"] else None
    while head < len(cells):
        cell = cells[head]
        opcode = cell["opcode"]
        if opcode == HALT:
            stop = "halted"
            break
        if steps >= args["max_steps"]:
            stop = "step_limit"
            break
        next_head = head + 1
        if opcode == MEASURE:
            projected = project(coefficients, cell["target"], cell["outcome"])
            if not any(any(row) for row in projected):
                stop = "guard"
                break
            coefficients = projected
            measurement = cell["outcome"]
        elif opcode == JUMP_IF:
            if measurement is None:
                stop = "guard"
                break
            if measurement == 1:
                next_head = cell["destination"]
        else:
            status, coefficients, k = apply_gate(
                coefficients, k, opcode, cell["target"], WIDTH, phase_guard=cell["phase_guard"]
            )
            if status != CONTINUE:
                stop = "guard" if status == GUARD else "reject"
                break
        head = next_head
        steps += 1
        if trace is not None:
            trace.append({"head": head, "steps": steps, **snapshot()})
    else:
        stop = "boundary"

    result = {"head": head, "steps": steps, "stop": stop, "final": snapshot()}
    if trace is not None:
        result["trace"] = trace
    return result
