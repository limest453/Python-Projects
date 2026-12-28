mylist = ["1", "done", "milk", "wow", "5"]
#prints from any point to the end
print(mylist[0: len(mylist)])
#prints from any point to any point
print(mylist[1: 4])
#prints from any point to the end
print(mylist[3:])
#prints mylist
print(mylist[:])
#prints the list, skipping 1 element every time
print(mylist[::2])
#prints mylist backwards
print(mylist[::-1])
#same as 1 : but can start from any point and go backwards or skip some elements
print(mylist[::])
#prints mylist without brackets or quotations
for i in mylist:
  print(i,end = " ")
print("")
#prints mylist without brackets or quotations backwards
for i in mylist[::-1]:
  print(i, end = " ")
print("")
#prints mylist without brackets or quotations backwards
for i in range(-1, -len(mylist)-1, -1):
  print(mylist[i], end = " ")
print("")
#adds any item to the list end of the list
mylist1 = ["1", "done", "milk", "wow", "5"]
mylist1.append("hello")
print(mylist1)
#adds more than 1 item to the end of the list
mylist2 = ["1", "done", "milk", "wow", "5"]
mylist2.extend(["4", "5", "hihihihihihihhiihhihihihihih"])
print(mylist2)
#adds the individual characters of your string
mylist3 = ["1", "done", "milk", "wow", "5"]
mylist3.extend("byebyebeybeyebyebeyebye")
print(mylist3)
#removes the item of which you wrote
mylist4 = ["1", "done", "milk", "wow", "5"]
mylist4.remove("done")
print(mylist4)
#removes the item of which value you put
mylist5 = ["1", "done", "milk", "wow", "5"]
mylist5.pop(2)
print(mylist5)
#adds any string to any point on the list
mylist6 = ["1", "done", "milk", "wow", "5"]
mylist6.insert(3, "don")
print(mylist6)