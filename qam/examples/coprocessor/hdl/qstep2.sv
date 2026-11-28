`timescale 1ns/1ps
// Baustufe 0 des Quanten-Coprozessors: exakte Zustandsvektor-Einheit fuer zwei Qubits.
//
// Jede der vier Amplituden ist ein Element von Z[w]/sqrt(2)^k mit w = exp(i*pi/4):
//   amp[i] = (c[4i] + c[4i+1] w + c[4i+2] w^2 + c[4i+3] w^3) / sqrt(2)^k
// Die Exponentenzahl k ist fuer den ganzen Zustand gemeinsam. Damit sind alle
// Clifford+T-Gatter exakt: T multipliziert mit w (ein Oktantschritt), H addiert und
// subtrahiert Paare und erhoeht k um eins. Es gibt keine Rundung.
//
// Amplitudenindex i: Bit q von i ist Qubit q (Reihenfolge wie Qiskit).
// Ein Gatter pro Takt. Status wie die MMA-Antwort:
//   0 continue  Gatter ausgefuehrt
//   1 guard     Wertebereich, Phasenregel oder Projektionszweig verletzt; Einheit stoppt
//   2 reject    unbekannter Opcode; Zustand bleibt, Einheit stoppt
module qstep2 #(
    parameter integer W = 16
) (
    input wire clk,
    input wire rst,
    // Laden setzt den Zustand auf |00> und den Status auf continue.
    input wire load,
    input wire op_valid,
    input wire [3:0] opcode,
    input wire target,
    output wire [16*W-1:0] coeffs,
    output wire [7:0] k,
    output wire [1:0] status,
    output wire [15:0] gates_done
);
    qstep2_guarded #(.W(W)) core (
        .clk(clk), .rst(rst), .load(load), .op_valid(op_valid), .opcode(opcode),
        .target(target), .phase_guard_en(1'b0), .coeffs(coeffs), .k(k),
        .status(status), .gates_done(gates_done)
    );
endmodule

module qstep2_guarded #(
    parameter integer W = 16
) (
    input wire clk,
    input wire rst,
    input wire load,
    input wire op_valid,
    input wire [3:0] opcode,
    input wire target,
    input wire phase_guard_en,
    output wire [16*W-1:0] coeffs,
    output wire [7:0] k,
    output wire [1:0] status,
    output wire [15:0] gates_done
);
    qstep2_projected #(.W(W)) core (
        .clk(clk), .rst(rst), .load(load), .op_valid(op_valid), .opcode(opcode),
        .target(target), .phase_guard_en(phase_guard_en), .project(1'b0), .project_outcome(1'b0),
        .coeffs(coeffs), .k(k), .status(status), .gates_done(gates_done)
    );
endmodule

module qstep2_projected #(
    parameter integer W = 16
) (
    input wire clk,
    input wire rst,
    input wire load,
    input wire op_valid,
    input wire [3:0] opcode,
    input wire target,
    input wire phase_guard_en,
    // Project onto the specified computational-basis outcome, retaining the branch norm.
    input wire project,
    input wire project_outcome,
    output reg [16*W-1:0] coeffs,
    output reg [7:0] k,
    output reg [1:0] status,
    output reg [15:0] gates_done
);
    localparam [3:0] OP_NOP = 0, OP_X = 1, OP_Z = 2, OP_S = 3, OP_SDG = 4,
                     OP_T = 5, OP_TDG = 6, OP_H = 7, OP_CX = 8;
    localparam [1:0] CONTINUE = 0, GUARD = 1, REJECT = 2;
    localparam integer TW = W + 2;  // Arbeitsbreite mit Reserve fuer Summen
    localparam signed [TW-1:0] MAXV = (1 <<< (W - 1)) - 1;
    localparam signed [TW-1:0] MINV = -(1 <<< (W - 1));
    localparam integer PHASE_SUM_W = 2*W + 3;
    localparam integer PHASE_SQUARE_W = 2*PHASE_SUM_W + 1;

    reg signed [TW-1:0] t [0:15];
    reg signed [TW-1:0] u;
    reg signed [TW-1:0] v;
    reg [8:0] kn;
    reg bad, ovf, all_even, nonzero;
    integer m, i, j, p, rot, b;

    // Spinorzelle: q1 = 0 und Im(conj(alpha)*beta) > 0, mit alpha=amp[0], beta=amp[1].
    function automatic positive_spinor_phase(input [16*W-1:0] state);
        reg signed [W-1:0] a [0:3], c [0:3];
        reg signed [PHASE_SUM_W-1:0] axis, diagonal;
        reg signed [PHASE_SQUARE_W-1:0] twice_axis_squared, diagonal_squared;
        integer digit;
        begin
            for (digit = 0; digit < 4; digit = digit + 1) begin
                a[digit] = state[digit*W +: W];
                c[digit] = state[(digit+4)*W +: W];
            end
            axis = a[0]*c[2] - a[2]*c[0] + a[1]*c[3] - a[3]*c[1];
            diagonal = a[0]*c[1] - a[1]*c[0] + a[1]*c[2] - a[2]*c[1]
                     + a[2]*c[3] - a[3]*c[2] + a[0]*c[3] - a[3]*c[0];

            // Der gemeinsame Nenner ist positiv. Bei entgegengesetzten
            // Vorzeichen entscheidet der exakte Vergleich von 2*axis^2 und diagonal^2.
            twice_axis_squared = (axis * axis) <<< 1;
            diagonal_squared = diagonal * diagonal;
            if (state[16*W-1:8*W] != 0)
                positive_spinor_phase = 1'b0;
            else if (axis >= 0 && diagonal >= 0)
                positive_spinor_phase = axis > 0 || diagonal > 0;
            else if (axis > 0)
                positive_spinor_phase = twice_axis_squared > diagonal_squared;
            else
                positive_spinor_phase = diagonal > 0 && diagonal_squared > twice_axis_squared;
        end
    endfunction

    // Multipliziert Amplitude a mit w^rot durch eine signierte Permutation (w^4 = -1).
    task phase(input integer a, input integer rot_in);
        reg signed [TW-1:0] c0, c1, c2, c3;
        reg [4*TW-1:0] rotated;
        begin
            {c0, c1, c2, c3} = {t[4*a], t[4*a+1], t[4*a+2], t[4*a+3]};
            case (rot_in)
                1: rotated = {-c3, c0, c1, c2};
                2: rotated = {-c2, -c3, c0, c1};
                4: rotated = {-c0, -c1, -c2, -c3};
                6: rotated = {c2, c3, -c0, -c1};
                7: rotated = {c1, c2, c3, -c0};
                default: rotated = {c0, c1, c2, c3};
            endcase
            {t[4*a], t[4*a+1], t[4*a+2], t[4*a+3]} = rotated;
        end
    endtask

    task swap_amp(input integer a, input integer c);
        begin
            for (j = 0; j < 4; j = j + 1) begin
                u = t[4*a+j];
                t[4*a+j] = t[4*c+j];
                t[4*c+j] = u;
            end
        end
    endtask

    always @(posedge clk) begin
        if (rst || load) begin
            coeffs <= {{(16*W-1){1'b0}}, 1'b1};
            k <= 8'd0;
            status <= CONTINUE;
            gates_done <= 16'd0;
        end else if (op_valid && status == CONTINUE) begin
            for (m = 0; m < 16; m = m + 1)
                t[m] = $signed(coeffs[m*W +: W]);
            kn = {1'b0, k};
            bad = 1'b0;
            ovf = 1'b0;
            b = target ? 2 : 1;
            if (project) begin
                for (i = 0; i < 4; i = i + 1)
                    if (((i & b) != 0) != project_outcome)
                        for (j = 0; j < 4; j = j + 1) t[4*i+j] = 0;
            end else case (opcode)
                OP_NOP: ;
                OP_X: for (i = 0; i < 4; i = i + 1) if ((i & b) == 0) swap_amp(i, i | b);
                OP_CX: for (i = 0; i < 4; i = i + 1)
                    // Steuerqubit ist das jeweils andere Qubit.
                    if ((i & b) == 0 && (i & (3 ^ b)) != 0) swap_amp(i, i | b);
                OP_Z, OP_S, OP_SDG, OP_T, OP_TDG: begin
                    case (opcode)
                        OP_Z: rot = 4;
                        OP_S: rot = 2;
                        OP_SDG: rot = 6;
                        OP_T: rot = 1;
                        default: rot = 7;
                    endcase
                    for (i = 0; i < 4; i = i + 1) if ((i & b) != 0) phase(i, rot);
                end
                OP_H: begin
                    for (i = 0; i < 4; i = i + 1) if ((i & b) == 0) begin
                        p = i | b;
                        for (j = 0; j < 4; j = j + 1) begin
                            u = t[4*i+j] + t[4*p+j];
                            v = t[4*i+j] - t[4*p+j];
                            t[4*i+j] = u;
                            t[4*p+j] = v;
                        end
                    end
                    kn = kn + 9'd1;
                end
                default: bad = 1'b1;
            endcase

            // Kuerzen: sind alle Koeffizienten gerade und k >= 2, durch 2 teilen.
            all_even = 1'b1;
            for (m = 0; m < 16; m = m + 1) if (t[m][0]) all_even = 1'b0;
            if (!project && all_even && kn >= 2) begin
                for (m = 0; m < 16; m = m + 1) t[m] = t[m] >>> 1;
                kn = kn - 9'd2;
            end

            nonzero = 1'b0;
            for (m = 0; m < 16; m = m + 1) begin
                if (t[m] > MAXV || t[m] < MINV) ovf = 1'b1;
                if (t[m] != 0) nonzero = 1'b1;
            end
            if (kn > 9'd255) ovf = 1'b1;

            if (bad) status <= REJECT;
            else if (ovf || (project && !nonzero)
                         || (phase_guard_en && !positive_spinor_phase(coeffs))) status <= GUARD;
            else begin
                for (m = 0; m < 16; m = m + 1) coeffs[m*W +: W] <= t[m][W-1:0];
                k <= kn[7:0];
                gates_done <= gates_done + 16'd1;
            end
        end
    end
endmodule
