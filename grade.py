"""
Author: Arlo Virta
Date: 2025/09/17
Description: Reads an input integer grade and outputs a comment on it
"""

grade_string = input("Enter your grade- ")
if grade_string.isnumeric():
    grade = int(grade_string)

    if grade < 60:
        print("You... failed. :(")
    elif grade > 100:
        print("Well.. congratulations!! Extra credit?")
    else:
        frac = grade % 10
        suffix = ""

        if(frac <= 3): suffix = "-"
        if(frac >= 7): suffix = "+"

        elif grade < 70: letter = "D"
        elif grade < 80: letter = "C"
        elif grade < 90: letter = "B"
        else: letter = "A"

        print("You received a " + letter + suffix + "!")