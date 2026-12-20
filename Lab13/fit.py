# ECOR 1031 Lab 13 - fit module
# Remember to include type annotations for your functions

__author__ = "Mark Paul"
__student_number__ = "100823088"

import numpy as np

#==========================================#
# Place your curve_fit function after this line


def curve_fit(students: list[dict], attribute: str, degree: int) -> str:
    # Group average grades by each distinct attribute value.
    totals = {}
    counts = {}
    for student in students:
        value = student[attribute]
        if value not in totals:
            totals[value] = 0
            counts[value] = 0
        totals[value] += student['AvgGrade']
        counts[value] += 1

    x = []
    y = []
    for value in totals:
        x.append(value)
        y.append(totals[value] / counts[value])

    # Limit the degree to the interpolating polynomial's degree.
    if len(x) == 0:
        return "Empty list."
    if degree >= len(x):
        degree = len(x) - 1
    coefficients = np.polyfit(x, y, degree)

    # Format the equation using descending powers and signed coefficients.
    equation = "y = "
    first = True
    for i in range(len(coefficients)):
        power = degree - i
        coefficient = round(float(coefficients[i]), 12)
        if coefficient != 0:
            if coefficient < 0:
                equation += "-"
            elif not first:
                equation += "+"
            magnitude = abs(coefficient)
            if power == 0 or magnitude != 1:
                if magnitude == int(magnitude):
                    equation += str(int(magnitude))
                else:
                    equation += f"{magnitude:.12f}".rstrip("0").rstrip(".")
            if power == 1:
                equation += "x"
            elif power > 1:
                equation += "x^" + str(power)
            first = False
    if first:
        equation += "0"
    return equation


# Do NOT include a main script in your submission
