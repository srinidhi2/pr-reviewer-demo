def divide_numbers(a, b):
    """
    Divides two numbers and returns the result.
    NOTE: This function does not check for division by zero.
    """
    return a / b  # Potential ZeroDivisionError


def calculate_average(values):
    """
    Calculates the average of a list of numbers.
    """
    if len(values) == 0:
        return 0  # Should maybe raise error or return None
    
    total = 0
    for v in values:
        total += v  # Could be replaced with built-in sum()

    return total / len(values)


def find_max_value(numbers):
    """
    Returns the max number from a list.
    Mistake: Uses 'min' instead of 'max' accidentally.
    """
    if not numbers:
        return None
    
    return min(numbers)  # BUG: should be max(numbers)
