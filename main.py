import random

secret = random.randint(1, 30)
attempts = 0

print("START GUESS")
print("Guess a number from 1 to 30!")

while True:
    guess = input("Your guess: ")

    if not guess.isdigit():
        print("Enter a number!")
        continue
    guess = int(guess)
    attempts += 1
    if guess < secret:
        print("Too low!")
    elif guess > secret:
        print("Too high!")
    else:
        print("YOU WON!")
        print("Attempts:", attempts)
        break
print("Thanks for playing STAR GUESS!")
print("Hope you enjoyed the game!")
print("See you next time!")
