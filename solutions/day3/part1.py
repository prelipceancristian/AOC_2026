from solutions.common.load_lines import load_lines


def main():
    lines = load_lines(3)
    line_count = len(lines)
    column_count = len(lines[0])
    square_count = 0
    for line_index, line in enumerate(lines):
        for col_index, column in enumerate(line):
            if column != '#':
                continue
            offset = min(line_count - line_index, column_count - col_index)
            for i in range(1, offset):
                if lines[line_index][col_index + i] == '#' and lines[line_index + i][col_index] == '#' and lines[line_index + i][col_index + i] == '#':
                    square_count += 1
    print(square_count)
