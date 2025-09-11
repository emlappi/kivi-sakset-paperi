import random
from operator import truediv

# let´s ask from the user what die and how many times they want to use it
dice = int(input("What die do you want to use?\n"))
times = int(input("How many dices do you want to be thrown?\n"))

# get the random number from the die
sides = random.randint(1,dice)

# how to count the times dices have being rolleddd