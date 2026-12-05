from math import floor

from solutions.common.load_lines import load_lines


def main():
    line = load_lines(5)[0]
    raw_instructions = line.split(' ')
    buttons: list[Button] = [map_to_button(raw_instruction) for raw_instruction in raw_instructions]
    outputs: set[int] = {0}
    for button1 in buttons:
        for button2 in buttons:
            for button3 in buttons:
                x = 0
                x = button1.press(x)
                x = button2.press(x)
                x = button3.press(x)
                if x not in outputs:
                    outputs.add(x)
    print(sum(outputs))

def map_to_button(raw_instruction: str) -> Button:
    if 'oct' in raw_instruction:
        return OctButton(raw_instruction)
    if 'bksp' in raw_instruction:
        return BackspaceButton(raw_instruction)
    if '->' in raw_instruction:
        return SwapButton(raw_instruction)
    if '/' in raw_instruction:
        return DivButton(raw_instruction)
    if '*' in raw_instruction:
        return MultiplyButton(raw_instruction)
    return AppendButton(raw_instruction)


class Button:
    def __init__(self, raw_instruction: str) -> None:
        self.raw_instruction = raw_instruction

    def is_input_empty(self, input: list[int]) -> bool:
        return len(input) == 0 and input[0] == 0

    def press(self, input: int) -> int:
        return -1

class AppendButton(Button):
    def __init__(self, raw_instruction: str) -> None:
        super().__init__(raw_instruction)
        self.append_value = int(self.raw_instruction.strip('[]'))

    def press(self, input: int):
        return input * 10 + self.append_value

class MultiplyButton(Button):
    def __init__(self, raw_instruction: str) -> None:
        super().__init__(raw_instruction)
        self.append_value = int(self.raw_instruction.strip('[*]'))

    def press(self, input: int):
        return input * self.append_value

class DivButton(Button):
    def __init__(self, raw_instruction: str) -> None:
        super().__init__(raw_instruction)
        self.append_value = int(self.raw_instruction.strip('[/]'))

    def press(self, input: int):
        return floor(input / self.append_value)

class SwapButton(Button):
    def __init__(self, raw_instruction: str) -> None:
        super().__init__(raw_instruction)
        args = self.raw_instruction.strip('[]').split('->')
        self.initial_value = int(args[0])
        self.new_value = int(args[1])
    
    def press(self, input: int):
        if input == 0:
            return 0 if self.initial_value != 0 else self.new_value
        updated: list[int] = []
        while input != 0:
            updated.append(input % 10)
            input = input // 10
        updated = [x if x != self.initial_value else self.new_value for x in updated]
        updated.reverse()

        # dumb
        return int("".join([str(x) for x in updated]))

class OctButton(Button):
    def __init__(self, raw_instruction: str) -> None:
        super().__init__(raw_instruction)

    def press(self, input: int) -> int:
        if input == 0:
            return 0
        updated: list[int] = []
        while input != 0:
            updated.append(input % 8)
            input = input // 8
        updated.reverse()

         # dumb
        return int("".join([str(x) for x in updated]))

class BackspaceButton(Button):
    def __init__(self, raw_instruction: str) -> None:
        super().__init__(raw_instruction)

    def press(self, input: int) -> int:
        return input // 10

        

        





