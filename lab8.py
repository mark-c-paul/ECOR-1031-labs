# ECOR 1031 - Lab 8

__author__ = "Mark Paul"
__student_number__ = "100823088"

# ======================================================
# Exercise 1

def middle_way(list1: list[int], list2: list[int]) -> list[int]:
    """Return a new list containing the middle elements of list1 and list2.
    
    Both parameters must be lists of exactly three integers.
    
    >>> middle_way([1, 2, 3], [4, 5, 6])
    [2, 5]
    """
    return [list1[1], list2[1]]

# ======================================================
# Exercise 2

def make_ends(nums: list[int]) -> list[int]:
    """Return a new list containing the first and last elements of nums.
    
    nums must not be empty.
    
    >>> make_ends([4, 5, 6, 7])
    [4, 7]
    """
    return [nums[0], nums[-1]]

# ======================================================
# Exercise 3

def common_end(list1: list[int], list2: list[int]) -> bool:
    """Return True if list1 and list2 share the same first element, the same
    last element, or if both their first and last elements are the same.
    Otherwise return False. Neither list may be empty.
    
    >>> common_end([1, 2, 3], [1, 5, 3])
    True
    >>> common_end([1, 2, 3], [4, 5, 6])
    False
    """
    return list1[0] == list2[0] or list1[-1] == list2[-1]

# ======================================================
# Exercise 4

def count_evens(nums: list[int]) -> int:
    """Return the number of even integers in nums.
    
    >>> count_evens([2, 1, 2, 3, 4])
    3
    >>> count_evens([])
    0
    """
    count = 0
    for num in nums:
        if num % 2 == 0:
            count = count + 1
    return count

# ======================================================
# Exercise 5

def big_diff(nums: list[int]) -> int:
    """Return the difference between the largest and smallest integers in nums.
    
    nums must contain at least two integers.
    
    >>> big_diff([10, 3, 5, 6])
    7
    """
    smallest = nums[0]
    largest = nums[0]
    for num in nums:
        if num < smallest:
            smallest = num
        if num > largest:
            largest = num
    return largest - smallest

# ======================================================
# Exercise 6

def has22(nums: list[int]) -> bool:
    """Return True if nums contains two consecutive 2's, otherwise False.
    
    >>> has22([1, 2, 2, 3])
    True
    >>> has22([4, 2, 3, 2])
    False
    """
    result = False
    for i in range(len(nums) - 1):
        if nums[i] == 2 and nums[i + 1] == 2:
            result = True
    return result

# ======================================================
# Exercise 7

def centered_average(nums: list[int]) -> float:
    """Return the centered average of nums: the mean of all integers except
    one copy of the smallest and one copy of the largest value.
    
    nums must contain at least three integers.
    
    >>> centered_average([1, 1, 5, 5, 10, 8, 7])
    5.2
    """
    smallest = min(nums)
    largest = max(nums)
    total = 0
    skip_smallest = False
    skip_largest = False
    for num in nums:
        if num == smallest and not skip_smallest:
            skip_smallest = True
        elif num == largest and not skip_largest:
            skip_largest = True
        else:
            total = total + num
    return total / (len(nums) - 2)

# ======================================================
# Exercise 8

def bank_statement(transactions: list[float]) -> list[float]:
    """Return a new list with the total deposits, total withdrawals (negative),
    and current balance, each rounded to two decimal places.
    
    transactions must contain at least one number.
    
    >>> bank_statement([100.0, -20.0, 50.0])
    [150.0, -20.0, 130.0]
    """
    deposits = 0.0
    withdrawals = 0.0
    for amount in transactions:
        if amount > 0:
            deposits = deposits + amount
        else:
            withdrawals = withdrawals + amount
    balance = deposits + withdrawals
    return [round(deposits, 2), round(withdrawals, 2), round(balance, 2)]

# ======================================================
# Exercise 9

def reverse(lst: list) -> list:
    """Return a new list containing the elements of lst in reverse order.
    
    >>> reverse([4, 2, 3, 2])
    [2, 3, 2, 4]
    >>> reverse([])
    []
    """
    result = []
    for i in range(len(lst) - 1, -1, -1):
        result = result + [lst[i]]
    return result



