numbers = []

for i in range(3):
    num = int(input(f"Enter the {i+1} number: "))
    numbers.append(num)
print("Numbers entered: ", numbers)
print("Sum: ", sum(numbers))
print("Largest number: ", max(numbers))

List1 = [3,4,5]
List2 = List1.copy()
List2.append(6)
print(List1)
print(List2)

#2 List2 = List1 does not create a new list it assigns the memory address of list1 to list2
