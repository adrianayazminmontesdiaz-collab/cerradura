How it works

This project implements a digital lock using Verilog.

The system receives two 4-bit binary numbers:

- The first number is entered through ui_in[3:0].
- The second number is entered through uio_in[3:0].

The system compares both numbers. If both numbers are equal, the lock opens and output uo_out[0] becomes HIGH (1). If the numbers are different, the lock remains closed and the output stays LOW (0).

The output uo_out[0] indicates the state of the digital lock.

How to test

To test the digital lock:

1. Apply a 4-bit binary number to ui_in[3:0].
2. Apply another 4-bit binary number to uio_in[3:0].
3. Wait for the output to update.
4. Check the value of uo_out[0].

Expected results:

- If both numbers are equal, uo_out[0] = 1 (lock open).
- If both numbers are different, uo_out[0] = 0 (lock closed).

Example:

- ui_in = 0101
- uio_in = 0101
- Output = 1

If the inputs are different, the output will be 0.

External hardware

No external hardware is required. The digital lock operates using the inputs and outputs provided by the Tiny Tapeout interface.
