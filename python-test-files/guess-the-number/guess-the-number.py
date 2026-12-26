# Simple game: the player has 5 attempts to guess a random integer in a range.
import random


def play_game(input_fn=input, print_fn=print, randint_fn=random.randint, max_attempts=5):
    lower = int(input_fn("Enter Lower bound:- "))
    upper = int(input_fn("Enter Upper bound:- "))
    secret = randint_fn(lower, upper)
    print_fn("\n\tYou've only 5 chances to guess the integer!\n")

    for attempt in range(1, max_attempts + 1):
        guess = int(input_fn("Guess a number:- "))

        if secret == guess:
            print_fn("Congratulations you did it in ", attempt, " try")
            print_fn("\nThank you for playing the Guess the Number game!")
            return True
        if secret > guess:
            print_fn("You guessed too small!")
        elif secret < guess:
            print_fn("You Guessed too high!")

    print_fn("\nThe number is %d" % secret)
    print_fn("\tBetter Luck Next time!")
    print_fn("\nThank you for playing the Guess the Number game!")
    return False


if __name__ == "__main__":
    play_game()
