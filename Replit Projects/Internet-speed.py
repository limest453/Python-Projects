print("Check in www.fast.com")
internet = float(input("What is your internet speed today"))
while internet > 0:
  if internet >= 50:
    print("Your internet speed is the best (I never get up to 50)")
  elif internet < 50 and internet >= 25:
    print("Okay, your internet is fine but there must be something wrong with your connection")
  elif internet < 25 and internet >= 10:
    print("Your speed is verrrrrrrrryyyy poor. Don't turn on your computer!!! Wait.. you already did...")
  elif internet < 10 and internet >= 3:
    print("HOW ARE YOU EVEN RUNNING THIS PROJECT, YOUR SPEED IS SUPER SLOWWWWWW!! HOW DO YOU LIVE LIKE THIS, unless your me...")
  elif internet < 3 and internet >= 1:
    print("Say bye-bye to your internet router, change your wifi.")
  break
else:
  print("please enter a valid speed, I am watching you.")
  