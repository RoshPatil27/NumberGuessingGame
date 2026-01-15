from utils import generate_number, check_guess

def number_guessing_game():
    print("Welcome to the Number Guessing Game!")
    print("I have selected a number between 1 and 100.")
    
    secret_number = generate_number()
    attempts = 0
    guess = None

    while guess != secret_number:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1
            result = check_guess(guess, secret_number)

            if result == "low":
                print("Too low! Try again.")
            elif result == "high":
                print("Too high! Try again.")
            else:
                print(f"Congratulations! You guessed the number {secret_number} in {attempts} attempts.")
                break
        except ValueError:
            print("Invalid input! Please enter an integer.")

if __name__ == "__main__":
    number_guessing_game()
    print("Thanks for playing!")