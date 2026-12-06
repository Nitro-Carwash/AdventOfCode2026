import numpy as np
from numpy.typing import NDArray
import math
from collections import defaultdict
from itertools import pairwise

def load_input() -> list[tuple[str,list[str]]]:
    with open('in06', 'r') as f:
        stripped = [(l.strip()) for l in f.readlines()]
        return [(c[:c.index('-')], c[c.index('-')+1:].split(',')) for c in stripped]


def construct_matrix(adjacencies: list[tuple[str,list[str]]]):
    # Create adjacency matrix
    a_matrix: dict[str, set[str]] = defaultdict(set)
    for v, e in adjacencies:
        a_matrix[v].update(e)
        for v2 in e:
            a_matrix[v2].add(v)

    size = int(math.sqrt(len(a_matrix.keys())))
    matrix = [[0 for _ in range(size)] for _ in range(size)]

    # Find the 2 closer corners and the paths to get to them
    start = next(v for v in a_matrix.keys() if len(a_matrix[v]) == 2)
    bfs = [(start, [start])]
    corner_paths = []
    seen = {bfs[0][0]}

    while len(bfs) > 0:
        if len(corner_paths) == 2:
            break

        v, path = bfs.pop(0)
        e = a_matrix[v]
        next_v = [(v2, path + [v2]) for v2 in e if v2 not in seen]
        bfs.extend(next_v)
        corner_paths.extend([c[1] for c in next_v if len(a_matrix[c[0]]) == 2])
        seen.update([v2 for v2, _ in next_v])

    # Construct matrix based on corner's paths (which will be the top row and leftmost column)
    c1, c2 = corner_paths
    seen = set()
    for i in range(size):
        matrix[0][i] = c1[i]
        matrix[i][0] = c2[i]
        seen.update([c1[i], c2[i]])

    for i in range(1, size):
        for j in range(1, size):
            matrix[i][j] = next((c for c in a_matrix[matrix[i - 1][j]].intersection(a_matrix[matrix[i][j - 1]]) if c not in seen), 0)
            seen.add(matrix[i][j])

    return matrix


def solve_a(adjacencies: list[tuple[str,list[str]]]) -> str:
    matrix = construct_matrix(adjacencies)
    return matrix[len(matrix)//2][len(matrix)//2]


def solve_b(matrix, real_id_to_pos: dict[str, tuple[int, int]], goal: str) -> tuple[int, int]:
    m = solve_b_helper(np.array(matrix), real_id_to_pos)

    keys = list(real_id_to_pos.keys())
    gr, gc = np.argwhere(m == goal)[0]
    r0, c0 = np.argwhere(m == keys[0])[0]
    rr, rc = real_id_to_pos[keys[0]]
    return int(gr - r0 + rr), int(gc - c0 + rc)


def solve_b_helper(matrix: NDArray[np.str_], real_id_to_pos: dict[str, tuple[int, int]], rotates: int = 3, flipud: int = 1, fliplr: int = 1) -> NDArray[np.str_]:
    id_to_pos = {k: tuple(np.argwhere(matrix == k)[0].tolist()) for k in real_id_to_pos.keys()}
    matched = all(
        tuple(a - b for a, b in zip(real_id_to_pos[i], real_id_to_pos[j])) ==
        tuple(a - b for a, b in zip(id_to_pos[i], id_to_pos[j]))
        for i, j in pairwise(real_id_to_pos.keys())
    )

    if matched:
        return matrix

    match = None
    if rotates > 0:
        match = solve_b_helper(np.rot90(matrix).copy(), real_id_to_pos, rotates - 1, flipud, fliplr)
    if match is None and flipud > 0:
        match = solve_b_helper(np.flipud(matrix).copy(), real_id_to_pos, rotates, flipud - 1, fliplr)
    if match is None and fliplr > 0:
        match = solve_b_helper(np.fliplr(matrix).copy(), real_id_to_pos, rotates, flipud, fliplr - 1)

    return match


print(solve_a(load_input()))
print(solve_b(construct_matrix(load_input()), {'1': (47, 30), '2': (29, 59), '3': (56, 35)}, '2026'))