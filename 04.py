def load_input() -> list[str]:
    with open('in04', 'r') as f:
        return [l.strip() for l in f.readlines()]

def solve(barcode: str) -> int:
    for i in range(len(barcode)):
        constructable = True
        for j in range(i + 1) :
            cursor = j + i + 1
            seen_static = set()

            while cursor < len(barcode) and constructable:
                if barcode[j] != '?' and barcode[cursor] != barcode[j] and barcode[cursor] != '?':
                    constructable = False
                elif barcode[j] == '?' and barcode[cursor] != '?':
                    seen_static.add(barcode[cursor])
                    if len(seen_static) > 1:
                        constructable = False
                cursor += i + 1

            if not constructable:
                break

        if constructable:
            return i + 1

print(f'Sum of number of instructions for each barcode: {sum([solve(b) for b in load_input()])}')
print(f'Number of instructions as one big barcode: {solve("".join(load_input()))}')