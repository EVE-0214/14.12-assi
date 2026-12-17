# from qrcodeproject import check_vehicle

# check_vehicle("dfds","fds")

import random 

gg= ['rock','sissors','paper']


player =input(">>").lower()

computer= random.choice(gg)
print("computer choice",computer)

if player == computer:
    print("Draw!")
elif (player == "rock" and computer == 'sissors') or \
      (player == "paper" and computer == "rock") or \
        (player == "sissors" and computer == "paper"):
      print("You win")
elif player in gg:
     print("computer win")
else:
     print("invalid ")
      