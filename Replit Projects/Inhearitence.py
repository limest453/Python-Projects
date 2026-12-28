#Types of inheritance
#1. Single (1 base class and 1 derived class)
#2. Multiple (More than 1 base class and 1 derived class)
#3. Multi-level (1 base class, 1 intermediate class and 1 derived class)
#4. Hierarchical (1 base and more that 1 derived)
class student:
    def __init__(self, name):
        self.name = name
    def myname(self):
        print("Hi! My name is {}!".format(self.name))
Identity = student("Ayush")
Identity.myname()
Identity1 = student("Adam")
Identity1.myname()
Identity2 = student("Jaden")
Identity2.myname()
Identity3 = student("Rishabh")
Identity3.myname()
Identity4 = student("Rayan")
Identity4.myname()
Identity5 = student("Anay")
Identity5.myname()
Identity6 = student("Jaden")
Identity6.myname()
Identity7 = student("Leo")
Identity7.myname()
Identity8 = student("Duncan")
Identity8.myname()
Identity9 = student("Ahmed")
Identity9.myname()
Identity10 = student("Mohammed")
Identity10.myname()
print("")
class animals:
  def dog(self, name):
    self.name = name
    print("Hello! My name is {}!".format(self.name))
    print("I can bark!")
abilities = animals()
abilities.dog("Rover")
print("")
class polygon:
  def __init__(self, sides):
    self.sides = sides
  def perimeter(self):
    perimeter = sum(self.sides)
    return perimeter
class quadrilateral(polygon):
  def info(self):
    print("Hello! This is a quadtrilatural!")
class pentagon(polygon):
  def info(self):
    print("Hello! This is a pentagon!")
q = quadrilateral([3,6,9,7])
p = q.perimeter()
print("The perimeter is", p)
