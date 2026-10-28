# ECOR 1031 Lab 6

__author__ = "Mark Paul"
__student_number__ = "100823088"

# ======================================================
# Exercise 1

def add_up(n: int) -> float:
    """
    Return the sum of the series 1/n + 2/(n-1) + ... + n/1.
    
    Parameter:
        n: A positive integer determining the number of terms
           in the series.
    
    Returns:
        The sum of the series as a floating-point number.
    
    Preconditions:
        n >= 1
    """
    total = 0.0

    for numerator in range(1, n + 1):
        denominator = n - numerator + 1
        total += numerator / denominator

    return total


# ======================================================
# Exercise 2

def fib(n: int) -> int:
    """
    Return the nth Fibonacci number.
    
    Parameter:
        n: A positive integer representing the position
            in the Fibonacci sequence.
    
    Returns:
        The Fibonacci number at position n.
    
    Preconditions:
        n >= 1
    """
    previous = 0
    current = 1

    for count in range(n):
        previous, current = current, previous + current

    return previous


# ======================================================
# Exercise 3

def years_to_double(initial: float, rate: float) -> int:
    """
    Return the number of years required to double an investment.
    
    Parameters:
        initial: The initial amount of money deposited.
        rate: The annual interest rate expressed as a percentage.
    
    Returns:
        The number of years required for the investment to
        reach at least twice its initial value.
    
    Preconditions:
        initial > 0
        rate > 0
    """
    balance = initial
    target = 2 * initial
    years = 0

    while balance < target:
        balance += balance * rate / 100
        years += 1

    return years


# ======================================================
# Exercise 4

def replicate(s: str) -> str:
    """
    Return a string repeated as many times as its length.
    
    Parameter:
        s: The string to be replicated.
    
    Returns:
        A new string containing len(s) copies of s.
    
    Preconditions:
        None.
    """
    result = ""

    for count in range(len(s)):
        result += s

    return result


# ======================================================
# Exercise 5

def repeat_separator(word: str, sep: str, n: int) -> str:
    """
    Return a string containing repeated words separated by a separator.
    
    Parameters:
        word: The string to be repeated.
        sep: The string used to separate each occurrence of word.
        n: The number of times word appears in the result.
    
    Returns:
        A string containing n occurrences of word, with sep
        placed between consecutive occurrences.
    
    Preconditions:
        len(word) >= 1
        len(sep) >= 1
        n >= 1
    """
    result = word

    for count in range(1, n):
        result += sep + word

    return result


# ======================================================
# Exercise 6

def has_pair(s: str, ch: str) -> bool:
    """
    Determine whether a string contains two consecutive occurrences
    of a specified character.
    
    Parameters:
        s: The string to search.
        ch: The character to check for consecutive occurrences.
    
    Returns:
        True if two consecutive occurrences of ch are found.
        False otherwise.
    
    Preconditions:
        len(s) >= 2
        len(ch) == 1
    """
    for index in range(len(s) - 1):
        if s[index] == ch and s[index + 1] == ch:
            return True

    return False


# ======================================================
# Main script

def main():
    # Exercise 1
    print("\nExercise 1")
    n = int(input("Enter a positive integer: "))
    print("add_up:", add_up(n))

    # Exercise 2
    print("\nExercise 2")
    n = int(input("Enter Fibonacci position: "))
    print("fib:", fib(n))

    # Exercise 3
    print("\nExercise 3")
    initial = float(input("Enter initial deposit: "))
    rate = float(input("Enter annual interest rate: "))
    print("years_to_double:", years_to_double(initial, rate))

    # Exercise 4
    print("\nExercise 4")
    s = input("Enter a string: ")
    print("replicate:", replicate(s))

    # Exercise 5
    print("\nExercise 5")
    word = input("Enter a word: ")
    sep = input("Enter a separator: ")
    n = int(input("Enter number of repetitions: "))
    print("repeat_separator:", repeat_separator(word, sep, n))

    # Exercise 6
    print("\nExercise 6")
    s = input("Enter a string: ")
    ch = input("Enter a character: ")
    print("has_pair:", has_pair(s, ch))

if __name__ == "__main__":
    main()
