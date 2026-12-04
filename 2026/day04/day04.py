import os
import logging
logging.basicConfig(
        level=os.environ.get("LOG_LEVEL", "INFO").upper(),
        format="%(asctime)s - %(filename)s - %(funcName)s() - %(levelname)s - %(message)s"
        )
logger = logging.getLogger(__name__)


def part1(barcodes: list) -> int:
    total_instructions = 0
    for barcode in barcodes:
        logger.debug("=================")
        logger.debug(f"{barcode}")
        logger.debug("=================")
        # slice the front of the barcode in increasing chunks to get an instruction to check.
        for i in range(1, len(barcode)+1):
            valid_instruction = 0
            instruction = barcode[:i]

            # check instruction against the next chunks in the barcode.
            remainder_of_barcode = barcode[i:]
            logger.debug(f"{i} {instruction} {remainder_of_barcode}")

            # If our instructions contain a wildcard "?" character, we need to
            # check iterations of the instruction.
            if "?" in instruction:
                # We only really need to sub in the colours that already exist in the
                # barcode, otherwise we're wasting our time.
                uniq_colours = set(barcode)
                uniq_colours.discard("?")
                logger.debug(f"unique colours in barcode: {uniq_colours}")

                # If it's all ? or just one colour, we can shortcut.
                if len(uniq_colours) <= 1:
                    total_instructions += 1
                    break

                wildcard_instruction_variants = generate_wildcard_instruction_permutations(instruction, uniq_colours)
                logger.debug(f"total variants: {len(wildcard_instruction_variants)}")
                logger.debug(wildcard_instruction_variants)

                for wildcard_instruction_variant in wildcard_instruction_variants:
                    valid_instruction = check_instruction(wildcard_instruction_variant, remainder_of_barcode)
                    if valid_instruction:
                        break
            else:
                valid_instruction = check_instruction(instruction, remainder_of_barcode)

            if valid_instruction:
                total_instructions += valid_instruction
                break

    return total_instructions

def generate_wildcard_instruction_permutations(instruction: str, unique_colours: set[str]) -> list[str]:
    #logger.debug(instruction)
    instructions = []

    if "?" in instruction:
        # go swap out the first ? with all our potential colours
        for new_colour in unique_colours:
            new_instruct = instruction.replace("?", new_colour, 1)


            # If after swapping, there is still a ?, recurse it back through this function.
            if "?" in new_instruct:
                instructions.extend(generate_wildcard_instruction_permutations(new_instruct, unique_colours))
            else:
                instructions.extend([new_instruct])
    else:
        instructions.extend([instruction])

    return instructions

def check_instruction(instruction: str, remainder_of_barcode: str) -> int:
    instruction_length = len(instruction)
    barcode = f"{instruction}{remainder_of_barcode}"
    bad_chunk = False
    for chunk in range(len(remainder_of_barcode) // instruction_length + 1):
        if bad_chunk:
            break
        barcode_chunk = remainder_of_barcode[chunk * instruction_length:chunk * instruction_length + instruction_length]
        barcode_chunk_lenth = len(barcode_chunk)
        logger.debug(f"{instruction} {chunk} {barcode_chunk}")

        # If we got to the end and our last chunk is empty, then we've succceeded.
        if barcode_chunk_lenth == 0:
            logger.debug(f"solution found, barcode_chunk is empty, length {instruction_length}: {instruction} goes into {barcode}")
            return instruction_length

        # At the end, the last chunk may be longer than the
        # instruction. That's ok if the instruction isn't all needed.
        if barcode_chunk_lenth < instruction_length:
            logger.debug(f"last chunk: {barcode_chunk}")
            remainder_of_chunk_matches = True
            for i in range(barcode_chunk_lenth):
                logger.debug(f"checking last chunk: {barcode_chunk[i]} matches {instruction[i]}")
                if barcode_chunk[i] != "?" and barcode_chunk[i] != instruction[i]:
                    remainder_of_chunk_matches = False
                    break

            # happy path
            if remainder_of_chunk_matches:
                logger.debug(f"solution found, length {instruction_length}: {instruction} goes into {barcode}")
                return instruction_length

        # compare instruction to the barcode chunk.
        # if whole match, great.
        if instruction == barcode_chunk:
            logger.debug(f"Full {instruction} matches full {barcode_chunk}")
            continue
        # otherwise, we need to go character by character
        for i, instr_char in enumerate(instruction):
            # ? is wildcard, matches everything
            if barcode_chunk[i] == "?":
                continue
            if instr_char != barcode_chunk[i]:
                bad_chunk = True
                break

    return 0


def part2(barcodes: list) -> int:
    return part1(["".join(barcodes)])



if __name__ == '__main__':
    with open('test-input.txt') as file:
        puzzle_lines = file.read().splitlines()
    logger.info(part1(puzzle_lines))
    logger.info(part2(puzzle_lines))
