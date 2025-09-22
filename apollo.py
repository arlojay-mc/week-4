"""
Author: Arlo Virta
Date: 2025/09/22
Description: Simple command-line quiz question relating to the Apollo launch
"""

year = input("What year did Apollo land on the moon?- ")

if year.isnumeric():
    year = int(year)
    distance = year - 1969 # no abdominal muscles (abs())

    if distance == 0:
        print(f"Spot on! Your answer of {year} is correct for the year of the Apollo launch.")
    elif distance == 1 or distance == -1:
        print(f"Close! 1969 was the correct answer. You were only 1 year off.")
    else:
        print(f"Nope! {year} is the wrong answer, sorry.")
else:
    print(f"Please enter a valid number! \"{year}\" is not a valid year.")