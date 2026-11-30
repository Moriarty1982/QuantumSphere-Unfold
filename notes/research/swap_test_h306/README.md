# H306: Hypothese gegen Messung mit einem Prüf-Qubit (SWAP-Test, Paritätsvergleich)

Erkundung vom 30.11.2026 (nicht blind), angeregt von Marcs Idee eines „XOR-Qubits“.

| Datei | Inhalt |
|---|---|
| `Vorab_H306_SWAP_Test.md` | Vorab-Notiz (Commit f4c7d05) |
| `k530_swap_test.py`, `k530_out.txt` | Qiskit: Schaltungen, PMNS-Zeilen Register v5.7.0 gegen JUNO/NuFIT, diskrete Bits |
| `k530b_gegenprobe.wl`, `k530b_out.txt` | Wolfram: Identitäten exakt, Überlappungen mit 30 Stellen |
| `Ergebnis_H306_SWAP_Test.md` | Ergebnis |

```sh
pip install "qiskit>=2,<3"
python notes/research/swap_test_h306/k530_swap_test.py > notes/research/swap_test_h306/k530_out.txt
```
