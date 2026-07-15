import random

print("welcome to the dice game !!!")

# while True:
#     choice =input("press 'enter' to roll the dice or 'q' to quit:")
#     if choice == 'q':
#         print("thanks for playing!!!")
#         break
#     elif choice == '':
#         die = [1,2,3,4,5,6]
#         print(random.choice(die))
#     else:
#         print("invalid input, please try again.")

while True:
    choice =input("press 'enter' to roll the dice or 'q' to quit:")
    choice = choice.strip()
    if choice == 'q':
        print("thanks for playing!!!")
        break
    elif choice == '':
        print(random.randint(1,6))
    else:
        print("invalid input, please try again.")

print("THE GAME IS OVER !!!")
