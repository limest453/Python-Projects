import time
print("Hello, welcome to the quiz!!")
time.sleep(2)
print("")
answer = input("Are you ready to play the quiz? (y/n)" )
print("")
print("")
score = 0
totalQ = 3
if answer.lower() == "y":
  answer = input("What is the most famous programming language?" )
  if answer.upper() == "JAVASCRIPT":
    score += 1
    time.sleep(1)
    print("correct!")
  else:
    time.sleep(1)
    print("incorrect!")
  print("")
  answer = int(input("What is 807 + 6578? "))
  if answer == 7385:
    score += 1
    time.sleep(1)
    print("correct!")
  else:
    time.sleep(1)
    print("incorrect!")
  print("")
  answer = input("What is the capital of India? ")
  if answer.upper() == "NEW DELHI" or "DELHI" or "NEWDELHI":
    score += 1
    time.sleep(1)
    print("correct!")
  else:
    time.sleep(1)
    print("incorrect!")
else:
  print("Well, run this again when your ready!")
time.sleep(2)
print("Thank you for playing, your score is", score)
print("")
time.sleep(1)
marks = (score/totalQ) * 100
print("You got", marks, "% correct!")