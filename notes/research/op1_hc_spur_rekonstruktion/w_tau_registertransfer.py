"""Re-evaluate the project's k525 rows with only the frame offset changed."""
from math import sqrt
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]
                       / "abhaengigkeiten_modellgroessen_k525"))
from k525_modell import INPUTS, rows


def evaluate(gamma):
    inputs = {key: entry[0] for key, entry in INPUTS.items()}
    inputs["beta"] = sqrt((gamma - 1) / (gamma + 1))
    return rows(inputs)


if __name__ == "__main__":
    baseline = evaluate(1.8646997646093726)
    fitted = evaluate(1.864119526555581)
    print("Zeile | Register | W–Tau-Fit | Differenz")
    for label, base in baseline.items():
        value = fitted[label]
        print(f"{label} | {base:.12g} | {value:.12g} | {value - base:+.12g}")
