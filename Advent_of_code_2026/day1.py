import ast
import math
import re
from collections import Counter
from pathlib import Path

INPUT_PATH = Path("dayone-1.txt")
TOP_K = 3


def load_numbers(file_path: Path) -> list[int | float]:
    """Load numbers from dayonedata-1.py."""
    if not file_path.exists():
        raise FileNotFoundError(f"Input file not found: {file_path}")

    source = file_path.read_text(encoding="utf-8")

    try:
        tree = ast.parse(source)
        for node in tree.body:
            if isinstance(node, ast.Assign):
                evaluated = ast.literal_eval(node.value)
                if isinstance(evaluated, (list, tuple)) and all(
                    isinstance(x, (int, float)) and not isinstance(x, bool)
                    for x in evaluated
                ):
                    return list(evaluated)
    except (SyntaxError, ValueError):
        pass

    tokens = re.findall(r"-?\d+(?:\.\d+)?", source)
    return [float(t) if "." in t else int(t) for t in tokens]


def find_top_frequent_and_multiply(
    numbers: list[int | float],
    k: int = TOP_K,
) -> tuple[list[tuple[int | float, int]], int | float]:
    """Count occurrences and return the top k most frequent numbers and their product."""
    counts = Counter(numbers)
    top_items = counts.most_common(k)  # [(number, count), ...]

    if len(top_items) < k:
        raise ValueError(f"Only found {len(top_items)} unique number(s), needed {k}.")

    top_numbers = [num for num, _ in top_items]
    product = math.prod(top_numbers)
    return top_items, product


def find_least_frequent_and_multiply(
    numbers: list[int | float],
    k: int = TOP_K,
) -> tuple[list[tuple[int | float, int]], int | float]:
    """Count occurrences and return the k least frequent numbers and their product."""
    counts = Counter(numbers)

    if len(counts) < k:
        raise ValueError(f"Only found {len(counts)} unique number(s), needed {k}.")

    least_items = counts.most_common()[: -k - 1 : -1]  # [(number, count), ...]
    least_numbers = [num for num, _ in least_items]
    product = math.prod(least_numbers)
    return least_items, product


def main() -> None:
    numbers = load_numbers(INPUT_PATH)

    top_items, top_product = find_top_frequent_and_multiply(numbers, TOP_K)
    least_items, least_product = find_least_frequent_and_multiply(numbers, TOP_K)

    print(f"--- Top {TOP_K} Most Common ---")
    for num, freq in top_items:
        print(f"Number: {num} (appears {freq} times)")
    print(f"Top {TOP_K} numbers: {[num for num, _ in top_items]}")
    print(f"Product: {top_product}\n")

    print(f"--- Bottom {TOP_K} Least Common ---")
    for num, freq in least_items:
        print(f"Number: {num} (appears {freq} times)")
    print(f"Least {TOP_K} numbers: {[num for num, _ in least_items]}")
    print(f"Product: {least_product}")


if __name__ == "__main__":
    main()
