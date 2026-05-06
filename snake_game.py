# 1 for snake
# -1 for water
# 0 for gun


# -- only 3 cases, player win
# Player = Gun, Computer = Snake ✅
# Player = Water, Computer = Gun ✅
# Player = Snake, Computer = Water ✅


# 3 options: Snake 🐍, Water 💧, Gun 🔫

# Rules:
# Snake pani peeta hai → Snake beats Water
# Pani gun ko dooba deta hai → Water beats Gun
# Gun snake ko maarta hai → Gun beats Snake


# **Flow:**
# ```
# User types "s"
#     ↓
# youDict → 1 (comparison)
#     ↓
# conditions check: 1 vs computer
#     ↓
# reverseDict → "Snake" (print)
# Simple reason: Numbers se compare karna easy, Names se print karna easy! 💡




import random
# comp take random choice
computer = random.choice([-1,0,1])
# user take number
yourstr = input("Enter your choice: ")
# convert s,w,g into number (for comparison)
youDict = {"s":1, "w":-1, "g":0}
# convert num into readable name (for print)
reverseDict = {1:"Snake",-1:"Water",0:"Gun"}

# you=youDict["s"] = 1
you=youDict[yourstr]

# print on screen
print(f"You chose {reverseDict[you]}\nComputer chose {reverseDict[computer]}")

# draw condition 
if(computer==you):
  print("Its draw")
  
# 3 win cases and 3 lose cases
else:
  # snake and water
  if(you==1 and computer==-1):
    print("You win")
  # water and gun
  elif(you==-1 and computer==0):
    print("You win")
  # gun and snake
  elif(you==0 and computer==1):
    print("You win")
  # snake and gun
  elif(you==1 and computer==0):
    print("You lose")
  # water and snake
  elif(you==-1 and computer==1):
    print("You lose")
  # gun and water
  elif(you==0 and computer==-1):
    print("You lose")
  else:
    print("GAME END!")
    
    
    
    
  # ----->>>> CLEAN SOLUTION
  # if(you==1 and computer==-1):
  #   print("You win")
  # elif(you==-1 and computer==0):
  #   print("You win")
  # elif(you==0 and computer==1):
  #   print("You win")
  # else:
  #   print("You lose!")
    