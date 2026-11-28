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
Bandlänge und ein Budget von 0 bis 64 Gattern und startet den Lauf einmalig.
Das Befehlswort ist sechs Bit breit und enthält von links nach rechts
`phase_guard`, `target` und `opcode[3:0]`. Die Opcodes 0–8 bezeichnen die
Gatter wie in `qstep2`. Opcode 15 ist `HALT`. Der Controller startet bei
`00` mit 16-Bit-Koeffizienten. Er gibt Kopfposition, Schrittzähler,
Stoppgrund und den exakten Zustand aus.

Am Bandende hält er mit `boundary`. Eine erreichte `HALT`-Zelle hält mit
`halted`, auch bei ausgeschöpftem Budget. Vor jeder weiteren Gatterzelle
greift dann das Budget mit `step_limit`. Eine gesperrte oder ungültige
Gatterzelle hält mit `guard` bzw. `reject` und bleibt unter dem Kopf.

Der lokale MMA-Adapter nimmt dasselbe Programm als QAM-Operator mit
`payload.cells` an. Jede Zelle deklariert `opcode`, `target` und den
booleschen Schalter `phase_guard`. Der MML-Auftrag `RUN_QTAPE` gibt
`program`, `max_steps` und `trace` vor. MMA prüft die Kontext-Guards
und speichert sein Ergebnis mit SHA-512-Kennung in SQLite. Standard ist
`backend: "software"`. Mit `backend: "hdl"` lädt und startet MMA den
Controller in Icarus Verilog. Der Beleg enthält dann die SHA-512-Fingerabdrücke
der HDL-Quellen und des Treibers. Bei `trace: true` liefern beide Backends
den Anfangszustand und den Zustand nach jedem erfolgreich ausgeführten Gatter.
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
HDL and MMA matched exactly in 140 cases: {'halted': 25, 'boundary': 39, 'step_limit': 16, 'guard': 13, 'reject': 47}
Compared 1256 initial and committed states.
Maximum decoded HDL / Qiskit state difference: 9.037e-16
```

Wolfram Language vergleicht zusätzlich die ersten beiden HDL-Ausgaben
mit exakten Gattermatrizen. Die Ausgabe enthält Phasenrichtung, Prüfwert
und Differenz der beiden Amplituden. [Wolfram-Skript](wolfram/qtape_exakt.wl)

```text
{1, 1/(2*Sqrt[2]), {0, 0}}
{-1, -1/2*1/Sqrt[2], {0, 0}}
```
