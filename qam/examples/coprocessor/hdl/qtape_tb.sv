`timescale 1ns/1ps
// +stim=FILE reads B length budget, G encoded_word per cell, then E to run.
// +trace also prints the initial state and each committed step.
// +control adds the last measurement outcome, with 2 denoting no outcome.
module qtape_tb;
    reg clk = 0, rst = 1, write_en = 0, start = 0;
    reg [5:0] write_addr = 0;
    reg [13:0] write_data = 0;
    reg [6:0] length = 0, max_steps = 0;
    wire busy, done;
    wire [2:0] stop;
    wire [6:0] head, steps;
    wire [255:0] coeffs;
    wire [7:0] k;
    wire measurement_valid, measurement;

    qtape_core dut (
        .clk(clk), .rst(rst), .write_en(write_en), .write_addr(write_addr), .write_data(write_data),
        .start(start), .length(length), .max_steps(max_steps), .busy(busy), .done(done),
        .stop(stop), .head(head), .steps(steps), .coeffs(coeffs), .k(k),
        .measurement_valid(measurement_valid), .measurement(measurement)
    );

    always #5 clk = ~clk;

    integer fd, parsed, input_length, input_budget, word, loaded, cases, cycle;
    reg in_case;
    reg trace_enabled, control_enabled;
    reg [6:0] last_steps;
    reg [8*8-1:0] command;
    reg [8*512-1:0] path;

    task print_state;
        integer coeff;
        begin
            $write(" head %0d steps %0d k %0d c", head, steps, k);
            for (coeff = 0; coeff < 16; coeff = coeff + 1)
                $write(" %0d", $signed(coeffs[coeff*16 +: 16]));
            if (control_enabled)
                $write(" m %0d", measurement_valid ? {1'b0, measurement} : 2'd2);
            $write("\n");
        end
    endtask

    task print_trace;
        begin
            $write("trace %0d", cases);
            print_state();
        end
    endtask

    initial begin
        if (!$value$plusargs("stim=%s", path))
            $fatal(1, "Missing +stim");
        fd = $fopen(path, "r");
        if (fd == 0)
            $fatal(1, "Cannot open stimulus");
        cases = 0;
        in_case = 0;
        trace_enabled = $test$plusargs("trace");
        control_enabled = $test$plusargs("control");
        @(negedge clk) rst = 0;
        parsed = $fscanf(fd, "%s", command);
        while (parsed == 1) begin
            case (command)
                "B": begin
                    if (in_case || $fscanf(fd, "%d %d", input_length, input_budget) != 2)
                        $fatal(1, "Invalid case header");
                    if (input_length < 0 || input_length > 64 || input_budget < 0 || input_budget > 64)
                        $fatal(1, "Length and budget must each be in 0..64");
                    length = input_length[6:0];
                    max_steps = input_budget[6:0];
                    loaded = 0;
                    in_case = 1;
                end
                "G": begin
                    if (!in_case || loaded >= input_length || $fscanf(fd, "%d", word) != 1)
                        $fatal(1, "Unexpected or invalid tape cell");
                    if (word < 0 || word > 16383)
                        $fatal(1, "Tape word outside 0..16383");
                    write_addr = loaded[5:0];
                    write_data = word[13:0];
                    write_en = 1;
                    @(negedge clk) write_en = 0;
                    loaded = loaded + 1;
                end
                "E": begin
                    if (!in_case || loaded != input_length)
                        $fatal(1, "Incomplete stimulus tape");
                    start = 1;
                    @(negedge clk) start = 0;
                    last_steps = steps;
                    if (trace_enabled)
                        print_trace();
                    for (cycle = 0; !done && cycle < 132; cycle = cycle + 1) begin
                        @(negedge clk);
                        if (trace_enabled && steps != last_steps) begin
                            print_trace();
                            last_steps = steps;
                        end
                    end
                    if (!done || busy)
                        $fatal(1, "Tape did not stop");
                    $write("case %0d stop %0d", cases, stop);
                    print_state();
                    cases = cases + 1;
                    in_case = 0;
                end
                default: $fatal(1, "Unknown stimulus command %s", command);
            endcase
            parsed = $fscanf(fd, "%s", command);
        end
        if (in_case)
            $fatal(1, "Missing end of stimulus case");
        $fclose(fd);
        $finish(0);
    end
endmodule
