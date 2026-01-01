import random
number=random.randint(0,50)
chances=3
attempt=1

while attempt<=chances:
    user_guess=int(input("Guess a number between 0 to 50 "))
    if user_guess==number:
        print(f"🎉 Congrats! your guess was correct.The number is {number}")
        break
    elif user_guess<number:
        print(f"Sorry! Your Guess is too low.")
    else:
        print(f"Sorry! Your Guess is too high.")
    print(f"You have only {chances-attempt} left.")
    attempt+=1
if attempt>chances:
    print(f"Sorry! you have lost all your chances and the correct number is {number}")



