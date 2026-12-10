# Problem 6.4 - Resolving a Dependency Conflict (Intermediate)
#
# What we have to do:
#     Two internal SDKs need incompatible versions of urllib3:
#         - legacy-sdk requires urllib3<2
#         - modern-sdk requires urllib3>=2
#
#     Inspect both packages' pyproject.toml files, show the conflict, and
#     explain how upgrading legacy-sdk + pinning with constraints.txt
#     resolves the conflict so "pip check" reports no broken requirements.
#
# Hint:
#     - Read each package's [project].dependencies using tomllib.
#     - Two packages conflict when one requires "<2" and the other ">=2"
#       of the same library (there is no version that satisfies both!).

import tomllib
from pathlib import Path


def read_dependencies(pkg_dir: Path) -> tuple[str, list[str]]:
    # Load the package name and its list of dependencies from pyproject.toml
    with (pkg_dir / "pyproject.toml").open("rb") as file:
        data = tomllib.load(file)
    project = data["project"]
    return str(project["name"]), list(project["dependencies"])


def main() -> None:
    base = Path(__file__).parent
    legacy_name, legacy_deps = read_dependencies(base / "legacy-sdk")
    modern_name, modern_deps = read_dependencies(base / "modern-sdk")

    print(f"{legacy_name} requires: {legacy_deps}")
    print(f"{modern_name} requires: {modern_deps}")
    print("Conflict: no single version of urllib3 can satisfy both '<2' and '>=2'.")
    print(
        "Fix: upgrade legacy-sdk to support urllib3>=2 and install with -c constraints.txt."
    )


if __name__ == "__main__":
    main()
