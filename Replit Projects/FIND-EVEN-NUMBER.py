sum = 0
number = 0
nestedtuple = ((1,2,3,4,5,6,7,8,9),  (1,5,6,4,3), (56,76,32))
print(nestedtuple)
for i in nestedtuple:
  for x in i:
    number += 1
    sum += x
print("")
print("The sum of all the elements in the list are", sum)
print("")
print("There are", number, "of elements in the list")

