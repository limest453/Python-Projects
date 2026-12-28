#tuple is a collection of elements that are unchangeable
tuple = ("Bob", "Dave", "Jack", "Jake", "Jeremy", "Timothy", "Ayush")
print(tuple)
print(tuple[-1])
print(tuple[2:5])
tuple1 = (1,2,3,4,5,6,7,8,9)
tupleboolean = (True,False,True,False,True,False)
tuplefloat = (2.3,4.5,5.6,7.8,2.3,1.2)
for i in tupleboolean:
  print(i,end = "")
print("")
i = 0
while i < len(tupleboolean):
  print(tupleboolean[i])
  i +=1
nestedtuple = (tuple1 + tupleboolean + tuplefloat)
print(nestedtuple)
print(nestedtuple.count(2.3))
print(tupleboolean.count(True))
print(nestedtuple.index(4.5))
tuple2 = (1,2,3,4,5)
tuple3 = (6,7,8,9,10)
tuple4 = (tuple2 + tuple3)
print(tuple4)
print(tuple4[-2])
print(tuple4.count(i))
