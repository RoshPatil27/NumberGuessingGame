import random

class NumberGame:
    def __init__(self):
        self.number = random.randint(1, 100)
        self.attempts = 0

    def guess(self, value):
        self.attempts += 1

        if value == self.number:
            return "correct"
        elif value < self.number:
            return "low"
        else:
            return "high"