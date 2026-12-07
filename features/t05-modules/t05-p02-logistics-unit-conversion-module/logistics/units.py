# Problem 5.2 - Logistics Unit Conversion Module (Easy)
#
# What we have to do:
#     A shipping company converts distances and weights in many services.
#     The module must work BOTH as an importable library AND as a quick
#     command-line tool.
#
#     Create logistics/units.py with:
#         - module-level constants (KM_TO_MILES, KG_TO_LB)
#         - functions km_to_miles(km) and kg_to_lb(kg)
#         - main() guarded by: if __name__ == "__main__":
#
#     Sample Input : python -m logistics.units 5 km
#     Sample Output: 3.11 miles
#
# Hint:
#     - When Python imports a module, __name__ is "logistics.units".
#     - When Python runs it directly with "python -m logistics.units",
#       __name__ is "__main__".
#     - Putting main() inside "if __name__ == '__main__':" guarantees that
#       importing this file prints nothing.

import sys

# Module-level conversion constants
KM_TO_MILES = 0.621371
KG_TO_LB = 2.20462


def km_to_miles(km: float) -> float:
    # Convert kilometres to miles, rounded to 2 decimal places
    return round(km * KM_TO_MILES, 2)


def kg_to_lb(kg: float) -> float:
    # Convert kilograms to pounds, rounded to 2 decimal places
    return round(kg * KG_TO_LB, 2)


def main() -> None:
    # Expect: python -m logistics.units <value> <unit>
    if len(sys.argv) != 3:
        print("Usage: python -m logistics.units <value> <km|kg>")
        return

    value = float(sys.argv[1])
    unit = sys.argv[2].lower()

    if unit == "km":
        print(f"{km_to_miles(value):.2f} miles")
    elif unit == "kg":
        print(f"{kg_to_lb(value):.2f} lb")
    else:
        print(f"Unsupported unit: {unit}. Use 'km' or 'kg'.")


# Only run main() when executed from the command line, not when imported
if __name__ == "__main__":
    main()
