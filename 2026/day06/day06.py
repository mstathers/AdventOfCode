from collections import deque
def part1(puzzle_lines: list[str]) -> dict[tuple, str]:
    mesh = {}
    for light_instruction in puzzle_lines:
        light, connection_string = light_instruction.split("-")
        connections = set(connection_string.split(","))


        if light in mesh:
            mesh[light].update(connections)
        else:
            mesh[light] = connections

        for connection in connections:
            if connection not in mesh:
                mesh[connection] = set()
            mesh[connection].add(light)

    # Initialize a dict to use as a grid.
    grid = {}

    # Corners only have two neighbours
    corners = {i: v for i, v in mesh.items() if len(v) == 2}
    # Edges have three neighbours
    edges = {i: v for i, v in mesh.items() if len(v) == 3}
    # Middle bits, have 4 neighbours
    middles = {i: v for i, v in mesh.items() if len(v) == 4}

    # Put the first corner into the grid at 0,0
    first_corner = next(iter(corners))
    grid[(0,0)] = first_corner
    del mesh[first_corner]
    del corners[first_corner]


    # We're going to work around the grid, filling the edges and corners.
    direction = 'e'
    stack = deque([(first_corner, 0, 0)])
    while stack:
        prev_val, row, column = stack.pop()

        # This means we've gone all the way around.
        if len(corners) == 0 and len(edges) == 0:
            break

        corner = False

        try:
            match = [i for i, v in edges.items() if prev_val in v][0]
            del edges[match]

        except IndexError:
            match = [i for i, v in corners.items() if prev_val in v][0]
            corner = True
            del corners[match]


        if direction == 'e':
            grid[(row, column+1)] = match
            stack.append((match, row, column+1))
        elif direction == 's':
            grid[(row-1, column)] = match
            stack.append((match, row-1, column))
        elif direction == 'w':
            grid[(row, column-1)] = match
            stack.append((match, row, column-1))
        elif direction == 'n':
            grid[(row+1, column)] = match
            stack.append((match, row+1, column))


        if corner:
            # If we hit a corner, we have to turn.
            if direction == 'e':
                direction = 'n'
            elif direction == 'n':
                direction = 'w'
            elif direction == 'w':
                direction = 's'
            else:
                return 0



        del mesh[match]


    # Now we will fill all the middle of the grid.
    direction = 'e'
    stack = deque([(1, 1)])
    while stack:
        row, column = stack.pop()

        # We've filled it up
        if len(middles) == 0:
            break

        neighbours = set()
        candidates = [
                (row-1, column),
                (row+1, column),
                (row, column-1),
                (row, column+1),
                ]
        #neighbours = {p for p in candidates if p in grid}
        neighbours = {grid[p] for p in candidates if p in grid}

        # We've filled it
        if len(neighbours) == 4:
            match = [i for i, v in middles.items() if v <= neighbours][0]
            grid[(row, column)] = match
            del middles[match]
            del mesh[match]

            break

        #print(f"neighbours of ({row}, {column}): {neighbours}")
        match = [i for i, v in middles.items() if neighbours <= v][0]

        grid[(row, column)] = match
        del middles[match]
        del mesh[match]


        # Next
        if direction == 'e':
            if (row, column+1) in grid:
                direction = 'n'
                stack.append((row+1, column))
            else:
                stack.append((row, column+1))
        elif direction == 'n':
            if (row+1, column) in grid:
                direction = 'w'
                stack.append((row, column-1))
            else:
                stack.append((row+1, column))
        elif direction == 'w':
            if (row, column-1) in grid:
                direction = 's'
                stack.append((row-1, column))
            else:
                stack.append((row, column-1))
        elif direction == 's':
            if (row-1, column) in grid:
                direction = 'e'
                stack.append((row, column+1))
            else:
                stack.append((row-1, column))





    return grid

def part2(grid: dict[tuple, str]) -> str:
    #print([i for i, v in grid.items() if v == '1'])
    #print([i for i, v in grid.items() if v == '2'])
    #print([i for i, v in grid.items() if v == '3'])
    #print([i for i, v in grid.items() if v == '7'])

    def translate_grid(grid):
        dest_x = 47
        dest_y = 30
        cur_x, cur_y = [i for i, v in grid.items() if v == '1'][0]

        diff_x = dest_x - cur_x
        diff_y = dest_y - cur_y

        #print(dest_x, cur_x, diff_x)
        #print(dest_y, cur_y, diff_y)

        new_grid = {}
        for x, y in grid:
            val = grid[(x,y)]
            new_grid[(x + diff_x, y + diff_y)] = val

        return new_grid


    def light_orientation_checker(grid):
        translated_grid = translate_grid(grid)

        if [i for i, v in translated_grid.items() if v == '1'][0] != (47, 30):
            return False
        if [i for i, v in translated_grid.items() if v == '2'][0] != (29, 59):
            return False
        if [i for i, v in translated_grid.items() if v == '3'][0] != (56, 35):
            return False

        return [i for i, v in translated_grid.items() if v == '2026'][0]

    def rotate_90(grid):
        max_x = max(x[0] for x in grid)
        new_grid = {}
        for x, y in grid:
            val = grid[(x,y)]
            new_grid[(y, max_x - x)] = val
        return new_grid

    def rotate_180(grid):
        max_x = max(x[0] for x in grid)
        max_y = max(x[1] for x in grid)
        new_grid = {}
        for x, y in grid:
            val = grid[(x,y)]
            new_grid[(max_y - y, max_x - x)] = val
        return new_grid

    def rotate_270(grid):
        max_y = max(x[1] for x in grid)
        new_grid = {}
        for x, y in grid:
            val = grid[(x,y)]
            new_grid[(max_y - y, x)] = val
        return new_grid


    ## Normal orientation
    loc = light_orientation_checker(grid)
    if loc:
        return loc

    loc = light_orientation_checker(rotate_90(grid))
    if loc:
        return loc

    loc = light_orientation_checker(rotate_180(grid))
    if loc:
        return loc

    loc = light_orientation_checker(rotate_270(grid))
    if loc:
        return loc


    flipped_grid = {}
    max_x = max(x[0] for x in grid)
    max_y = max(x[1] for x in grid)
    for x, y in grid:
        val = grid[(x,y)]
        flipped_grid[(max_x - x, max_y - y)] = val

    loc = light_orientation_checker(flipped_grid)
    if loc:
        return loc

    loc = light_orientation_checker(rotate_90(flipped_grid))
    if loc:
        return loc

    loc = light_orientation_checker(rotate_180(flipped_grid))
    if loc:
        return loc

    loc = light_orientation_checker(rotate_270(flipped_grid))
    if loc:
        return loc



if __name__ == '__main__':
    with open('input.txt') as file:
        puzzle_lines = file.read().splitlines()
    grid = part1(puzzle_lines)
    max_x = max(x[0] for x in grid)
    max_y = max(x[1] for x in grid)
    print(f"part1: {grid[(max_x//2,max_y//2)]}")
    print(part2(grid))
