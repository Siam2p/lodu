# random Number game 

import random
Dice_rolling = True 

while Dice_rolling:
  print(random.randint(1,6))
  Play_again = input("Do you want to roll again [y/n]: ")
  if(Play_again.lower() == "y"):
    continue

  elif(Play_again.lower() == "n"):
    print("GAME OVER")
    break
  
  else:
    print("RONG NUMBER TAP")
    print("RESULT ERROR")
    print("GAME OVER")
    break

