from risc import calculate


def run_cisc(operation, a, b):
    """
    A simplified educational CISC model.

    A single arithmetic instruction can read both operands, perform the
    operation, and store the result. We assign a configurable illustrative
    cost of 4 cycles to that complex instruction.
    """
    trace = []
    memory = {"A": a, "B": b, "RESULT": 0}

    result = calculate(operation, memory["A"], memory["B"])
    memory["RESULT"] = result
    trace.append(
        f"{operation.upper()} RESULT, A, B"
        "   ; read operands, calculate, and store"
    )

    instruction_count = 1
    cycles = 4  # Illustrative cost of one complex instruction.
    cpi = cycles / instruction_count if instruction_count else 0

    trace.append(f"\nMemory: {memory}")

    return {
        "processor": "CISC",
        "result": result,
        "instructions": instruction_count,
        "cycles": cycles,
        "cpi": cpi,
        "trace": "\n".join(trace),
    }
