# ECOR 1031 - Lab 11

__author__ = "Mark Paul"
__student_number__ = "100823088"

#==========================================#
# If you want to define auxiliary functions
# to make your code more modular, place them here

#==========================================#
# Place your load_data function after this line


def load_data(filename: str, filters: dict) -> list[dict]:
    """
    Return a list of student dictionaries loaded from filename, including
    only students that match the attribute and value in filters.

    Parameters:
        filename: Name of the CSV file containing student data.
        filters: A dictionary containing one filter attribute and value.
                 Valid attributes are School, Age, Health, Failures and All.

    Returns:
        A list of student dictionaries without the filtering attribute,
        or with all attributes if the filter is All. An invalid filter
        prints "Invalid Value" and returns an empty list.

    Preconditions:
        The file exists and contains correctly formatted student data.
        filters contains one key-value pair.

    Examples:
        >>> load_data('student-mat.csv', {'All': -1})[0]
        {'School': 'GP', 'ID': 1, 'Age': 18, 'StudyTime': 2.5, 'Failures': 0, 'Health': 3, 'Absences': 6, 'FallGrade': 5, 'WinterGrade': 6}
        >>> load_data('student-mat.csv', {'Age': 18})[0]
        {'School': 'GP', 'ID': 1, 'StudyTime': 2.5, 'Failures': 0, 'Health': 3, 'Absences': 6, 'FallGrade': 5, 'WinterGrade': 6}
        >>> load_data('student-mat.csv', {'G1': 10})
        Invalid Value
        []
    """
    students = []

    # Get the filter attribute and check that it is valid.
    if len(filters) != 1:
        print("Invalid Value")
        return students

    filter_key = list(filters.keys())[0]
    if filter_key not in ['School', 'Age', 'Health', 'Failures', 'All']:
        print("Invalid Value")
        return students

    filter_value = filters[filter_key]
    file = open(filename, "r")
    headers = []

    for line in file:
        values = line.strip().split(',')

        # Read the column names from the first line of the file.
        if headers == []:
            for value in values:
                headers.append(value.strip().lstrip("\ufeff").strip().strip('"').strip())
        else:
            student = {}

            # Convert each attribute to its required data type.
            for i in range(len(headers)):
                key = headers[i]
                value = values[i].strip().strip('"').strip()
                attribute = key.lower().replace(" ", "").replace("_", "")

                if attribute == 'school':
                    student[key] = value
                elif attribute == 'studytime':
                    student[key] = float(value)
                elif attribute in ['id', 'age', 'failures', 'health',
                                   'absences', 'fallgrade', 'wintergrade']:
                    student[key] = int(value)
                elif '.' in value:
                    # Handle decimal data even if a header is named differently.
                    student[key] = float(value)
                else:
                    student[key] = int(value)

            # Keep all students or only those matching the filter.
            if filter_key == 'All':
                students.append(student)
            elif student[filter_key] == filter_value:
                del student[filter_key]
                students.append(student)

    file.close()
    return students


#==========================================#
# Place your add_average function after this line


def add_average(students: list[dict]) -> list[dict]:
    """
    Add the average of each student's fall and winter grades to their
    dictionary as AvgGrade, rounded to two decimal places.

    Parameters:
        students: A list of student dictionaries containing FallGrade
                  and WinterGrade.

    Returns:
        The updated list of student dictionaries.

    Preconditions:
        Each student dictionary contains numeric FallGrade and WinterGrade.

    Examples:
        >>> add_average([{'FallGrade': 5, 'WinterGrade': 6}])
        [{'FallGrade': 5, 'WinterGrade': 6, 'AvgGrade': 5.5}]
        >>> add_average([])
        []
    """
    for student in students:
        # Calculate and store the student's average grade.
        student['AvgGrade'] = round(
            (student['FallGrade'] + student['WinterGrade']) / 2, 2)

    return students


# Do NOT include a main script in your submission
