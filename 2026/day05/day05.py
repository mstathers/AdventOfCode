from itertools import product

def apply_button(start_value: int, button: str, part2=False) -> int:
    """
    With part2, we need to limit the output to no more than 4 digits, so we use
    an optional flag for this.
    """
    button = button.strip('[]')

    if button == 'bksp':
        if start_value < 10:
            return 0
        return int(str(start_value)[:-1])
    if button == 'oct':
        end_value = int(f"{start_value:o}")
        if part2:
            if end_value < 10000:
                return end_value
            return start_value
        return end_value
    if "->" in button:
        from_num = str(button)[0]
        to_num = str(button)[-1]
        return int(str(start_value).replace(from_num,to_num))
    if "/" in button:
        divisor = int(str(button)[-1])
        return start_value // divisor
    if "*" in button:
        multiplier = int(str(button)[-1])
        end_value = start_value * multiplier
        if part2:
            if end_value < 10000:
                return end_value
            return start_value
        return end_value


    if start_value != 0:
        end_value = int(str(start_value)+button)
        if part2:
            if end_value < 10000:
                return end_value
            return start_value
        return end_value


    # if we started with 0
    return int(button)

def part1(buttons: list) -> int:
    result_numbers = set()
    memoize = {}

    # becuase we want product with length of 0, up to 3 items
    all_possible_combinations = [x for i in range(0, 4) for x in product(buttons, repeat=i)]
    for button_combo in all_possible_combinations:
        if len(button_combo) == 0:
            value = 0
        elif button_combo[:-1] in memoize:
            start_value = memoize[button_combo[:-1]]
            value = apply_button(start_value, button_combo[-1])
            memoize[button_combo] = value
        else:
            value = apply_button(0, button_combo[0])
            memoize[button_combo] = value

        result_numbers.add(value)

    return sum(result_numbers)

def part2(buttons: list) -> int:
    """
    DFS madness
    """
    from collections import deque
    stack = deque([(0, '0')])
    result_numbers = set()

    while stack:
        value, button = stack.pop()
        result = apply_button(value, button, True)

        if result not in result_numbers:
            result_numbers.add(result)
            for button in buttons:
                stack.append((result, button))

    return sum(result_numbers)

if __name__ == '__main__':
    with open('input.txt') as file:
        puzzle_lines = file.read().strip().split(" ")
    print(part1(puzzle_lines))
    print(part2(puzzle_lines))
