import random

secret = random.randint(1, 10)
guess = 0

print("Guess a number between 1 and 10!")

while guess != secret:
    guess = int(input("Your guess: "))
    
    if guess < secret:
        print("Too low! Try again.")
    elif guess > secret:
        print("Too high! Try again.")
    else:
        print("Congratulations! You guessed it right!")