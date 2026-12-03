from solutions.common.load_lines import load_lines


def main():
    lines = load_lines(3)
    used: set[tuple[tuple[int, int], tuple[int, int]]] = set()
    coords_list = get_tree_coords(lines)
    square_count = 0
    for point_a in coords_list:
        for point_b in coords_list:
            if point_a == point_b:
                continue
            if (point_a, point_b) in used or (point_b, point_a) in used:
                continue
            point_mid = ((point_a[0] + point_b[0]) / 2, (point_a[1] + point_b[1]) / 2)
            # v = ((point_a[0] - point_b[0]) / 2, (point_a[1] - point_b[1]) / 2)
            # v = (a, b) => perp = (-b, a)
            perp = ((point_b[1] - point_a[1]) / 2, (point_a[0] - point_b[0]) / 2)
            point_c = ((point_mid[0] + perp[0]), (point_mid[1] + perp[1]))
            point_d = ((point_mid[0] - perp[0]), (point_mid[1] - perp[1]))
            if point_c in coords_list and point_d in coords_list:
                square_count += 1
                used.add((point_a, point_b))
                used.add((point_c, point_d))
    print(square_count)


def get_tree_coords(lines: list[str]) -> set[tuple[int, int]]:
    points = set()
    for i in range(len(lines)):
        for j in range(len(lines[i])):
            if lines[i][j] == '#':
                points.add((i, j))
    return points

    