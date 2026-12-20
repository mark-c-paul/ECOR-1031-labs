# ECOR 1031 Lab 13 - batch UI module
# Remember to include type annotations for your functions

__author__ = "Mark Paul"
__student_number__ = "100823088"

#==========================================#
# Place your script for your batch_UI after this line
# You are allowed to create auxiliary functions

from load_data import load_data, add_average
from sort import sort
from fit import curve_fit
from plot import histogram


def batch_ui() -> None:
    filename = input("Please enter the name of the file where your commands are stored: ")
    commands = open(filename, 'r')
    students = []
    loaded = False
    running = True

    # Each line contains a complete command separated by semicolons.
    for line in commands:
        if running and line.strip() != '':
            parts = line.strip().split(';')
            command = parts[0].strip().upper()
            if command == 'E':
                running = False
            elif command == 'L':
                data_file = parts[1].strip()
                attribute = parts[2].strip()
                value = -1
                if attribute != 'All':
                    value = parts[3].strip()
                    if attribute != 'School':
                        value = int(value)
                students = add_average(load_data(data_file, {attribute: value}))
                loaded = True
                print("Data loaded")
            elif not loaded:
                print("File not loaded. Please, load a file first.")
            elif command == 'S':
                attribute = parts[1].strip()
                order = parts[2].strip().upper()
                display = parts[3].strip().upper()
                print(sort(students, order, attribute))
                if display == 'Y':
                    print(students)
            elif command == 'C':
                attribute = parts[1].strip()
                degree = int(parts[2])
                if len(students) == 0:
                    print("Empty list.")
                elif attribute not in students[0] or isinstance(students[0][attribute], str):
                    print("Invalid Value")
                else:
                    print(curve_fit(students, attribute, degree))
            elif command == 'H':
                attribute = parts[1].strip()
                if len(students) == 0:
                    print("Empty list.")
                elif attribute not in students[0]:
                    print("Invalid Value")
                else:
                    histogram(students, attribute)
    commands.close()


if __name__ == '__main__':
    batch_ui()
