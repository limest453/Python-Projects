#way 1
number = int(input("Enter the number of which table you want "))
if number < 20 and number > 1:
 for i in range(0, number + number + 1):
   print("{} x {} = {}".format(number, i, number*i))
else:
  print("not valid")
#way 2 (with lists)
number1 = int(input("Enter the number of which table you want "))
mylist = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
for i in range(0, len(mylist) + 1, number1):
  print("{} x {} = {}".format(number1, i, number1*i))