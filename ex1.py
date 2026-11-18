password = ""
while password != "python123":
    password = input("Enter password: ")
print("access granted")

def reverse_string(s):
    reversed_s = ""

    for char in s:
        reversed_s = char + reversed_s
    return reversed_s
