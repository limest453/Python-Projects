import math as m

list = {1, 2, 3, 4}
print(len(list))
print(m.sqrt(169))
print(m.factorial(100))
print(m.factorial(6))


def my_name():
    print("I am printing this with the help of functions")


def hello(i, x):
    area = i * x
    print(area)
    return area


def diamater(r):
    return 2 * r


def volume(r):
  return(4/3) * 3.14 * r * r * r
  


my_name()
hello(2, 3)
radius = int(input("what is the radius of your sphere? "))
d = diamater(radius)
print("The diamater of your sphere is", d)
v = volume(radius)
print("The volume of your sphere is", v)
