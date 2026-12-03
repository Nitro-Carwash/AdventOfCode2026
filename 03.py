def load_input() -> list[str]:
    with open('in03', 'r') as f:
        return [l.strip() for l in f.readlines()]


def solve(grid: list[str], axis_aligned: bool) -> int:
    square_count = 0
    trees = {(c, r) for r, row in enumerate(grid) for c, cell in enumerate(row) if cell == '#'}

    for c0, r0 in trees:
        for c1, r1 in trees:
            dc, dr = c1 - c0, r1 - r0

            if dc <= 0 or dr < 0:
                continue
            if axis_aligned and dr != 0:
                continue

            if (c1 + dr, r1 - dc) in trees and (c0 + dr, r0 - dc) in trees:
                square_count += 1

    return square_count


print(f"Count of axis-aligned squares: {solve(load_input(), True)}")
print(f"Count of all squares: {solve(load_input(), False)}")