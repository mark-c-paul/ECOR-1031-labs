# ECOR 1031 Lab 4

__author__ = "Mark Paul"
__student_number__ = "100823088"

import math

# =====================================================
# Exercise 1

def area_of_disk(radius):
    return math.pi * radius ** 2


# =======================================================
# Exercise 2

LITRES_PER_GALLON = 4.54609
KMS_PER_MILE = 1.60934

def convert_to_litres_per_100_km(mpg):
    return 100 * LITRES_PER_GALLON / (mpg * KMS_PER_MILE)


# =======================================================
# Exercise 3

def accumulated_amount(principal, rate, n, time):
    return principal * (1 + rate / n) ** (n * time)


# =======================================================
# Exercise 4

def lateral_area_of_cone(height, radius):
    return math.pi * radius * math.sqrt(radius ** 2 + height ** 2)


# =======================================================
# Exercise 5

def coupon(amount_spent):
    if amount_spent < 10:
        return 0
    elif amount_spent <= 60:
        return amount_spent * 0.08
    elif amount_spent <= 150:
        return amount_spent * 0.10
    elif amount_spent <= 210:
        return amount_spent * 0.12
    else:
        return amount_spent * 0.14


# =======================================================
# Exercise 6

def bakers_party(is_weekend, pastries):
    if is_weekend:
        return pastries >= 40
    return 40 <= pastries <= 60


# =======================================================
# Exercise 7

def squirrel_play(is_summer, temperature):
    if is_summer:
        return 60 <= temperature <= 100
    return 60 <= temperature <= 90


# =======================================================
# Exercise 8

def great_42(a, b):
    return a == 42 or b == 42 or a + b == 42 or abs(a - b) == 42
