from solutions.common.load_lines import load_lines


def main(reverse: bool = True):
    ids = [int(x) for x in load_lines(1)]

    freq: dict[int, int] = {}
    for item_id in ids:
        freq[item_id] = freq.get(item_id, 0) + 1
    
    best = sorted(freq.items(), key=lambda kvp:kvp[1], reverse=reverse)[:3]

    print(best[0][0] * best[1][0] * best[2][0])
