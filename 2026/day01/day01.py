from collections import Counter

def part1(puzzle_lines: list) -> int:
    items = Counter(puzzle_lines)

    combined_ids = int(items.most_common(3)[0][0]) * \
                   int(items.most_common(3)[1][0]) * \
                   int(items.most_common(3)[2][0])

    return combined_ids

def part2(puzzle_lines: list) -> int:
    items = Counter(puzzle_lines)

    least_common_items = items.most_common()[:-3-1:-1]


    return int(least_common_items[0][0]) * \
           int(least_common_items[1][0]) * \
           int(least_common_items[2][0])


if __name__ == '__main__':
    with open('input.txt') as file:
        puzzle_lines = file.read().splitlines()
    print(part1(puzzle_lines))
    print(part2(puzzle_lines))
