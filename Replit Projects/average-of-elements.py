mylist = ["1", "done", "milk", "wow", "5"]
mylist[1] = "don"
print(mylist)
mylist1 = ["6", "2", "7", "4", "8", "9", "5", "3.56", "1", "3"]
mylist1.sort()
print(mylist1)
mylist2 = ["ayush", "done", "milk", "wow", "crack"]
mylist2.sort()
print(mylist2)
mylist3 = ["ayush", "done", "milk", "wow", "crack"]
mylist3.sort(reverse = True)
print(mylist3)
print(mylist2 + mylist3)
nestedlist = [["1", "done", "milk", "wow", "5"], ["ayush", "done", "milk", "wow", "crack"], ["6", "2", "7", "4", "8", "9", "5"]]
print(nestedlist)
print(nestedlist[0][3])
nestedlist1 = [[1, 2, 22, 4, 7], [45, 56, 23, 65, 3], [3.45, 34, 87, 9, 8]]
sum = 0
count = 0
for i in nestedlist1:
  for x in i:
    count += 1
    sum += x
print(sum)
print(count)
average = sum/count
print("The average of the list is", average)
animals = ["Giraffe", "Lion", "Peakock", "Emu", "Eagle", "Camel", "Tiger"]
newlist = []
for x in animals:
  if "e" in x:
    newlist.append(x)
  elif "E" in x:
    newlist.append(x)
  else:
    newlist.append("WWWWWWWWWWWWWWWWWWW")
print(newlist)