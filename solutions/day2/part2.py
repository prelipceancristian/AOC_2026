from solutions.common.load_lines import load_lines


def main():
    line = load_lines(2)[0]

    freq: dict[str, int] = {}
    for ch in line:
        freq[ch] = freq.get(ch, 0) + 1

    initial = 'r'
    total = 0
    while len(freq) != 0:
        options = {k: distance(initial, k) for k in freq.keys()}
        best_key, best_distance = max(options.items(), key=lambda kvp:kvp[1])

        total += best_distance
        initial = best_key
        freq[best_key] -= 1

        if freq[best_key] == 0:
            freq.pop(best_key)

    print(total)


def distance(initial: str, current: str) -> int:
    waypoints = 'roygbv'
    diff = waypoints.index(current) - waypoints.index(initial)
    if diff <= 0:
        diff += len(waypoints)
    return diff
        