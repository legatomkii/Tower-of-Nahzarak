#imports
import os
import sys
import tkinter as tk
import characters
from rooms import rooms
import weapons
import healthbars
import random

#Load Bundled Resources for PyInstaller installation
# def resource_path(file_name):
#     base_path = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
#     return os.path.join(base_path, file_name)

#game startup - creating basic variables
inventory = []
current_room = 'Outside'
visited_rooms = ['Outside']
player = characters.Hero("Hero", 10)

#prints a main menu and available commands
def show_menu():
    print('''
    Tower of Nahzarak
    ==========
    Commands:
    go [direction]
    get [item]
    attack [enemy]
    look around
    ''')

#shows location and inventory
def details():
    print('==========')
    print(f"Current Location: {current_room}")
    print(f"Inventory: {inventory}")
    print(player.health_bar.draw())
    print(f"Command List: Input 'commands'")
    print('==========')

#shortened command list for player to call as reminder
def commands():
    print('''
    ==========
    Commands:
    go [direction]
    get [item]
    use [object]
    look around
    ''')

#combat menu
def combat_menu():
    print('''
    ==========
    Commands:
    attack
    look around
    use [item]
    equip [weapon]
    run [direction]
    ''')

#pickup items
def pickup_items():
    pass

#clear terminal to keep clean
def clear_terminal():
    os.system('cls' if os.name == 'nt' else 'clear')

#creating random encounters
def random_encounter():
    encounter_chance = random.randint(1, 100)
    #encounter percentage chance
    if encounter_chance <= 20:  # 20% chance of encounter
        enemies = ["Test Wraith", "Test Goblin"]
        #enemy weighting for random chance - if items for completing the game are required, this should increase
        enemy = random.choice(enemies)
        print(f"A wild {enemy} appears!")
        # Handle enemy encounter logic here
        combat(self, enemy)
    else:
        continue

#handling combat logic
def combat(self, target):
    action = input("> ")
    action = action.split(" ", 1)
    if action == "attack":
        # Handle attack logic here
        pass

#main game loop
show_menu()
print("You find yourself standing outside a grand and imposing tower, its stone walls weathered and worn by time. \nThe air is thick with an eerie silence, broken only by the occasional rustle of leaves in the wind. \nThe tower's entrance looms before you, a heavy wooden door adorned with intricate carvings and a tarnished brass handle. \nYou have arrived to put an end to a cursed relic that has drained the surrounding forest of light and life, said to reside in this abandoned and long forgotten wizard's tower.")
while True:
    details()
    
    #developing action inputs - first word determines action choice, all others are direction or target
    action = input("> ")
    action = action.split(" ", 1)
    
    #handling move logic from room to room
    clear_terminal()
    if action[0] == "go":
        direction = action[1]
        if direction in rooms[current_room]:
            current_room = rooms[current_room][direction]
            print(f"You go {direction} to the {current_room}.")

            #making it so description only appears the first time you enter a room
            if current_room not in visited_rooms:
                print(rooms[current_room]["description"])
                visited_rooms.append(current_room)
        else:
            print("You can't go that way.")

    #handling pickup and interaction of items
    clear_terminal()
    elif action[0] == "get":
        if action[1] == rooms[current_room]["item"]:
            print(f"You pick up a {action[1]}.")
            inventory.append(action[1])
            rooms[current_room]["item"] = None
        else:
            print(f"You don't see a {action[1]} here."

    #handling look around command logic
    elif action[0] == "look" and action[1] == "around":
        if current_room in rooms and "description" in rooms[current_room]:
            print(rooms[current_room]["description"])

    elif action[0] == "commands":
        print (commands())
    
    #catch-all case
    else:
        print("Unknown command. Please try again.")

#victory condition


#loss condition
