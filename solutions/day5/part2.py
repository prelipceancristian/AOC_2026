from solutions.common.load_lines import load_lines
from solutions.day5.part1 import Button, map_to_button


def main():
    line = load_lines(5)[0]
    raw_instructions = line.split(' ')
    buttons: list[Button] = [map_to_button(raw_instruction) for raw_instruction in raw_instructions]
    outputs: set[int] = set()
    queue: set[int] = {0}
    while len(queue) != 0:
        starting_point = queue.pop()
        for button in buttons:
            output = button.press(starting_point)
            if output >= 10000:
                continue
            if output not in outputs:
                outputs.add(output)
                queue.add(output)
    print(sum(outputs))
