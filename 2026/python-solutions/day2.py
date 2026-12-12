# Puzzle Day 2: https://adventofcode.com/2026/day/2

from pathlib import Path

from input_paths import get_input_path

script_path = Path(__file__).resolve()

input_path = get_input_path(script_path.stem)

WAYPOINT_CODES = {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}
WP_KEYS = WAYPOINT_CODES.keys()
TOTAL_KEYS = len(WP_KEYS)


def get_waypoints_program():
    with open(input_path, "r") as file:
        waypoints_program = file.read()
        return waypoints_program


def get_total_distance(program):
    total_distance = 0
    prev_code = 1

    for char in program:
        cur_code = WAYPOINT_CODES[char]
        distance = 0

        if cur_code > prev_code:
            distance = cur_code - prev_code
        else:
            distance = cur_code + 6 - prev_code

        total_distance += distance
        prev_code = cur_code

    return total_distance


def count_program_wps(program):
    program_counts = {}

    # Store wp count by code
    for key in WP_KEYS:
        code = WAYPOINT_CODES[key]

        if code not in program_counts:
            count = program.count(key)
            program_counts[code] = count

    return program_counts


def get_next_code(cur_code, distance, total_wp_keys):
    next_code = (cur_code + distance) % total_wp_keys

    if next_code == 0:
        next_code = total_wp_keys

    return next_code


def get_rearranged_distance(program):
    total_distance = 0
    program_wp_count = count_program_wps(program)
    cur_code = 1

    while sum(program_wp_count.values()) > 0:
        for distance in range(TOTAL_KEYS, 0, -1):
            next_code = get_next_code(cur_code, distance, TOTAL_KEYS)
            next_code_count = program_wp_count[next_code]

            if next_code_count != 0:
                if next_code == cur_code:
                    total_distance += next_code_count * distance
                    program_wp_count[next_code] = 0
                else:
                    total_distance += distance
                    program_wp_count[next_code] -= 1
                    cur_code = next_code
                    break

    return total_distance


try:
    program = get_waypoints_program()

    # # Part 1: Calculate the distance the original program would cause the robot to travel
    total_distance = get_total_distance(program)
    print(f"Part 1 Answer: Total distance {total_distance}")

    # Part 2: Calculate the distance the rearranged program would cause the robot to travel
    rearranged_distance = get_rearranged_distance(program)
    print(f"Part 2: Rearranged distance {rearranged_distance}")


except Exception as err:
    print(f"Error: {err}")
