import random
import time
words = ["Volcano", "Aliance", "Government", "Political", "Mortal", "Responsive", "Secondary", "Wednesay", "Mostrising", "Fiesta"]
word = random.choice(words)
name = input("Please enter the player's name.")
print("")
guessedletters = " "
chance = 13

print("Ok! Let's guess the word!")
print("")
print("Remeber, the word starts with a capital letter!")
print("")
while chance > 0:
  guess = input("Guess the letter of the word!!")
  guessedletters += guess
  wrong = 0
  for letter in word:
    if letter in guessedletters:
      print(letter)
    else:
      print("_")
      wrong += 1
  if wrong == 0:
    print("Congratulations," , name , "YOU HAVE WON!!")
    print("")

    print("The word is...")
    print("")
    print("(Drumroll)")
    print("")
    print(word)
    break
  if guess not in word:
    chance -= 1
    print("Wrong guess, that letter is not in the word")
    print("")
  if chance == 0:
    print("Congratulations!")
    print("")
    time.sleep(2)
    print("(Drumroll)")
    print("")
    time.sleep(2)
    print("YOU HAVE RUN OUT OF CHANCES AND LOST!!")