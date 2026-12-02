from collections import Counter

waypoints = {'r': 1, 'o': 2, 'y': 3, 'g': 4, 'b': 5, 'v': 6}

def load_input() -> str:
    with open('in02', 'r') as f:
        return f.read().strip()

def solve_a(program: str) -> int:
    total_dist = 0
    cur = 1
    for w in [waypoints[c] for c in program]:
        total_dist += w - cur if w > cur else 6 - cur + w
        cur = w
    return total_dist

def solve_b(program: str) -> int:
    freq = Counter(program)
    return 6 * sum(f[1] for f in freq.items()) - (7 - min(waypoints[w] for w in freq.keys() if w != 'r'))

print(f"Distance traveled given the existing program: {solve_a(load_input())}")
print(f"Max possible distance given the existing waypoints: {solve_b(load_input())}")