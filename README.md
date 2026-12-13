# RISC vs CISC Simulator

A beginner-friendly, menu-driven Python project that demonstrates the basic differences between **RISC (Reduced Instruction Set Computer)** and **CISC (Complex Instruction Set Computer)** architectures.

The program performs arithmetic operations using two simplified processor models, displays the instruction sequences, and compares instruction count, clock cycles, and CPI.

> **Important:** This is an educational simulation. It does not reproduce the internal design or real performance of a commercial processor. The instruction and clock-cycle costs are simplified assumptions chosen to demonstrate the concepts.

---

## 1. Project objectives

This project aims to:

- Understand the basic difference between RISC and CISC.
- Demonstrate how the same task can be represented using different instruction styles.
- Simulate arithmetic operations using simplified RISC and CISC instruction sequences.
- Display registers and memory values where applicable.
- Compare instruction count, clock cycles, and Cycles Per Instruction (CPI).
- Show why fewer instructions do not automatically mean faster execution.

## 2. What are RISC and CISC?

### RISC — Reduced Instruction Set Computer

RISC is a processor design approach that uses a relatively small set of simple instructions.

Typical characteristics:

- Instructions are designed to perform relatively simple operations.
- Complex tasks can be divided into several simple instructions.
- A load/store design is common: data is loaded from memory into registers, processed in registers, and stored back to memory.
- Simple instructions can be designed for efficient execution.

Example: adding values stored in memory locations `A` and `B`, then saving the answer in `RESULT`:

```text
LOAD R1, A
LOAD R2, B
ADD  R3, R1, R2
STORE RESULT, R3
```

Explanation:

1. `LOAD R1, A` loads the value at memory location `A` into register `R1`.
2. `LOAD R2, B` loads the value at memory location `B` into register `R2`.
3. `ADD R3, R1, R2` adds the values in `R1` and `R2`, storing the answer in `R3`.
4. `STORE RESULT, R3` stores the value in `R3` at memory location `RESULT`.

### CISC — Complex Instruction Set Computer

CISC is a processor design approach that provides instructions capable of performing more complex tasks.

Typical characteristics:

- It provides a larger and more varied instruction set.
- Some instructions can combine multiple low-level actions.
- A complex instruction may require more than one clock cycle internally.
- Instructions can reduce the number of instructions needed to express a task.

Simplified example:

```text
ADD RESULT, A, B
```

In this project's educational model, this one instruction represents reading both operands, adding them, and storing the result.

Real CISC processors may use more complicated instruction formats and execution mechanisms. The example above is pseudocode for learning, not the exact assembly syntax of a particular processor.

---

## 3. RISC vs CISC — basic comparison

| Feature | RISC | CISC |
|---|---|---|
| Full form | Reduced Instruction Set Computer | Complex Instruction Set Computer |
| Instruction style | Generally simple | Can include complex instructions |
| Work per instruction | Usually smaller | Can be larger |
| Instructions for a task | May require more | May require fewer |
| Execution cycles | Depends on the processor and instruction | Depends on the processor and instruction |
| Example in this project | Four simple instructions | One combined instruction |

Neither architecture is automatically faster in every situation. Actual performance depends on many factors, including clock frequency, CPI, pipelining, cache behaviour, memory access, and the processor's implementation.

## 4. Project structure

The project contains the following files:

```text
RISC_CISC_Simulator/
│
├── main.py
├── risc.py
├── cisc.py
├── performance.py
└── README.md
```

### `main.py` — Main program

This is the file you run.

It is responsible for:

- Displaying the menu.
- Taking input from the user.
- Checking that numeric inputs are valid.
- Preventing division by zero.
- Calling the RISC and CISC simulation functions.
- Displaying the instruction traces and performance results.

### `risc.py` — RISC simulator

This file contains the simplified RISC model.

It:

- Represents values using registers such as `R1`, `R2`, and `R3`.
- Represents memory using locations such as `A`, `B`, and `RESULT`.
- Displays a sequence of four simple instructions for each arithmetic operation.
- Calculates the result and returns the instruction count, clock cycles, and CPI.

### `cisc.py` — CISC simulator

This file contains the simplified CISC model.

It:

- Represents values in memory.
- Uses one combined arithmetic instruction for each operation.
- Calculates the result and returns the instruction count, clock cycles, and CPI.

### `performance.py` — Performance comparison

This file:

- Displays RISC and CISC metrics side by side.
- Checks whether both models produced the same mathematical result.
- Explains the simplified timing assumptions.

---

## 5. Menu options

When the program starts, it displays this menu:

```text
========== RISC vs CISC SIMULATOR ==========
1. Addition
2. Subtraction
3. Multiplication
4. Division
5. Exit
============================================
```

### Option 1 — Addition

Takes two numbers and adds them using both processor models.

### Option 2 — Subtraction

Takes two numbers and subtracts the second number from the first.

### Option 3 — Multiplication

Multiplies the two entered numbers.

### Option 4 — Division

Divides the first number by the second. Division by zero is rejected.

### Option 5 — Exit

Terminates the program.

---

## 6. Important computer architecture concepts used

### Registers

Registers are small, high-speed storage locations inside the CPU.

The RISC model uses:

- `R1` — stores the first input.
- `R2` — stores the second input.
- `R3` — stores the arithmetic result.

### Memory

Memory locations store data.

In this project:

- `A` stores the first input.
- `B` stores the second input.
- `RESULT` stores the final answer.

### Instruction count

Instruction count is the total number of instructions executed for a task.

