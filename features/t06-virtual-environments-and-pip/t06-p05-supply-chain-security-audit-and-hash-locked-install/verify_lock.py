# Problem 6.5 - Supply-Chain Security Audit and Hash-Locked Install (Hard)
#
# What we have to do:
#     A security review requires proving that every production package is
#     free of known vulnerabilities (via pip-audit) and has not been
#     tampered with (via SHA-256 hash-locked requirements.lock).
#
#     This script checks that every package entry in requirements.lock has
#     at least one "--hash=sha256:" pin attached to it.
#
# Hint:
#     - Join continuation lines ending with "\" into one logical entry.
#     - Every entry must contain both "==" (exact version) and
#       "--hash=sha256:" (tamper-proof hash check).

from pathlib import Path


def check_lockfile(lock_text: str) -> list[str]:
    # Collect any entries that are missing an exact pin or SHA-256 hash
    problems: list[str] = []
    entries: list[str] = []
    current = ""

    for raw_line in lock_text.splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if line.endswith("\\"):
            current += line[:-1].strip() + " "
        else:
            current += line
            entries.append(current)
            current = ""

    for entry in entries:
        package_name = entry.split(" ")[0]
        if "==" not in package_name:
            problems.append(f"{package_name}: missing exact == version pin")
        if "--hash=sha256:" not in entry:
            problems.append(f"{package_name}: missing --hash=sha256: pin")

    return problems


def main() -> None:
    lock_path = Path(__file__).parent / "requirements.lock"
    problems = check_lockfile(lock_path.read_text(encoding="utf-8"))

    if len(problems) == 0:
        print(
            "All packages in requirements.lock are version-pinned and SHA-256 hash-locked."
        )
    else:
        for problem in problems:
            print(f"ERROR: {problem}")


if __name__ == "__main__":
    main()
