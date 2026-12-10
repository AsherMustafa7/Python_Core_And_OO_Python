# Problem 6.3 - Separating Runtime and Developer Dependencies (Intermediate)
#
# What we have to do:
#     A production container was 400 MB larger than needed because test and
#     lint tools were installed in it.
#
#     Declare runtime dependency "requests" under [project].dependencies
#     and developer tools ("pytest", "ruff", "mypy") under
#     [project.optional-dependencies].dev in pyproject.toml.
#
# Hint:
#     - Python 3.11+ includes "tomllib" in the standard library to read
#       pyproject.toml files directly.
#     - Plain "pip install ." installs ONLY [project].dependencies.
#     - "pip install '.[dev]'" installs BOTH runtime and dev dependencies.

import tomllib
from pathlib import Path


def main() -> None:
    pyproject_path = Path(__file__).parent / "pyproject.toml"
    with pyproject_path.open("rb") as file:
        data = tomllib.load(file)

    project = data["project"]
    runtime_deps: list[str] = project["dependencies"]
    dev_deps: list[str] = project["optional-dependencies"]["dev"]

    print(f"Runtime dependencies (pip install .)      : {runtime_deps}")
    print(f"Dev dependencies (pip install '.[dev]')   : {dev_deps}")


if __name__ == "__main__":
    main()
