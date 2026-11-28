# Quanten-Coprozessor, Baustufe 0

Erste Baustufe des [Bauplans](../../../notes/quanten_coprozessor/Bauplan.md): eine exakte Zustandsvektor-Einheit für
zwei Qubits in SystemVerilog. Jede Amplitude ist $(c_0 + c_1\omega + c_2\omega^2 + c_3\omega^3)/\sqrt2^{\,k}$ mit
ganzzahligen $c_j$ und $\omega = e^{i\pi/4}$; $k$ gilt für den ganzen Zustand. Damit rechnet die Einheit alle
Clifford+T-Gatter ohne Rundung. Ein Gatter pro Takt; Status `continue`, `guard` (Überlauf der Wortbreite W) oder
`reject` (unbekannter Opcode) wie bei MMA.

| Datei | Inhalt |
|---|---|
| [`hdl/qstep2.sv`](hdl/qstep2.sv) | die Einheit, Opcodes `NOP X Z S SDG T TDG H CX` |
| [`hdl/qstep2_tb.sv`](hdl/qstep2_tb.sv) | Testbench, liest ein einfaches Befehlsband (`B`, `G op ziel`, `E`) |
| [`check.py`](check.py) | erzeugt Fälle, simuliert mit Icarus Verilog, vergleicht mit exakter Referenz und Qiskit |
| [`check_out.txt`](check_out.txt) | Ausgabe des Laufs mit 2000 Schaltungen, Seed 1 |
| [`wolfram/qstep2_exakt.wl`](wolfram/qstep2_exakt.wl) | exakte Gegenprobe mit Kronecker-Matrizen, [Ausgabe](wolfram/qstep2_exakt_out.txt) |

```sh
python -m qam.examples.coprocessor.check --cases 2000 --seed 1
```

Braucht `iverilog`/`vvp` im Suchpfad und Qiskit 2.x. Ergebnis vom 25.11.2026: 2005 Fälle für W = 16, 4 und 3
bitgenau gleich der Referenz, alle `continue`-Fälle gleich Qiskit (Abweichung ≤ 3·10⁻¹⁵), sechs Fälle exakt gleich
Wolfram. Die Darstellung ist noch nicht kanonisch (Kürzen nur durch 2, nicht durch √2). Keine Synthese, keine
Hardware-Messung.

## Phasen-Guard für eine Spinorzelle

`qstep2_guarded` verwendet denselben Status wie `qstep2`. Wenn `phase_guard_en` beim
Befehl gesetzt ist, wird der aktuelle Zustand als Spinorzelle mit `q1 = 0` gelesen.
Der Befehl braucht dann `Im(conj(alpha) * beta) > 0` für die Amplituden
von `00` und `01`. Zustände außerhalb dieser Kodierung und ein Vorzeichen
kleiner oder gleich null liefern `guard` (Status 1). Ein unbekannter Opcode
liefert weiterhin `reject` (Status 2).

Bei `guard` bleiben Koeffizienten, Exponent und Gatterzähler stehen. Der Status
bleibt bis `load` oder Reset gesetzt, auch wenn `phase_guard_en` wieder deaktiviert
wird. `qstep2` verwendet den Kern mit deaktivierter Phasenprüfung.
Die Regel gehört zum endlichen Spinorzellen-Modell. Ihre Herleitung aus der
Transportlinie des Companion bleibt offen.

```sh
iverilog -g2012 -s qstep2_guarded_tb -o build/qstep2_guarded.vvp \
  qam/examples/coprocessor/hdl/qstep2.sv qam/examples/coprocessor/hdl/qstep2_guarded_tb.sv
vvp -n build/qstep2_guarded.vvp
```

Icarus-Simulation vom 28.11.2026 mit `-Pqstep2_guarded_tb.W=3`, `4` bzw. `16`:

```text
W=3: phase guard, status latch, load and reset passed
W=4: phase guard, status latch, load and reset passed
W=16: phase guard, status latch, load and reset passed
```

Die bestehende Suite mit deaktiviertem Phasen-Guard stimmte erneut in 2005
Fällen je Wortbreite bitgenau mit der Referenz überein. Die maximale
Abweichung zu Qiskit in den `continue`-Fällen betrug $3{,}28\cdot10^{-15}$.

