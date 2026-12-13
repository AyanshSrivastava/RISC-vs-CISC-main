from risc import run_risc
from cisc import run_cisc
from performance import compare_results


def get_number(prompt):
    """Read a valid number from the user."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")


def run_comparison(operation, a, b):
    print("\n" + "=" * 58)
    print(f"                {operation.upper()} COMPARISON")
    print("=" * 58)

    # Both simulators receive exactly the same inputs.
    risc_result = run_risc(operation, a, b)
    cisc_result = run_cisc(operation, a, b)

    print("\nRISC SIMULATOR")
    print("-" * 58)
    print(risc_result["trace"])
    print(f"Final result:       {risc_result['result']}")
    print(f"Instruction count:  {risc_result['instructions']}")
    print(f"Clock cycles:       {risc_result['cycles']}")
    print(f"CPI:                {risc_result['cpi']:.2f}")

    print("\nCISC SIMULATOR")
    print("-" * 58)
    print(cisc_result["trace"])
    print(f"Final result:       {cisc_result['result']}")
    print(f"Instruction count:  {cisc_result['instructions']}")
    print(f"Clock cycles:       {cisc_result['cycles']}")
    print(f"CPI:                {cisc_result['cpi']:.2f}")

    print("\nPERFORMANCE SUMMARY")
    print("-" * 58)
    compare_results(risc_result, cisc_result)


def main():
    while True:
        print("\n========== RISC vs CISC SIMULATOR ==========")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Exit")
        print("============================================")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "5":
            print("Exiting simulator. Thank you!")
            break

        operations = {
            "1": "addition",
            "2": "subtraction",
            "3": "multiplication",
            "4": "division",
        }

        if choice not in operations:
            print("Invalid choice. Please select from 1 to 5.")
            continue

        operation = operations[choice]
        a = get_number("Enter first number (A): ")
        b = get_number("Enter second number (B): ")

        if operation == "division" and b == 0:
            print("Division by zero is not allowed.")
            continue

        run_comparison(operation, a, b)


if __name__ == "__main__":
    main()
