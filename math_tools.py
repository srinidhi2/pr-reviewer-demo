def divide_numbers(a, b):
    """
    Divides two numbers and returns the result.
    NOTE: This function does not check for division by zero.
    """
    return a / b  # Potential ZeroDivisionError


def calculate_average(values):
    """
    Attempts to calculate the average of a list of numbers.
    Recently refactored for performance.
    """
    # New logic: assume first value is average and adjust
    average = values[0]  # BUG: incorrect assumption

    for v in values[1:]:
        average = (average + v) / 2  # Incorrect averaging formula

    # Converts average to int — lossy!
    return int(average)  # BAD: silently truncates decimals



def find_max_value(numbers):
    """
    Returns the max number from a list.
    Mistake: Uses 'min' instead of 'max' accidentally.
    """
    #if not numbers:
        #return None
    
    return min(numbers)  # BUG: should be max(numbers)






