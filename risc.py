def calculate(operation, a, b):
    """Perform the requested arithmetic operation."""
    if operation == "addition":
        return a + b
    if operation == "subtraction":
        return a - b
    if operation == "multiplication":
        return a * b
    if operation == "division":
        return a / b
    raise ValueError("Unknown operation")


def run_risc(operation, a, b):
    """
    A simplified educational RISC model.

    Each simple instruction is assigned one clock cycle.
    This is a teaching model, not a benchmark of a real processor.
    """
    trace = []
    registers = {"R1": a, "R2": b, "R3": 0}
    memory = {"A": a, "B": b, "RESULT": 0}

    instructions = [
        f"LOAD R1, A       ; R1 = {a}",
        f"LOAD R2, B       ; R2 = {b}",
        f"{operation.upper()} R3, R1, R2",
        "STORE RESULT, R3",
    ]

    result = calculate(operation, registers["R1"], registers["R2"])
    registers["R3"] = result
    memory["RESULT"] = result
    trace.extend(instructions)

    instruction_count = 4
    cycles = instruction_count  # 1 cycle per simple instruction in this model.
    cpi = cycles / instruction_count if instruction_count else 0

    trace.append(f"\nRegisters: {registers}")
    trace.append(f"Memory:    {memory}")

    return {
        "processor": "RISC",
        "result": result,
        "instructions": instruction_count,
        "cycles": cycles,
        "cpi": cpi,
        "trace": "\n".join(trace),
    }
