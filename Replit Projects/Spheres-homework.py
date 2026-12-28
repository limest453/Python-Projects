L = 0
W = 0
def rectangle():
  L = int(input("Enter the length of the rectangle "))
  W = int(input("Enter the bredth of the rectange "))
  area = L * W
  perimeter = L + L + W + W
  if L == W:
    print("That is a square!")
    print("The area of your square is", area)
    print("The perimeter of your square is", perimeter)
  else:
    print("The area of your rectange is", area)
    print("The perimeter of your rectange is", perimeter)
def books():
  books = int(input("How many books do you have? "))
  shelves = int(input("How many shelves do you have? "))
  each = round(books/shelves)
  print("You should put", each,"books in each of your shelves to make it look even and nice")

rectangle()
books()
