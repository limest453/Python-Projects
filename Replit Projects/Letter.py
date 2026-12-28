answer = input("What is A in the chinese alphabet?")
correct = "诶"
maybe = "贼德"
if correct not in answer:
  print("Incorrect, try again")
  print(" Hint = the answer is 贼德 (maybe)")
else:
  print("CORRECT! THE ANSWER IS 诶!")