mylist = ["1", "done", "milk", "wow", "5"]
print(mylist)
answer = int(input("Find the length of the given list"))
print("")
if answer == len(mylist):
  print("correct that is the length of this list")
else:
  print("wrong, the correct answer is", len(mylist))
print("")
mylist.insert(5, mylist[0])
mylist.insert(-1, mylist[4])
mylist.pop(0)
mylist.pop(4)
mylist.insert(0, mylist[3])
mylist.pop(4)
print(mylist)
mylist1 = [1, 2, 3, 4, 5,6,7,8,9]
size = len(mylist1)
print(size)
x = mylist1[0]
mylist1[0] = mylist1[size-1]
mylist1[size-1] = x
print(mylist1)