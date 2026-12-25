"""Read and check the config file."""
from pathlib import Path
from typing import Any
import json


class Parsing:
    """Load the game settings."""

    def __init__(self, file_name: str) -> None:
        """Check the file name and load the data."""
        self.file_name = self.parse_file_name(file_name)
        self.data = self.validate_json(file_name)

    def parse_data(self, data_to_validate: Any) -> dict[str, Any]:
        """Check every setting."""
        data: dict[str, dict[str, Any]] = {
            "highscore_filename": {"default": "highscores.json", "min": None},
            "level": {"default": None, "min": None},
            "lives": {"default": 3, "min": 1},
            "pacgum": {"default": 42, "min": 1},
            "points_per_pacgum": {"default": 10, "min": 1},
            "points_per_super_pacgum": {"default": 50, "min": 1},
            "points_per_ghost": {"default": 200, "min": 1},
            "seed": {"default": 42, "min": 1},
            "level_max_time": {"default": 90, "min": 1}}

        if type(data_to_validate) is not dict:
            print("Warning: Invalid configuration. Using defaults.")
            data_to_validate = {}
        valid_data = {}
        for key, rule in data.items():
            if key not in data_to_validate:
                print(f"Warning: Missing '{key}'. Using default value.")
            value = data_to_validate.get(key, rule["default"])
            valid_data[key] = self.parse_vars(key, rule, value)
        return valid_data

    def parse_vars(self, key: str, rule: dict[str, Any], value: Any) -> Any:
        """Check one setting"""
        if key == "level":
            return self.parse_levels(value)
        if key == "highscore_filename":
            if type(value) is not str or Path(value).suffix.lower() != '.json':
                print(f"Warning: Invalid value for '{key}'. "
                      f"Expected a filename ending in '.json'. "
                      f"Using default: {rule['default']}.")
                return rule["default"]
        elif type(value) is not int or value < rule["min"]:
            print(f"Warning: Invalid value for '{key}': '{value}'. "
                  f"Expected an integer greater than or equal to "
                  f"{rule['min']}. Using default: {rule['default']}.")
            return rule["default"]
        return value

    def parse_levels(self, value: Any) -> list[dict[str, Any]]:
        """Check the levels and keep at least 10"""
        min_width, min_height = 14, 10
        default = 15

        if type(value) is not list:
            print("Warning: Invalid level configuration. "
                  "Using 10 default levels.")
            return [{"width": default, "height": default} for _ in range(10)]
        levels = []
        for level in value:
            if type(level) is not dict:
                print("Warning: Invalid level format. "
                      "Using default dimensions.")
                levels.append({"width": default, "height": default})
                continue
            # the get method returns None if the key is missing.
            width = level.get("width")
            if type(width) is not int or width < min_width:
                print(f"Warning: Invalid or missing width. "
                      f"Using default: {default}.")
                level.update({"width": default})

            height = level.get("height")
            if type(height) is not int or height < min_height:
                print(f"Warning: Invalid or missing height. "
                      f"Using default: {default}.")
                level.update({"height": default})

            levels.append(level)
        if len(levels) < 10:
            print("Warning: Fewer than 10 levels. Adding default levels.")
            levels.extend({"width": default, "height": default}
                          for _ in range(10 - len(levels)))
        return levels

    def parse_file_name(self, file_name: str) -> str:
        """Accept only .json files"""
        pt = Path(file_name)
        if pt.suffix.lower() != '.json':
            raise ValueError(f"Expected .json file, got '{pt.name}'")
        return file_name

    def remove_comments(self, text: str) -> str:
        """remove the comment lines and add new line"""
        data = ""
        for line in text.splitlines(keepends=True):
            if line.strip().startswith("#"):
                data += "\n"
                continue
            data += line
        return data

    def validate_json(self, file_name: str) -> dict[str, Any]:
        """Read the file and return valid data"""
        pt = Path(file_name)
        try:
            text = self.remove_comments(pt.read_text(encoding="utf-8"))
        except OSError:
            raise Exception(f"Cannot read file: {pt.name}")
        try:
            data = json.loads(text)
        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid JSON structure at line {e.lineno}")
        validated_data = self.parse_data(data)
        return validated_data
