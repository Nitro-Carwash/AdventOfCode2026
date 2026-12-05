def load_input() -> list[str]:
    with open('in05', 'r') as f:
        return f.readline().strip().replace('[', '').replace(']', '').split(' ')

def apply_button_press(value: int, button: str):
    if button.startswith('*'):
        v = value * int(button[1:])
    elif button.startswith('/'):
        v = value // int(button[1:])
    elif "->" in button:
        v = int(str(value).replace(button[0], button[-1]))
    elif button == "oct":
        v = int(oct(value)[2:])
    elif button == "bksp":
        v = value // 10
    else:
        v = int(button) if value == 0 else 10 * value + int(button)

    return v if v <= 9999 else value

def solve(buttons: list[str], depth_limit: int) -> int:
    next_values = {(0, 1)}
    seen = set()

    while len(next_values) > 0:
        v, depth = next_values.pop()
        if depth_limit != -1 and depth > depth_limit:
            continue

        for button in buttons:
            v_next = apply_button_press(v, button)
            if v_next not in seen:
                seen.add(v_next)
                next_values.add((v_next, depth + 1))

    return sum(seen)

print(solve(load_input(), 3))
print(solve(load_input(), -1))