# ECOR 1031 - Lab 9

__author__ = "Mark Paul"
__student_number__ = "100823088"

# ======================================================
# Exercise 1

def make_pi() -> list[int]:
    """Return a list containing the first three digits of pi.

    Returns:
        A list containing 3, 1, and 4, in that order.
    """
    return [3, 1, 4]


# ======================================================
# Exercise 2

def sum_list(numbers: list[int]) -> list[int | float]:
    """Find the sum, number of elements, and average of a list.

    Args:
        numbers: A list of integers, which may be empty.

    Returns:
        A list containing the sum, count, and average, in that order.
        If numbers is empty, return [0, 0, 0].
    """
    total = 0
    for number in numbers:
        total += number

    count = len(numbers)
    if count == 0:
        return [0, 0, 0]

    return [total, count, total / count]


# ======================================================
# Exercise 3

def sum13(numbers: list[int]) -> int:
    """Sum the integers, excluding every 13 and the value after each 13.

    Args:
        numbers: A list of integers, which may be empty.

    Returns:
        The sum after excluding 13s and their immediate followers.
    """
    total = 0
    for i in range(len(numbers)):
        if numbers[i] != 13 and (i == 0 or numbers[i - 1] != 13):
            total += numbers[i]

    return total


# ======================================================
# Exercise 4

def sum15(numbers: list[int]) -> int:
    """Sum integers outside sequences beginning with 1 and ending with 5.

    Each 1 is assumed to have a 5 after it. Both endpoints of each
    ignored sequence are excluded from the sum.

    Args:
        numbers: A list of integers, which may be empty.

    Returns:
        The sum of all numbers outside the ignored sequences.
    """
    total = 0
    ignoring = False

    for number in numbers:
        if number == 1:
            ignoring = True

        if not ignoring:
            total += number

        if number == 5 and ignoring:
            ignoring = False

    return total


# ======================================================
# Exercise 5

def divisors(n: int) -> list[int]:
    """Find all positive divisors of a positive integer.

    Args:
        n: A positive integer.

    Returns:
        A list of the positive divisors of n in ascending order.
    """
    result = []
    for number in range(1, n + 1):
        if n % number == 0:
            result += [number]

    return result


# ======================================================
# Exercise 6

def no_evens_zero(numbers: list[int]) -> None:
    """Remove even integers, including zero, from a list in place.

    Args:
        numbers: The list of integers to modify.

    Returns:
        None. The original list is changed to contain only odd values.
    """
    i = 0
    while i < len(numbers):
        if numbers[i] % 2 == 0:
            del numbers[i]
        else:
            i += 1


# ======================================================
# Exercise 7

def double_odd_index(numbers: list[int | float]) -> None:
    """Double values at odd indices in a list, changing it in place.

    Args:
        numbers: A list of numbers to modify.

    Returns:
        None. Values at indices 1, 3, 5, etc. are doubled.
    """
    for i in range(1, len(numbers), 2):
        numbers[i] *= 2


# ======================================================
# Exercise 8

def no_duplicates(numbers: list[int]) -> list[int]:
    """Return a new list containing each integer only once.

    Args:
        numbers: A list of integers, which may contain duplicates.

    Returns:
        A new list with duplicates removed, retaining the original
        order of each value's first appearance.
    """
    result = []
    for number in numbers:
        if number not in result:
            result += [number]

    return result
