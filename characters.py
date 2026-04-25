from weapons import *
from healthbars import HealthBar
import random

import weapons

#creates class for both the player and enemies
class Character:
    def __init__(self, name: str, health=50, damage=1, accuracy=0, dodge=0):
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
        if hit_chance >= dodge_chance:
            target.health -= self.weapon.damage
            target.health = max(target.health, 0)
            target.health_bar.update()
            print(f"{self.name} attacks {target.name} with their {self.weapon.name} and hits for {self.weapon.damage} damage!")
        else:
            print(f"{self.name} attacks {target.name} with their {self.weapon.name} but misses!")
#creates the player character
#HERO WEAPON TEMPORARILY SET TO TEST SWORD FOR TESTING PURPOSES, SHOULD START WITH FISTS AND ALLOW PLAYER TO PICK UP NEW WEAPONS
class Hero(Character):
    def __init__(self, name: str = "Hero", health: int = 10):
        super().__init__(name=name, health=health, damage=1, accuracy=2, dodge=2)
        self.health_bar = HealthBar(self, color = "green")
        #THIS SHOULD BE CHANGED TO FISTS AFTER TESTING
        self.weapon = test_sword

    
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
    def __init__(self):
        self.name = "Wraith"
        self.health = 5
        self.health_max = 5
        self.weapon = ghostly_claws
        self.accuracy = 3
        self.dodge = 3
        self.health_bar = HealthBar(self, color = "red")
        self.loot = [weapons.sword, weapons.bow]
        self.rare_loot = weapons.test_sword
        self.description = "A ghostly wraith materializes before you, its ethereal form flickering and shifting as it hovers in the air. \nIts hollow eyes seem to pierce through the darkness"


class Goblin(Enemy):
    def __init__(self):
        self.name = "Goblin"
        self.health = 8
        self.health_max = 8
        self.weapon = fists
        self.accuracy = 2
        self.dodge = 1
        self.health_bar = HealthBar(self, color = "red")
        self.loot = [weapons.sword, weapons.bow]
        self.rare_loot = weapons.test_sword
        self.description = "A small and scrappy goblin scurries into view, its beady eyes glinting with mischief and malice. \nIts wiry frame is covered in rough, mottled skin, and its sharp teeth are bared in a menacing snarl as it brandishes a crude weapon, ready to attack."

class DarkMage(Enemy):
    def __init__(self):
        self.name = "Dark Mage"
        self.health = 12
        self.health_max = 12 
        self.weapon = wand
        self.accuracy = 4
        self.dodge = 2
        self.health_bar = HealthBar(self, color = "red")
        self.loot = [weapons.sword, weapons.bow]
        self.rare_loot = weapons.wand
        self.description = "A sinister dark mage emerges from the shadows, his eyes glowing with an eerie and malevolent light. \nClad in tattered robes that seem to writhe and shift with a life of their own, he wields a twisted and gnarled wand that crackles with dark energy. \nHis presence exudes an aura of dread and foreboding, as if the very air around him is tainted by his dark magic."