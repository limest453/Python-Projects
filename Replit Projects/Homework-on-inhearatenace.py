class box:
  box_is_from = "United States Of America"
  def __init__(self, size):
    self.size = size
    print("The size of the box is {}cm!".format(size))
paper = box(23)
print("")
class student:
  age = 12 #age is a class variable
  def __init__(self,name): #function is a method
    self.name = name #name is an instant variable
    print("My name is", name)
  def class_(self): #function is a method
    print("I am in class 7O")
school = student("Ayush") #calling a class, which contains a method
school.class_() #calling a method
print("I am", school.age, "years old") 
print("")