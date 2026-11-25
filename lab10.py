# ECOR 1031 - Lab 10

__author__ = "Mark Paul"
__student_number__ = "100823088"

# ======================================================
# No submission is needed for Exercise 1

# ======================================================
# Exercise 2


def average(numbers: list[tuple[int, int, int]]) -> list[tuple[int, int, int]]:
    """
    Return a new list of tuples containing the integer average of
    each original tuple repeated three times.

    Parameter:
        numbers: A list of tuples, each containing three integers.

    Returns:
        A new list of tuples containing the integer averages,
        calculated using floor division.

    Preconditions:
        Each tuple contains exactly three integers.
    """
    result = []
    for a, b, c in numbers:
        avg = (a + b + c) // 3
        result.append((avg, avg, avg))
    return result


# ======================================================
# No submission is needed for Exercise 3

# ======================================================
# Exercise 4


def sum_x(points: set[tuple[float, float]]) -> float:
    """
    Return the sum of all x-coordinates in a set of points.

    Parameter:
        points: A set of tuples containing x and y coordinates.

    Returns:
        The sum of the x-coordinates as a floating-point number.

    Preconditions:
        Each tuple contains exactly two floats.
    """
    total = 0.0
    for x, y in points:
        total += x
    return total


# ======================================================
# No submission is needed for Exercise 5

# ======================================================
# Exercise 6


def frequency(words: list[str]) -> dict[str, int]:
    """
    Return the frequency of each word in a list.

    Parameter:
        words: A list of strings representing words.

    Returns:
        A dictionary with each word as a key and its frequency
        as an integer value.

    Preconditions:
        All elements in words are strings.
    """
    result = {}
    for word in words:
        if word in result:
            result[word] += 1
        else:
            result[word] = 1
    return result


# ======================================================
# Exercise 7


def merge_dict(dict1: dict, dict2: dict) -> dict:
    """
    Return a new dictionary containing the keys of both dictionaries.
    Add the values of shared keys without modifying either input.

    Parameters:
        dict1: The first dictionary containing integer values.
        dict2: The second dictionary containing integer values.

    Returns:
        A new dictionary containing the merged key-value pairs.

    Preconditions:
        All values in both dictionaries are integers.
    """
    result = dict1.copy()
    for key in dict2:
        if key in result:
            result[key] += dict2[key]
        else:
            result[key] = dict2[key]
    return result
