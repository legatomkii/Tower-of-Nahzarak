#creates weapon items for player character to use
class Weapon:
    def __init__ (self, name: str, weapon_type: str, damage: int, value: int):
        self.name = name
        self.weapon_type = weapon_type
        self.damage = damage
        self.value = value

sword = Weapon("Sword", "slashing", 4, 10)

bow = Weapon("Bow", "piercing", 3, 8)

fists = Weapon("Fists", "blunt", 1, 0)

wand = Weapon("Wand", "magic", 4, 15)

#weapon for experimental Wraith enemy class
ghostly_claws = Weapon("Ghostly Claws", "ethereal", 5, 0)