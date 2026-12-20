# ECOR 1031 Lab 13 - text UI module
# Remember to include type annotations for your functions

__author__ = "Mark Paul"
__student_number__ = "100823088"

#==========================================#
# Place your script for your text_UI after this line
# You are allowed to create auxiliary functions

from load_data import load_data, add_average
from sort import sort
from fit import curve_fit
from plot import histogram


def text_ui() -> None:
    students = []
    loaded = False
    running = True
    while running:
        print("The available commands are:")
        print("    L)oad Data")
        print("    S)ort Data")
        print("    C)urve Fit")
        print("    H)istogram")
        print("    E)xit")
        command = input("Please type your command: ").strip().upper()

        if command == 'E':
            running = False
        elif command == 'L':
            filename = input("Please enter the name of the file: ")
            attribute = input("Please enter the attribute to use as a filter: ")
            while attribute not in ['School', 'Age', 'Health', 'Failures', 'All']:
                print("Invalid Value")
                attribute = input("Please enter the attribute to use as a filter: ")
            value = -1
            if attribute != 'All':
                value = input("Please enter the value of the attribute: ")
                if attribute != 'School':
                    value = int(value)
            students = add_average(load_data(filename, {attribute: value}))
            loaded = True
            print("Data loaded")
        elif command not in ['S', 'C', 'H']:
            print("Invalid command.")
        elif not loaded:
            print("File not loaded. Please, load a file first.")
        elif command == 'S':
            prompt = "Please enter the attribute you want to use for sorting:\n'Age', 'AvgGrade', 'StudyTime': "
            attribute = input(prompt)
            while attribute not in ['Age', 'AvgGrade', 'StudyTime']:
                print("Invalid Value")
                attribute = input(prompt)
            order = input("Ascending (A) or Descending (D) order: ").strip().upper()
            while order not in ['A', 'D']:
                order = input("Ascending (A) or Descending (D) order: ").strip().upper()
            result = sort(students, order, attribute)
            display = input("Do you want to display the data?: ").strip().upper()
            print(result)
            if display == 'Y':
                print(students)
        elif command == 'C':
            attribute = input("Please enter the attribute you want to use to find the best fit for AvgGrade: ")
            degree = int(input("Please enter the order of the polynomial to be fitted: "))
            if len(students) == 0:
                print("Empty list.")
            elif attribute not in students[0] or isinstance(students[0][attribute], str):
                print("Invalid Value")
            else:
                print(curve_fit(students, attribute, degree))
        elif command == 'H':
            attribute = input("Please enter the attribute you want to use for plotting: ")
            if len(students) == 0:
                print("Empty list.")
            elif attribute not in students[0]:
                print("Invalid Value")
            else:
                histogram(students, attribute)


if __name__ == '__main__':
    text_ui()
