# ECOR 1031 Lab 12 - sort module
# Remember to include type annotations for your functions

__author__ = "Mark Paul"
__student_number__ = "100823088"


#==========================================#
# Place your sort_students_age_bubble function after this line

def sort_students_age_bubble(students: list[dict], order: str) -> str:
    if len(students) == 0:
        return "Empty list."
    if "Age" not in students[0]:
        return "List not sorted. Age key not present."

    # Compare adjacent students and swap them if they are out of order.
    for i in range(len(students) - 1):
        swapped = False
        for j in range(len(students) - 1 - i):
            if ((order == "A" and students[j]["Age"] > students[j + 1]["Age"])
                    or (order == "D" and students[j]["Age"] < students[j + 1]["Age"])):
                students[j], students[j + 1] = students[j + 1], students[j]
                swapped = True
        if not swapped:
            break
    return "List sorted."


#==========================================#
# Place your sort_students_time_selection function after this line

def sort_students_time_selection(students: list[dict], order: str) -> str:
    if len(students) == 0:
        return "Empty list."
    if "StudyTime" not in students[0]:
        return "List not sorted. StudyTime key not present."

    # Find the smallest (A) or largest (D) remaining study time.
    for i in range(len(students) - 1):
        selected = i
        for j in range(i + 1, len(students)):
            if ((order == "A" and students[j]["StudyTime"] < students[selected]["StudyTime"])
                    or (order == "D" and students[j]["StudyTime"] > students[selected]["StudyTime"])):
                selected = j
        students[i], students[selected] = students[selected], students[i]
    return "List sorted."


#==========================================#
# Place your sort_students_avg_insertion function after this line

def sort_students_avg_insertion(students: list[dict], order: str) -> str:
    if len(students) == 0:
        return "Empty list."
    if "AvgGrade" not in students[0]:
        return "List not sorted. AvgGrade key not present."

    # Shift out-of-order students and insert the current student.
    for i in range(1, len(students)):
        item = students[i]
        j = i - 1
        while j >= 0 and (
                (order == "A" and students[j]["AvgGrade"] > item["AvgGrade"])
                or (order == "D" and students[j]["AvgGrade"] < item["AvgGrade"])):
            students[j + 1] = students[j]
            j = j - 1
        students[j + 1] = item
    return "List sorted."


#==========================================#
# Place your sort function after this line

def sort(students: list[dict], order: str, attribute: str) -> str:
    if attribute == "Age":
        return sort_students_age_bubble(students, order)
    elif attribute == "StudyTime":
        return sort_students_time_selection(students, order)
    elif attribute == "AvgGrade":
        return sort_students_avg_insertion(students, order)
    return f"Invalid input, the list cannot be sorted by {attribute}."


# Do NOT include a main script in your submission
