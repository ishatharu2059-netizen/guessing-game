import random

def play_game():
    lucky_num=random.randint(1,50)
    attempts = 0
    while attempts < 5:
        user_num=int(input("enter the lucky number:"))
        attempts += 1
        if user_num==lucky_num:
            print("you won. Game over!!")
            break
        elif user_num < lucky_num:
            print("Too low :")
        else:
            print("Too high:")
        if attempts == 5 and user_num != lucky_num:
            print("sorry ! You used all 5 attempts.")
            print("sorry! You used all 5 attempts.")
           
    print("Thank you for playing.")

play_game()