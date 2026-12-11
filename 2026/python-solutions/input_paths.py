from pathlib import Path


def get_inputs_folder_path():
    # Get the absolute path of the current script
    script_path = Path(__file__).resolve()

    # Navigate up to current year project root
    cur_year_root = script_path.parent.parent

    return cur_year_root / "inputs"


def get_input_path(script_stem=""):
    if script_stem == "" or type(script_stem) != str:
        return

    file_name = script_stem.split("-")[0] + ".txt"

    inputs_folder_path = get_inputs_folder_path()

    return inputs_folder_path / file_name
