#The prefix, poly means many
#The root word morphisim means change
#Polymorphisim means many changes; to preform a task in different ways
#Methods are functions defined in the body of a class
class parrot:
  def __init__(self,name,age): # is an instance attribute
    self.name = name 
    self.age = age
  def sing(self, song): # is an instance method
   return "{} sings {}".format(self.name, song)
  def flying(self):
    return "{} is now flying".format(self.name)
animal = parrot("SQUAK the parrot", 98)
print(animal.sing("the song Middle"))
print(animal.flying())
print("")
class myname:
  def __init__(self,name,age):
    self.name = name
    self.age = age
  def read(self,book):
    return "{} is reading {}!".format(self.name, book)
  def play(self,friend):
    return "{} is playing with {}!".format(self.name, friend)
  def watch(self, tv_show, friend):
    return "{} is watching {} with {}!".format(self.name, tv_show, friend)
named = myname("Ayush", 11)
print(named.read("Harry Potter"))
print(named.play("Harry Potter"))
print(named.watch("Harry Potter", "Harry Potter"))
print("")
#Polymorphism
class Parrot:
  def fly(self):
    print("Parrot can fly")
  def swim(self):
    print("Parrot can't swim")
class penguin:
  def fly(self):
    print("Penguin can't fly")
  def swim(self):
    print("Penguin can swim")
def flying(bird): #common interface
  bird.fly()
P = Parrot()
p = penguin()
flying(p)
flying(P)
def swim(bird):
  bird.swim()
swim(p)
swim(P)