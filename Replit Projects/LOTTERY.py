from random import randint
score = 0
again = 0
print("Welcome to the lottery, for a chance to win lot's of money!!")
print("But beware, you might not get anything at all...")
print("\nLet's begin!")
player = int(input("\nChoose any number from 1 to 10 "))
computer = randint(1,10)
print("You chose", player)
print("The lottery number is", computer)
if player == computer:
  score += 1
  print("\nCONGRATULATIONS!! YOU GOT THE LOTTERY NUMBER!")
  print(player, "is the same as", computer,"!")
  again = int(input("Do you want to try again? (press 1 for yes and 2 for no)"))
if again == 1:
  again = 0
  player = int(input("\nChoose any number from 1 to 10 "))
  computer = randint(1,10)
  print("You chose", player)
  print("The lottery number is", computer)
  if player == computer:
    score += 1
    print("\nCONGRATULATIONS!! YOU GOT THE LOTTERY NUMBER!")
    print(player, "is the same as", computer,"!")
    again = int(input("Do you want to try again? (press 1 for yes and 2 for no)"))
  else:
    print("\nUnlucky,", player, "is not the same as", computer)
    again = int(input("Do you want to try again? (press 1 for yes and 2 for no)"))
    if again == 1:
      again = 0
      player = int(input("\nChoose any number from 1 to 10 "))
      computer = randint(1,10)
      print("You chose", player)
      print("The lottery number is", computer)
      if player == computer:
        score += 1
        print("\nCONGRATULATIONS!! YOU GOT THE LOTTERY NUMBER!")
        print(player, "is the same as", computer,"!")
        again = int(input("Do you want to try again? (press 1 for yes and 2 for no)"))
      else:
        print("\nUnlucky,", player, "is not the same as", computer)
        again = int(input("Do you want to try again? (press 1 for yes and 2 for no)"))
        if again == 1:
          x = score
          score = score*57
          print("\nYou are out of tries, your score is", x, "so you won", score, "AED!!!")
        else:
          x = score
          score = score*57
          print("\nOk then, your score is", x, "so you won", score, "AED!!!")
          print("\ntry again later")
    else:
      x = score
      score = score*57
      print("\nOk then, your score is", x, "so you won", score, "AED!!!")
      print("\ntry again later")
else:
  print("\nUnlucky,", player, "is not the same as", computer)
  again = int(input("Do you want to try again? (press 1 for yes and 2 for no)"))
if again == 1:
  again = 0
  player = int(input("\nChoose any number from 1 to 10 "))
  computer = randint(1,10)
  print("You chose", player)
  print("The lottery number is", computer)
  if player == computer:
    score += 1
    print("\nCONGRATULATIONS!! YOU GOT THE LOTTERY NUMBER!")
    print(player, "is the same as", computer,"!")
    again = int(input("Do you want to try again? (press 1 for yes and 2 for no)"))
  else:
    print("\nUnlucky,", player, "is not the same as", computer)
    again = int(input("Do you want to try again? (press 1 for yes and 2 for no)"))
    if again == 1:
      again = 0
      player = int(input("\nChoose any number from 1 to 10 "))
      computer = randint(1,10)
      print("You chose", player)
      print("The lottery number is", computer)
      if player == computer:
        score += 1
        print("\nCONGRATULATIONS!! YOU GOT THE LOTTERY NUMBER!")
        print(player, "is the same as", computer,"!")
        again = int(input("Do you want to try again? (press 1 for yes and 2 for no)"))
      else:
        print("\nUnlucky,", player, "is not the same as", computer)
        again = int(input("Do you want to try again? (press 1 for yes and 2 for no)"))
        if again == 1:
          x = score
          score = score*57
          print("\nYou are out of tries, your score is", x, "so you won", score, "AED!!!")
        else:
          x = score
          score = score*57
          print("\nOk then, your score is", x, "so you won", score, "AED!!!")
          print("\ntry again later")
    else:
      x = score
      score = score*57
      print("\nOk then, your score is", x, "so you won", score, "AED!!!")
      print("\ntry again later")
else:
  x = score
  score = score*57
  print("\nOk then, your score is", x, "so you won", score, "AED!!!")
  print("\ntry again later")