# Puzzle Day 5: https://adventofcode.com/2026/day/5

from itertools import chain, product
from pathlib import Path

from input_paths import get_input_path

script_path = Path(__file__).resolve()

input_path = get_input_path(script_path.stem)

MULTIPLICATION = "*"
QUOTIENT = "/"
REPLACE = "->"
OCT = "oct"
BKSP = "bksp"
APPEND = "append"  # For button_type naming, when none of other signs appears in button string
signs = [MULTIPLICATION, QUOTIENT, REPLACE, OCT, BKSP]


def append(value: int, num_to_append: str) -> int:
    if value == 0:
        return int(num_to_append)

    return int(str(value) + num_to_append)


def multiplication(value: int, mult_btn: str) -> int:
    multiplier = int(mult_btn.split(MULTIPLICATION)[1])
    return value * multiplier


def quotient(value: int, quot_btn: str) -> int:
    divisor = int(quot_btn.split(QUOTIENT)[1])

    if divisor == 0:
        return 0

    return value // divisor


def replace(value: int, rp_btn: str) -> int:
    old_num_str, new_num_str = rp_btn.split(REPLACE)
    value_string = str(value)
    return int(value_string.replace(old_num_str, new_num_str))


def convert_to_oct(value: int, oct_btn: str = OCT) -> int:
    # Built-in oct function would return number with '0o' prefix
    return int(format(value, "o"))


def backspace(value: int, bksp_btn: str = BKSP) -> int:
    return value // 10


operation_dict = {
    APPEND: append,
    MULTIPLICATION: multiplication,
    QUOTIENT: quotient,
    REPLACE: replace,
    OCT: convert_to_oct,
    BKSP: backspace,
}


def get_buttons() -> list:
    with open(input_path, "r") as file:
        button_strings = file.read().split(" ")
        return [button.replace("[", "").replace("]", "") for button in button_strings]


def get_button_type(button: str) -> str:
    for sign in signs:
        if sign in button:
            return sign

    # None of the other signs appears in button string
    return APPEND


def get_perms_with_repeat(buttons: list, max_len: int):
    return chain.from_iterable(product(buttons, repeat=n) for n in range(max_len + 1))


def get_value(btn_perm: tuple) -> int:
    value = 0

    if len(btn_perm) == 0:
        return 0

    for btn in btn_perm:
        btn_type = get_button_type(btn)
        operation = operation_dict[btn_type]
        value = operation(value, btn)

    return value


try:
    buttons = get_buttons()
    btn_perms = get_perms_with_repeat(buttons, 3)

    result_set = set()

    for btn_perm in btn_perms:
        result = get_value(btn_perm)
        result_set.add(result)

    print(f"Part 1 Answer: {sum(result_set)}")
except Exception as err:
    print(f"Error: f{err}")
