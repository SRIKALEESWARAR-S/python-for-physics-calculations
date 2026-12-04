from pathlib import Path
import sys

DEFAULT_INPUT = Path("day4.txt")


def min_instructions(barcode: str) -> int:
    """Return the shortest repeating instruction length that matches `barcode`."""
    length = len(barcode)
    if length == 0:
        return 0

    for period in range(1, length + 1):
        slot_colors: dict[int, str] = {}
        conflicts = False

        for idx, ch in enumerate(barcode):
            if ch == "?":
                continue
            slot = idx % period
            existing = slot_colors.get(slot)
            if existing is None:
                slot_colors[slot] = ch
            elif existing != ch:
                conflicts = True
                break

        if not conflicts:
            return period

    return length


def build_example_pattern(barcode: str, period: int, default_color: str = "r") -> str:
    """Construct one valid instruction string of length `period` for `barcode`."""
    pattern = [default_color] * period
    for idx, ch in enumerate(barcode):
        if ch != "?":
            pattern[idx % period] = ch
    return "".join(pattern)


def giant_barcode_instructions(barcodes: list[str]) -> tuple[int, str, str]:
    """Join all lines into a single barcode and find minimum instructions."""
    giant_barcode = "".join(barcodes)
    min_len = min_instructions(giant_barcode)
    sample_instr = build_example_pattern(giant_barcode, min_len)
    return min_len, giant_barcode, sample_instr


def load_barcodes(file_path: Path) -> list[str]:
    """Load non-empty barcode lines from `file_path`."""
    if not file_path.exists():
        raise FileNotFoundError(f"Input file not found: {file_path}")

    return [
        line.strip()
        for line in file_path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]


def total_required_instructions(barcodes: list[str]) -> tuple[int, list[int]]:
    """Compute per-barcode minimum instructions and their grand total."""
    per_line = [min_instructions(code) for code in barcodes]
    return sum(per_line), per_line


def main() -> None:
    input_path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_INPUT
    barcodes = load_barcodes(input_path)

    total, per_line = total_required_instructions(barcodes)
    giant_min, giant_code, giant_sample = giant_barcode_instructions(barcodes)

    for idx, (code, count) in enumerate(zip(barcodes, per_line), start=1):
        sample_instr = build_example_pattern(code, count)
        print(f"Line {idx}: min={count} (e.g., {sample_instr}) <- {code}")

    print(f"\nTotal required instructions across {len(barcodes)} lines: {total}")
    print(f"Giant barcode length: {len(giant_code)}")
    print(f"Giant barcode min instructions: {giant_min} (e.g., {giant_sample})")


if __name__ == "__main__":
    main()