class P13kemon:
    def __init__(self, name, attack, hp):
        self.name = name
        self.hp = hp
        self.og_hp = hp
        self.og_attack = attack

        if 50 <= attack <= 200:
            self.attack_stat = attack
        else:
            raise ValueError("Attack value must be between 50 and 200.")

        self.defense = 250 - attack

    def attack(self, opponent):
        if self.hp > 0:
            damage = 25 * self.attack_stat / opponent.defense
            opponent.hp -= damage
            if opponent.hp <= 0:
                opponent.hp = 0
            return damage 
        else:
            return 0
        
    def heal(self):
        if self.hp > 0:
            self.hp += 30
            if self.hp > self.og_hp:
                self.hp = self.og_hp

    def enhance(self):
        self.attack_stat = round(1.5 * self.attack_stat)

    def reset(self):
        self.hp = self.og_hp
        self.attack_stat = self.og_attack

    def __str__(self):
        return f"{self.name} (Attack: {self.attack_stat}, Defense: {self.defense}, HP: {self.hp}.)"


pokemon1 = P13kemon("Mina", 100, 100)

pokemon1.enhance()
print(pokemon1.attack_stat)

pokemon1.enhance()
print(pokemon1.attack_stat)

pokemon1.enhance()
print(pokemon1.attack_stat)