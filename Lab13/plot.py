# ECOR 1031 Lab 12 - plot module
# Remember to include type annotations for your functions

__author__ = "Mark Paul"
__student_number__ = "100823088"

import matplotlib.pyplot as plt


#==========================================#
# Place your histogram function after this line

def histogram(students: list[dict], attribute: str) -> float:
    if len(students) == 0:
        return -1

    values = []
    for student in students:
        values.append(student[attribute])

    plt.figure()
    if isinstance(values[0], str):
        # Count how often each category occurs and plot its frequency.
        counts = {}
        for value in values:
            if value in counts:
                counts[value] += 1
            else:
                counts[value] = 1
        plt.bar(list(counts.keys()), list(counts.values()))
        result = -1
    else:
        # Use ten intervals for numeric data.
        plt.hist(values, bins=10)
        result = max(values)

    plt.xlabel(attribute)
    plt.ylabel("Frequency")
    plt.title(f"Histogram of {attribute}")
    plt.show()
    return result


# Do NOT include a main script in your submission
