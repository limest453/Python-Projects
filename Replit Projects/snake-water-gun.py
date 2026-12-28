from random import randint
computer = ""
print("Welcome to the snake water gun robot!")
print("\nSelect one of the below items")
player = input("1. Snake\n2. Water\n3. Gun\n\nChoose either 1, 2 or 3")
if player == "1":
  player = "snake"
elif player == "2":
  player = "water"
elif player == "3":
  player = "gun"
print("\nyour choice is", player)
number = randint(1,3)
if number == 1:
  computer = "snake"
elif number == 2:
  computer = "water"
elif number == 3:
  computer = "gun"
print("computer's choice is", computer)
if player == computer:
  print("IT'S A TIEE!")
  print("Try again")
elif player == "snake":
  if computer == "water":
    print("YOU LOSE,", computer, "cover", player)
  else:
    print("YOU WIN,", player, "crushes", computer)
elif player == "water":
  if computer == "snake":
    print("YOU WINN,", player, "splashes", computer)
  else:
    print("YOU LOSEE,", player, "get sucked up by", computer)
elif player == "gun":
  if computer == "water":
    print("YOU WINN,", player, "sucks up", computer)
  else:
    print("YOU LOSSE,", computer, "get crushed by", player)