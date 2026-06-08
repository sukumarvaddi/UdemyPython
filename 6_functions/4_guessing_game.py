import random

def get_integer(prompt):
    while True:
        temp = input(prompt)
        if temp.isnumeric():
            return int(temp)
        else: print("Please enter a valid integer.")

maximumNumber = 1000
answer = random.randint(1, maximumNumber)

guess = ""

while guess != answer:
    guess = get_integer("Guess the number: ")
    if guess < answer:
        print("Your guess is too low.")
    elif guess == answer:
        print("Congratulations! You guessed the number! The guess is {0}".format(guess))
    else:
        print("Your guess is too high.")
print("The answer was {0}".format(answer))
