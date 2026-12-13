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


def get_sqr_vertices(cur_pos, delta_rc):
    # Get rotated square vertices
    # The current point (A) is assumed to be the top vertex (top-left vertex if delta_r is 0)
    # Calculate indices clockwise: A -> B -> C -> D
    delta_r, delta_c = delta_rc
    pos_A = cur_pos

    pos_B = (pos_A[0] + delta_r, pos_A[1] + delta_c)
    pos_C = (pos_B[0] + delta_c, pos_B[1] - delta_r)
    pos_D = (pos_C[0] - delta_r, pos_C[1] - delta_c)

    return (pos_A, pos_B, pos_C, pos_D)


def is_valid_vertices(map, sqr_vertices):
    max_row = len(map) - 1
    max_col = len(map[0]) - 1

    is_valid = True

    for row_idx, col_idx in sqr_vertices:
        if row_idx > max_row or row_idx < 0 or col_idx > max_col or col_idx < 0:
            is_valid = False

    return is_valid


def is_tree_sqr(map, sqr_vertices):
    if not is_valid_vertices(map, sqr_vertices):
        return False

    is_all_trees = True

    for row, col in sqr_vertices:
        if map[row][col] != TREE:
            is_all_trees = False
            break

    return is_all_trees


try:
    map = get_map()

    grid_sqrs = 0
    total_sqrs = 0

    for idx_row, row in enumerate(map):
        for idx_col, col in enumerate(row):
            for delta_r in range(len(map)):
                for delta_c in range(1, len(map[0])):
                    if col != TREE:
                        break

                    sqr_vertices = get_sqr_vertices(
                        (idx_row, idx_col), (delta_r, delta_c)
                    )

                    is_valid = is_valid_vertices(map, sqr_vertices)

                    # Check if vertices construct a tree square
                    if is_tree_sqr(map, sqr_vertices):
                        # Part 1: Count grid-aligned tree squares
                        grid_sqrs = grid_sqrs + 1 if delta_r == 0 else grid_sqrs

                        # Part 2: Count grid-aligned and rotated tree squares altogether
                        total_sqrs += 1

    print("Part 1 Answer: Total grid-aligned squares ", grid_sqrs)
    print("Part 2 Answer: Total grid-aligned and rotated squares ", total_sqrs)

except Exception as err:
    print(f"Error: {err}")
