def square():
  L = int(input("Enter the length of the square"))
  W = int(input("Enter the width of the square"))
  area = L*W
def triangle():
  H = int(input("Enter the perpendicular height of the triangle"))
  B = int(input("Enter the base of the triangle"))
  area = 0.5*B*H
  print("The area of your triangle is", area)
def rectange():
 L = int(input("Enter the length of the rectangle"))
 W = int(input("Enter the width of the rectange"))
 area = L*W
 print("The area of your rectangle is", area)
print("Enter 1 for a triangle")
print("Enter 2 for a rectangle")
print("Enter 3 for a square")
choice = int(input("Enter either 1, 2 or 3"))
if choice == 1:
  triangle()
elif choice == 2:
  rectange()
elif choice == 3:
  square()
