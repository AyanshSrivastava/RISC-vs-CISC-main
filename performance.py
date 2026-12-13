def compare_results(risc_result, cisc_result):
    """Display a simple comparison of the two educational CPU models."""
    print(f"{'Metric':<22}{'RISC':>12}{'CISC':>12}")
    print("-" * 46)
    print(
        f"{'Instructions':<22}"
        f"{risc_result['instructions']:>12}"
        f"{cisc_result['instructions']:>12}"
    )
    print(
        f"{'Clock cycles':<22}"
        f"{risc_result['cycles']:>12}"
        f"{cisc_result['cycles']:>12}"
    )
    print(
        f"{'CPI':<22}"
        f"{risc_result['cpi']:>12.2f}"
        f"{cisc_result['cpi']:>12.2f}"
    )

    if risc_result["result"] == cisc_result["result"]:
        print("\nResult check: PASS — both models produced the same answer.")
    else:
        print("\nResult check: ERROR — the models produced different answers.")

    print(
        "\nNote: These are illustrative cycle assumptions for learning. "
        "Real CPUs have different instruction timings, pipelines, caches, "
        "and hardware designs. Fewer instructions do not automatically "
        "mean lower execution time."
    )
