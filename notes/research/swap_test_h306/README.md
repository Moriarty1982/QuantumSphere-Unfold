# H306–H308: Hypothese gegen Messung mit einem Prüf-Qubit (SWAP-Test, Paritätsvergleich, χ²-Kodierung, ganzes Register)

Erkundung vom 30.11.2026 (nicht blind), angeregt von Marcs Idee eines „XOR-Qubits“.

| Datei | Inhalt |
|---|---|
| `Vorab_H306_SWAP_Test.md` | Vorab-Notiz (Commit f4c7d05) |
| `k530_swap_test.py`, `k530_out.txt` | Qiskit: Schaltungen, PMNS-Zeilen Register v5.7.0 gegen JUNO/NuFIT, diskrete Bits |
| `k530b_gegenprobe.wl`, `k530b_out.txt` | Wolfram: Identitäten exakt, Überlappungen mit 30 Stellen |
| `Ergebnis_H306_SWAP_Test.md` | Ergebnis H306 |
| `Vorab_H307_Chi2_Kodierung.md` | Vorab-Notiz H307 (Commit 623f0c8) |
| `k531_chi2_kodierung.py`, `k531_out.txt` | Qiskit: Gauß-Pakete in Messfehler-Einheiten, χ² = −4 ln F |
| `k531b_gegenprobe.wl`, `k531b_out.txt` | Wolfram: Überlappung symbolisch, Kovarianz, χ² und p |
| `Ergebnis_H307_Chi2_Kodierung.md` | Ergebnis H307 |
| `Vorab_H308_Register_Chi2.md` | Vorab-Notiz H308 (Commit a74d267) |
| `k532_register_chi2.py`, `k532_out.txt` | ganzes Register im χ²-Prüf-Qubit, Zählpostulat gegen ½ ln 3 (importiert k525_modell.py) |
| `k532b_gegenprobe.wl`, `k532b_out.txt` | Wolfram: χ² aller Varianten, m_W und Ω_m aus β |
| `Ergebnis_H308_Register_Chi2.md` | Ergebnis H308 |

```sh
pip install "qiskit>=2,<3"
python notes/research/swap_test_h306/k530_swap_test.py > notes/research/swap_test_h306/k530_out.txt
```
