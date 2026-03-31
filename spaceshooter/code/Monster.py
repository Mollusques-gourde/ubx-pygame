class attack() :

    def bite(self):
        print(f"The monster bites")
    def strike(self):
        print(f"The monster strikes")
    def slash(  self):
        print(f"The monster slashes")
    def kick(self):
        print(f"The monster kicks")

attack_set = attack()

class monster :
    def __init__(self, attack_method = attack_set.bite) :
        self.health = 90
        self.energy = 40
        self.attack = attack_method

    def __str__(self) :
        return f"monster health : {self.health} and energy : {self.energy}"

    
    def move(self, speed):
        print(f"monster move at a speed of {speed}")
    
    def get_damage(self, damage):
        self.health -= damage

class Hero :
    def __init__(self, name) :
        self.name = name
        self.health = 100
        self.energy = 50
        self.attack = attack_set.strike

class scorpion(monster) :
    def __init__(self, health, energy) :
        super().__init__(health, energy)
    def posionattack(self):
        print(f"The scorpion uses poison attack")
monster1 = monster()
print(monster1)
monster1.attack()