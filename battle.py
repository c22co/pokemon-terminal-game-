from p13kemon import P13kemon
from field import Field
import random 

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

direction = input("Which direction would you like to move? (up, down, left, right)")

if direction not in ["up", "down", "left", "right"]:
    print("Invalid direction. Please enter up, down, left, or right.")
else:
    result = field.move(direction)

    while result == None:
        direction = input("Which direction would you like to move? (up, down, left, right)")
        if direction not in ["up", "down", "left", "right"]:
            print("Invalid direction. Please enter up, down, left, or right.")
        else:
            result = field.move(direction)
            print(field)
            if result is None:
                print(field)
                print(f"You moved {direction}.")
    else:
        opponent = result
        print(f"You encountered {opponent.name}!")

        while player.hp > 0 and opponent.hp > 0:
            action = input("Would you like to attack or heal? (attack, heal)")
            if action == "attack":
                damage = player.attack(opponent)
                print(f"You dealt {damage} damage to {opponent.name}.")
                if opponent.hp <= 0:
                    print(f"You defeated {opponent.name}! {opponent.name} has been captured.")
                    field.grid[field.player_position[0]][field.player_position[1]] = player
                else:
                    print(f"{opponent.name} has {opponent.hp} HP left.")
            elif action == "heal":
                player.heal()
                print(f"You healed your p13kemon. It now has {player.hp} HP.")
            else:
                print("Invalid action. Please enter attack or heal.")

            damage = opponent.attack(player)
            print(f"{opponent.name} dealt {damage} damage to your p13kemon.")
            if player.hp <= 0:
                print(f"Your p13kemon has been defeated by {opponent.name}. Game over.")
            else:
                print(f"Your p13kemon has {player.hp} HP left.")

            
            
