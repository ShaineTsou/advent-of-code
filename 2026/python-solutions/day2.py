# Puzzle Day 2: https://adventofcode.com/2026/day/2

from pathlib import Path

from input_paths import get_input_path

script_path = Path(__file__).resolve()

input_path = get_input_path(script_path.stem)

WAYPOINT_CODES = {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}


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


try:
    program = get_waypoints_program()

    # Part 1: Calculate the distance the original program would cause the robot to travel
    total_distance = get_total_distance(program)
    print(f"Part 1 Answer: Total distance {total_distance}")

except Exception as err:
    print(f"Error: {err}")
