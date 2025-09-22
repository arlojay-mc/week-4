"""
Author: Arlo Virta
Date: 2025/09/22
Description: Mixes colors together based on user input
"""

print("This color mixer accepts three colors: red, yellow, and blue. Lowercase, case sensitive!") # no .lower() yet

red = False
yellow = False
blue = False

valid = True # awkward without functions and raising errors

first_color = input("Enter first color- ")
second_color = input("Enter second color- ")

if first_color == "red": red = True
elif first_color == "yellow": yellow = True
elif first_color == "blue": blue = True
else: valid = False

if second_color == "red": red = True
elif second_color == "yellow": yellow = True
elif second_color == "blue": blue = True
else: valid = False

if valid:
    mixed_color = "Unknown color"

    # awkward without return statements
    if red and yellow: mixed_color = "orange"
    elif red and blue: mixed_color = "purple"
    elif yellow and blue: mixed_color = "green"

    elif red: mixed_color = "red"
    elif yellow: mixed_color = "yellow"
    elif blue: mixed_color = "blue"

    print(f"Colors mixed; {first_color} + {second_color} = {mixed_color}!")
else:
    print("One or more invalid colors entered! Check that they're both part of the list and all lowercase.")