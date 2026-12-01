from random import randint

num_guesses = 0
MAX_GUESSES = 7
num_to_guess = randint(1, 100)

print(f"You have {MAX_GUESSES} guesses")

while num_guesses < 7:
    num_guesses += 1
    guess = int(input(f"Guess {num_guesses} of {MAX_GUESSES}: Enter a number between 1 and 100: "))

    if guess == num_to_guess:
        print("Success!")
        break
    elif guess > num_to_guess:
        print("Too high")
    else:
        print("Too low")
    # end of if

    if num_guesses == 7:
        print("You're out of guesses, it was", num_to_guess)
    # end of if
# end of loop

