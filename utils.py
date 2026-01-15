import random

def generate_number(start=1, end=100):
    """
    Generate a random integer between start and end.
    Default range is 1 to 100.
    """
    return random.randint(start, end)


def check_guess(user_guess, secret_number):
    """
    Compare user guess with the secret number.
    Returns a message: 'low', 'high', or 'correct'
    """
    if user_guess < secret_number:
        return "low"
    elif user_guess > secret_number:
        return "high"
    else:
        return "correct"
