"""Run bounded two-qubit instruction tapes in the Icarus HDL simulator."""

import os
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory

from qam.tools import quantum_tape, receipt_context
from scripts.qsc_audit.tensor_grammar_check import digest_bytes

PROJECT_ROOT = Path(__file__).resolve().parents[2]
HDL = PROJECT_ROOT / "qam" / "examples" / "coprocessor" / "hdl"
HDL_SOURCES = tuple(HDL / name for name in ("qstep2.sv", "qtape_core.sv", "qtape_tb.sv"))
STOPS = ("running", "halted", "boundary", "step_limit", "guard", "reject")


class ExecutionError(RuntimeError):
    """A requested HDL execution could not be completed or decoded."""


def source_hashes():
    sources = (Path(__file__).resolve(), Path(receipt_context.__file__).resolve(), *HDL_SOURCES)
    return {path.relative_to(PROJECT_ROOT).as_posix(): digest_bytes(path.read_bytes())
            for path in sources}


def write_stimulus(path, cases):
    with path.open("w", encoding="ascii", newline="\n") as stream:
        for tape, budget in cases:
            print(f"B {len(tape)} {budget}", file=stream)
            for cell in tape:
                word = cell["opcode"] | cell["target"] << 4 | cell["phase_guard"] << 5
                print(f"G {word}", file=stream)
            print("E", file=stream)


def simulate(stimulus, *, trace=False):
    """Compile only the checked-in controller and run one stimulus file."""
    native = tuple(shutil.which(tool) for tool in ("iverilog", "vvp"))
    wsl = None if all(native) or os.name != "nt" else shutil.which("wsl.exe")
    prefix = [wsl, "--exec"] if wsl else []
    run_command = receipt_context.run_command

    def simulator_path(path):
        if not wsl:
            return str(path)
        translated = run_command([*prefix, "wslpath", "-a", str(path)]).strip()
        if not translated.startswith("/") or "\n" in translated:
            raise ExecutionError(f"Could not translate HDL path for WSL: {path}")
        return translated

    try:
        if wsl:
            launchers = tuple(PROJECT_ROOT / "build" / "hdl-tools" / tool
                              for tool in ("iverilog", "vvp"))
            if all(path.is_file() for path in launchers):
                iverilog, vvp = (simulator_path(path) for path in launchers)
            else:
                iverilog, vvp = "iverilog", "vvp"
        elif all(native):
            iverilog, vvp = native
        else:
            raise ExecutionError("RUN_QTAPE HDL requires Icarus Verilog (iverilog and vvp).")

        with TemporaryDirectory(prefix="qsc-qtape-sim-") as directory:
            executable = simulator_path(Path(directory) / "qtape.vvp")
            run_command([*prefix, iverilog, "-g2012", "-s", "qtape_tb", "-o", executable,
                         *(simulator_path(path) for path in HDL_SOURCES)])
            command = [*prefix, vvp, "-n", executable, f"+stim={simulator_path(stimulus.resolve())}"]
            if trace:
                command.append("+trace")
            return run_command(command)
    except ExecutionError:
        raise
    except (OSError, RuntimeError) as error:
        raise ExecutionError(f"RUN_QTAPE HDL simulator failed: {error}") from error


def parse_state(fields):
    if len(fields) != 23 or fields[:7:2] != ["head", "steps", "k", "c"]:
        raise ValueError("Invalid state layout")
    head, steps, k = map(int, fields[1:6:2])
    coefficients = list(map(int, fields[7:]))
    limit = 1 << (quantum_tape.WIDTH - 1)
    if (not 0 <= head == steps <= quantum_tape.CAPACITY or not 0 <= k <= 255
            or any(not -limit <= coefficient < limit for coefficient in coefficients)):
        raise ValueError("State field out of bounds")
    return {"head": head, "steps": steps, "k": k, "coefficients": coefficients}


def parse_output(output, case_count, *, trace=False):
    results = []
    trace_rows = []
    try:
        for line in output.splitlines():
            fields = line.split()
            if not fields:
                continue
            kind, case = fields[:2]
            if int(case) != len(results) or len(results) >= case_count:
                raise ValueError("Unexpected case number")
            if kind == "trace" and trace:
                state = parse_state(fields[2:])
                if state["steps"] != len(trace_rows):
                    raise ValueError("Missing or duplicate committed step")
                trace_rows.append(state)
                continue
            if kind != "case" or fields[2] != "stop":
                raise ValueError("Unexpected simulator row")
            stop = int(fields[3])
            if not 1 <= stop < len(STOPS):
                raise ValueError("Invalid stop code")
            state = parse_state(fields[4:])
            result = {
                "head": state["head"], "steps": state["steps"], "stop": STOPS[stop],
                "final": {"k": state["k"], "coefficients": state["coefficients"]},
            }
            if trace:
                if len(trace_rows) != state["steps"] + 1 or trace_rows[-1] != state:
                    raise ValueError("Incomplete trace or final state mismatch")
                if trace_rows[0]["k"] != 0 or trace_rows[0]["coefficients"] != [1] + [0] * 15:
                    raise ValueError("Invalid initial trace state")
                result["trace"] = trace_rows
                trace_rows = []
            results.append(result)
        if len(results) != case_count or trace_rows:
            raise ValueError("Incomplete simulator output")
    except (ValueError, IndexError) as error:
        raise ExecutionError(f"RUN_QTAPE HDL returned an invalid response: {error}") from error
    return results


def run(program, args):
    quantum_tape.validate(program, args)
    try:
        with TemporaryDirectory(prefix="qsc-qtape-run-") as directory:
            stimulus = Path(directory) / "stimulus.txt"
            write_stimulus(stimulus, [(program["cells"], args["max_steps"])])
            output = simulate(stimulus, trace=args["trace"])
    except OSError as error:
        raise ExecutionError(f"Could not prepare RUN_QTAPE HDL input: {error}") from error
    return parse_output(output, 1, trace=args["trace"])[0]
