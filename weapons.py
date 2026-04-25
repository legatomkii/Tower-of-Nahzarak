#creates weapon items for player character to use
class Weapon:
    def __init__ (self, name: str, weapon_type: str, damage: int, accuracy: int):
        self.name = name
        self.weapon_type = weapon_type
        self.damage = damage
        self.accuracy = accuracy

sword = Weapon("Sword", "slashing", 4, 5)

axe = Weapon("Axe", "slashing", 6, 2)

claymore = Weapon("Claymore", "slashing", 8, 1)

bow = Weapon("Bow", "piercing", 3, 6)

fists = Weapon("Fists", "blunt", 1, 0)

wand = Weapon("Wand", "magic", 4, 5)

test_sword = Weapon("Test Sword", "slashing", 999, 999)

#weapon for experimental Wraith enemy class
ghostly_claws = Weapon("Ghostly Claws", "ethereal", 5, 2)