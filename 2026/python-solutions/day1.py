# Puzzle Day 1 - Part 1: https://adventofcode.com/2026/day/1

from pathlib import Path

from input_paths import get_input_path

script_path = Path(__file__).resolve()

input_path = get_input_path(script_path.stem)


def get_id_list():
    with open(input_path, "r") as file:
        id_list = file.read().splitlines()
        return id_list


def get_id_counts(id_list):
    id_counts = {}

    for id in id_list:
        if id in id_counts:
            id_counts[id] += 1

        if id not in id_counts:
            id_counts[id] = 1

    return id_counts


def get_three_most_common_ids_product(sorted_id_counts):
    # Multiply top three ids
    product = 1
    for id in sorted_id_counts[:3]:
        product *= int(id)

    print(f"Part 1 Answer: {product}")
    return product


def get_three_least_common_ids_product(sorted_id_counts):
    product = 1
    for id in sorted_id_counts[-3:]:
        product *= int(id)

    print(f"Part 2 Answer: {product}")
    return product


try:
    id_list = get_id_list()

    id_counts = get_id_counts(id_list)

    # Sort id_counts by times it appears in descending order
    sorted_id_counts = sorted(id_counts, key=id_counts.get, reverse=True)

    # Part 1: Identify the three most common IDs in the list
    get_three_most_common_ids_product(sorted_id_counts)

    # Part 2: Identify thre three least common IDs in the list
    get_three_least_common_ids_product(sorted_id_counts)


except Exception as err:
    print(f"Error: {err}")
