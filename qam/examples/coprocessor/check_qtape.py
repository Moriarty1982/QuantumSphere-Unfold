"""Compare the bounded RUN_QTAPE MMA adapter and the SystemVerilog tape controller."""

import argparse
from contextlib import closing
import json
from pathlib import Path
import random
from tempfile import TemporaryDirectory

from qam.tools import quantum_tape_hdl, readout_db


ROOT = Path(__file__).resolve().parent
MMA_STOPS = {"guard": "guard", "reject": "reject"}


def cell(opcode, target=0, phase_guard=False):
    return {"opcode": opcode, "target": target, "phase_guard": phase_guard}


def examples(context):
    positive = context["qam"]["objects"]["positive_phase"]["payload"]["cells"]
    negative = context["qam"]["objects"]["negative_phase"]["payload"]["cells"]
    cases = [
        (positive, 3), (negative, 3), ([], 0), ([], 64), ([cell(15)], 0),
        ([cell(7)], 0), ([cell(7)], 1), ([cell(8), cell(15)], 1),
        ([cell(9, phase_guard=True), cell(15)], 2), ([cell(1, phase_guard=True)], 1),
        ([cell(7), cell(5), cell(8, 1), cell(1, phase_guard=True)], 4),
        ([cell(0)] * 64, 64), ([cell(0)] * 63 + [cell(15)], 63), ([cell(0)] * 64, 63),
    ]
    cases.extend((positive[:prefix], 64) for prefix in range(1, len(positive)))
    cases.extend((negative[:prefix], 64) for prefix in range(1, len(negative)))
    rng = random.Random(29)
    for trial in range(120):
        length = rng.randrange(1, 65)
        opcodes = 9 if trial % 3 == 0 else 16
        tape = [cell(rng.randrange(opcodes), rng.randrange(2), bool(rng.randrange(5) == 0))
                for _ in range(length)]
        if trial % 3 == 0:
            tape = [cell(instruction["opcode"], instruction["target"]) for instruction in tape]
        cases.append((tape, rng.randrange(0, 65)))
    return cases


def compare(output, cases, context, check_qiskit=False, *, trace=None):
    if check_qiskit:
        from qam.examples.coprocessor.check import decode, qiskit_state

    if trace is None:
        trace = any(row.startswith("trace ") for row in output.splitlines())
    results = quantum_tape_hdl.parse_output(output, len(cases), trace=trace)
    counts = {stop: 0 for stop in quantum_tape_hdl.STOPS[1:]}
    max_error = 0.0
    with closing(readout_db.connect(":memory:")) as db:
        for index, (observed, (tape, budget)) in enumerate(zip(results, cases, strict=True)):
            context["qam"]["objects"]["comparison"] = {
                "kind": "operator", "payload": {"cells": tape}, "indices": {},
                "guards": [], "source": "RUN_QTAPE HDL comparison",
            }
            request = {
                "id": f"comparison_{index}", "instruction": "RUN_QTAPE", "guards": [],
                "arguments": {"program": "comparison", "max_steps": budget, "trace": trace},
            }
            receipt = readout_db.execute_mml(db, context, request)
            stop = observed["stop"]
            if receipt["result"] != observed or receipt["mma_status"] != MMA_STOPS.get(stop, "continue"):
                raise AssertionError(f"Case {index}: HDL {observed}, MMA {receipt}")
            counts[stop] += 1
            if check_qiskit:
                gates = [(c["opcode"], c["target"]) for c in tape[:observed["steps"]]]
                amplitudes = decode(observed["final"]["k"], observed["final"]["coefficients"])
                error = max(abs(a - b) for a, b in zip(amplitudes, qiskit_state(gates), strict=True))
                if error > 1e-12:
                    raise AssertionError(f"Case {index}: Qiskit state error {error:.3e}")
                max_error = max(max_error, error)
    print(f"HDL and MMA matched exactly in {len(results)} cases: {counts}")
    if trace:
        print(f"Compared {sum(len(result['trace']) for result in results)} initial and committed states.")
    if check_qiskit:
        print(f"Maximum decoded HDL / Qiskit state difference: {max_error:.3e}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    offline = parser.add_mutually_exclusive_group()
    offline.add_argument("--write-stimulus", type=Path)
    offline.add_argument("--hdl-output", type=Path)
    parser.add_argument("--qiskit", action="store_true", help="also compare decoded states to Qiskit")
    args = parser.parse_args()
    context = json.loads((ROOT / "mma_context.json").read_text(encoding="utf-8"))
    cases = examples(context)
    if args.write_stimulus:
        quantum_tape_hdl.write_stimulus(args.write_stimulus, cases)
    elif args.hdl_output:
        compare(args.hdl_output.read_text(encoding="utf-8"), cases, context, args.qiskit)
    else:
        with TemporaryDirectory() as directory:
            stimulus = Path(directory) / "stimulus.txt"
            quantum_tape_hdl.write_stimulus(stimulus, cases)
            output = quantum_tape_hdl.simulate(stimulus, trace=True)
            compare(output, cases, context, args.qiskit, trace=True)


if __name__ == "__main__":
    main()
