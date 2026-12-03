DEBUG=False

def part1(grid: dict[tuple[int, int], str]) -> int:
    total_squares = 0

    x_max = max(grid, key=lambda k: k[0])[0]
    y_max = max(grid, key=lambda k: k[1])[1]

    for x, y in grid:
        if DEBUG: print(x, y, grid[(x, y)])
        if grid[(x, y)] == '#':

            # No point in searching beyond the range of the grid
            max_step_out = min(x_max - x, y_max - y)
            if max_step_out == 0:
                continue

            for i in range(1, max_step_out+1):
                if grid[(x+i, y+i)] != '#':
                    continue
                if grid[(x+i, y)] != '#':
                    continue
                if grid[(x, y+i)] != '#':
                    continue

                total_squares += 1

    return total_squares

def part2(grid: dict[tuple[int, int], str]) -> int:
    total_squares = 0

    x_max = max(grid, key=lambda k: k[0])[0]
    y_max = max(grid, key=lambda k: k[1])[1]

    for x, y in grid:
        #print(x, y, grid[(x, y)])
        if grid[(x, y)] == '#':

            # No point in searching beyond the range of the grid
            max_step_out = min(x_max - x, y_max - y)
            if max_step_out == 0:
                continue

            for i in range(1, x_max+1):
                # rotation
                for r in range(min(i, x_max + 1)):
                    if DEBUG: print(f"({x}, {y}), step: {i}, rotation: {r}")
                    if (x+i-r, y+r) not in grid:
                        continue
                    if grid[(x+i-r, y+r)] != '#':
                        continue
                    else:
                        if DEBUG: print(f"90deg: ({x}, {y}), step: {i}, rotation: {r}: ({x+i-r}, {y+r}): {grid[(x+i-r, y+r)]}")

                    if (x+i-2*r, y+i) not in grid:
                        continue
                    if grid[(x+i-2*r, y+i)] != '#':
                        continue
                    else:
                        if DEBUG: print(f"180deg: ({x}, {y}), step: {i}, rotation: {r}: ({x+i-2*r}, {y+i}): {grid[(x+i-2*r, y+i)]}")

                    if (x-r, y+i-r) not in grid:
                        continue
                    if grid[(x-r, y+i-r)] != '#':
                        continue
                    else:
                        if DEBUG: print(f"270deg: ({x}, {y}), step: {i}, rotation: {r}: ({x-r}, {y+i-r}): {grid[(x-r, y+i-r)]}")

                    total_squares += 1

    return total_squares

if __name__ == '__main__':
    with open('test-input.txt') as file:
        grid = {}
        for y, line in enumerate(file.read().split('\n')):
            for x, val in enumerate(line):
                grid[(x, y)] = val
    print(part1(grid))
    print(part2(grid))
