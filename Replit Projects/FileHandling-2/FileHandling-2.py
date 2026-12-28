def Read():
  f = open("Manes_of_magic.txt")
  g = f.read()
  print(g)
  f.close()
Read()
print("")
def count():
 f = open("Manes_of_magic.txt")
 g = f.read()
 h = len(g)
 print("There are " + str(h) + " letters / commas / fullstops/ exclaimation marks/ ellipsis in this text!")
count()
print("")
def lower():
  f = open("Manes_of_magic.txt")
  g = f.read()
  cnt = 0
  for i in g:
    if i.islower():
      cnt = cnt + 1
    f.close()
  print("There are " + str(cnt) + " lower case letters in this text!")
lower()
print("")
def upper():
  f = open("Manes_of_magic.txt")
  g = f.read()
  cnt = 0
  for i in g:
    if i.isupper():
      cnt = cnt + 1
    f.close()
  print("There are " + str(cnt) + " upper case letters in this text!")
upper()