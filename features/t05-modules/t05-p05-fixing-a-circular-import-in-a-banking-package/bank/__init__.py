# Problem 5.5 - Fixing a Circular Import in a Banking Package (Hard)
#
# What we have to do:
#     After a refactor, bank.accounts imported bank.transactions AND
#     bank.transactions imported bank.accounts, causing an ImportError at
#     startup.
#
#     Fix the circular import in TWO different ways while keeping mypy green:
#         (a) Extract shared types into bank/types.py (this bank/ package).
#         (b) Use typing.TYPE_CHECKING with string annotations
#             (see fix_b_type_checking/bank/).
#
#     Sample Input : python -c "import bank.accounts; print('OK')"
#     Sample Output: OK
#
# Hint:
#     - Circular imports happen when Module A imports Module B at top level
#       AND Module B imports Module A at top level.
#     - Fix (a) breaks the cycle cleanly: both modules depend on bank/types.py,
#       which imports neither of them.
#     - Fix (b) puts the type-only import inside "if TYPE_CHECKING:" so it
#       only runs during mypy analysis and is skipped at Python runtime.
