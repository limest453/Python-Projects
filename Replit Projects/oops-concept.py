#oops stands for object oriented programming
#The 6 concepts of oops are class
#1. class
#2. object
#3. inheritance
#4. encapsulation
#5. polymorphism
#6. abstraction
#defined the class with the keyword class and created an object. If you dont want to put anything inside the class write pass
class person(): #class with the name person
  pass #dont't want to write anything in the class, so pass
p1 = person() #called class in object
#created a class mentioning the type as food, made a function and wrote text inside. Made a object and called the class in it and called the function in it
class fruits(): #class with the name fruit
  type = "food" #type of class variable
  def f1(self): #function with the name f1 and an argument as self
    print("This is a type of fruit accessed through object")#print text
apple = fruits() #called class in object
apple.f1() #called funtion in object
#made a class with an __init__ function with argument, made an object with the values of the arguments and printed the values
class Person(): #class with the name Person
  def __init__(self, name, age):#__init__ can initialize functions just with calling the class, the function has 3 argument(self,name,age)
    self.name = name #self parimeter is the reference of the class and 
    self.age = age #is used to access variables belonging to the class
P1 = Person("Ayush", 11) #added function arguments to object
print(P1.name) #printing name value
print(P1.age) #printing age value

    