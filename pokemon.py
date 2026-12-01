class P13kemon:
    def __init__(self, name, attack, defense, hp):
        self.name = name
        
        if 50 < attack < 200:
            self.attack = attack
        else:
            print("Attack value must be between 50 and 200.")
        self.defense = 250 - attack
    if hp > 0:
        self.hp = hp

    def attack(self):
        print(f"{self.name} attacks with {self.type} type!")
