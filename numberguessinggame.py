import random

random_number=random.randint(0,10)
attempt=3

while attempt>0:
    user_input=int(input("Please enter any number from 0 to 10- "))
    attempt-=1
    if user_input==random_number:
        print("you have guessed correct number!")
        break
    else:
        print("you have guessed worng number.")
        if attempt!=0:
            print(attempt,"attempt/attempts left")
        else:
            print("Game over!!")
            print("Correct number was ",random_number)