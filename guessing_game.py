import random
from art import logo
print(logo)
print("Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 100")
chosen_number = random.choice(range(1,101))
def checker(guessed):
    if guessed > chosen_number:
        print("Too High!")
        print("Guess again!")
        return 2
    elif guessed < chosen_number:
        print("Too Low!")
        print("Guess again!")
        return 0
    elif guessed == chosen_number:
        print(f"You are correct! The number I thought of was indeed {chosen_number}!")
        return 1
level = input("Choose a difficulty: Type 'easy' or 'hard': ")
if level.lower() == "easy":
    attempts = 10
elif level.lower() == "hard":
    attempts = 5
guessing = True
while guessing:
    print(f"You've got {attempts} attempts remaining to guess the number")
    guess = int(input("Make a guess: "))
    if guess!= chosen_number:
        attempts-=1
    if attempts > 0:
        check = checker(guess)
        if check == 1:
            guessing = False
    elif attempts == 0:
        print("You're out of guesses! You lose...")
        print(f"However, the number I thought of was {chosen_number}")
        guessing=False

