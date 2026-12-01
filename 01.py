import math
from collections import Counter

def load_input() -> list[int]:
    with open('in01', 'r') as f:
        return [int(l.strip()) for l in f.readlines()]

def solve_a(inventory: list[int]) -> int:
    return math.prod([f[0] for f in Counter(inventory).most_common(3)])

def solve_b(inventory: list[int]) -> int:
    return math.prod([f[0] for f in Counter(inventory).most_common()][-3:])

print(f"3 most common IDs: {solve_a(load_input())}")
print(f"3 least common IDs: {solve_b(load_input())}")