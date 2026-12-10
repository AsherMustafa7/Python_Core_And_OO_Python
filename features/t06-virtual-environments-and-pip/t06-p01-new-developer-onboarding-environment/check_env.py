# Problem 6.1 - New Developer Onboarding Environment (Easy)
#
# What we have to do:
#     A new joiner installed packages globally and broke another project on
#     the same laptop. The team requires a dedicated virtual environment
#     (.venv) for every project.
#
#     Prove that Python is running from the project's virtual environment
#     interpreter and not the global system Python.
#
# Hint:
#     - sys.executable shows the full path to the Python interpreter.
#     - Inside a virtual environment, sys.prefix is different from
#       sys.base_prefix (which always points to the system Python).
#     - importlib.metadata.version("requests") checks if requests is
#       installed without needing to import the whole library.

import importlib.metadata
import sys


def is_in_virtualenv() -> bool:
    # Inside a venv, sys.prefix points to .venv while sys.base_prefix is global
    return sys.prefix != sys.base_prefix


def main() -> None:
    print(f"Python executable : {sys.executable}")
    print(f"Inside virtualenv : {is_in_virtualenv()}")

    # Check if requests is installed in this environment
    try:
        version = importlib.metadata.version("requests")
        print(f"requests version  : {version}")
    except importlib.metadata.PackageNotFoundError:
        print("requests version  : not installed (run: pip install requests)")


if __name__ == "__main__":
    main()
