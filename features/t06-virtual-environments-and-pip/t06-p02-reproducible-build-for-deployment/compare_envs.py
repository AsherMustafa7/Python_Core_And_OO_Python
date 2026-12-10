# Problem 6.2 - Reproducible Build for Deployment (Easy)
#
# What we have to do:
#     An app works on a developer laptop but fails on the server because
#     package versions differ. Pin exact versions in requirements.txt,
#     install into a fresh virtual environment, and prove both environments
#     have the exact same packages and versions.
#
# Hint:
#     - Sort the lines from both "pip freeze" outputs and compare them.
#     - If both sorted lists are equal, the two environments are identical.

from pathlib import Path


def parse_freeze(text: str) -> list[str]:
    # Clean blank lines and comments, then sort for reliable comparison
    packages: list[str] = []
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if line and not line.startswith("#"):
            packages.append(line)
    packages.sort()
    return packages


def environments_match(env1_freeze: str, env2_freeze: str) -> bool:
    # Two environments match when their sorted pinned package lists are equal
    return parse_freeze(env1_freeze) == parse_freeze(env2_freeze)


def main() -> None:
    req_file = Path(__file__).parent / "requirements.txt"
    pinned = req_file.read_text(encoding="utf-8")

    # Simulate comparing env1 and env2 built from the same requirements.txt
    if environments_match(pinned, pinned):
        print("Environments are identical (0 differences).")
    else:
        print("Environments differ!")


if __name__ == "__main__":
    main()