## Quantenbefehlsband und MMA-Beleg

In `qtape_core.sv` lädt der Host bis zu 64 Befehlswörter, übergibt die
Bandlänge und ein Budget von 0 bis 64 Befehlen und startet den Lauf einmalig.
Das 14-Bit-Befehlswort enthält von links nach rechts
`operand[6:0]`, `phase_guard`, `target` und `opcode[4:0]`.
Die Opcodes 0–8 bezeichnen die Gatter wie in `qstep2`. Opcode 15 ist
`HALT`, 16 ist `MEASURE` und 17 ist `JUMP_IF`. Der Controller startet bei
`00` mit 16-Bit-Koeffizienten. Er gibt Kopfposition, Schrittzähler,
Stoppgrund und den exakten Zustand aus.

Am Bandende hält er mit `boundary`. Eine erreichte `HALT`-Zelle hält mit
`halted`, auch bei ausgeschöpftem Budget. Vor jeder weiteren Ausführung
greift dann das Budget mit `step_limit`. Eine gesperrte oder ungültige
Zelle hält mit `guard` bzw. `reject` und bleibt unter dem Kopf.

Der lokale MMA-Adapter nimmt dasselbe Programm als QAM-Operator mit
`payload.cells` an. Jede Zelle deklariert `opcode`, `target` und den
booleschen Schalter `phase_guard`. Messung und Sprung setzen diesen
Schalter auf `false`. Der MML-Auftrag `RUN_QTAPE` gibt
`program`, `max_steps` und `trace` vor. MMA prüft die Kontext-Guards
und speichert sein Ergebnis mit SHA-512-Kennung in SQLite. Standard ist
`backend: "software"`. Mit `backend: "hdl"` lädt und startet MMA den
Controller in Icarus Verilog. Der Beleg enthält dann die SHA-512-Fingerabdrücke
der HDL-Quellen und des Treibers. Bei `trace: true` liefern beide Backends
den Anfangszustand und den Zustand nach jedem erfolgreich ausgeführten Befehl.
[Positives Beispiel](run_qtape_positive_phase.json) ·
[Guard-Beispiel](run_qtape_negative_phase.json) ·
[HDL-Anfrage](run_qtape_hdl.json) · [QAM-Kontext](mma_context.json)

