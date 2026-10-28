# ECOR 1031 Lab 5

import math

__author__ = "Mark Paul"
__student_number__ = "100823088"

# ======================================================
# Exercise 1

def tip(meal_cost: float, satisfaction: int) -> float:
    if satisfaction == 1:
        return meal_cost * 0.20
    elif satisfaction == 2:
        return meal_cost * 0.15
    else:
        return meal_cost * 0.05


# ======================================================
# Exercise 2

def multiply_uniques(a: int, b: int, c: int) -> int:
    if a == b == c:
        return 1
    elif a == b:
        return c
    elif a == c:
        return b
    elif b == c:
        return a
    else:
        return a * b * c


# ======================================================
# Exercise 3

def area_of_disk(radius: float) -> float:
    return math.pi * radius ** 2


def distance(x1: int, y1: int, x2: int, y2: int) -> float:
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)


def area_of_circle(xc: int, yc: int, xp: int, yp: int) -> float:
    return area_of_disk(distance(xc, yc, xp, yp))


# ======================================================
# Exercise 4

def parrot_trouble(talking: bool, hour: int) -> bool:
    return talking and (hour < 7 or hour > 20)


# ======================================================
# Exercise 5

def alarm_clock(day: int, vacation: bool) -> str:
    if day == 0 or day == 6:
        return "off" if vacation else "10:00"
    else:
        return "10:00" if vacation else "7:00"


# ======================================================
# Exercise 6

def close_far(a: int, b: int, c: int) -> bool:
    return ((abs(a - b) <= 1 and abs(a - c) >= 2 and abs(b - c) >= 2)
            or (abs(a - c) <= 1 and abs(a - b) >= 2 and abs(b - c) >= 2))


# ======================================================
# Exercise 7

def blackjack(a: int, b: int) -> int:
    if a > 21 and b > 21:
        return 0
    elif a > 21:
        return b
    elif b > 21:
        return a
    else:
        return max(a, b)


# ======================================================
# Exercise 8

def assistance(income: float, children: int) -> float:
    if income < 20000:
        return 2000 * children
    elif income < 30000 and children >= 2:
        return 1000 * children
    elif income < 40000 and children >= 3:
        return 1500 * children
    else:
        return 0
