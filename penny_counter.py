"""
Author: Arlo Virta
Date: 2025/09/22
Description: Gives feedback to the user based on how many pennies they have in a jar
"""

penny_count = input("How many pennies in the jar?- ")
if penny_count.isnumeric():
    penny_count = int(penny_count)

    if penny_count < 100:
        print("You have less than a dollar.")
    elif penny_count == 100:
        print("You have exactly one dollar.")
    else:
        print("You have more than a dollar.")
    
    print(f"You have exactly ${penny_count / 100:,.2f} in the penny jar.")
else:
    print(f"Your penny count of \"{penny_count}\" is not a positive whole number!")