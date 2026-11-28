`timescale 1ns/1ps
module qstep2_guarded_tb;
    parameter integer W = 16;
    reg clk = 0, rst = 0, load = 0, op_valid = 0, phase_guard_en = 0, target = 0;
    reg [3:0] opcode = 0;
    wire [16*W-1:0] coeffs;
    wire [7:0] k;
    wire [1:0] status;
    wire [15:0] gates_done;

    qstep2_guarded #(.W(W)) dut (
        .clk(clk), .rst(rst), .load(load), .op_valid(op_valid), .opcode(opcode),
        .target(target), .phase_guard_en(phase_guard_en),
        .coeffs(coeffs), .k(k), .status(status), .gates_done(gates_done)
    );

    always #5 clk = ~clk;

    task issue(input [3:0] op, input tgt);
        begin
            opcode = op;
            target = tgt;
            op_valid = 1;
            @(negedge clk) op_valid = 0;
        end
    endtask

    task initialize(input use_reset);
        begin
            rst = use_reset;
            load = !use_reset;
            @(negedge clk);
            rst = 0;
            load = 0;
            phase_guard_en = 0;
            if ({status, k, gates_done} !== 26'd0 || coeffs !== 1)
                $fatal(1, "Reset or load failed");
        end
    endtask

    task guarded_step(input [3:0] phase_op, input common_phase, input entangle,
                      input [3:0] next_op, input [1:0] expected_status);
        reg [16*W-1:0] saved_coeffs;
        reg [7:0] saved_k;
        reg [15:0] saved_count;
        begin
            initialize(0);
            issue(7, 0);  // H
            issue(phase_op, 0);
            if (common_phase) begin
                issue(1, 1);  // X T X on q1 rotates both components.
                issue(5, 1);
                issue(1, 1);
            end
            if (entangle)
                issue(8, 1);

            saved_coeffs = coeffs;
            saved_k = k;
            saved_count = gates_done;
            phase_guard_en = 1;
            @(negedge clk);
            if (status !== 2'd0)
                $fatal(1, "Idle cycle latched guard");
            issue(next_op, 0);
            if (status !== expected_status)
                $fatal(1, "Unexpected status %0d, expected %0d", status, expected_status);
            if (expected_status == 0) begin
                if (gates_done !== saved_count + 16'd1 ||
                    coeffs !== {saved_coeffs[16*W-1:8*W], saved_coeffs[4*W-1:0],
                                saved_coeffs[8*W-1:4*W]})
                    $fatal(1, "Allowed X failed to update the spinor");
            end else begin
                phase_guard_en = 0;
                issue(1, 0);
                if ({status, k, gates_done, coeffs} !==
                    {expected_status, saved_k, saved_count, saved_coeffs})
                    $fatal(1, "Stopped core changed state or accepted another gate");
            end
        end
    endtask

    initial begin
        @(negedge clk);
        guarded_step(5, 0, 0, 1, 0);  // +45 degrees: continue
        guarded_step(6, 0, 0, 1, 1);  // -45 degrees: guard
        guarded_step(0, 0, 0, 1, 1);  // Zero phase: guard
        guarded_step(5, 1, 0, 1, 0);
        guarded_step(6, 1, 0, 1, 1);
        guarded_step(0, 1, 0, 1, 1);
        guarded_step(5, 0, 1, 1, 1);  // Outside the single-spinor encoding
        guarded_step(6, 0, 0, 9, 2);  // Unknown opcode: reject
        guarded_step(6, 0, 0, 1, 1);
        initialize(1);
        issue(7, 0);
        if (status !== 2'd0 || gates_done !== 16'd1)
            $fatal(1, "Core did not resume after reset");
        $display("W=%0d: phase guard, status latch, load and reset passed", W);
        $finish;
    end
endmodule
