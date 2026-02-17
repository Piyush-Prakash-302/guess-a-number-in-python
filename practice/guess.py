import random

def play_guessing_game():
    lower, upper = 1, 100
    secret = random.randint(lower, upper)
    attempts = 0

    print(f"Welcome to the Number Guessing Game!\nGuess a number between {lower} and {upper}.")

    while True:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < secret:
                print("Too low, try again.\n")
            elif guess > secret:
                print("Too high, try again.\n")
            else:
                print(f" Correct! You guessed {secret} in {attempts} attempts.")
                break
        except ValueError:
            print("Invalid input. Please enter a number.")

if __name__ == "__main__":
    play_guessing_game()