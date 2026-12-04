from solutions.common.load_lines import load_lines


def main():
    lines = [l.strip() for l in load_lines(4)]
    print(sum([get_min_instructions(line) for line in lines]))


def get_min_instructions(line: str) -> int:
    for size in range(1, len(line) + 1):
        pattern = [ch for ch in line[:size]]
        if is_pattern_valid(pattern, line):
            return len(pattern)
    raise Exception("could not find a minimum length")


def is_pattern_valid(pattern: list[str], line: str) -> bool:
    chunk_index = 0
    while chunk_index < len(line):
        chunk = line[chunk_index: chunk_index + len(pattern)]
        for (i, ch) in enumerate(chunk):
            if ch == '?':
                continue
            if pattern[i] == '?':
                pattern[i] = ch
                continue
            if pattern[i] == ch:
                continue
            # found discrepancy
            return False
        chunk_index += len(pattern)
    return True