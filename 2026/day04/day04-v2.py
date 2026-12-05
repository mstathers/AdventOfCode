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

        # We only really need to sub in the colours that already exist in the
        # barcode, otherwise we're wasting our time.
        uniq_colours = set(barcode)
        uniq_colours.discard("?")
        logger.debug(f"Unique colours in barcode: {uniq_colours}")

        # If it's all ? or just one colour, we can shortcut.
        if len(uniq_colours) <= 1:
            logger.debug("Shortcut found, instruction length 1.")
            total_instructions += 1
            continue

        # Split barcode into ever increasing chunks
        for chunk_size in range(len(uniq_colours), len(barcode)+1):
            chunks = [barcode[i:i+chunk_size] for i in range(0, len(barcode), chunk_size)]
            logger.debug(f"Chunk size {chunk_size}: {chunks}")

            # build a list of empty sets, to hold values for each index in each chunk.
            chunk_sets = [set() for _ in range(chunk_size)]

            # populate the chunk_sets.
            for i in range(len(chunks)):
                for j in range(0, chunk_size):
                    if j < len(chunks[i]):
                        logger.debug(f"chunk {i} {chunks[i]} index {j} {chunks[i][j]}")
                        chunk_sets[j].add(chunks[i][j])

            # We iterate through the chunk set for each letter position,
            # removing "?" first. There should only be one element if this
            # instruction is successful.
            failed_instruction = False
            for chunk_idx in chunk_sets:
                chunk_idx.discard("?")
                if len(chunk_idx) > 1:
                    failed_instruction = True
                    break

            if not failed_instruction:
                logger.debug(f"Successful instruction found, size: {chunk_size}")
                total_instructions += chunk_size
                break


    return total_instructions


def part2(barcodes: list) -> int:
    return part1(["".join(barcodes)])



if __name__ == '__main__':
    with open('test-input.txt') as file:
        puzzle_lines = file.read().splitlines()
    logger.info(part1(puzzle_lines))
    logger.info(part2(puzzle_lines))
