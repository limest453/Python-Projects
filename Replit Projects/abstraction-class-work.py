class computer:
  def __init__(self):
    self.maxprice = 900
  def sell(self):
    print("selling price: {}".format(self.maxprice))
  def setmaxprice(self,price):
    self.maxprice = price
tech_shop = computer()
tech_shop.sell()
tech_shop.setmaxprice(1000)
#Abstraction is hiding the irrelevent or not needed to know parts/code of a project, it decreases the complexity of a project by letting the user use it instead of seeing how it works.
from abc import ABC, abstractmethod
class animal(ABC):
  def move(self):
    pass
class human(animal):
  def move(self):
    print("I can walk and run")
class snake(animal):
  def move(self):
    print("I can crawl and slither")
class dog(animal):
  def move(self):
    print("I can bark")
class lion(animal):
  def move(self):
    print("I can roar")
stuff = snake()
stuff.move()
stuff1 = human()
stuff1.move()
stuff2 = dog()
stuff2.move()
stuff3 = lion()
stuff3.move()


