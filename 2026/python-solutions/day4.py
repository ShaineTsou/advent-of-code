# Puzzle Day 4: https://adventofcode.com/2026/day/4

from pathlib import Path

from input_paths import get_input_path

script_path = Path(__file__).resolve()

input_path = get_input_path(script_path.stem)


def get_barcodes():
    with open(input_path, "r") as file:
        barcode_strings = file.read().split("\n")
        return [list(string) for string in barcode_strings]


def get_colour_positions(barcode):
    colour_positions = []

    for i, char in enumerate(barcode):
        if char != "?":
            colour_positions.append(i + 1)

    return colour_positions


def count_instructions(barcode):
    positions_in_barcode = get_colour_positions(barcode)

    instructions = []

    for pattern_len in range(1, len(barcode) + 1):
        pattern = barcode[:pattern_len]
        is_pattern_valid = True

        for pos_in_barcode in positions_in_barcode:
            pos_in_pattern = pos_in_barcode % len(pattern)

            pattern_colour = pattern[pos_in_pattern - 1]
            barcode_colour = barcode[pos_in_barcode - 1]

            if pattern_colour == "?":
                pattern[pos_in_pattern - 1] = barcode_colour
            elif pattern_colour != barcode_colour:
                is_pattern_valid = False
                break

        if is_pattern_valid:
            instructions = pattern
            break

    return len(instructions)


try:
    barcodes = get_barcodes()
    total = 0

    for barcode in barcodes:
        subtotal = count_instructions(barcode)
        total += subtotal

    print(f"Part 1 Answer: Total instructions {total}")
except Exception as err:
    print(f"Error: {err}")
