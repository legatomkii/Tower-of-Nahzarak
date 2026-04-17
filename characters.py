from weapons import *
from healthbars import HealthBar

#creates class for both the player and enemies
class Character:
    def __init__(self, name: str, health: int, damage: int, accuracy: int, dodge: int):
        self.name = name
        self.health = health
        self.health_max = health
        self.damage = damage
        self.weapon = fists
        self.accuracy = accuracy
        self.dodge = dodge

    #function for attacking for all characters
    def attack(self, target):
        hit_chance = self.accuracy + random.randint(1, 10)
        dodge_chance = target.dodge + random.randint(1, 10)
        if hit_chance > dodge_chance:
            target.health -= self.weapon.damage
            target.health = max(target.health, 0)
            target.health_bar.update()
            print(f"{self.name} attacks {target.name} with their {self.weapon.name} and hits for {self.weapon.damage} damage!")
        else:
            print(f"{self.name} attacks {target.name} with their {self.weapon.name} but misses!")
#creates the player character
class Hero(Character):
    def __init__(self, name: str, health: int):
        super().__init__(name=name, health=health, damage=0)
        self.health_bar = HealthBar(self, color = "green")
    
#method for characters to equip new weapons
    def equip(self, weapon):
        self.weapon = weapon
        print(f"{self.name} equips {weapon.name}.")

#method for characters to drop current weapon and revert to their fists
    def drop(self):
        if self.weapon == fists:
            print(f"{self.name} has no weapon to drop.")
            return
        else:
            print(f"{self.name} drops {self.weapon.name}.")
            self.weapon = fists
    
#creates class for enemies
class Enemy(Character):
    def __init__(self, name: str, health: int, weapon):
        super().__init__(name=name, health=health, damage=0)
        self.weapon = weapon
        self.health_bar = HealthBar(self, color = "red")

#experimental class for an enemy type
class Wraith(Enemy):
    def __init__(self, name: str, health: 10, weapon=ghostly_claws):
        super().__init__(name=name, health=health, weapon=weapon)

class Goblin(Enemy):
    def __init__(self, name: str, health: 4, weapon=fists):
        super().__init__(name=name, health=health, weapon=weapon)