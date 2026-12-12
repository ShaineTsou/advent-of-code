# Puzzle Day 3: https://adventofcode.com/2026/day/3

from pathlib import Path

from input_paths import get_input_path

script_path = Path(__file__).resolve()

input_path = get_input_path(script_path.stem)


TREE = "#"


def get_map():
    with open(input_path, "r") as file:
        rows = file.read().split("\n")
        return [list(row) for row in rows]


def get_edge_idx(index, sqr_size):
    return index + sqr_size - 1


def is_tree_sqr(map, cur_pos=(0, 0), sqr_size=2):
    row_idx, col_idx = cur_pos
    sqr_bottom_idx = get_edge_idx(row_idx, sqr_size)
    sqr_right_idx = get_edge_idx(col_idx, sqr_size)

    corners = [
        (row_idx, col_idx),
        (row_idx, sqr_right_idx),
        (sqr_bottom_idx, col_idx),
        (sqr_bottom_idx, sqr_right_idx),
    ]

    is_square = True

    for row, col in corners:
        if map[row][col] != TREE:
            is_square = False
            break

    return is_square


def count_grid_sqrs(map):
    max_row = len(map) - 1
    max_col = len(map[0]) - 1

    total_sqrs = 0

    for sqr_size in range(2, len(map[0]) + 1):
        for row_idx, row in enumerate(map):
            if get_edge_idx(row_idx, sqr_size) > max_row:
                break

            for col_idx, col in enumerate(row):
                if get_edge_idx(col_idx, sqr_size) > max_col:
                    break

                is_square = is_tree_sqr(map, (row_idx, col_idx), sqr_size)

                if is_square:
                    total_sqrs += 1

    return total_sqrs


try:
    map = get_map()

    # Part 1: Count the number of grid-aligned squares the map contains
    grid_sqrs = count_grid_sqrs(map)
    print(f"Part 1 Answer: Total squares {grid_sqrs}")

except Exception as err:
    print(f"Error: {err}")
