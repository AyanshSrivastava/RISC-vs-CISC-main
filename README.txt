RISC vs CISC SIMULATOR
======================

HOW TO RUN IN VS CODE
1. Extract this ZIP file.
2. Open the extracted RISC_CISC_Simulator folder in VS Code.
3. Open Terminal > New Terminal.
4. Run:

       python main.py

   If that command does not work on Windows, try:

       py main.py

5. Choose an operation from the menu and enter the requested values.

FILES
-----
main.py        Menu, input handling, and simulator output.
risc.py        Simplified RISC instruction sequence.
cisc.py        Simplified CISC instruction sequence.
performance.py Instruction count, cycle count, and CPI comparison.

IMPORTANT PROJECT NOTE
----------------------
This is a simplified educational simulator, not a cycle-accurate model
of a commercial CPU.

The RISC example uses four simple instructions per operation, each
assigned one cycle in this model.

The CISC example uses one complex instruction per operation, assigned
four cycles in this model. This illustrates why instruction count alone
does not determine performance.

CPI = Total clock cycles / Number of instructions

Both models calculate the same arithmetic result. The cycle assumptions
are deliberately simple and are explained in the program output.
