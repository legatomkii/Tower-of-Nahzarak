import characters
import weapons
import tkinter as tk   

#testing character creation and weapon equipping
hero = characters.Hero("Test Hero", 10)
wraith = characters.Wraith("Test Wraith", 10, weapons.ghostly_claws)
root = tk.Tk()

print(f"Hero Name: {hero.name}")
print(f"Hero Health: {hero.health}")
print(f"Hero Weapon: {hero.weapon.name}")
print(hero.attack(wraith))
print(f"Hero Health Bar: {hero.health_bar.draw()}")
print(f"Wraith Health Bar: {wraith.health_bar.draw()}")
