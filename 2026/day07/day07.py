def part1(puzzle_lines: list[str]) -> tuple[int, int]:
    nodes = {}
    between_nodes = {}

    # Parse input
    for puzzle_line in puzzle_lines:
        point, instr = puzzle_line.split(" is ")

        # If the input give us coordinates, we might as well store them
        # processed as a tuple immediately.
        # 'A is at 10606,13707'
        if "at" in instr:
            x, y = instr.removeprefix("at ").split(",")
            nodes[point] = (int(x),int(y))
            continue

        if point not in nodes:
            nodes[point] = instr

        if "between" in instr:
            between_nodes[point] = instr

    def get_location(target: str, prev=None) -> tuple:
        """
        Part2

        Turns out it looks like we need a system of linear equations. We get to
        the point where we need A to solve B, and B to solve C, and C to solve
        A. Perhaps:
        https://docs.sympy.org/latest/modules/solvers/solveset.html#sympy.solvers.solveset.linsolve

        The following is what I put together up until the realization about
        what is actually required.

        Was using this sample input:

        A is at 0,0
        D is at 2,0
        A is between B and C
        D is between B and X
        C is between D and X
        SHOVEL is at 9999,9999

        """
        if target not in nodes:
            possibly_related_nodes = [node for node in between_nodes if target in between_nodes[node]]
            print(f"target {target}, possibly_related_nodes {possibly_related_nodes}")
            for possibly_related_node in possibly_related_nodes:
                origin_a, origin_b = between_nodes[possibly_related_node].removeprefix("between ").split(" and ")
                print(f"target {target}, possibly_related_node {possibly_related_node}, origin_a {origin_a}, origin_b {origin_b}")

                # avoid infinite loop
                if prev:
                    print(f"prev {prev}")
                    if (possibly_related_node, origin_a, origin_b) in prev:
                        print(f"been here before, prev: {prev}")
                        continue
                else:
                    prev = set()

                # Because we use "in" above, X could match XXX. This checks.
                if target != origin_a and target != origin_b:
                    continue


                if target == origin_a:
                    alt_origin = origin_b
                else:
                    alt_origin = origin_a
                print(f"target {target}, {possibly_related_node} -> {alt_origin}")

                first_x, first_y = get_location(possibly_related_node, prev.add((possibly_related_node, origin_a, origin_b)))
                second_x, second_y = get_location(alt_origin , prev.add((possibly_related_node, origin_a, origin_b)))
                diff_x = first_x - second_x
                diff_y = first_y - second_y

                print(f"target {target}: {possibly_related_node} {first_x, first_y}, {alt_origin} {second_x, second_y}")
                nodes[target] = (second_x + diff_x, second_y + diff_y)
                return nodes[target]


            raise

        """
        END PART 2
        """


        if type(nodes[target]) is tuple:
            return nodes[target]

        # '-91,+60 from D'
        if 'from' in nodes[target]:
            instr, origin = nodes[target].split(' from ')
            instr_x, instr_y = map(int, instr.split(','))
#            print(instr_x, instr_y, origin)

            origin_x, origin_y = get_location(origin)

            nodes[target] = (origin_x + instr_x, origin_y + instr_y)
            return nodes[target]

        # 'between E and B'
        if 'between' in nodes[target]:
            origin_a, origin_b = nodes[target].removeprefix("between ").split(" and ")
#            print(origin_a, origin_b)

            origin_a_x, origin_a_y = get_location(origin_a)
            origin_b_x, origin_b_y = get_location(origin_b)

            nodes[target] = ((origin_a_x + origin_b_x)//2, (origin_a_y + origin_b_y)//2)
            return nodes[target]

        raise



    """
    part2 attempts. Maybe the points draw a literal bix X shape on a grid.
    Tried to print the grid (too big). Then Tried to get points that had
    neighbouring points off at the angles.
    """
#    #visuallize all nodes on grid:
#    valid_nodes = {x for x in nodes.values() if type(x) == tuple}
#    largest_x = max(x for x, y in valid_nodes)
#    largest_y = max(y for x, y in valid_nodes)
#
#    print(largest_x, largest_y)
#    #for node in valid_nodes:
#    #    print(node)
#
#    for x in range(largest_x+1):
#        for y in range(largest_y+1):
#            #print(x, y)
#            if (x, y) in valid_nodes:
#                print("*", end='')
#            else:
#                print(" ", end='')
#
#        print()

#    valid_nodes = {x for x in nodes.values() if type(x) == tuple}
#    big_x_nodes = set()
#    for node_x, node_y in valid_nodes:
#        print(node_x, node_y)
#
#        if (node_x+1, node_y+1) in valid_nodes:
#            print(node_x+1, node_y+1)
#        if (node_x-1, node_y-1) in valid_nodes:
#            print(node_x-1, node_y-1)
#        if (node_x+1, node_y-1) in valid_nodes:
#            print(node_x+1, node_y-1)
#        if (node_x-1, node_y+1) in valid_nodes:
#            print(node_x-1, node_y+1)
#
#        big_x_nodes.add((node_x, node_y))
#        break
#
#    print(len(big_x_nodes))

    # Part 2
    #print(get_location("X"))

    SHOVEL = get_location('SHOVEL')
    return SHOVEL


if __name__ == '__main__':
    with open('input.txt') as file:
        puzzle_lines = file.read().splitlines()
    print(f"part1: SHOVEL location: {part1(puzzle_lines)}")
