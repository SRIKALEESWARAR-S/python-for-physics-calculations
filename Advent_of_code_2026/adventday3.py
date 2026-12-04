from pathlib import Path
import sys

DEFAULT_INPUT = Path("trees.txt")


def load_grid(file_path: Path) -> list[str]:
    """Load non-empty grid rows from a text file."""
    if not file_path.exists():
        raise FileNotFoundError(f"Input file not found: {file_path}")

    lines = [
        line.strip()
        for line in file_path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    if not lines:
        raise ValueError("Grid file is empty.")

    width = len(lines[0])
    if any(len(row) != width for row in lines):
        raise ValueError("Grid rows have inconsistent lengths.")

    return lines


def count_grid_squares(grid: list[str], include_rotated: bool = True) -> int:
    """Count squares whose four corners all contain '#'.

    Set `include_rotated=False` for grid-aligned squares only, or
    `include_rotated=True` to include squares at any rotation.
    """
    height = len(grid)
    width = len(grid[0])

    tree_list = [
        (r, c)
        for r in range(height)
        for c in range(width)
        if grid[r][c] == "#"
    ]
    tree_set = set(tree_list)
    num_trees = len(tree_list)
    squares = 0

    for i in range(num_trees):
        r1, c1 = tree_list[i]
        for j in range(num_trees):
            if i == j:
                continue
            r2, c2 = tree_list[j]
            dr = r2 - r1
            dc = c2 - c1

            if not include_rotated and not (dr == 0 or dc == 0):
                continue

            p1 = (r1, c1)
            p2 = (r2, c2)
            p3 = (r2 - dc, c2 + dr)
            p4 = (r1 - dc, c1 + dr)

            if p3 in tree_set and p4 in tree_set:
                if p1 < p2 and p1 < p3 and p1 < p4:
                    squares += 1

    return squares


def main() -> None:
    input_path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_INPUT
    grid = load_grid(input_path)

    aligned_count = count_grid_squares(grid, include_rotated=False)
    all_rotations_count = count_grid_squares(grid, include_rotated=True)

    print(f"Grid-aligned squares: {aligned_count}")
    print(f"Total squares (including rotated): {all_rotations_count}")


if __name__ == "__main__":
    main()