# GUESS THE NUMBER
"""
import random
target = random.randint(1,100)
while True:
    userchoice = int(input("Guess the Target or Quit(Q) : "))
    if(userchoice == "Q"):
        break
    if(userchoice == target):
        print("Success : Correct Guess !! ")
        break
    elif(userchoice < target):
        print("Your number wass too small. Take a Bigger guess...")
    else:
        print("Your number was too big. Take a Smaller guess...")


print("--------GAME OVER------")  """     





# RANDOM PASSWORD GENERATOR

import random
import string
pass_len = 6
charValues = string. ascii_letters + int.digits +string.punctuation

password = "".join([random.choice(charValues) for i in range(pass_len)])
#for i in range (pass_len):
  # password += random.choice(charValues)


print("Your random password is :  ",password) 