Der HDL-Auftrag benötigt `iverilog` und `vvp`. Unter Windows kann der
Adapter die Werkzeuge über WSL erreichen, auch über die lokalen Starter in
`build/hdl-tools/`. Ein Simulatorfehler meldet einen Ausführungsfehler
mit CLI-Code 2. Der Belegabruf per Hash steht auch ohne Simulator zur
Verfügung. Für eine Wiederholung des HDL-Laufs muss der Simulator erreichbar
sein. [MCP-Werkzeuge](../../../mcp/README.md#hdl-and-mma-comparison-in-codex)

```sh
python -m qam.examples.coprocessor.check_qtape
# Optional mit Qiskit für die dekodierten Amplituden
python -m qam.examples.coprocessor.check_qtape --qiskit
```

Simulationsausgabe vom 28.11.2026:

```text
HDL and MMA matched exactly in 151 cases: {'halted': 29, 'boundary': 40, 'step_limit': 18, 'guard': 16, 'reject': 48}
Compared 1352 initial and committed states.
Maximum decoded HDL / Qiskit state difference: 9.037e-16
```

Wolfram Language vergleicht zusätzlich die ersten beiden HDL-Ausgaben
mit exakten Gattermatrizen. Die Ausgabe enthält Phasenrichtung, Prüfwert
und Differenz der beiden Amplituden. [Wolfram-Skript](wolfram/qtape_exakt.wl)

```text
{1, 1/(2*Sqrt[2]), {0, 0}}
{-1, -1/2*1/Sqrt[2], {0, 0}}
```

### Messung und Sprung

- `MEASURE` projiziert `target` auf den im Feld `outcome` gewählten Wert
  0 oder 1. In diesem Zweig fallen alle Amplituden des anderen Werts weg.
  Der Zustand bleibt unnormiert und seine Koeffizienten bleiben exakt.
  Das Gewichtsverhältnis des neuen zum vorherigen Zustand liefert über
  die quadrierten Normen die Wahrscheinlichkeit des gewählten Ergebnisses.
  Ein Zweig mit Gewicht null erzeugt einen `guard`.
- `JUMP_IF` nutzt das letzte Messergebnis. Bei 1 springt der Kopf auf
  `destination` (nullbasiert, 0 bis 64), bei 0 rückt er um eine Zelle weiter.
  Ohne vorheriges Messergebnis greift ein `guard`. Rücksprünge und
  Schleifen nutzen dasselbe Schrittbudget. `target` ist bei diesem
  Befehl 0.

MMA-Belege für Bänder mit diesen Befehlen enthalten das letzte Messbit als
`measurement` im Endzustand und in der angeforderten Spur. Vor der ersten
Messung steht dort `null`. Die beiden Beispielaufträge untersuchen je
einen ausgewählten Bell-Zweig und nehmen dadurch verschiedene Routen.
[QAM-Kontext](measurement_context.json) · [Zweig 0](run_qtape_measure_0.json) ·
[Zweig 1](run_qtape_measure_1.json) · [Exakte Wolfram-Gegenprobe](wolfram/qtape_measurement_exakt.wl)

```text
{0, 1/2, {0, 0, 1/Sqrt[2], 0}}
{1, 1/2, {0, 0, 0, -(1/Sqrt[2])}}
```

### FPGA-Netzliste simulieren

Yosys bildet den Controller auf Logikzellen der Lattice-ECP5-Familie ab.
Icarus führt anschließend dieselben Befehlsbänder mit den ECP5-Zellmodellen
aus. `YOSYS_DATDIR` zeigt auf das Datenverzeichnis der verwendeten Yosys-
Installation. Die Befehle laufen vom Repository-Stamm aus.

```sh
mkdir -p build
yosys -s qam/examples/coprocessor/hdl/qtape_ecp5.ys
python -m qam.examples.coprocessor.check_qtape --write-stimulus build/qtape-ecp5.txt
iverilog -g2012 -s qtape_tb -I "$YOSYS_DATDIR/ecp5" -o build/qtape-ecp5.vvp \
  "$YOSYS_DATDIR/ecp5/cells_sim.v" build/qtape-ecp5.v \
  qam/examples/coprocessor/hdl/qtape_tb.sv
vvp -n build/qtape-ecp5.vvp +stim=build/qtape-ecp5.txt +trace +control > build/qtape-ecp5-output.txt
python -m qam.examples.coprocessor.check_qtape --hdl-output build/qtape-ecp5-output.txt
```

Im lokalen Lauf mit Yosys 0.9 und Icarus 10.3 brauchte die Zellbibliothek
eine Syntaxanpassung. Vier einfache Assertions im unbenutzten
`TRELLIS_SLICE`-Modell wurden in einer Kopie als gleichwertige
`if`/`$error`-Prüfungen geschrieben. Verwende bei diesem Parserfehler
die erzeugte Kopie als Eingabe für `iverilog`.

```sh
python - "$YOSYS_DATDIR/ecp5/cells_sim.v" <<'PY'
from pathlib import Path
import re
import sys

model = Path(sys.argv[1]).read_text(encoding="utf-8")
model, count = re.subn(
    r"assert\(([ABCD]0==[ABCD]1)\);",
    lambda match: f"if (({match[1]}) !== 1'b1) $error(\"ECP5 slice assertion failed\");",
    model,
)
assert count == 4
Path("build/ecp5-cells-sim-compatible.v").write_text(model, encoding="utf-8")
PY
```

Die Emulation prüft das logische Verhalten nach der Abbildung auf FPGA-Zellen.
Ein bestimmtes Board, Platzierung, Routing und reale Taktgrenzen erfordern
eine anschließende gerätebezogene Prüfung.

Yosys 0.9 meldete für `qtape_core` 22.046 LUT4, 309 Flipflops und 16
verteilte RAM-Zellen. `check` meldete 0 Probleme.

Ausgabe des ECP5-Netzlistenlaufs mit `--qiskit`:

```text
HDL and MMA matched exactly in 151 cases: {'halted': 29, 'boundary': 40, 'step_limit': 18, 'guard': 16, 'reject': 48}
Compared 1352 initial and committed states.
Maximum decoded HDL / Qiskit state difference: 9.037e-16
```
