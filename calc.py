def add(first_number, second_number):
    """Return the sum of two numbers."""
    return first_number + second_number


def subtract(first_number, second_number):
    """Return the second number subtracted from the first number."""
    return first_number - second_number


def divide(first_number, second_number):
    """Return the first number divided by the second number."""
    if second_number == 0:
        raise ValueError("Cannot divide by zero")
    return first_number / second_number
