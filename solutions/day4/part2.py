from solutions.common.load_lines import load_lines
from solutions.day4.part1 import get_min_instructions


def main():
    lines = [l.strip() for l in load_lines(4, True)]
    line = "".join(lines)
    print(get_min_instructions(line))