For one operation in this model:

- RISC executes 4 instructions.
- CISC executes 1 instruction.

### Clock cycles

A clock cycle is one basic timing interval of the processor's clock.

An instruction may take one or more clock cycles to execute. The number depends on the processor and the instruction.

For this simulation, the assumptions are:

| Model | Instructions per operation | Assumed cycles |
|---|---:|---:|
| RISC | 4 simple instructions | 1 cycle per instruction = 4 cycles |
| CISC | 1 complex instruction | 4 cycles per instruction = 4 cycles |

These assumptions intentionally give both models the same total cycle count for one operation. This makes it possible to demonstrate that a lower instruction count does not necessarily mean fewer clock cycles.

### CPI — Cycles Per Instruction

CPI tells us the average number of clock cycles required per instruction.

Formula:

```text
CPI = Total clock cycles / Instruction count
```

For one operation in this project:

**RISC:**

```text
Instruction count = 4
Clock cycles      = 4
CPI               = 4 / 4 = 1
```

**CISC:**

```text
Instruction count = 1
Clock cycles      = 4
CPI               = 4 / 1 = 4
```

The CISC model has fewer instructions, but its average cycles per instruction are higher in this example.

### Execution time

A commonly used simplified CPU execution-time relationship is:

```text
CPU Execution Time = Instruction Count × CPI × Clock Cycle Time
```

This project reports instruction count, cycles, and CPI. It does not measure actual wall-clock execution time or simulate a real CPU clock frequency.

---

## 7. How the program works

The overall flow is:

1. The user starts `main.py`.
2. The menu is displayed.
3. The user chooses an operation.
4. The program asks for the input values.
5. The same values are passed to both simulator functions.
6. The RISC simulator generates its instruction trace and metrics.
7. The CISC simulator generates its instruction trace and metrics.
8. The program displays both results.
9. The performance module compares their metrics.
10. The menu appears again until the user chooses Exit.

The two models use the same arithmetic calculation so that the final answers can be compared fairly. Their instruction styles and timing assumptions are different.

---

## 8. How to install and run

### Requirements

- A computer with Python 3 installed.
- Visual Studio Code.
- Python extension for VS Code (recommended).

No external Python libraries are required.

### Steps

1. Download and extract the project ZIP file.
2. Open Visual Studio Code.
3. Select **File → Open Folder**.
4. Select the extracted `RISC_CISC_Simulator` folder.
5. Open **Terminal → New Terminal**.
6. Run:

```bash
python main.py
```

If `python` is not recognised on Windows, try:

```bash
py main.py
```

---

## 9. Sample demonstration

Suppose the user chooses addition and enters:

```text
A = 10
B = 20
```

The simplified RISC trace is:

```text
LOAD R1, A
LOAD R2, B
ADD R3, R1, R2
STORE RESULT, R3
```

The simplified CISC trace is:

```text
ADD RESULT, A, B
```

Both produce:

```text
Final result = 30
```

Expected metrics for one operation under the project's assumptions:

| Metric | RISC | CISC |
|---|---:|---:|
| Instruction count | 4 | 1 |
| Clock cycles | 4 | 4 |
| CPI | 1 | 4 |

This is the central observation of the project: **CISC uses fewer instructions in this example, but it does not use fewer total clock cycles under the selected assumptions.**

---

## 10. Limitations and scope

This project is intentionally small and designed for an introductory Computer Organization and Architecture demonstration.

- It is not a complete CPU emulator.
- It does not implement real machine-code instruction encoding.
- It does not model instruction pipelining, cache memory, hazards, branch prediction, or interrupts.
- Its RISC and CISC instruction sequences are illustrative pseudocode.
- Its clock-cycle values are assumptions, not measurements from real processors.
- It does not prove that one architecture is always faster than the other.

A more realistic simulator would need processor-specific instruction definitions and timing, plus a model of memory and execution hardware.

---

## 11. Possible viva questions

**Q1. What is RISC?**  
RISC stands for Reduced Instruction Set Computer. It uses a relatively small set of simple instructions.

**Q2. What is CISC?**  
CISC stands for Complex Instruction Set Computer. It provides instructions that can perform more complex operations.

**Q3. Why does RISC use more instructions in this example?**  
Because the task is divided into separate load, arithmetic, and store instructions.

**Q4. Why does CISC use fewer instructions in this example?**  
Because one combined instruction represents multiple actions.

**Q5. Does fewer instruction count mean faster execution?**  
No. Execution time also depends on CPI and clock cycle time, along with other processor factors.

**Q6. What is CPI?**  
CPI is the average number of clock cycles required per instruction.

**Q7. What is a register?**  
A register is a small, high-speed storage location inside the CPU.

**Q8. What is the purpose of `main.py`?**  
It handles the menu, user input, and calls the RISC and CISC simulators.

**Q9. Why do both models receive the same inputs?**  
To compare their instruction behaviour while ensuring that both perform the same task.

**Q10. Is this a real processor benchmark?**  
No. It is an educational simulation with simplified instruction sequences and assumed cycle costs.

---

## 12. Conclusion

The RISC vs CISC Simulator demonstrates two different ways of representing the same arithmetic task. The RISC model uses multiple simple instructions, while the CISC model uses fewer, more complex instructions. By comparing instruction count, clock cycles, and CPI, the project illustrates why instruction count alone is not enough to determine processor performance.

The project provides a simple practical introduction to instruction sets, registers, memory, and CPU performance metrics using Python.
