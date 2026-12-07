# Problem 4.2 - Patient BMI Screening (Easy)
#
# What we have to do:
#     A clinic app calculates a patient's Body Mass Index (BMI) at check-in
#     and assigns a health category for the doctor.
#
#     Write bmi_and_category(weight_kg, height_m) -> tuple[float, str]:
#         - BMI = weight_kg / (height_m * height_m), rounded to 2 places
#         - below 18.5  -> "Underweight"
#         - below 25    -> "Normal"
#         - below 30    -> "Overweight"
#         - 30 or above -> "Obese"
#         - reject zero or negative inputs with ValueError
#
#     Sample Input : bmi_and_category(70, 1.75)
#                    bmi_and_category(95, 1.70)
#     Sample Output: (22.86, 'Normal')
#                    (32.87, 'Obese')
#
# Hint:
#     - Validate weight_kg and height_m at the very start of the function.
#     - Use an if / elif / else ladder in increasing order of thresholds.
#     - Return both values together as a tuple: return (bmi, category).


def bmi_and_category(weight_kg: float, height_m: float) -> tuple[float, str]:
    # Reject invalid inputs before doing any math
    if weight_kg <= 0:
        raise ValueError("weight_kg must be greater than 0")
    if height_m <= 0:
        raise ValueError("height_m must be greater than 0")

    # Compute BMI and round to 2 decimal places
    bmi = round(weight_kg / (height_m * height_m), 2)

    # Pick the category based on standard BMI cutoffs
    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25:
        category = "Normal"
    elif bmi < 30:
        category = "Overweight"
    else:
        category = "Obese"

    return (bmi, category)


# Sample runs from the problem statement
print(bmi_and_category(70, 1.75))
print(bmi_and_category(95, 1.70))
