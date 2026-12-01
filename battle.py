from p13kemon import P13kemon
from field import Field

user_name = input("What is your name?")
print(f"Hello, {user_name}! This game is called p13kemon. You will be playing as a p13kemon trainer and your goal is to defeat all the opponents on the grid. You will start at position (2, 2) on a 5x5 grid. You can move up, down, left, or right. If you encounter an opponent, you will have the option to attack or heal. Good luck!")
p1kemon_name = input("What is the name of your p13kemon?")
attack = int(input("What is the attack value of your p13kemon? (between 50 and 200)"))
if attack < 50 or attack > 200:
    print("Invalid attack value. Please enter a value between 50 and 200.")
else:
    player = P13kemon(p1kemon_name, attack, 100)
    field = Field(player)
    print(field) 
