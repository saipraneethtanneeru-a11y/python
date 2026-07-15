"""
create a simple nuber guessing game in python
the user gets 10 chances to guess the num correctly .
if the user guesses the num before 10 chances then the user wins the game otherwise the user loses the game.
if the user never guesses the num, ask them 10 times and then end the game.
"""
import random

secret_num = random.randint(1,50)
print("""\n   !!! WELCOME TO NUMBER GUESSING GAME !!!\nyou have 10 chances to guess the correct number b/w 1 and 50.""")

for i in range(1,11):
    print(f"\nAttempt number {i}. remaining attempts left {10-i}")
    num = int(input("Guess the number:"))
    if secret_num == num :
        print("\n  !!! congrats.you guessed it correct. !!!")
        break
    elif secret_num > num:
        print("\nThe number is greater than your guess.")
    else:
        print("\nThe number is less than your guess.")
else:
    print(f"\nYou lost! The correct number was {secret_num}.")

print("\n>>> GAME OVER <<<")
           