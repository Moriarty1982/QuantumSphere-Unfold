`timescale 1ns/1ps
// Fixed-capacity controller for qstep2 gates, projections and conditional jumps.
module qtape_core (
    input wire clk,
    input wire rst,
    // Write every cell below length while busy is low before starting a run.
    input wire write_en,
    input wire [5:0] write_addr,
    input wire [13:0] write_data,  // {operand[6:0], phase_guard_en, target, opcode[4:0]}
    input wire start,             // One-clock pulse while busy is low.
    input wire [6:0] length,      // 0..64 loaded cells.
    input wire [6:0] max_steps,   // 0..64 committed instructions.
    output wire busy,
    output wire done,             // Held until the next start or reset.
    output reg [2:0] stop,
    output reg [6:0] head,        // Index of the unexecuted cell at stop.
    output reg [6:0] steps,       // Number of committed instructions.
    output wire [255:0] coeffs,
    output wire [7:0] k,
    output reg measurement_valid,
    output reg measurement
);
    localparam [2:0] RUNNING = 0, HALTED = 1, BOUNDARY = 2,
                     STEP_LIMIT = 3, GUARD = 4, REJECT = 5;
    localparam [1:0] IDLE = 0, FETCH = 1, COMMIT = 2;
    localparam [1:0] CORE_GUARD = 1, CORE_REJECT = 2;
    localparam [4:0] OP_HALT = 15, OP_MEASURE = 16, OP_JUMP_IF = 17;
    localparam [6:0] CAPACITY = 64;

    reg [13:0] tape [0:63];
    reg [1:0] control;
    reg [6:0] tape_length, budget;
    wire [13:0] instruction = tape[head[5:0]];
    wire [4:0] opcode = instruction[4:0];
    wire target = instruction[5];
    wire phase_guard = instruction[6];
    wire [6:0] operand = instruction[13:7];
    wire [1:0] core_status;
    wire beginning = start && !busy;
    wire invalid_control = opcode > OP_JUMP_IF
        || (opcode == OP_MEASURE && (phase_guard || operand > 1))
        || (opcode == OP_JUMP_IF && (target || phase_guard || operand > CAPACITY));
    wire issue = control == FETCH && head < tape_length
                 && opcode != OP_HALT && steps < budget
                 && opcode != OP_JUMP_IF && !invalid_control;

    assign busy = control != IDLE;
    assign done = !busy && stop != RUNNING;

    qstep2_projected #(.W(16)) datapath (
        .clk(clk), .rst(rst), .load(beginning), .op_valid(issue),
        .opcode(opcode[3:0]), .target(target), .phase_guard_en(phase_guard),
        .project(opcode == OP_MEASURE), .project_outcome(operand[0]),
        .coeffs(coeffs), .k(k), .status(core_status), .gates_done()
    );

    always @(posedge clk)
        if (!rst && !busy && write_en)
            tape[write_addr] <= write_data;

    always @(posedge clk) begin
        if (rst) begin
            control <= IDLE;
            stop <= RUNNING;
            head <= 0;
            steps <= 0;
            tape_length <= 0;
            budget <= 0;
            measurement_valid <= 0;
            measurement <= 0;
        end else if (beginning) begin
            head <= 0;
            steps <= 0;
            tape_length <= length;
            budget <= max_steps;
            measurement_valid <= 0;
            measurement <= 0;
            if (length > CAPACITY || max_steps > CAPACITY) begin
                stop <= REJECT;
            end else begin
                stop <= RUNNING;
                control <= FETCH;
            end
        end else if (control == FETCH) begin
            // Stop checks precede decoding and committing the next instruction.
            if (head >= tape_length || opcode == OP_HALT || steps >= budget) begin
                if (head >= tape_length)
                    stop <= BOUNDARY;
                else if (opcode == OP_HALT)
                    stop <= HALTED;
                else
                    stop <= STEP_LIMIT;
                control <= IDLE;
            end else if (invalid_control) begin
                stop <= REJECT;
                control <= IDLE;
            end else if (opcode == OP_JUMP_IF) begin
                if (!measurement_valid) begin
                    stop <= GUARD;
                    control <= IDLE;
                end else begin
                    head <= measurement ? operand : head + 1'b1;
                    steps <= steps + 1'b1;
                end
            end else begin
                control <= COMMIT;
            end
        end else if (control == COMMIT) begin
            // The datapath updates its status on the preceding issue edge.
            if (core_status == CORE_GUARD || core_status == CORE_REJECT) begin
                stop <= core_status == CORE_GUARD ? GUARD : REJECT;
                control <= IDLE;
            end else begin
                if (opcode == OP_MEASURE) begin
                    measurement_valid <= 1'b1;
                    measurement <= operand[0];
                end
                head <= head + 1'b1;
                steps <= steps + 1'b1;
                control <= FETCH;
            end
        end
    end
endmodule
