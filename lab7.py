# ECOR 1031 Lab 7

import lab6

__author__ = "Mark Paul"
__student_number__ = "100823088"


# ======================================================
# Test add_up()

def test_add_up():
    failed = 0

    # Test 1
    try:
        result = lab6.add_up(1)
        assert type(result) is float, "add_up(1) returned the wrong type"
        assert abs(result - 1.0) < 0.001, "add_up(1) should return 1.0"
    except Exception as error:
        failed += 1
        print("add_up(1) failed:", error)

    # Test 2
    try:
        result = lab6.add_up(2)
        assert type(result) is float, "add_up(2) returned the wrong type"
        assert abs(result - 2.5) < 0.001, "add_up(2) should return 2.5"
    except Exception as error:
        failed += 1
        print("add_up(2) failed:", error)

    # Test 3
    try:
        result = lab6.add_up(5)
        assert type(result) is float, "add_up(5) returned the wrong type"
        assert abs(result - 8.7) < 0.001, "add_up(5) should return 8.7"
    except Exception as error:
        failed += 1
        print("add_up(5) failed:", error)

    return failed

# ======================================================
# Test years_to_double()

def test_years_to_double():
    failed = 0

    # Test 1
    try:
        result = lab6.years_to_double(10000, 5.0)
        assert type(result) is int, "Incorrect return type"
        assert result == 15, "Expected 15 years"
    except Exception as error:
        failed += 1
        print(error)

    # Test 2
    try:
        result = lab6.years_to_double(100, 100.0)
        assert result == 1, "Expected 1 year"
    except Exception as error:
        failed += 1
        print(error)

    # Test 3
    try:
        result = lab6.years_to_double(100, 1.0)
        assert result == 70, "Expected 70 years"
    except Exception as error:
        failed += 1
        print(error)

    return failed

# ======================================================
# Test replicate()

def test_replicate():
    failed = 0

    # Test 1
    try:
        result = lab6.replicate('a')
        assert type(result) is str, "replicate('a') returned the wrong type"
        assert result == 'a', "replicate('a') should return 'a'"
    except Exception as error:
        failed += 1
        print("replicate('a') failed:", error)

    # Test 2
    try:
        result = lab6.replicate('abc')
        assert type(result) is str, "replicate('abc') returned the wrong type"
        assert result == 'abcabcabc', "replicate('abc') should return 'abcabcabc'"
    except Exception as error:
        failed += 1
        print("replicate('abc') failed:", error)

    # Test 3
    try:
        result = lab6.replicate('')
        assert type(result) is str, "replicate('') returned the wrong type"
        assert result == '', "replicate('') should return ''"
    except Exception as error:
        failed += 1
        print("replicate('') failed:", error)

    return failed

# ======================================================
# Test repeat_separator()

def test_repeat_separator():
    failed = 0

    # Test 1
    try:
        result = lab6.repeat_separator('Word', 'X', 3)
        assert type(result) is str, "repeat_separator('Word', 'X', 3) returned the wrong type"
        assert result == 'WordXWordXWord', "repeat_separator('Word', 'X', 3) should return 'WordXWordXWord'"
    except Exception as error:
        failed += 1
        print("repeat_separator('Word', 'X', 3) failed:", error)

    # Test 2
    try:
        result = lab6.repeat_separator('This', 'And', 2)
        assert type(result) is str, "repeat_separator('This', 'And', 2) returned the wrong type"
        assert result == 'ThisAndThis', "repeat_separator('This', 'And', 2) should return 'ThisAndThis'"
    except Exception as error:
        failed += 1
        print("repeat_separator('This', 'And', 2) failed:", error)

    # Test 3
    try:
        result = lab6.repeat_separator('This', 'And', 1)
        assert type(result) is str, "repeat_separator('This', 'And', 1) returned the wrong type"
        assert result == 'This', "repeat_separator('This', 'And', 1) should return 'This'"
    except Exception as error:
        failed += 1
        print("repeat_separator('This', 'And', 1) failed:", error)

    return failed

# ======================================================
# Test has_pair()

def test_has_pair():
    failed = 0

    # Test 1
    try:
        result = lab6.has_pair('abccd', 'c')
        assert type(result) is bool, "has_pair('abccd', 'c') returned the wrong type"
        assert result == True, "has_pair('abccd', 'c') should return True"
    except Exception as error:
        failed += 1
        print("has_pair('abccd', 'c') failed:", error)

    # Test 2
    try:
        result = lab6.has_pair('abcdc', 'c')
        assert type(result) is bool, "has_pair('abcdc', 'c') returned the wrong type"
        assert result == False, "has_pair('abcdc', 'c') should return False"
    except Exception as error:
        failed += 1
        print("has_pair('abcdc', 'c') failed:", error)

    # Test 3
    try:
        result = lab6.has_pair('aa', 'a')
        assert type(result) is bool, "has_pair('aa', 'a') returned the wrong type"
        assert result == True, "has_pair('aa', 'a') should return True"
    except Exception as error:
        failed += 1
        print("has_pair('aa', 'a') failed:", error)

    return failed


# ======================================================
# Main script

if __name__ == "__main__":
    print("add_up failed tests:", test_add_up())
    print("years_to_double failed tests:", test_years_to_double())
    print("replicate failed tests:", test_replicate())
    print("repeat_separator failed tests:", test_repeat_separator())
    print("has_pair failed tests:", test_has_pair())
