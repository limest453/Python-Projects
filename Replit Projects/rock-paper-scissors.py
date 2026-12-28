from random import randint
print("Welcome to the rock paper scissors bot!")
print("\nSelect one of the below items")
player = input("1. Rock\n2. Paper\n3. Scissor\n\nChoose either 1, 2 or 3")
if player == "1":
  player = "rock"
elif player == "2":
  player = "raper"
elif player == "3":
  player = "scissor"
print("\nYour choice is", player)
number = randint(1,3)
if number == 1:
  computer = "rock"
elif number == 2:
  computer = "paper"
elif number == 3:
  computer == "scissor"
print("Computer's choice is", computer)
if player == computer:
  print("IT'S A TIEEEEEEEEEEEEE")
  print("Try again")
elif player == "rock":
  if computer == "paper":
    print("YOU LOSE", computer, "covers", player)
  else:
    print("YOU WIN", player, "smashed", computer, "(You have some anger issues)")
elif player == "paper":
  if computer == "rock":
    print("YOU WINN", player, "covers", computer)
  else:
    print("YOU LOSEE", computer, "cuts", player)
elif player == "scissor":
  if computer == "paper":
    print("YOU WINN", player, "cuts", computer)
  else:
    print("YOU LOSSE", computer, "smashes", player)