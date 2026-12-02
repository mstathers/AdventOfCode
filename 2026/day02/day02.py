def part1(program: str) -> int:
    cur_pos = "r"
    waypoints = ("r", "o", "y", "g", "b", "v")

    distance_travelled = 0

    for next_pos in program:
        cur_pos_idx = waypoints.index(cur_pos)
        next_pos_idx = waypoints.index(next_pos)

        pos_diff = cur_pos_idx - next_pos_idx

        if pos_diff == 0:
            distance_travelled += len(waypoints)
        elif pos_diff < 0:
            distance_travelled += abs(pos_diff)
        elif pos_diff > 0:
            distance_travelled += len(waypoints) - pos_diff

        cur_pos = next_pos

    return distance_travelled

def part2(program: str) -> int:
    from collections import Counter
    waypoints = ("r", "o", "y", "g", "b", "v")
    distance_travelled = 0

    instructions_followed = 0

    program_counter = Counter(program)

    # because we start at "r", we handle that out of the loop.
    if program_counter["r"] > 0:
            distance_travelled += program_counter["r"] * len(waypoints)
            instructions_followed += program_counter["r"]

    for waypoint in reversed(waypoints):
        # we already did "r", so skip.
        if waypoint == "r":
            continue

        # if we've gone to all the waypoints in the program, stop.
        if instructions_followed == len(program):
            break


        distance_travelled -= 1

        if program_counter[waypoint] > 0:
            distance_travelled += program_counter[waypoint] * len(waypoints)
            instructions_followed += program_counter[waypoint]

    return distance_travelled


if __name__ == '__main__':
    with open('test-input.txt') as file:
        puzzle_lines = file.read().strip()
    print(part1(puzzle_lines))
    print(part2(puzzle_lines))
